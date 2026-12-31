// S.T. Engine — установщик по лицензии: ставит набор плана, проверяет каждый
// навык собственным скриптом (--self-test) и печата��т отчёт.
// Ни одного сетевого вызова: всё работает с локальными файлами.
import fs from 'node:fs';
import path from 'node:path';
import { spawnSync } from 'node:child_process';

import { allowedSkills, checkLicense, decodeKey, tierInfo } from './st-license.mjs';

const SELF_TEST = '--self-test';

// Версия навыка из skill.yaml.
export function skillVersion(dir) {
  const f = path.join(dir, 'skill.yaml');
  if (!fs.existsSync(f)) return '';
  const m = fs.readFileSync(f, 'utf8').match(/^version:\s*"?([^"\n]+)"?/m);
  return m ? m[1].trim() : '';
}

// Путь к скрипту навыка: skill.yaml → scripts/<name>.py.
export function skillScript(dir) {
  const mf = path.join(dir, 'skill.yaml');
  let name = null;
  if (fs.existsSync(mf)) {
    const m = fs.readFileSync(mf, 'utf8').match(/^script:\s*"?([^"\n]+)"?/m);
    if (m) name = m[1].trim();
  }
  if (!name) {
    const sd = path.join(dir, 'scripts');
    if (fs.existsSync(sd)) {
      const files = fs.readdirSync(sd).filter((f) => f.endsWith('.py') && !f.startsWith('_'));
      if (files.length) name = files.sort()[0];
    }
  }
  return name ? path.join(dir, 'scripts', name) : null;
}

// Установленные навыки в целевых каталогах: имя → каталог.
export function installedSkills(targets) {
  const out = new Map();
  for (const t of targets) {
    if (!fs.existsSync(t)) continue;
    for (const d of fs.readdirSync(t)) {
      const dir = path.join(t, d);
      if (fs.existsSync(path.join(dir, 'SKILL.md'))) {
        if (!out.has(d)) out.set(d, dir);
      }
    }
  }
  return out;
}

// Самопроверка навыка: его собственный скрипт с --self-test.
export function selfTest(dir) {
  const script = skillScript(dir);
  if (!script || !fs.existsSync(script)) {
    return { ok: false, code: null, reason: 'нет скрипта', output: '' };
  }
  const res = spawnSync('python3', [script, SELF_TEST], { encoding: 'utf8', timeout: 60000 });
  if (res.error) return { ok: false, code: null, reason: res.error.message, output: '' };
  const code = res.status === null ? 1 : res.status;
  return { ok: code === 0, code, reason: code === 0 ? '' : `код возврата ${code}`, output: (res.stdout || '').trim() };
}

function copyDir(src, dst) {
  fs.mkdirSync(dst, { recursive: true });
  for (const e of fs.readdirSync(src, { withFileTypes: true })) {
    const s = path.join(src, e.name), d = path.join(dst, e.name);
    if (e.isDirectory()) copyDir(s, d);
    else fs.copyFileSync(s, d);
  }
}

// skill_core рядом с каталогом навыков: адаптеры ищут пакет skill_core рядом с собой.
export function ensureSkillCore(pkgRootDir, targets, force) {
  const src = path.join(pkgRootDir, 'skill_core');
  if (!fs.existsSync(src)) return { copied: 0, skipped: 0 };
  let copied = 0, skipped = 0;
  const seen = new Set();
  for (const t of targets) {
    const dst = path.join(path.dirname(path.resolve(t)), 'skill_core');
    if (seen.has(dst)) continue;
    seen.add(dst);
    if (fs.existsSync(dst) && !force) { skipped++; continue; }
    fs.rmSync(dst, { recursive: true, force: true });
    copyDir(src, dst);
    copied++;
  }
  return { copied, skipped };
}

