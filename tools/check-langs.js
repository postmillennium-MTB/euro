#!/usr/bin/env node
/* Lists the text a language is missing in index.html.

   Usage:
     node tools/check-langs.js xx         one language (xx = its code)
     node tools/check-langs.js --all      every language in LANGS except English
     node tools/check-langs.js xx --count only the totals

   It reads the data blocks straight from index.html (LANGS, T, THEMES, PARKS,
   PROVINCES, NUM_WORDS), with no build step and no packages, and reports:
     - T keys that English has and the language lacks (these fall back to English
       on the page, so nothing breaks, but the text shows in English)
     - park, country and colour-scheme text fields with no entry for the language
   Exit code 1 when anything is missing, 0 when complete.

   A code does not need to be in LANGS yet: checking one before it is listed is
   the way to see how much work a new language needs. */
'use strict';
const fs = require('fs');
const path = require('path');

const file = path.join(__dirname, '..', 'index.html');
const html = fs.readFileSync(file, 'utf8');

/* Each block starts with "const NAME = [" or "const NAME = {" at the start of a
   line and ends at the first line that is only "];" or "};". */
function block(name) {
  const re = new RegExp('^const ' + name + ' = ([\\[{])', 'm');
  const m = re.exec(html);
  if (!m) throw new Error('block not found: ' + name);
  const close = m[1] === '[' ? '];' : '};';
  const start = m.index + m[0].length - 1;
  const lines = html.slice(start).split('\n');
  let end = -1;
  for (let i = 0; i < lines.length; i++) if (lines[i] === close) { end = i; break; }
  if (end < 0) throw new Error('end of block not found: ' + name);
  const src = lines.slice(0, end).join('\n') + '\n' + close.charAt(0);
  return (0, eval)('(' + src + ')');
}

const LANGS = block('LANGS');
const T = block('T');
const THEMES = block('THEMES');
const PARKS = block('PARKS');
const PROVINCES = block('PROVINCES');
const NUM_WORDS = block('NUM_WORDS');

const args = process.argv.slice(2);
const countOnly = args.includes('--count');
let codes = args.filter(a => !a.startsWith('--'));
if (args.includes('--all')) codes = LANGS.map(l => l.code).filter(c => c !== 'en');
if (!codes.length && args.includes('--all')) {
  console.log('Only English is in LANGS, so there is nothing to check.');
  process.exit(0);
}
if (!codes.length) {
  console.log('Languages in LANGS: ' + LANGS.map(l => l.code).join(', '));
  console.log('Usage: node tools/check-langs.js <code> | --all');
  process.exit(LANGS.length > 1 ? 1 : 0);
}

/* T keys present in English and missing (or empty) in the other language. */
function missingKeys(en, other, prefix, out) {
  Object.keys(en).forEach(k => {
    const p = prefix ? prefix + '.' + k : k;
    const a = en[k], b = other ? other[k] : undefined;
    if (a && typeof a === 'object' && !Array.isArray(a)) missingKeys(a, b, p, out);
    else if (b === undefined || b === null || b === '') out.push(p);
  });
  return out;
}

/* Every {en: …} field on an object (one level deep) that lacks the language. */
function missingFields(obj, code) {
  return Object.keys(obj).filter(k => {
    const v = obj[k];
    return v && typeof v === 'object' && !Array.isArray(v)
      && typeof v.en === 'string' && v.en !== '' && !v[code];
  });
}

let total = 0;
codes.forEach(code => {
  const listed = LANGS.some(l => l.code === code);
  const tKeys = missingKeys(T.en, T[code], '', []);
  const parks = PARKS.map(p => ({ id: p.id, slug: p.slug, f: missingFields(p, code) })).filter(x => x.f.length);
  const parkFields = parks.reduce((a, x) => a + x.f.length, 0);
  const provs = PROVINCES.map(p => ({ code: p.code, f: missingFields(p, code) })).filter(x => x.f.length);
  const themes = THEMES.map(t => ({ id: t.id, f: missingFields(t, code) })).filter(x => x.f.length);
  const numWords = NUM_WORDS[code] ? 0 : 1;
  const n = tKeys.length + parkFields + provs.length + themes.length + numWords;
  total += n;

  console.log('== ' + code + (listed ? '' : ' (not in LANGS yet)') + ': ' + n + ' missing');
  console.log('   interface text (T): ' + tKeys.length + ' of ' + missingKeys(T.en, {}, '', []).length + ' keys');
  console.log('   park text fields:   ' + parkFields + ' in ' + parks.length + ' of ' + PARKS.length + ' parks');
  console.log('   countries:          ' + provs.length + ' of ' + PROVINCES.length);
  console.log('   colour schemes:     ' + themes.length + ' of ' + THEMES.length);
  console.log('   number words:       ' + (numWords ? 'missing' : 'present'));
  if (countOnly) return;
  if (tKeys.length) console.log('\n   T keys:\n' + tKeys.map(k => '     ' + k).join('\n'));
  if (provs.length) console.log('\n   Countries:\n' + provs.map(x => '     ' + x.code + ': ' + x.f.join(', ')).join('\n'));
  if (themes.length) console.log('\n   Colour schemes:\n' + themes.map(x => '     ' + x.id + ': ' + x.f.join(', ')).join('\n'));
  if (parks.length) console.log('\n   Parks:\n' + parks.map(x => '     ' + x.id + ' ' + x.slug + ': ' + x.f.join(', ')).join('\n'));
  console.log('');
});
process.exit(total ? 1 : 0);
