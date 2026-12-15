# hilal update: günlük bülten kuralları

Bu repo hilal'in (İstanbul'da yaşayan UI/UX tasarımcı) günlük sitesini ve 09:00 sabah mailini üretir. Tüm içerik Türkçe.

## Günlük veri (data/YYYY-MM-DD.json) yazarken
- **Doğruluk:** Her öğe WebSearch/WebFetch ile doğrulanmış gerçek bilgi ve çalışan bir https kaynak linki taşır. Uydurma, tahmin veya kaynakta olmayan bilgi yok.
- **Özet kuralı:** hilal "Kaynağa git"e tıklamadan ana bilgiyi okuyabilmeli. Her `ai` ve `ds` öğesinin kaynağını WebFetch ile açıp oku:
  - `s`: 2-3 cümle, en az 160 karakter. Ne oldu, kim, ne zaman, kime açık; en önemli somut bilgiyi (sayı, tarih, fiyat, sürüm) içerir.
  - `k`: kaynaktan 3-5 somut madde (rakamlar, tarihler, nasıl çalıştığı, sınırlamalar), her biri tek cümle.
  - `w`: hilal'in işine somut etkisi, tek cümle.
  - `u`: mümkünse haberin kendi sayfası.
  - `ist` öğelerinde `d`: etkinlik ne (sanatçı/yönetmen, tür, içerik), kaynakta varsa bilet/fiyat/son gün.
- Ayrıntı ve örnek: `docs/ortak-icerik-formati.md` > "Özet kuralı".

## Türkçe: çeviri değil, doğal Türkçe
- Kaynaklar İngilizce olsa da metin kelime kelime çevrilmez; anlam aktarılır ve bir Türk editörün yazacağı gibi doğal Türkçe yazılır (Türkçe söz dizimi, kısa cümleler, birebir deyim/fiil çevirisi yok, gereksiz edilgen yok).
- Yerleşik Türkçe terimi kullan; ürün/özellik adları ve Türkçesi oturmamış terimler orijinal kalır.
- Yayından önce her metni İngilizceye bakmadan baştan oku (anadil kontrolü) ve takılan cümleyi yeniden kur.
- Ayrıntı, örnek listesi ve önce/sonra örnekleri: `docs/turkce-dil-rehberi.md`. Bu kurala bütün alanlar (`t`, `s`, `k`, `w`, `d`, `tr`, `q`, NBA metinleri) dahil.

## Genel kültür, garip bilgiler, NBA bilgi köşesi (her gün zorunlu)
- `mz`: 5 müzik genel kültür bilgisi (gruplar, şarkılar, üyeler). `sn`: 5 sinema & dizi bilgisi. `gb`: 5 garip bilgi, tahmin sorusu biçiminde (`q`, `c` şıklar, `a` cevap, `s` açıklama). `nf`: 3 NBA oyuncu/takım bilgisi, **ilki Houston Rockets**.
- Ayrıntı: `.claude/agents/genel-kultur-researcher.md` ve `.claude/agents/nba-researcher.md`.
- Araştırmadan önce `data/bilgi-gecmisi.json`'u oku; orada olan bilgileri tekrar verme. `build.js` tekrarları reddeder ve geçmişi günceller (dosyayı commit'le).
- Her bilgi WebFetch ile açılıp okunmuş bir kaynaktan, `s` en az 120 karakter ve somut (isim, yıl, sayı).
- `scripts/build.js` bu kuralı denetler. Hata verirse kaynağı yeniden okuyup veriyi düzelt; kuralı gevşetme.
