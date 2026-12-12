// Kullanım: node scripts/build.js data/2026-12-06.json [--send]
// data JSON'ından docs/index.html (site) ve mail/bulten.html (mail) üretir; --send ile mail/send.json'u gönderime hazırlar.
const fs = require('fs'), path = require('path');
const root = path.join(__dirname, '..');
const file = process.argv[2], send = process.argv.includes('--send');
const D = JSON.parse(fs.readFileSync(file, 'utf8'));
const err = [], J = JSON.stringify;
if (!/^\d{4}-\d{2}-\d{2}$/.test(D.edition)) err.push('edition YYYY-MM-DD olmalı');
if ((D.ai || []).length < 2) err.push('en az 2 AI haberi');
if ((D.ds || []).length < 3) err.push('en az 3 tasarım içeriği');
if ((D.ux || []).length < 1) err.push('1 UX ilkesi');
if ((D.ist || []).length < 1) err.push('en az 1 İstanbul etkinliği');
if (!D.nba || !(D.nba.games || []).length && !D.nba.home) err.push('NBA verisi');
for (const x of [...(D.ai||[]), ...(D.ds||[]), ...(D.ist||[]), ...(D.ux||[])]) if (!/^https:\/\//.test(x.u || '')) err.push('kaynak linki yok: ' + (x.t || x.id));
// Özet kuralı: hilal kaynağa gitmeden ana bilgiyi okuyabilmeli. 13 Aralık 2026 baskısından itibaren zorunlu.
const OZET = D.edition >= '2026-12-13';
for (const x of (OZET ? [...(D.ai||[]), ...(D.ds||[])] : [])) {
  const n = x.t || x.id;
  if ((x.s || '').length < 160) err.push(`özet çok kısa (en az 160 karakter, 2-3 cümle, somut bilgi): ${n}`);
  if (!Array.isArray(x.k) || x.k.length < 3 || x.k.length > 5) err.push(`k alanında 3-5 somut bilgi maddesi olmalı: ${n}`);
  else for (const f of x.k) if (f.length < 25) err.push(`k maddesi fazla kısa: "${f}" (${n})`);
}
for (const x of (OZET ? (D.ist||[]) : [])) if ((x.d || '').length < 40) err.push(`etkinlik açıklaması (d) eksik/kısa: ${x.t}`);
// Genel kültür bölümleri: mz (müzik), sn (sinema & dizi), gb (garip bilgiler), nf (NBA oyuncu/takım bilgisi).
// Her bilgi kaynaklı, somut ve daha önceki baskılarda kullanılmamış olmalı (geçmiş: data/*.json).
const BOL = { mz: ['Müzik genel kültür', 5], sn: ['Sinema & dizi', 5], gb: ['Garip bilgiler', 5], nf: ['NBA bilgi köşesi', 3] };
const norm = s => (s || '').toLocaleLowerCase('tr').replace(/[^a-z0-9çğıöşü]+/g, ' ').trim();
const gecmis = [];
for (const f of fs.readdirSync(path.join(root, 'data')).filter(f => /^\d{4}-\d{2}-\d{2}\.json$/.test(f)).sort()) {
  const ed = f.slice(0, 10); if (ed >= D.edition) continue;
  const O = JSON.parse(fs.readFileSync(path.join(root, 'data', f), 'utf8'));
  for (const k in BOL) for (const x of (O[k] || [])) gecmis.push({ tarih: ed, bolum: k, id: x.id, konu: x.konu || '', baslik: x.t || x.q });
}
const eskiId = new Set(gecmis.map(g => g.id)), eskiBaslik = new Set(gecmis.map(g => norm(g.baslik)));
const buGun = new Set();
for (const [k, [ad, n]] of Object.entries(BOL)) {
  const L = D[k] || [];
  if (L.length < n) err.push(`${ad}: en az ${n} bilgi olmalı (${L.length} var)`);
  for (const x of L) {
    const nm = x.t || x.q || x.id;
    if (!/^[a-z0-9-]{6,}$/.test(x.id || '')) err.push(`${ad}: id küçük harf-tire slug olmalı: ${nm}`);
    if (!/^https:\/\//.test(x.u || '')) err.push(`${ad}: kaynak linki yok: ${nm}`);
    if (!x.src) err.push(`${ad}: kaynak adı (src) yok: ${nm}`);
    if ((x.s || '').length < 120) err.push(`${ad}: bilgi metni (s) en az 120 karakter, somut (isim, yıl, sayı) olmalı: ${nm}`);
    if (k == 'gb') { if (!x.q || !x.a) err.push(`${ad}: soru (q) ve cevap (a) olmalı: ${nm}`); if (x.c && !x.c.includes(x.a)) err.push(`${ad}: cevap şıklarda yok: ${nm}`); }
    else if (!x.t || !x.konu) err.push(`${ad}: başlık (t) ve konu olmalı: ${nm}`);
    if (k == 'nf' && !['Takım', 'Oyuncu'].includes(x.tip)) err.push(`${ad}: tip "Takım" ya da "Oyuncu" olmalı: ${nm}`);
    if (eskiId.has(x.id) || eskiBaslik.has(norm(nm))) err.push(`${ad}: bu bilgi daha önce verildi (tekrar yok): ${nm}`);
    if (buGun.has(x.id)) err.push(`${ad}: aynı id iki kez: ${x.id}`); buGun.add(x.id);
  }
}
if ((D.nf || []).length && !/Rockets/.test(D.nf[0].konu || '')) err.push('NBA bilgi köşesi: ilk bilgi Houston Rockets ile ilgili olmalı');
if (err.length) { console.error('HATA:\n- ' + err.join('\n- ')); process.exit(1); }
for (const k in BOL) for (const x of (D[k] || [])) gecmis.push({ tarih: D.edition, bolum: k, id: x.id, konu: x.konu || '', baslik: x.t || x.q });
fs.writeFileSync(path.join(root, 'data/bilgi-gecmisi.json'), J({ not: 'scripts/build.js üretir. Araştırmadan önce oku; buradaki konuları/bilgileri tekrar verme.', bilgiler: gecmis }, null, 1) + '\n');
D.ai.forEach((x, i) => { x.id = x.id || 'a' + (i + 1); x.top = i == 0 ? 1 : 0; });
D.ds.forEach((x, i) => { x.id = x.id || 'd' + (i + 1); });
const logos = fs.readdirSync(path.join(root, 'docs/img/nba')).map(f => f.replace('.png', ''));
const data = `const EDITION=${J(D.edition)},SAAT=${J(D.saat || '07:00')};
const AI=${J(D.ai)};
const DS=${J(D.ds)};
const UX=${J(D.ux)};
const NBA=${J(D.nba)};
const IST=${J(D.ist)};
const MZ=${J(D.mz||[])},SN=${J(D.sn||[])},GB=${J(D.gb||[])},NF=${J(D.nf||[])};
const INS=[];
const LOGO=${J(logos)};`;
const tpl = fs.readFileSync(path.join(root, 'site/template.html'), 'utf8');
fs.writeFileSync(path.join(root, 'docs/index.html'), tpl.replace('/*__DATA__*/', () => data));
console.log('site: docs/index.html');

(async () => {
  const { chromium } = require('playwright');
  const base = 'https://hilalbayerr.github.io/hilal-update/';
  const b = await chromium.launch(); const p = await b.newPage();
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  for (const h of ['bugun', 'ai', 'tasarim', 'ux', 'istanbul', 'nba', 'kultur', 'garip']) {
    await p.goto('file://' + path.join(root, 'docs/index.html') + '#' + h); await p.waitForTimeout(150);
    const t = await p.evaluate(() => document.getElementById('app').innerText);
    if (t.length < 100 || t.includes('${') || t.includes('undefined')) errs.push(`#${h} sayfası bozuk`);
  }
  await p.goto('file://' + path.join(root, 'docs/index.html') + '#bulten'); await p.waitForSelector('.mail-bg table');
  const r = await p.evaluate(() => {
    const box = [...document.querySelectorAll('.mail-bg div')].find(d => (d.getAttribute('style') || '').includes('#F4F4F2'));
    return { html: box.outerHTML, subj: document.querySelector('.client-h + div div').innerText };
  });
  await b.close();
  if (errs.length) { console.error('HATA: ' + errs.join('; ')); process.exit(1); }
  const html = r.html.replace(/href="#([^"]*)"/g, (m, h) => `href="${base}#${h}"`);
  if (html.includes('${') || html.includes('undefined')) { console.error('HATA: mail bozuk'); process.exit(1); }
  fs.mkdirSync(path.join(root, 'mail'), { recursive: true });
  fs.writeFileSync(path.join(root, 'mail/bulten.html'), `<!doctype html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${r.subj}</title><link href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;600;700;800&display=swap" rel="stylesheet"><style>a{text-decoration:none;color:inherit}</style></head><body style="margin:0;background:#F4F4F2">${html}</body></html>`);
  fs.writeFileSync(path.join(root, 'mail/send.json'), J({ edition: D.edition, built_at: new Date().toISOString(), send_at: `${D.edition}T${D.saat || '07:00'}:00+03:00`, send }, null, 2) + '\n');
  console.log('mail: mail/bulten.html', send ? '(gönderime hazır)' : '(gönderilmeyecek)');
})();
