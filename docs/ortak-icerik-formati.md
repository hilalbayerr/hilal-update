# Ortak içerik formatı (araştırmacılar için referans)

Her araştırmacı bölüm dosyasını şu JSON yapısında yazar:

```json
{
  "section": "ai | uiux | nba | istanbul",
  "date": "YYYY-MM-DD",
  "generated_at": "ISO 8601, Europe/Istanbul",
  "items": [
    {
      "id": "kısa-benzersiz-slug",
      "title": "Türkçe başlık",
      "summary": "2-3 cümlelik Türkçe özet: ne oldu + en önemli somut bilgi (sayı, tarih, kime açık)",
      "details": "3-6 cümlelik Türkçe açıklama (site için), kaynaktaki somut bilgilerle",
      "key_facts": ["kaynaktan 3-5 somut bilgi maddesi"],
      "why_it_matters": "hilal için neden önemli, 1 cümle",
      "url": "orijinal kaynak linki",
      "source": "kaynak adı",
      "published_at": "YYYY-MM-DD",
      "image": "varsa görsel URL'si, yoksa null",
      "tags": ["etiket"],
      "priority": 1,
      "meta": {}
    }
  ]
}
```

`meta` bölüme özel alanlar içindir (site bunları ayrı gösterir):
- `ai`: `{"group": "claude | ai-duyuru"}`
- `uiux`: haber/okuma/ilham için boş; günün ilkesinde `{"principle_no": 37, "try_today": "Bugün dene cümlesi"}`
- `istanbul`: `{"category": "konser | sinema | sergi | etkinlik", "start_time": "20:30", "end_time": null, "venue": "Mekân adı"}`
- `nba`: skor öğelerinde `{"home": "HOU", "away": "DAL", "home_score": 118, "away_score": 109, "status": "final"}`

Kurallar:
- Her öğenin gerçek ve açılabilen bir `url`'si olmalı. Uydurma link, tarih veya olay yok.
- Son 24-48 saatte yayınlanmış içerik tercih edilir (etkinliklerde: o gün ve yakın günler).
- `priority`: 1 = mutlaka oku, 2 = ilginç, 3 = arşiv.
- Görsellerde telif sahibine kaynak verilir; görsel dosyası indirilmez, link verilir.

## Dil: doğal Türkçe, çeviri kokmasın

Tüm metinler kaynaktaki anlamı aktaran doğal Türkçeyle yazılır; kelime kelime çeviri yapılmaz. Kurallar, terim listesi, anadil kontrolü ve önce/sonra örnekleri: `docs/turkce-dil-rehberi.md`.

## Özet kuralı: kaynağa gitmeden ana bilgi

hilal "Kaynağa git"e tıklamadan haberin ne olduğunu, somut detaylarını ve kendisi için ne anlama geldiğini okuyabilmeli. Başlık + tek genel cümle yetmez.

Her AI ve tasarım öğesi için kaynağı **WebFetch ile aç ve oku**, sonra:

- **`s` (özet, 2-3 cümle, en az 160 karakter):** Ne oldu, kim yaptı, ne zaman, nerede/kime açık. Kaynaktaki en önemli somut bilgiyi (sayı, tarih, fiyat, sürüm, plan adı) mutlaka içersin. "Yeni bir özellik duyuruldu" gibi genel cümleler yok.
- **`k` (kaynakta öne çıkanlar, 3-5 madde):** Kaynaktan alınmış somut bilgiler: rakamlar, tarihler, nasıl çalıştığı, kimlere/hangi planlara açık olduğu, sınırlamalar, fiyat, alıntı. Her madde tek başına anlaşılır, tek cümle. Kaynakta olmayan hiçbir bilgi yazılmaz; kaynak bir bilgiyi vermiyorsa o madde yazılmaz.
- **`w` (neden önemli, 1 cümle):** hilal'in (İstanbul'da yaşayan UI/UX tasarımcı) işine, araçlarına veya kararlarına somut etkisi. Mümkünse yapılacak bir şey söylesin ("14 Aralık'tan önce projelerini taşı").
- **`u`:** Mümkünse haberin kendi sayfası (genel değişiklik günlüğü yerine ilgili başlığa/yazıya giden link).
- İstanbul öğelerinde **`d` (1-2 cümle):** etkinlik ne (sanatçı/yönetmen, tür, içerik), bilet/fiyat veya ücretsiz olduğu, son gün gibi pratik bilgi. Yalnızca kaynakta yazanlar.

