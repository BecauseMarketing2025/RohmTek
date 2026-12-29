/**
 * RohmTek product admin
 *
 * Paste this whole file into the Apps Script editor of a Google Sheet (Extensions > Apps Script).
 * Setup and handoff steps are in the guide that came with it (admin/README.md).
 *
 * What it does
 *   - gives the website the product list (anyone can read it; hidden products are left out)
 *   - lets admin.html change the list, only after the right password
 *   - keeps the last 50 versions so any change can be undone
 *
 * The password is never stored. Only a salted fingerprint of it is kept in this script's private properties.
 * This script can only open the Sheet it belongs to.
 *
 * @OnlyCurrentDoc
 */

const COLS = ['ID', 'Shown', 'Maker', 'Name', 'Category', 'Type label', 'Short description', 'Longer description',
  'Spec 1', 'Spec 2', 'Spec 3', 'Spec 4', 'Best for', 'Tags', 'Product photo', 'In-use photo', 'Photo position'];
const CATS = ['xrf', 'ftir', 'perm', 'hard', 'prep', 'other'];
const CHUNK = 45000;            // a Google Sheets cell holds 50,000 characters
const MAX_PRODUCTS = 60;
const MAX_PHOTO = 400000;       // characters; admin.html shrinks photos well below this
const KEEP_BACKUPS = 50;
const SESSION_SECONDS = 21600;  // 6 hours
const MAX_TRIES = 5;
const LOCK_MINUTES = 15;
const HASH_ROUNDS = 1000;

/* ---------- menu in the Sheet ---------- */

function onOpen() {
  SpreadsheetApp.getUi().createMenu('RohmTek admin')
    .addItem('1. Set up this Sheet', 'setUpSheet')
    .addItem('2. Set or change the password', 'setPassword')
    .addSeparator()
    .addItem('Unlock sign-in', 'unlockSignIn')
    .addItem('Sign everyone out', 'signEveryoneOut')
    .addToUi();
}

function setUpSheet() {
  tab_('Products', COLS);
  tab_('Backups', ['Saved', 'Products', 'Data']);
  tab_('Photos', ['ID', 'Data']);
  SpreadsheetApp.getUi().alert('The Sheet is ready. Next: RohmTek admin > 2. Set or change the password.');
}

function setPassword() {
  const ui = SpreadsheetApp.getUi();
  const a = ui.prompt('Admin password', 'Type a new password of at least 12 characters. Everyone who edits products will use it.', ui.ButtonSet.OK_CANCEL);
  if (a.getSelectedButton() !== ui.Button.OK) return;
  const pw = a.getResponseText();
  if (pw.length < 12) { ui.alert('That password is too short. Use at least 12 characters.'); return; }
  const b = ui.prompt('Admin password', 'Type it once more.', ui.ButtonSet.OK_CANCEL);
  if (b.getSelectedButton() !== ui.Button.OK) return;
  if (b.getResponseText() !== pw) { ui.alert('The two passwords did not match. Nothing was changed.'); return; }
  storePassword_(pw);
  ui.alert('Password saved. Anyone who was signed in has been signed out.');
}

function unlockSignIn() {
  clearTries_();
  SpreadsheetApp.getUi().alert('Sign-in is unlocked.');
}

function signEveryoneOut() {
  props_().setProperty('EPOCH', Utilities.getUuid());
  SpreadsheetApp.getUi().alert('Everyone has been signed out.');
}

/* ---------- web app ---------- */

function doGet(e) {
  try {
    const all = readProducts_();
    if (!all.length) return json_({ version: '', products: null });
    const shown = all.filter(function (p) { return !p.hidden; });
    const version = version_(shown);
    if (e && e.parameter && e.parameter.v === version) return json_({ same: true, version: version });
    return json_({ version: version, products: shown, photos: photosFor_(shown) });
  } catch (err) {
    console.error(err);
    return json_({ error: 'server' });
  }
}

function doPost(e) {
  let q;
  try { q = JSON.parse(e.postData.contents); } catch (err) { return json_({ error: 'bad-request' }); }
  if (!q || typeof q !== 'object') return json_({ error: 'bad-request' });
  try {
    if (q.action === 'login') return json_(login_(String(q.password || '')));
    if (!signedIn_(q.token)) return json_({ error: 'signed-out' });
    if (q.action === 'list') return json_(list_());
    if (q.action === 'logout') { CacheService.getScriptCache().remove(sessionKey_(q.token)); return json_({ ok: true }); }
    if (q.action === 'photo') return json_(locked_(function () { return savePhoto_(q.data); }));
    if (q.action === 'save') return json_(locked_(function () { return save_(q); }));
    if (q.action === 'backups') return json_({ backups: listBackups_() });
    if (q.action === 'restore') return json_(locked_(function () { return restore_(q); }));
    return json_({ error: 'bad-request' });
  } catch (err) {
    if (err && err.friendly) return json_({ error: 'invalid', message: err.friendly });
    console.error(err);
    return json_({ error: 'server' });
  }
}

