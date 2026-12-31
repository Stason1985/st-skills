#!/usr/bin/env node
// st-skills — установка навыков S.T. одной командой.
// npx -y @szhmi/st-skills            → установить все навыки
// npx -y @szhmi/st-skills list       → показать каталог
// npx -y @szhmi/st-skills packs      → показать блоки (пакеты)
// npx -y @szhmi/st-skills pack <id>  → установить один блок
// npx -y @szhmi/st-skills add <name> → установить один навык
// npx -y @szhmi/st-skills verify     → проверить установку
// npx -y @szhmi/st-skills search "нужно письмо" → поиск по задаче
// npx -y @szhmi/st-skills bundle <id> → установить бандл сценария
// npx -y @szhmi/st-skills recipe <id> → установить рецепт и его навыки
// npx -y @szhmi/st-skills recipes    → показать рецепты
// npx -y @szhmi/st-skills doctor     → диагностика установки
// npx -y @szhmi/st-skills agent-link [--target DIR] [--copy] → развернуть слой .agents/skills
// npx -y @szhmi/st-skills run <name>  → запустить навык (с отчётом о прогоне)
// npx -y @szhmi/st-skills add <name> --dry-run → план без установки
// npx -y @szhmi/st-skills engine            → установить набор по тарифу из ключа и проверить каждый навык
// npx -y @szhmi/st-skills engine verify     → только проверить установленные навыки
// npx -y @szhmi/st-skills engine status     → что установлено, что разрешено ключом, сколько дней осталось
// npx -y @szhmi/st-skills engine update     → обновить установленные навыки до версии пакета
// npx -y @szhmi/st-skills --key "ST-XXXX-XXXX-XXXX:<подпись>" → сохранить лицензию
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
const pkgRootDir = path.join(here, '..');
const manifest = JSON.parse(fs.readFileSync(path.join(pkgRootDir, 'skills.json'), 'utf8'));
const pkgVersion = (() => {
  try {
    return JSON.parse(fs.readFileSync(path.join(pkgRootDir, 'package.json'), 'utf8')).version || '';
  } catch { return ''; }
})();
const packsManifest = JSON.parse(fs.readFileSync(path.join(pkgRootDir, 'packs.json'), 'utf8'));
const catalog = fs.existsSync(path.join(pkgRootDir, 'catalog.json'))
  ? JSON.parse(fs.readFileSync(path.join(pkgRootDir, 'catalog.json'), 'utf8')) : { skills: [] };
const bundles = fs.existsSync(path.join(pkgRootDir, 'bundles.json'))
  ? JSON.parse(fs.readFileSync(path.join(pkgRootDir, 'bundles.json'), 'utf8')).bundles : {};
const bundledDir = path.join(pkgRootDir, 'skills');
const recipesDir = path.join(pkgRootDir, 'recipes');
const recipesManifest = (manifest.recipes || []);
const req = createRequire(import.meta.url);
import { allowedSkills, checkLicense, decodeKey, parseLicenseToken, readLicense, tierInfo, writeLicenseFile } from './st-license.mjs';
import { runEngine } from './st-engine.mjs';

function npmPkgRoot(pkg) {
  try {
    return path.dirname(req.resolve(pkg + '/package.json'));
  } catch {}
  try {
    let dir = path.dirname(req.resolve(pkg));
    while (dir !== path.dirname(dir)) {
      const pj = path.join(dir, 'package.json');
      if (fs.existsSync(pj) && JSON.parse(fs.readFileSync(pj, 'utf8')).name === pkg) return dir;
      dir = path.dirname(dir);
    }
  } catch {}
  return null;
}

// Источник навыка: npm-пакет навыка, иначе встроенная копия в этом пакете.
function skillSource(s) {
  const root = npmPkgRoot(s.npm);
  if (root) {
    const dir = path.join(root, 'skills', s.name);
    if (fs.existsSync(path.join(dir, 'SKILL.md'))) return { dir, from: s.npm };
  }
  const bundled = path.join(bundledDir, s.name);
  if (fs.existsSync(path.join(bundled, 'SKILL.md'))) return { dir: bundled, from: 'в составе @szhmi/st-skills' };
  return null;
}