Örnek (Canva Cora, 9to5Mac, 8 Aralık 2026):

```json
{
  "t": "Canva, tek AI ajanı Cora ile yapay zekâ stratejisini yeniledi",
  "s": "Canva 8 Aralık'ta Cora'yı tanıttı: Nisan'da duyurulan ama kalite ve maliyet sorunları yüzünden durdurulan Canva AI 2.0'ın yerine gelen, sekiz ayda yeniden kurulmuş tek bir tasarım ajanı. Önceki düzineden fazla ayrı ajanı birleştiriyor; sunum, doküman, web sitesi, video ve e-posta gibi tamamen düzenlenebilir tasarımları tek sohbetten üretiyor ve ücretsiz plan dahil dünya genelinde kademeli olarak açılıyor.",
  "k": [
    "Çalıştırma maliyeti Nisan'daki Canva AI'a göre %90'dan fazla düşük; Standard, Premium ve Ultra olmak üzere üç zekâ seviyesi seçilebiliyor.",
    "Slack, Salesforce, Gmail ve Notion'a bağlanıyor; mevcut Canva tasarımlarını, marka varlıklarını ve marka kurallarını hatırlayıp yeniden kullanıyor.",
    "Kendi bulut ortamında web'de araştırıp kod yazıp çalıştırabiliyor; laptop kapansa da işe devam ediyor.",
    "Prompt yazarken insan yapımı şablonlar canlı beliriyor ve seçilen şablonun yaratıcısına ödeme yapılıyor; Kasım'da eklenen AI veri kullanımı kapatma ayarları korunuyor."
  ],
  "w": "Her öğe (metin, görsel, yerleşim) düzenlenebilir kaldığı için Cora'yı taslağı devralıp senin incelttiğin bir iş ortağı olarak deneyebilirsin; Figma ve Claude Design ile karşılaştırmak için iyi bir an."
}
```

## Genel kültür bölümleri (mz, sn, gb, nf)

Günlük veride dört evergreen bölüm daha var. Haber değil, kalıcı bilgi; ama yine kaynaklı ve somut.

| alan | bölüm | adet | alanlar |
|---|---|---|---|
| `mz` | Müzik genel kültür | 5 | `id, konu, t, s, u, src` |
| `sn` | Sinema & dizi | 5 | `id, konu, t, s, u, src` |
| `gb` | Garip bilgiler (tahmin sorusu) | 5 | `id, q, c (şıklar, isteğe bağlı), a, s, u, src` |
| `nf` | NBA oyuncu/takım bilgisi | 3 | `id, tip (Takım/Oyuncu), konu, t, s, u, src`; ilki Rockets |

- `id` kalıcı slug; geçmiş `data/bilgi-gecmisi.json`'da tutulur ve aynı `id` ya da başlık bir daha kullanılamaz.
- `s` en az 120 karakter: kaynaktaki isim, yıl, sayı. Sitede `#kultur`, `#garip` sayfaları ve NBA altında görünür; mailde müzik ve sinema tam metin, garip bilgilerde yalnız sorular ("Cevapları sitede gör").

`scripts/build.js` bu kuralı denetler: `s` 160 karakterden kısaysa, `k` 3-5 madde değilse veya İstanbul öğesinde `d` yoksa derleme hata verir.

Günlük derlemede (`data/YYYY-MM-DD.json`) alan adları kısadır: `summary` → `s`, `key_facts` → `k`, `why_it_matters` → `w`, `url` → `u`; İstanbul'da açıklama → `d`.