/* ---------- sign-in ---------- */

function login_(password) {
  // one attempt at a time, so guesses cannot be run side by side
  return locked_(function () {
    const p = props_();
    if (!p.getProperty('PW_HASH')) return { error: 'no-password' };
    const until = Number(p.getProperty('LOCK_UNTIL') || 0);
    if (Date.now() < until) return { error: 'locked', minutes: Math.ceil((until - Date.now()) / 60000) };
    if (password.length > 200 || !same_(hash_(password, p.getProperty('PW_SALT')), p.getProperty('PW_HASH'))) {
      const tries = Number(p.getProperty('TRIES') || 0) + 1;
      if (tries >= MAX_TRIES) {
        p.setProperties({ TRIES: '0', LOCK_UNTIL: String(Date.now() + LOCK_MINUTES * 60000) });
        return { error: 'locked', minutes: LOCK_MINUTES };
      }
      p.setProperty('TRIES', String(tries));
      return { error: 'wrong-password', left: MAX_TRIES - tries };
    }
    clearTries_();
    const token = (Utilities.getUuid() + Utilities.getUuid()).replace(/-/g, '');
    CacheService.getScriptCache().put(sessionKey_(token), epoch_(), SESSION_SECONDS);
    return { token: token, hours: SESSION_SECONDS / 3600 };
  });
}

function signedIn_(token) {
  if (typeof token !== 'string' || !/^[0-9a-f]{64}$/.test(token)) return false;
  return CacheService.getScriptCache().get(sessionKey_(token)) === epoch_();
}

function sessionKey_(token) { return 's:' + sha_(String(token)); }

function epoch_() {
  const p = props_();
  let v = p.getProperty('EPOCH');
  if (!v) { v = Utilities.getUuid(); p.setProperty('EPOCH', v); }
  return v;
}

function storePassword_(pw) {
  const salt = Utilities.getUuid() + Utilities.getUuid();
  props_().setProperties({ PW_SALT: salt, PW_HASH: hash_(pw, salt), EPOCH: Utilities.getUuid() });
  clearTries_();
}

function clearTries_() { props_().setProperties({ TRIES: '0', LOCK_UNTIL: '0' }); }

function hash_(pw, salt) {
  let h = salt + '|' + pw;
  for (let i = 0; i < HASH_ROUNDS; i++) h = Utilities.base64Encode(Utilities.computeHmacSha256Signature(h, salt, Utilities.Charset.UTF_8));
  return h;
}

function same_(a, b) {
  a = String(a); b = String(b);
  let d = a.length ^ b.length;
  for (let i = 0; i < a.length; i++) d |= a.charCodeAt(i) ^ b.charCodeAt(i % (b.length || 1));
  return d === 0;
}

/* ---------- products ---------- */

function list_() {
  const all = readProducts_();
  return { version: version_(all), products: all, photos: photosFor_(all) };
}

function save_(q) {
  const now = readProducts_();
  if (String(q.base || '') !== version_(now)) return { error: 'conflict' };
  const next = check_(q.products);
  if (now.length) backup_(now);
  writeProducts_(next);
  prunePhotos_(next);
  return { ok: true, version: version_(readProducts_()) };
}

