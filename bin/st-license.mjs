// Лицензия S.T. Engine на стороне CLI: разбор ключа, проверка подписи Ed25519,
// чтение файла лицензии и окружения. Всё офлайн, без единого сетевого вызова.
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import { createRequire } from 'node:module';

const req = createRequire(import.meta.url);

export const ALPHABET = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
export const KEY_PREFIX = 'ST-';
export const SINGLE_KEY_PREFIX = 'SK-';
export const PLAN_CODES = { free: 1, pro: 2, lifetime: 3, team: 4, single: 5 };
export const CODE_PLANS = { 1: 'free', 2: 'pro', 3: 'lifetime', 4: 'team', 5: 'single' };
export const SINGLE_PLAN_CODE = 5;
export const EPOCH_2020 = Date.UTC(2020, 0, 1);
const DAY = 86400000;

export function publicKeyPath(pkgRootDir) {
  const env = process.env.ST_SKILLS_PUBLIC_KEY;
  if (env && fs.existsSync(env)) return env;
  return path.join(pkgRootDir, 'keys', 'st_public.pem');
}

export function loadPublicKey(pkgRootDir) {
  const p = publicKeyPath(pkgRootDir);
  if (!fs.existsSync(p)) return null;
  return req('node:crypto').createPublicKey(fs.readFileSync(p, 'utf8'));
}

// Разбор ST-XXXX-XXXX-XXXX: план, день срока, случайная часть.
export function decodeKey(key) {
  const k = String(key || '').trim().toUpperCase();
  if (!k) return { ok: false, reason: 'empty' };
  let prefix;
  let body;
  if (k.startsWith(SINGLE_KEY_PREFIX)) {
    prefix = SINGLE_KEY_PREFIX;
    body = k.slice(SINGLE_KEY_PREFIX.length).replace(/-/g, '');
  } else if (k.startsWith(KEY_PREFIX)) {
    prefix = KEY_PREFIX;
    body = k.slice(KEY_PREFIX.length).replace(/-/g, '');
  } else {
    return { ok: false, reason: 'bad_format' };
  }
  if (body.length !== 12 || [...body].some((c) => !ALPHABET.includes(c))) return { ok: false, reason: 'bad_format' };
  let value = 0;
  for (const c of body) value = value * 32 + ALPHABET.indexOf(c);
  const planCode = Math.floor(value / 2 ** 57) & 0x7;
  const expDay = Math.floor(value / 2 ** 42) & 0x7fff;
  const nonce = value % 2 ** 42;
  const plan = CODE_PLANS[planCode];
  if (!plan) return { ok: false, reason: 'unknown_plan' };
  if ((prefix === SINGLE_KEY_PREFIX) !== (planCode === SINGLE_PLAN_CODE)) {
    return { ok: false, reason: 'prefix_plan_mismatch' };
  }
  return {
    ok: true, key: k, plan, planCode, expDay, prefix,
    expiresAt: expDay ? new Date(EPOCH_2020 + expDay * DAY).toISOString().slice(0, 10) : '',
  };
}

export function signMessage(key, planCode, expDay, skill = '') {
  let base = `ST-SKILLS-1|${String(key).trim().toUpperCase()}|${planCode}|${expDay}`;
  if (planCode === SINGLE_PLAN_CODE) base += `|${String(skill || '').trim()}`;
  return Buffer.from(base, 'utf8');
}

// Проверка подписи Ed25519. Возвращает {ok, reason}.
export function verifySignature(publicKey, key, planCode, expDay, signatureB64, skill = '') {
  if (!publicKey) return { ok: false, reason: 'no_public_key' };
  let sig;
  try {
    sig = Buffer.from(String(signatureB64 || '').trim(), 'base64');
  } catch {
    return { ok: false, reason: 'bad_signature_encoding' };
  }
  if (sig.length !== 64) return { ok: false, reason: 'bad_signature' };
  try {
    const good = req('node:crypto').verify(null, signMessage(key, planCode, expDay, skill), publicKey, sig);
    return good ? { ok: true, reason: '' } : { ok: false, reason: 'bad_signature' };
  } catch {
    return { ok: false, reason: 'bad_signature' };
  }
}

// Принимает объект лицензии или строку-токен "KEY:BASE64SIG".
export function parseLicenseToken(value) {
  const raw = String(value || '').trim();
  if (!raw) return null;
  if (raw.startsWith('{')) {
    try { return JSON.parse(raw); } catch { return null; }
  }
  const parts = raw.split(/[:|]/);
  if (parts.length >= 3) {
    // Формат тарифа single: KEY:BASE64SIG:SKILL — навык тоже входит в подпись.
    return { key: parts[0].trim(), signature: parts[1].trim(), skill: parts.slice(2).join(':').trim() };
  }
  if (parts.length >= 2) return { key: parts[0].trim(), signature: parts.slice(1).join(':').trim() };
  return { key: raw, signature: '' };
}

