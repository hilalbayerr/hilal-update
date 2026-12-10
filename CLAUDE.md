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
- `scripts/build.js` bu kuralı denetler. Hata verirse kaynağı yeniden okuyup veriyi düzelt; kuralı gevşetme.