function check_(list) {
  if (!Array.isArray(list) || !list.length) fail_('The list needs at least one product.');
  if (list.length > MAX_PRODUCTS) fail_('The list can hold up to ' + MAX_PRODUCTS + ' products.');
  const ids = {}, photos = photoIds_();
  const out = list.map(function (o, i) {
    o = o || {};
    const where = 'Product ' + (i + 1) + ': ';
    const id = String(o.id || '');
    if (!/^[a-z0-9][a-z0-9-]{0,47}$/.test(id)) fail_(where + 'the ID is not valid.');
    if (ids[id]) fail_(where + 'two products share the ID "' + id + '".');
    ids[id] = true;
    const name = text_(o.name, 60);
    if (!name) fail_(where + 'the name is missing.');
    const photo = function (v) {
      v = String(v || '');
      if (!v) return '';
      if (/^photo:[0-9a-f]{12}$/.test(v)) { if (!photos[v.slice(6)]) fail_(name + ': the photo was not found. Add it again.'); return v; }
      if (/^img\/[\w.\/-]+$/.test(v) && v.indexOf('..') < 0) return v;
      return fail_(name + ': the photo is not valid.');
    };
    return {
      id: id, hidden: o.hidden === true, mfr: text_(o.mfr, 40), name: name,
      cat: CATS.indexOf(o.cat) >= 0 ? o.cat : 'other', catL: text_(o.catL, 40),
      d: text_(o.d, 300), long: text_(o.long, 1200),
      specs: (Array.isArray(o.specs) ? o.specs : []).slice(0, 4).map(function (s) { return [text_(s && s[0], 40).replace(/:/g, ''), text_(s && s[1], 90)]; })
        .filter(function (s) { return s[0] && s[1]; }),
      best: words_(o.best, 5, 40), tags: words_(o.tags, 3, 28),
      shot: photo(o.shot), img: photo(o.img), pos: /^\d{1,3}% \d{1,3}%$/.test(o.pos) ? o.pos : ''
    };
  });
  if (!out.some(function (p) { return !p.hidden; })) fail_('At least one product must be shown on the website.');
  return out;
}

function text_(v, max) { return String(v == null ? '' : v).replace(/[\u0000-\u001f\u007f]+/g, ' ').replace(/\s+/g, ' ').trim().slice(0, max).trim(); }
function words_(v, n, max) { return (Array.isArray(v) ? v : []).map(function (x) { return text_(String(x).replace(/,/g, ' '), max); }).filter(String).slice(0, n); }
function fail_(message) { const e = new Error(message); e.friendly = message; throw e; }

function readProducts_() {
  const sh = ss_().getSheetByName('Products');
  if (!sh || sh.getLastRow() < 2) return [];
  const list = function (v) { return v.split(',').map(function (x) { return x.trim(); }).filter(String); };
  const seen = {};
  return sh.getRange(2, 1, sh.getLastRow() - 1, COLS.length).getDisplayValues().map(function (r) {
    r = r.map(function (v) { return v.trim(); });
    return {
      id: r[0], hidden: /^(no|false|hidden)$/i.test(r[1]), mfr: r[2], name: r[3],
      cat: CATS.indexOf(r[4].toLowerCase()) >= 0 ? r[4].toLowerCase() : 'other', catL: r[5], d: r[6], long: r[7],
      specs: r.slice(8, 12).map(function (s) { const i = s.indexOf(':'); return i < 1 ? null : [s.slice(0, i).trim(), s.slice(i + 1).trim()]; })
        .filter(function (s) { return s && s[1]; }),
      best: list(r[12]), tags: list(r[13]), shot: r[14], img: r[15], pos: r[16]
    };
  }).filter(function (p) { if (!p.id || !p.name || seen[p.id]) return false; seen[p.id] = true; return true; });
}

function writeProducts_(list) {
  const sh = tab_('Products', COLS);
  const rows = list.map(function (p) {
    const spec = function (i) { return p.specs[i] ? p.specs[i][0] + ': ' + p.specs[i][1] : ''; };
    return [p.id, p.hidden ? 'No' : 'Yes', p.mfr, p.name, p.cat, p.catL, p.d, p.long, spec(0), spec(1), spec(2), spec(3),
      p.best.join(', '), p.tags.join(', '), p.shot, p.img, p.pos].map(cell_);
  });
  const old = sh.getLastRow() - 1;
  sh.getRange(2, 1, rows.length, COLS.length).setValues(rows);
  if (old > rows.length) sh.getRange(2 + rows.length, 1, old - rows.length, COLS.length).clearContent();
}

/** A leading apostrophe keeps every value as plain text, so nothing typed on the page can run as a formula. */
function cell_(v) { v = String(v); return v ? "'" + v : ''; }

function version_(list) { return sha_(JSON.stringify(list)).slice(0, 16); }

/* ---------- photos ---------- */

function savePhoto_(data) {
  data = String(data || '');
  if (data.length > MAX_PHOTO) fail_('That photo is too large.');
  if (!/^data:image\/(webp|jpeg|png);base64,[A-Za-z0-9+\/]+=*$/.test(data)) fail_('That file is not a photo the website can use.');
  const id = sha_(data).slice(0, 12);
  if (!photoIds_()[id]) {
    const row = ["'" + id].concat(chunks_(data).map(cell_));
    const sh = tab_('Photos', ['ID', 'Data']);
    widen_(sh, row.length);
    sh.getRange(sh.getLastRow() + 1, 1, 1, row.length).setValues([row]);
  }
  return { ref: 'photo:' + id };
}