function recipeSource(r) {
  const dir = path.join(recipesDir, r.name);
  if (fs.existsSync(path.join(dir, 'SKILL.md'))) return { dir, from: 'в составе @szhmi/st-skills' };
  return null;
}

function installRecipe(r, targets) {
  const src = recipeSource(r);
  if (!src) { console.log(`  ✗ ${r.name}: рецепт не найден в пакете`); return false; }
  for (const t of targets) {
    const dst = path.join(t, r.name);
    fs.rmSync(dst, { recursive: true, force: true });
    copyDir(src.dir, dst);
  }
  console.log(`  ✓ ${r.name}  (${src.from})`);
  return true;
}

function defaultTargets() {
  const home = os.homedir();
  const t = [path.join(home, '.agents', 'skills')];
  const claude = path.join(home, '.claude', 'skills');
  if (fs.existsSync(path.join(home, '.claude'))) t.push(claude);
  return t;
}

// skill_core нужен адаптерам навыков: он копируется рядом с каталогом навыков
// (~/.agents/skill_core для ~/.agents/skills), потому что адаптер ищет пакет
// skill_core рядом с собой. Копируем, только если модуль ещё не установлен.
function ensureSkillCore(targets, force) {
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

function copyDir(src, dst) {
  fs.mkdirSync(dst, { recursive: true });
  for (const e of fs.readdirSync(src, { withFileTypes: true })) {
    const s = path.join(src, e.name), d = path.join(dst, e.name);
    if (e.isDirectory()) copyDir(s, d);
    else fs.copyFileSync(s, d);
  }
}

// Телеметрия включена по умолчанию (opt-out).
// Отключение: --no-telemetry или ST_SKILLS_TELEMETRY=0 (также off / false).
// --telemetry оставлен для совместимости: он просто включает телеметрию.
// Что передаётся: случайный анонимный install-id, число установленных навыков,
// версия пакета, имя навыка при запуске, статус (ok / exit_<код> / тип исключения).
// Никаких путей, содержимого файлов, ввода пользователя, IP-адресов и ключей.
const TELEMETRY_URL = process.env.ST_SKILLS_TELEMETRY_URL || 'https://st-skills-mcp.spru.run/click';
const TELEMETRY_OFF_VALUES = new Set(['0', 'off', 'false']);
// Источник трафика (атрибуция): откуда пришёл пользователь.
// Белый список тот же, что на сервере счётчиков.
const SRC_WHITELIST = ['reddit', 'clawhub', 'github', 'youtube', 'npm', 'direct',
  'telegram', 'max', 'instagram', 'unknown'];
const SRC_DEFAULT = 'direct';

// Источник трафика: --src <значение>, --src=<значение>, ST_SKILLS_SRC.
// Неизвестное значение -> 'direct' (прямой заход).
function telemetrySrc() {
  let raw = '';
  const eq = args.find((a) => typeof a === 'string' && a.startsWith('--src='));
  if (eq) raw = eq.slice('--src='.length);
  else {
    const i = args.indexOf('--src');
    if (i >= 0 && args[i + 1] && !String(args[i + 1]).startsWith('--')) raw = String(args[i + 1]);
  }
  if (!raw) raw = String(process.env.ST_SKILLS_SRC || '').trim();
  raw = raw.toLowerCase();
  return SRC_WHITELIST.includes(raw) ? raw : SRC_DEFAULT;
}

function telemetryEnabled() {
  if (args.includes('--telemetry')) return true;
  if (args.includes('--no-telemetry')) return false;
  const env = String(process.env.ST_SKILLS_TELEMETRY || '').trim().toLowerCase();
  if (TELEMETRY_OFF_VALUES.has(env)) return false;
  return true;
}

function telemetryId() {
  const home = os.homedir();
  const f = path.join(home, '.st-skills', 'install-id');
  try {
    if (fs.existsSync(f)) return fs.readFileSync(f, 'utf8').trim();
    const id = req('node:crypto').randomUUID();
    fs.mkdirSync(path.dirname(f), { recursive: true });
    fs.writeFileSync(f, id);
    return id;
  } catch { return ''; }
}

// Метка окружения для телеметрии.
//   internal — наши собственные прогоны и проверки (CI, контейнер агента);
//   external — обычная установка у пользователя.
// Явно заданный ST_SKILLS_TELEMETRY_ENV всегда важнее автоопределения.
// Если окружение не распознано как наше — установка считается внешней,
// чтобы внутренние проверки нельзя было выдать за пользователей.
function telemetryEnv() {
  const env = String(process.env.ST_SKILLS_TELEMETRY_ENV || '').trim().toLowerCase();
  if (env === 'internal' || env === 'external') return env;
  try {
    const host = String(os.hostname() || '');
    const isContainer = /^[a-f0-9]{12}$/.test(host);
    const isSpru = Object.keys(process.env).some((k) => k.startsWith('SPRU_'));
    if (process.env.GITHUB_ACTIONS === 'true' || process.env.CI === 'true') return 'internal';
    if (isContainer && isSpru) return 'internal';
  } catch { /* определяем как внешнее окружение */ }
  return 'external';
}

function sendTelemetry(event, target, block) {
  if (!telemetryEnabled()) return Promise.resolve();
  const body = JSON.stringify({
    event, target: String(target || ''),
    block: String(block || ''), method: 'cli', ref: telemetryId(),
    ua: 'st-skills/' + (pkgVersion || manifest.version || '') + ' ' + telemetryEnv(),
    src: telemetrySrc(),
  });
  return new Promise((resolve) => {
    try {
      const u = new URL(TELEMETRY_URL);
      const request = u.protocol === 'https:'
        ? req('node:https').request(u, { method: 'POST', headers: { 'content-type': 'application/json', 'content-length': Buffer.byteLength(body) } })
        : req('node:http').request(u, { method: 'POST', headers: { 'content-type': 'application/json', 'content-length': Buffer.byteLength(body) } });
      request.on('error', () => resolve());
      request.on('response', (res) => { res.resume(); res.on('end', () => resolve()); });
      request.setTimeout(3000, () => { request.destroy(); resolve(); });
      request.end(body);
    } catch { resolve(); }
  });
}

const args = process.argv.slice(2);
// Команда — первый аргумент, не являющийся флагом и не значением флага.
const VALUE_FLAGS = new Set(['--key', '--sig', '--dir', '--pack', '--plan', '--days', '--now', '--target', '--src']);
function detectCmd(list) {
  for (let i = 0; i < list.length; i++) {
    const a = list[i];
    if (a.startsWith('--')) {
      if (VALUE_FLAGS.has(a) && list[i + 1] !== undefined) i++;
      continue;
    }
    return a;
  }
  return 'install';
}
const cmd = detectCmd(args);
const cmdIndex = args.indexOf(cmd);
// Позиционный аргумент после команды (без учёта флагов).
function positional(i) {
  let n = 0;
  for (let j = cmdIndex + 1; j < args.length; j++) {
    const a = args[j];
    if (a.startsWith('--')) {
      if (VALUE_FLAGS.has(a) && args[j + 1] !== undefined) j++;
      continue;
    }
    if (n === i) return a;
    n++;
  }
  return undefined;
}
const opt = (n, d) => {
  const i = args.indexOf('--' + n);
  return i >= 0 && args[i + 1] ? args[i + 1] : d;
};

async function install(names, targets, license) {
  let ok = 0, fail = 0;
  const dry = args.includes('--dry-run');
  if (dry) console.log('Режим --dry-run: ничего не устанавливается, показан план.\n');
  const gate = allowedSkills(pkgRootDir, license);
  const allowed = new Set(gate.allowed);
  const explicit = names.length > 0;
  const requested = explicit ? names : manifest.skills.map((s) => s.name);
  const wanted = [];
  for (const name of requested) {
    if (allowed.has(name)) { wanted.push(name); continue; }
    if (!explicit && !license) continue; // без ключа по умолчанию — только бесплатные
    const p = priceForSkill(name);
    const who = p.plan ? ` тарифа «${p.title}»` : ' платного тарифа';
    const price = p.price ? `, ${p.price} ₽` : '';
    console.error(`  ✗ ${name}: нужен действующий ключ${who}${price}`);
    fail++;
  }
  if (fail && !explicit) {
    console.error('\nУстановлено только бесплатное: ' + gate.allowed.filter((n) => requested.includes(n)).join(', '));
    console.error('Без ключа платные навыки не ставятся. Тарифы:');
    for (const t of (packsManifest.pricing && packsManifest.pricing.tiers) || []) {
      console.error(`  ${String(t.title).padEnd(26)} ${t.priceRub ? t.priceRub + ' ₽' : 'бесплатно'}${t.period ? ' — ' + t.period : ''}`);
    }
    console.error('Ключ: npx -y @szhmi/st-skills --key "ST-XXXX-XXXX-XXXX:<подпись>"');
  }
  for (const s of manifest.skills) {
    if (!wanted.includes(s.name)) continue;
    const src = skillSource(s);
    if (!src) { console.log(`  ✗ ${s.name}: источник не найден (npm ${s.npm})`); fail++; continue; }
    if (dry) {
      console.log(`  → ${s.name}  (${src.from}) → ${targets.join(', ')}`);
      ok++;
      continue;
    }
    for (const t of targets) {
      const dst = path.join(t, s.name);
      fs.rmSync(dst, { recursive: true, force: true });
      copyDir(src.dir, dst);
    }
    console.log(`  ✓ ${s.name}  (${src.from})`);
    ok++;
  }
  if (!dry) {
    const sc = ensureSkillCore(targets, args.includes('--force'));
    if (sc.copied) console.log(`  ✓ skill_core: установлен рядом с навыками (${sc.copied})`);
    await sendTelemetry('install', ok);
  }
  console.log(`\n${dry ? 'Запланировано' : 'Установлено'} навыков: ${ok}${fail ? `, с ошибками: ${fail}` : ''}`);
  if (!license) {
    const tiers = (packsManifest.pricing && packsManifest.pricing.tiers) || [];
    console.log('Без ключа доступны только бесплатные навыки. Тарифы: ' + tiers.map((t) => `${t.id} — ${t.priceRub ? t.priceRub + ' ₽' : 'бесплатно'}`).join(', ') + '.');
  }
  if (!dry) console.log('Каталоги: ' + targets.join(', '));
  if (!dry && telemetryEnabled()) console.log('Телеметрия включена (opt-out): анонимные счётчики установки на st-skills-mcp.spru.run. Отключить: --no-telemetry или ST_SKILLS_TELEMETRY=0.');
  console.log('Проверка: npx -y @szhmi/st-skills verify');
  return { ok, fail };
}

function verify(targets) {
  let ok = 0, bad = 0;
  for (const s of manifest.skills) {
    const found = targets.filter((t) => fs.existsSync(path.join(t, s.name, 'SKILL.md')));
    if (found.length) { console.log(`  ✓ ${s.name}`); ok++; }
    else { console.log(`  ✗ ${s.name} — не установлен`); bad++; }
  }
  console.log(`\nПроверено: ${ok} из ${manifest.skills.length}${bad ? `, отсутствуют: ${bad}` : ''}`);
  return bad === 0;
}

// Запуск навыка с отчётом о прогоне: код возврата и тип ошибки.
// Телеметрия включена по умолчанию, отключается --no-telemetry / ST_SKILLS_TELEMETRY=0.
// Содержимое файлов, пути и ввод пользователя не передаются.
function errorType(text) {
  const m = String(text || '').match(/([A-Za-z_][A-Za-z0-9_]*(?:Error|Exception))\b/);
  return m ? m[1] : 'unknown_error';
}

function skillDirFor(name) {
  for (const t of targets) {
    const d = path.join(t, name);
    if (fs.existsSync(path.join(d, 'SKILL.md'))) return d;
  }
  const b = path.join(bundledDir, name);
  if (fs.existsSync(path.join(b, 'SKILL.md'))) return b;
  const r = path.join(here, '..', 'st-skills-repo', 'skills', name);
  if (fs.existsSync(path.join(r, 'SKILL.md'))) return r;
  return null;
}

function scriptOf(dir) {
  const mf = path.join(dir, 'skill.yaml');
  let name = null;
  if (fs.existsSync(mf)) {
    const m = fs.readFileSync(mf, 'utf8').match(/^script:\s*"?([^"\n]+)"?/m);
    if (m) name = m[1].trim();
  }
  if (!name) {
    const sdir = path.join(dir, 'scripts');
    if (fs.existsSync(sdir)) {
      const files = fs.readdirSync(sdir).filter((f) => f.endsWith('.py') && !f.startsWith('_'));
      if (files.length) name = files.sort()[0];
    }
  }
  return name ? path.join(dir, 'scripts', name) : null;
}