// Установка навыка в целевые каталоги. Возвращает true/false.
export function installSkill(srcDir, name, targets) {
  for (const t of targets) {
    const dst = path.join(t, name);
    fs.rmSync(dst, { recursive: true, force: true });
    copyDir(srcDir, dst);
  }
  return true;
}

// Набор навыков плана (по лицензии) — список имён.
export function planSkillSet(pkgRootDir, license) {
  const { allowed, plan } = allowedSkills(pkgRootDir, license);
  return { names: allowed, plan };
}

export function tierLine(pkgRootDir, plan) {
  const tier = tierInfo(pkgRootDir, plan);
  if (!tier) return '';
  const price = tier.priceRub ? `${tier.priceRub} ₽` : 'бесплатно';
  return `${tier.title} — ${price}`;
}

// Основной сценарий: engine [verify|status|update]
export function runEngine(pkgRootDir, targets, sub, opts) {
  const license = opts.license;
  const manifest = JSON.parse(fs.readFileSync(path.join(pkgRootDir, 'skills.json'), 'utf8'));
  const byName = new Map(manifest.skills.map((s) => [s.name, s]));
  const sourceOf = (name) => path.join(pkgRootDir, 'skills', name);
  const hasSource = (name) => fs.existsSync(path.join(sourceOf(name), 'SKILL.md'));

  const gate = allowedSkills(pkgRootDir, license);
  const check = license ? checkLicense(pkgRootDir, license) : null;

  if (sub === 'status') {
    const installed = installedSkills(targets);
    const allowed = new Set(gate.allowed);
    let covered = 0, blocked = 0;
    for (const name of installed.keys()) {
      if (allowed.has(name)) covered++; else blocked++;
    }
    console.log('S.T. Engine — состояние установки\n');
    console.log(`Каталоги: ${targets.join(', ')}`);
    console.log(`Установлено навыков: ${installed.size}`);
    console.log(`  разрешено лицензией: ${covered}`);
    if (blocked) console.log(`  установлено без разрешения: ${blocked}`);
    if (license) {
      const decoded = decodeKey(license.key || '');
      const src = check && check.ok ? 'файл или переменная окружения' : 'недействительна';
      const planName = (check && check.plan) || (decoded.ok ? decoded.plan : '') || 'неизвестен';
      console.log(`\nЛицензия: ${planName} (${src})`);
      console.log(`Ключ: ${license.key || '—'}`);
      const expiry = (check && check.expiresAt) || (decoded.ok ? decoded.expiresAt : '');
      console.log(`Срок до: ${expiry || 'бессрочно'}`);
      if (check && check.expiresAt) {
        console.log(`Осталось дней: ${check.daysLeft}`);
      }
      if (check && !check.ok) console.log(`Статус: ${check.reason}`);
    } else {
      console.log('\nЛицензия: нет (ключа не найдено)');
      console.log('Разрешены только бесплатные навыки.');
      console.log(`Тарифы: ${tierLine(pkgRootDir, 'pro')}`);
    }
    return check && license && !check.ok ? 1 : 0;
  }

  if (sub === 'verify') {
    const installed = installedSkills(targets);
    const allowed = new Set(gate.allowed);
    let ok = 0, bad = 0, skipped = 0;
    const errors = [];
    for (const [name, dir] of installed) {
      if (!allowed.has(name)) { skipped++; continue; }
      const st = selfTest(dir);
      if (st.ok) { console.log(`  ✓ ${name}`); ok++; }
      else { console.log(`  ✗ ${name} — ${st.reason}`); errors.push(`${name}: ${st.reason}`); bad++; }
    }
    console.log(`\nПроверено: ${ok}, ошибок: ${bad}${skipped ? `, пропущено (нет лицензии): ${skipped}` : ''}`);
    if (errors.length) console.log('Ошибки:\n  ' + errors.join('\n  '));
    return bad === 0 ? 0 : 1;
  }

  if (sub === 'update') {
    const installed = installedSkills(targets);
    const allowed = new Set(gate.allowed);
    let updated = 0, same = 0, failed = 0, skipped = 0;
    const errors = [];
    for (const [name, dir] of installed) {
      if (!allowed.has(name)) { skipped++; continue; }
      if (!hasSource(name)) { skipped++; continue; }
      const src = sourceOf(name);
      const newVer = skillVersion(src);
      const curVer = skillVersion(dir);
      if (newVer && curVer && newVer === curVer) {
        same++;
        continue;
      }
      ensureSkillCore(pkgRootDir, targets, opts.force);
      installSkill(src, name, targets);
      const st = selfTest(path.join(targets[0], name));
      if (st.ok) {
        console.log(`  ↑ ${name}  ${curVer || '—'} → ${newVer || '—'}`);
        updated++;
      } else {
        console.log(`  ✗ ${name} — обновление не прошло проверку: ${st.reason}`);
        errors.push(`${name}: ${st.reason}`);
        failed++;
      }
    }
    console.log(`\nОбновлено: ${updated}, без изменений: ${same}, ошибок: ${failed}${skipped ? `, пропущено: ${skipped}` : ''}`);
    if (errors.length) console.log('Ошибки:\n  ' + errors.join('\n  '));
    return failed === 0 ? 0 : 1;
  }

  // engine — установка набора плана и проверка каждого навыка.
  if (!license) {
    console.error('Ключ не найден. Задайте ключ: --key "ST-XXXX-XXXX-XXXX:<подпись>"');
    console.error('или переменную окружения ST_SKILLS_LICENSE.');
    console.error(`Без ключа доступны бесплатные навыки: ${allowedSkills(pkgRootDir, null).allowed.join(', ')}`);
    console.error(`Тарифы: ${tierLine(pkgRootDir, 'pro')} · ${tierLine(pkgRootDir, 'lifetime')} · ${tierLine(pkgRootDir, 'team')}`);
    return 1;
  }
  if (check && !check.ok) {
    console.error(`Лицензия недействительна: ${check.reason}`);
    if (check.reason === 'expired') console.error(`Срок истёк ${check.expiresAt}. Продлите подписку — тарифы: ${tierLine(pkgRootDir, 'pro')}`);
    return 1;
  }

  const plan = gate.plan;
  const wanted = gate.allowed;
  console.log(`S.T. Engine — установка по тарифу «${plan}»\n`);
  const installed = installedSkills(targets);
  let installedCount = 0, skippedCount = 0, missing = 0;
  const missingNames = [];
  for (const name of wanted) {
    if (!hasSource(name)) { missing++; missingNames.push(name); continue; }
    if (installed.has(name) && !opts.force) { skippedCount++; continue; }
    installSkill(sourceOf(name), name, targets);
    installedCount++;
  }
  ensureSkillCore(pkgRootDir, targets, opts.force);
  console.log(`Установлено: ${installedCount}, уже было: ${skippedCount}`);
  if (missing) console.log(`Нет в пакете: ${missingNames.join(', ')}`);

  // Проверка каждого навыка его собственным скриптом.
  const nowInstalled = installedSkills(targets);
  let verified = 0, errors = 0;
  const errorList = [];
  for (const name of wanted) {
    if (!hasSource(name)) continue;
    const dir = nowInstalled.get(name);
    if (!dir) { errors++; errorList.push(`${name}: не установлен`); continue; }
    const st = selfTest(dir);
    if (st.ok) { verified++; }
    else { errors++; errorList.push(`${name}: ${st.reason}`); }
  }
  console.log(`\nПроверено: ${verified}, ошибок: ${errors}`);
  if (errorList.length) console.log('Ошибки:\n  ' + errorList.join('\n  '));
  console.log(`\nИтог: установлено ${installedCount + skippedCount} из ${wanted.length}, проверено ${verified}, ошибок ${errors}`);
  if (errors) return 1;
  return 0;
}