function photoIds_() {
  const sh = ss_().getSheetByName('Photos'), out = {};
  if (!sh || sh.getLastRow() < 2) return out;
  sh.getRange(2, 1, sh.getLastRow() - 1, 1).getDisplayValues().forEach(function (r, i) { if (r[0]) out[r[0]] = i + 2; });
  return out;
}

function photosFor_(list) {
  const rows = photoIds_(), out = {};
  const sh = ss_().getSheetByName('Photos');
  refs_(list).forEach(function (id) {
    if (rows[id] && !out[id]) out[id] = sh.getRange(rows[id], 2, 1, sh.getLastColumn() - 1).getValues()[0].join('');
  });
  return out;
}

function refs_(list) {
  const out = [];
  list.forEach(function (p) { [p.shot, p.img].forEach(function (v) { if (/^photo:/.test(v || '')) out.push(v.slice(6)); }); });
  return out;
}

/** Removes photos that no product and no backup uses any more. New uploads from the last save are always in use. */
function prunePhotos_(list) {
  const keep = {};
  refs_(list).forEach(function (id) { keep[id] = true; });
  readBackups_().forEach(function (b) { refs_(b.products).forEach(function (id) { keep[id] = true; }); });
  const rows = photoIds_(), sh = ss_().getSheetByName('Photos');
  Object.keys(rows).filter(function (id) { return !keep[id]; }).map(function (id) { return rows[id]; })
    .sort(function (a, b) { return b - a; }).forEach(function (row) { sh.deleteRow(row); });
}

/* ---------- backups ---------- */

function backup_(list) {
  const sh = tab_('Backups', ['Saved', 'Products', 'Data']);
  const row = ["'" + new Date().toISOString(), "'" + list.length].concat(chunks_(JSON.stringify(list)).map(cell_));
  widen_(sh, row.length);
  sh.getRange(sh.getLastRow() + 1, 1, 1, row.length).setValues([row]);
  const extra = sh.getLastRow() - 1 - KEEP_BACKUPS;
  if (extra > 0) sh.deleteRows(2, extra);
}

function readBackups_() {
  const sh = ss_().getSheetByName('Backups');
  if (!sh || sh.getLastRow() < 2) return [];
  return sh.getRange(2, 1, sh.getLastRow() - 1, sh.getLastColumn()).getValues().map(function (r) {
    try { return { saved: String(r[0]), products: JSON.parse(r.slice(2).join('')) }; } catch (err) { return null; }
  }).filter(Boolean);
}

function listBackups_() {
  return readBackups_().reverse().map(function (b) {
    return { saved: b.saved, count: b.products.length, names: b.products.map(function (p) { return p.name; }) };
  });
}

function restore_(q) {
  const now = readProducts_();
  if (String(q.base || '') !== version_(now)) return { error: 'conflict' };
  const b = readBackups_().filter(function (x) { return x.saved === String(q.saved); })[0];
  if (!b) fail_('That earlier version is no longer available.');
  const next = check_(b.products);
  backup_(now);
  writeProducts_(next);
  return list_();
}

/* ---------- helpers ---------- */

function ss_() { return SpreadsheetApp.getActiveSpreadsheet(); }
function props_() { return PropertiesService.getScriptProperties(); }
function json_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
function chunks_(s) { const out = []; for (let i = 0; i < s.length; i += CHUNK) out.push(s.slice(i, i + CHUNK)); return out; }
function widen_(sh, n) { if (sh.getMaxColumns() < n) sh.insertColumnsAfter(sh.getMaxColumns(), n - sh.getMaxColumns()); }

function sha_(s) {
  return Utilities.computeDigest(Utilities.DigestAlgorithm.SHA_256, s, Utilities.Charset.UTF_8)
    .map(function (b) { return ('0' + (b & 255).toString(16)).slice(-2); }).join('');
}

function locked_(fn) {
  const lock = LockService.getScriptLock();
  if (!lock.tryLock(20000)) return { error: 'busy' };
  try { const out = fn(); SpreadsheetApp.flush(); return out; } finally { lock.releaseLock(); }
}

function tab_(name, headers) {
  const ss = ss_();
  let sh = ss.getSheetByName(name);
  if (!sh) sh = ss.insertSheet(name);
  widen_(sh, headers.length);
  if (sh.getLastRow() < 1) {
    sh.getRange(1, 1, 1, headers.length).setValues([headers]).setFontWeight('bold');
    sh.setFrozenRows(1);
  }
  return sh;
}