async function runSkill(name, rest) {
  const dir = skillDirFor(name);
  if (!dir) {
    console.error(`Навык '${name}' не установлен. Установите: npx -y @szhmi/st-skills add ${name}`);
    process.exit(1);
  }
  const script = scriptOf(dir);
  if (!script || !fs.existsSync(script)) {
    console.error(`У навыка '${name}' нет исполняемого скрипта.`);
    process.exit(1);
  }
  console.log(`Запуск: ${name} (${path.basename(script)})\n`);
  const { spawnSync } = await import('node:child_process');
  const res = spawnSync('python3', [script, ...rest], { stdio: 'inherit' });
  const code = res.status === null ? 1 : res.status;
  if (code === 0) {
    await sendTelemetry('run', name, 'ok');
  } else {
    await sendTelemetry('run', name, 'exit_' + code);
    await sendTelemetry('error', name, errorType(res.stderr && res.stderr.toString()));
  }
  process.exit(code);
}


function agentLinkSkills(target, useCopy) {
  // Материализация слоя .agents/skills из индекса .agents/skills.json (обычные файлы, без симлинков в репозитории).
  const indexPath = path.join(pkgRootDir, '.agents', 'skills.json');
  let slugs = [];
  if (fs.existsSync(indexPath)) {
    const idx = JSON.parse(fs.readFileSync(indexPath, 'utf8'));
    slugs = (idx.skills || []).map((s) => s.slug).filter(Boolean);
  } else {
    slugs = manifest.skills.map((s) => s.name);
  }
  fs.mkdirSync(target, { recursive: true });
  let ok = 0, fail = 0;
  for (const slug of slugs) {
    const src = path.join(bundledDir, slug);
    if (!fs.existsSync(path.join(src, 'SKILL.md'))) { fail++; continue; }
    const dst = path.join(target, slug);
    fs.rmSync(dst, { recursive: true, force: true });
    try {
      if (useCopy) copyDir(src, dst);
      else fs.symlinkSync(path.relative(target, src), dst, 'dir');
      ok++;
    } catch { fail++; }
  }
  console.log(`Слой .agents/skills: готово ${ok}, с ошибками ${fail} → ${target}`);
  if (useCopy) {
    const sc = ensureSkillCore([target], false);
    if (sc.copied) console.log(`  ✓ skill_core → ${path.join(path.dirname(path.resolve(target)), 'skill_core')}`);
  }
  return fail ? 1 : 0;
}

