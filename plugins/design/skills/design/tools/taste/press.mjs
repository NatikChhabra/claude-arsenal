#!/usr/bin/env node
// Press test: presses every control on a screen, each from a fresh load, and reports what the person would notice.
//   NOTHING  nothing on the page changed within 1.5 s        COVERED  something else lies on top of it
//   SLOW     the first change took over 100 ms (feels late)  STICKS   after a reload, controls from before are gone:
//                                                                     one curious press changed the app for good
// It presses for real, so it only runs on local addresses and files, and skips labels that delete, pay, send or sign out.
// Zero dependencies: Node 22+ and an installed Chrome / Edge / Chromium (or CHROME_PATH).
//
//   node press.mjs <http://localhost... | path/to/index.html> [--size 1440x900] [--skip "regex"] [--first "js expression"] [--json]
//
//   --first  runs after every load, to reach the screen under test (open a chat, a menu, a tab)
import { existsSync } from 'node:fs';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';
import { Browser, sleep } from './lib/cdp.mjs';

const argv = process.argv.slice(2);
const opt = (k, d) => { const i = argv.indexOf(k); return i >= 0 ? argv[i + 1] : d; };
const VALUED = ['--size', '--skip', '--first'];
const target = argv.find((a, i) => !a.startsWith('--') && !VALUED.includes(argv[i - 1]));
if (!target) { console.error('usage: node press.mjs <http://localhost... | file.html> [--size WxH] [--skip "regex"] [--first "js"] [--json]'); process.exit(2); }
const url = /^https?:/.test(target) ? target : existsSync(target) ? pathToFileURL(resolve(target)).href : null;
if (!url) { console.error('not found: ' + target); process.exit(2); }
if (/^http/.test(url) && !/^(localhost|127\.0\.0\.1|\[::1\])$/.test(new URL(url).hostname)) { console.error('press.mjs presses every button for real: local addresses and files only'); process.exit(2); }
const [width, height] = opt('--size', '1440x900').split('x').map(Number);
const skip = new RegExp(opt('--skip', '\\b(delete|remove|erase|pay|buy|order|send|submit|publish|post|sign ?out|log ?out|uninstall|reset|quit)\\b'), 'i');
const first = opt('--first');

const CONTROLS = `button,a[href],summary,select,[role=button],[role=menuitem],[role=option],[role=tab],[role=switch],input[type=checkbox],input[type=radio],input[type=button],input[type=submit]`;
const list = (sel) => {
  const seen = {};
  return [...document.querySelectorAll(sel)].map((e) => {
    const r = e.getBoundingClientRect(), x = r.x + r.width / 2, y = r.y + r.height / 2, hit = document.elementFromPoint(x, y);
    const label = (e.getAttribute('aria-label') || e.innerText || e.title || e.value || e.id || e.tagName).trim().replace(/\s+/g, ' ').slice(0, 60);
    return { label, x, y, show: r.width > 4 && r.height > 4 && x > 0 && y > 0 && x < innerWidth && y < innerHeight && !e.disabled && e.checkVisibility({ opacityProperty: true, visibilityProperty: true }), clear: !!hit && (e.contains(hit) || hit.contains(e)) };
  }).filter((o) => o.show).map((o) => { seen[o.label] = (seen[o.label] || 0) + 1; return { ...o, key: o.label + (seen[o.label] > 1 ? ' #' + seen[o.label] : '') }; });
};
// What a person can see: words, address, scroll, open and pressed things, field values. Digits are dropped so clocks don't count.
const look = () => JSON.stringify([document.body.innerText.replace(/\d+/g, '0'), location.href, Math.round(scrollY / 40), document.title,
  document.querySelectorAll('dialog[open],details[open],[aria-expanded=true],[aria-checked=true],[aria-pressed=true],[aria-selected=true],[aria-current],:popover-open').length,
  document.documentElement.className + document.body.className + (document.documentElement.dataset.theme || ''),
  [...document.querySelectorAll('input,textarea,select')].map((e) => e.value + e.placeholder + e.checked).join('|')]);

const browser = await Browser.launch({ width, height });
const page = await browser.newPage({ width, height });
const fresh = async () => { await page.goto('about:blank', { settleMs: 0 }); await page.goto(url, { settleMs: 900 }); if (first) { await page.eval(`(async()=>{${first}})()`); await sleep(700); } };
const mouse = (type, c, extra) => page.send('Input.dispatchMouseEvent', { type, x: c.x, y: c.y, ...extra });
const rows = [], add = (kind, key, note = '') => rows.push({ kind, control: key, note });

await fresh();
const all = await page.eval(list, CONTROLS);
let keys = new Set(all.map((c) => c.key));
for (const { key, label } of all) {
  if (skip.test(label)) { add('skipped', key); continue; }
  await fresh();
  const c = (await page.eval(list, CONTROLS)).find((o) => o.key === key);
  if (!c) { add('GONE', key, 'an earlier press took it away'); continue; }
  if (!c.clear) { add('COVERED', key); continue; }
  await mouse('mouseMoved', c); await sleep(120);
  const before = await page.eval(look), t0 = Date.now();
  await mouse('mousePressed', c, { button: 'left', clickCount: 1 }); await mouse('mouseReleased', c, { button: 'left', clickCount: 1 });
  let ms = null;
  while (ms === null && Date.now() - t0 < 1500) { if (await page.eval(look).catch(() => 'moved') !== before) ms = Date.now() - t0; else await sleep(15); }
  await sleep(250);
  await fresh();
  const now = new Set((await page.eval(list, CONTROLS)).map((o) => o.key)), lost = [...keys].filter((k) => !now.has(k));
  if (lost.length) add('STICKS', key, `after a reload ${lost.length} control(s) are gone: ${lost.slice(0, 6).join(', ')}`);
  keys = now;
  if (ms === null) add('NOTHING', key); else if (ms > 100) add('SLOW', key, ms + ' ms'); else if (!lost.length) add('ok', key, ms + ' ms');
}
const errors = page.consoleErrors.slice();
await browser.close();
const bad = rows.filter((r) => /^[A-Z]/.test(r.kind));
if (argv.includes('--json')) console.log(JSON.stringify({ rows, errors }, null, 1));
else {
  console.log(`DESIGN · PRESS  ${all.length} controls at ${width}x${height}`);
  for (const r of rows) console.log(`${r.kind.padEnd(8)} ${r.control}${r.note ? '  (' + r.note + ')' : ''}`);
  for (const e of errors) console.log('ERROR    ' + e.split('\n')[0]);
  console.log(bad.length || errors.length ? `${bad.length} to look at. NOTHING is right only for a control that is already on or already here.` : 'every control answers');
}
process.exit(bad.length || errors.length ? 1 : 0);
