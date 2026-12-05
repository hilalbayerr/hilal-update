"""design/prototype/site.html'den gerçek veriyle çalışan site/template.html üretir (bir kez çalıştırılır)."""
import re, sys
src = open('design/prototype/site.html', encoding='utf-8').read()
def rep(old, new, count=1):
    global src
    n = src.count(old)
    assert n == count, f'{n} kez bulundu: {old[:60]}'
    src = src.replace(old, new)
# veri bloğu -> yer tutucu
start = src.index('// Örnek içerik')
end = src.index('\n', src.index('const INS='))
src = src[:start] + '/*__DATA__*/' + src[end:]
rep('const d=new Date();', 'const d=new Date(EDITION+"T12:00:00");')
src = src.replace('07:00', '${SAAT}')
rep('Bu prototipteki içerikler örnektir.', '', 2)
rep('<p class="note">Örnek içerik: başlıklar ve skorlar prototip için yazıldı, gerçek haber değildir.</p>', '<p class="note">Tüm içerikler kaynaklarından derlendi; başlıklara tıklayınca orijinal habere gidersin.</p>')
# NBA genelleştirme
rep("${TB('HOU')}<b>Rockets</b>", '${TB(NBA.home)}<b>${NBA.hn}</b>')
rep('${TB(NBA.away)}<b>Mavericks</b>', '${TB(NBA.away)}<b>${NBA.an}</b>')
rep('>Galibiyet · ${NBA.star}', '>${NBA.res} · ${NBA.star}')
rep('HOU ${NBA.hs}–${NBA.as} ${NBA.away}', '${NBA.home} ${NBA.hs}–${NBA.as} ${NBA.away}', 2)
rep('Houston Rockets · ${NBA.time} TSİ', '${NBA.hn} – ${NBA.an} · ${NBA.time} TSİ')
rep('HOU · galibiyet', '${NBA.home} · ${NBA.res.toLowerCase()}')
rep('<img src="img/nba/${t}.png" alt="${t}">', '${LOGO.includes(t)?`<img src="img/nba/${t}.png" alt="${t}">`:`<b style="font-size:11px">${t}</b>`}')
rep('Bu sabah ${NBA.time} TSİ', '${NBA.time}')
rep('${NBA.time} TSİ', '${NBA.time}', 2)
rep('${g[4]} TSİ · maç sonu', '${g[4]} · maç sonu')
rep('${g[4]} TSİ</span>', '${g[4]}</span>')
# İstanbul satırı kaynağa gitsin
rep('<a href="#istanbul" aria-label="Etkinlik detayı', '<a href="${e.u}" target="_blank" rel="noopener" aria-label="Etkinlik detayı')
# ilham panosu boşsa gizle
rep('<div class="sub-h"><h3>İlham panosu</h3>', '${INS.length?`<div class="sub-h"><h3>İlham panosu</h3>')
rep('<div class="ins" id="ins">${INS.map((x,i)=>insTile(x,i)).join(\'\')}</div></section>', '<div class="ins" id="ins">${INS.map((x,i)=>insTile(x,i)).join(\'\')}</div>`:\'\'}</section>')
rep('+ ilham panosunda ${INS.length} yeni görsel · Tasarım sayfası →', '${DS.length} tasarım içeriğinin tümü →')
rep('<div class="card s12" style="background:var(--bg);padding-inline:0"><h2>İlham panosu</h2><div class="ins">${INS.map((x,i)=>insTile(x,i)).join(\'\')}</div></div>`', '${INS.length?`<div class="card s12" style="background:var(--bg);padding-inline:0"><h2>İlham panosu</h2><div class="ins">${INS.map((x,i)=>insTile(x,i)).join(\'\')}</div></div>`:\'\'}`')
open('site/template.html', 'w', encoding='utf-8').write(src)
print('ok')