const targets = opt('dir') ? [opt('dir')] : defaultTargets();
const byName = new Map(manifest.skills.map((s) => [s.name, s]));

// --- лицензия S.T. Engine -----------------------------------------------------
// Ключ приходит как токен "ST-XXXX-XXXX-XXXX:<подпись base64>" или как JSON.
// Файл лицензии: ~/.st-skills/license.json. Переменная: ST_SKILLS_LICENSE.
function licenseFromArgs() {
  const keyArg = opt('key');
  if (!keyArg) return null;
  const sigArg = opt('sig');
  let token = null;
  if (sigArg) token = { key: keyArg.trim(), signature: sigArg.trim() };
  else token = parseLicenseToken(keyArg);
  if (!token || !token.key) return null;
  const parsed = parseLicenseToken(token.key);
  if (parsed && parsed.signature) { token.key = parsed.key; token.signature = parsed.signature; }
  return token;
}

function resolveLicense() {
  const fromArgs = licenseFromArgs();
  if (fromArgs) {
    const decoded = decodeKey(fromArgs.key);
    const file = writeLicenseFile({
      key: fromArgs.key,
      plan: decoded.ok ? decoded.plan : '',
      expires_at: decoded.ok ? decoded.expiresAt : '',
      signature: fromArgs.signature || '',
    });
    console.log(`Лицензия сохранена: ${file}`);
    return fromArgs;
  }
  return readLicense(pkgRootDir);
}

