#!/usr/bin/env node
/* Writes park-list.csv, the spreadsheet copy of every park in index.html.

   Usage:
     node tools/park-list.js           rewrite park-list.csv
     node tools/park-list.js --check   exit 1 if park-list.csv is out of date

   Run it after every change to park data (Jon, December 2026), and commit the
   CSV with the change, so the list in the repo always matches the guide.
   Closed parks stay in the list with Status "Closed" and their note, which gives
   the date and source of the closure; parks are never deleted to mark a closure.

   It reads PARKS and PROVINCES straight from index.html, with no build step and
   no packages. Text is the English entry of each field. The file is UTF-8 with a
   byte-order mark, so Excel opens accented names correctly. */
'use strict';
const fs = require('fs');
const path = require('path');

const root = path.join(__dirname, '..');
const html = fs.readFileSync(path.join(root, 'index.html'), 'utf8');

/* Each block starts with "const NAME = [" at the start of a line and ends at the
   first line that is only "];" (the same reader as tools/check-langs.js). */
function block(name) {
  const m = new RegExp('^const ' + name + ' = \\[', 'm').exec(html);
  if (!m) throw new Error('block not found: ' + name);
  const lines = html.slice(m.index + m[0].length - 1).split('\n');
  const end = lines.indexOf('];');
  if (end < 0) throw new Error('end of block not found: ' + name);
  return (0, eval)('(' + lines.slice(0, end).join('\n') + '\n])');
}

const PARKS = block('PARKS');
const COUNTRY = Object.fromEntries(block('PROVINCES').map(p => [p.code, p.name.en]));
const en = v => (v && typeof v === 'object' ? v.en : v);
const KIND = { trail: 'One trail', lift: 'Lift rise', area: 'Whole area', tf: 'Trailforks', pub: 'As published' };

const COLS = [
  ['Country', p => COUNTRY[p.province] || p.province],
  ['Park', p => en(p.name)],
  ['Slug', p => p.slug],
  ['Status', p => ((p.badges || []).includes('closed') ? 'Closed' : 'Open')],
  ['Place', p => en(p.city)],
  ['Vertical (m)', p => p.vertM],
  ['Vertical measures', p => KIND[p.vertKind] || ''],
  ['Vertical estimated', p => (p.vertM == null ? '' : p.vertEst ? 'yes' : 'no')],
  ['Fan trail', p => en(p.trailName) || (p.trailRunKm && p.vertKind === 'trail' ? '(the card vertical)' : '')],
  ['Fan trail length (km)', p => p.trailRunKm],
  ['Fan trail drop (m)', p => (p.trailDropM != null ? p.trailDropM : p.trailRunKm && p.vertKind === 'trail' ? p.vertM : '')],
  ['Lift bottom (m)', p => p.liftBaseM],
  ['Lift top (m)', p => p.liftTopM],
  ['Lift', p => en(p.lift)],
  ['Trails', p => p.trailCount],
  ['Trail km', p => p.trailKm],
  ['Badges', p => (p.badges || []).join(' ')],
  ['Confidence', p => ({ v: 'Verified', m: 'Partly verified', l: 'Draft' }[p.conf] || p.conf)],
  ['Last checked', p => p.checked],
  ['Note', p => en(p.note)],
  ['Unconfirmed', p => en(p.unconfirmed)],
  ['Website', p => p.url],
  ['Sources', p => (p.sources || []).map(s => s.url + (s.gone ? ' (link no longer works)' : '')).join(' | ')],
];

const cell = v => {
  if (v == null) return '';
  const s = String(v);
  return /[",\n\r]/.test(s) ? '"' + s.replace(/"/g, '""') + '"' : s;
};
const rows = PARKS.slice().sort((a, b) =>
  (COUNTRY[a.province] || '').localeCompare(COUNTRY[b.province] || '', 'en') ||
  en(a.name).localeCompare(en(b.name), 'en'));
const csv = '\uFEFF' + [COLS.map(c => cell(c[0])).join(','),
  ...rows.map(p => COLS.map(c => cell(c[1](p))).join(','))].join('\r\n') + '\r\n';

const out = path.join(root, 'park-list.csv');
if (process.argv.includes('--check')) {
  const same = fs.existsSync(out) && fs.readFileSync(out, 'utf8') === csv;
  console.log(same ? 'park-list.csv is up to date.' : 'park-list.csv is out of date: run node tools/park-list.js');
  process.exit(same ? 0 : 1);
}
fs.writeFileSync(out, csv);
const closed = rows.filter(p => (p.badges || []).includes('closed')).length;
console.log('park-list.csv: ' + rows.length + ' parks (' + closed + ' closed), ' + new Set(rows.map(p => p.province)).size + ' countries.');