export function licenseFilePath() {
  return path.join(os.homedir(), '.st-skills', 'license.json');
}

// Читает лицензию: файл ~/.st-skills/license.json, затем переменная ST_SKILLS_LICENSE.
export function readLicense(pkgRootDir) {
  const file = licenseFilePath();
  let data = null;
  if (fs.existsSync(file)) {
    try { data = JSON.parse(fs.readFileSync(file, 'utf8')); } catch { data = null; }
  }
  const env = process.env.ST_SKILLS_LICENSE;
  if (env) {
    const parsed = parseLicenseToken(env);
    if (parsed) data = parsed;
  }
  if (!data) return null;
  return { ...data, source: env ? 'env' : 'file' };
}

export function writeLicenseFile(license, file) {
  const p = file || licenseFilePath();
  fs.mkdirSync(path.dirname(p), { recursive: true });
  fs.writeFileSync(p, JSON.stringify(license, null, 2) + '\n');
  try { fs.chmodSync(p, 0o600); } catch {}
  return p;
}

// Полная проверка лицензии: подпись, план, срок.
export function checkLicense(pkgRootDir, license, now = new Date()) {
  const res = { ok: false, reason: '', plan: '', key: '', expiresAt: '', daysLeft: 0, expired: false, skill: '' };
  if (!license || typeof license !== 'object') { res.reason = 'no_license'; return res; }
  const parsed = decodeKey(license.key);
  if (!parsed.ok) { res.reason = parsed.reason; return res; }
  const skill = String((license && license.skill) || '');
  const pub = loadPublicKey(pkgRootDir);
  const sig = verifySignature(pub, parsed.key, parsed.planCode, parsed.expDay, license.signature, skill);
  if (!sig.ok) { res.reason = sig.reason; return res; }
  const declared = String(license.plan || parsed.plan).toLowerCase();
  if (declared && declared !== parsed.plan) { res.reason = 'plan_mismatch'; return res; }
  let daysLeft = 0;
  let expired = false;
  if (parsed.expDay) {
    const end = EPOCH_2020 + parsed.expDay * DAY;
    daysLeft = Math.ceil((end - now.getTime()) / DAY);
    expired = daysLeft < 0;
  }
  res.ok = !expired;
  res.reason = expired ? 'expired' : '';
  res.plan = parsed.plan;
  res.key = parsed.key;
  res.expiresAt = parsed.expiresAt;
  res.daysLeft = daysLeft;
  res.expired = expired;
  res.skill = skill;
  return res;
}

// Навыки, разрешённые лицензией: бесплатные 5 + навыки плана (packs.json).
export function allowedSkills(pkgRootDir, license, now = new Date()) {
  const packs = JSON.parse(fs.readFileSync(path.join(pkgRootDir, 'packs.json'), 'utf8'));
  const skills = JSON.parse(fs.readFileSync(path.join(pkgRootDir, 'skills.json'), 'utf8'));
  const tiers = (packs.pricing && packs.pricing.tiers) || [];
  const freeTier = tiers.find((t) => t.id === 'free');
  const free = new Set([...(freeTier ? (freeTier.skills || freeTier.includes || []) : [])]);
  for (const s of skills.skills || []) if (s.free) free.add(s.name);
  const freeList = [...free].sort();
  if (!license) return { allowed: freeList, status: 'no_key', plan: 'free' };
  const check = checkLicense(pkgRootDir, license, now);
  if (!check.ok) return { allowed: freeList, status: check.reason || 'invalid', plan: check.plan || 'free', check };
  const tier = tiers.find((t) => t.id === check.plan);
  const known = new Set((skills.skills || []).map((s) => s.name));
  const names = new Set(free);
  if (check.plan === 'single') {
    const skill = String(check.skill || '');
    if (!skill) return { allowed: freeList, status: 'bad_skill', plan: 'single', check };
    names.add(skill);
    return { allowed: [...names].sort(), status: 'ok', plan: 'single', check };
  }
  if (tier && check.plan !== 'free') {
    for (const n of tier.skills || tier.includes || []) if (known.has(n)) names.add(n);
  }
  return { allowed: [...names].sort(), status: 'ok', plan: check.plan, check };
}

export function tierInfo(pkgRootDir, plan) {
  const packs = JSON.parse(fs.readFileSync(path.join(pkgRootDir, 'packs.json'), 'utf8'));
  const tiers = (packs.pricing && packs.pricing.tiers) || [];
  const tier = tiers.find((t) => t.id === plan);
  return tier || null;
}