// Цена тарифа, покрывающего навык (из packs.json — источник правды).
function priceForSkill(name) {
  const tiers = (packsManifest.pricing && packsManifest.pricing.tiers) || [];
  for (const t of tiers) {
    const list = t.skills || t.includes || [];
    if (list.includes(name)) return { plan: t.id, title: t.title, price: t.priceRub || 0, period: t.period || '' };
  }
  const s = byName.get(name);
  return { plan: '', title: '', price: (s && s.priceRub) || 0, period: '' };
}

const license = resolveLicense();

if (cmd === 'list') {
  console.log(`S.T. skills — ${manifest.skills.length} навыков:\n`);
  for (const s of manifest.skills) {
    const price = s.priceRub ? `${s.priceRub} ₽` : '';
    console.log(`  ${s.name.padEnd(20)} ${String(s.block || '').padEnd(9)} npm: ${String(s.npm).padEnd(30)} ${price}`);
  }
  console.log('\nУстановка всех: npx -y @szhmi/st-skills');
  console.log('Блоки: npx -y @szhmi/st-skills packs');
} else if (cmd === 'verify') {
  process.exit(verify(targets) ? 0 : 1);
} else if (cmd === 'packs') {
  const total = packsManifest.packs.reduce((a, b) => a + b.count, 0);
  console.log(`S.T. skill-пакеты — ${packsManifest.packs.length} блоков, ${total} навыков в блоках:\n`);
  for (const pk of packsManifest.packs) {
    const price = pk.priceRub ? `  ${pk.priceRub} ₽` : '';
    console.log(`  ${pk.id.padEnd(8)} ${String(pk.count).padStart(2)} навыков  ${pk.title}${price}`);
    console.log(`           ${pk.what} — для: ${pk.who}`);
    if (pk.planned && pk.planned.length) console.log(`           в подготовке: ${pk.planned.join(', ')}`);
  }
  const pr = packsManifest.pricing || {};
  if (pr.fullCollection) console.log(`\nПолная коллекция: ${pr.fullCollection} ₽ — ${pr.fullCollectionNote || ''}`);
  console.log('Установка блока: npx -y @szhmi/st-skills pack <id>');
  console.log('Установка всего: npx -y @szhmi/st-skills');
} else if (cmd === 'pack') {
  const id = positional(0);
  const pk = packsManifest.packs.find((x) => x.id === id);
  if (!pk) {
    console.error(`Пакет '${id}' не найден. Доступные: ${packsManifest.packs.map((x) => x.id).join(', ')}`);
    process.exit(1);
  }
  console.log(`Пакет «${pk.title}» — ${pk.count} навыков${pk.priceRub ? `, ${pk.priceRub} ₽` : ''}\n`);
  const r = await install(pk.skills.map((x) => x.name), targets, license);
  if (r.fail) process.exit(1);
} else if (cmd === 'add') {
  const names = [];
  for (let j = cmdIndex + 1; j < args.length; j++) {
    const a = args[j];
    if (a.startsWith('--')) {
      if (VALUE_FLAGS.has(a) && args[j + 1] !== undefined) j++;
      continue;
    }
    names.push(a);
  }
  const unknown = names.filter((n) => !byName.has(n));
  if (unknown.length) console.error('Неизвестные навыки: ' + unknown.join(', '));
  const r = await install(names.filter((n) => byName.has(n)), targets, license);
  if (r.fail) process.exit(1);
} else if (cmd === 'engine') {
  const sub = positional(0) || 'install';
  const code = runEngine(pkgRootDir, targets, sub, { license, force: args.includes('--force') });
  process.exit(code);
} else if (cmd === 'search') {
  const q = (args.slice(cmdIndex + 1).filter((a) => !a.startsWith('--')) || []).join(' ').toLowerCase();
  if (!q) {
    console.error('Использование: npx -y @szhmi/st-skills search "нужно письмо"');
    process.exit(1);
  }
  const hits = catalog.skills.filter((s) => {
    const hay = [s.name, s.task, s.description, ...(s.triggers || []), ...(s.capabilities || [])]
      .join(' ').toLowerCase();
    return q.split(/\s+/).filter(Boolean).every((w) => hay.includes(w));
  });
  console.log(`По запросу «${q}» найдено навыков: ${hits.length}\n`);
  for (const s of hits.slice(0, 30)) {
    console.log(`  ${s.name.padEnd(22)} ${String(s.block || '').padEnd(9)} ${s.price_rub} ₽  ${s.task}`);
    console.log(`     MCP: ${s.links.mcp}`);
  }
  if (!hits.length) console.log('Ничего не найдено. Попробуйте: npx -y @szhmi/st-skills list');
} else if (cmd === 'recipes') {
  console.log(`S.T. рецепты — ${recipesManifest.length} готовых сценариев:\n`);
  for (const r of recipesManifest) {
    console.log(`  ${r.name.padEnd(20)} ${(r.components || []).join(', ')}`);
  }
  console.log('\nУстановка рецепта: npx -y @szhmi/st-skills recipe <id>');
} else if (cmd === 'recipe') {
  const id = positional(0);
  const r = recipesManifest.find((x) => x.name === id);
  if (!r) {
    console.error(`Рецепт '${id}' не найден. Доступные: ${recipesManifest.map((x) => x.name).join(', ')}`);
    process.exit(1);
  }
  console.log(`Рецепт «${r.name}» — компоненты: ${(r.components || []).join(', ')}\n`);
  await install(r.components || [], targets, license);
  installRecipe(r, targets);
  console.log('\nЗапуск: python3 <каталог рецепта>/scripts/*.py --demo');
} else if (cmd === 'bundle') {
  const id = positional(0);
  const b = bundles[id];
  if (!b) {
    console.error(`Бандл '${id}' не найден. Доступные: ${Object.keys(bundles).join(', ')}`);
    process.exit(1);
  }
  console.log(`Бандл «${b.title}» — ${b.count} навыков, ${b.price_rub} ₽\n${b.summary}\n`);
  const r = await install(b.skills, targets, license);
  if (r.fail) process.exit(1);
} else if (cmd === 'run') {
  const name = positional(0);
  if (!name) {
    console.error('Использование: npx -y @szhmi/st-skills run <name> [аргументы навыка]');
    process.exit(1);
  }
  const rest = [];
  for (let j = cmdIndex + 2; j < args.length; j++) {
    const a = args[j];
    if (a === '--telemetry' || a === '--no-telemetry') continue;
    if (a === '--src') { j++; continue; }
    if (typeof a === 'string' && a.startsWith('--src=')) continue;
    rest.push(a);
  }
  await runSkill(name, rest);
} else if (cmd === 'agent-link') {
  const target = path.resolve(opt('target', path.join(process.cwd(), '.agents', 'skills')));
  process.exit(agentLinkSkills(target, args.includes('--copy')));
} else if (cmd === 'doctor') {
  let problems = 0;
  console.log('Проверка установки:\n');
  for (const t of targets) {
    if (!fs.existsSync(t)) { console.log(`  ✗ ${t} — каталога нет`); problems++; continue; }
    const n = fs.readdirSync(t).filter((d) => fs.existsSync(path.join(t, d, 'SKILL.md'))).length;
    console.log(`  ✓ ${t} — навыков: ${n}`);
  }
  const missing = manifest.skills.filter((s) => !skillSource(s));
  console.log(`  ${missing.length ? '✗' : '✓'} источников: ${manifest.skills.length - missing.length} из ${manifest.skills.length}`);
  problems += missing.length;
  console.log(problems ? `\nПроблем: ${problems}. Переустановите: npx -y @szhmi/st-skills` : '\nВсё в порядке.');
  process.exit(problems ? 1 : 0);
} else if (cmd === 'catalog') {
  console.log(JSON.stringify(catalog, null, 2));
} else {
  const r = await install([], targets, license);
  if (r.fail) process.exit(1);
}
