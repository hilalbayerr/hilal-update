# Tasarım v0.1

Canlı önizleme (canvas): https://claude.ai/artifact/Xy8VTNCqqz4Es6sk8XsJw2

| Dosya | Ne |
| --- | --- |
| `tokens.json` | Renk, tipografi, boşluk, köşe, gölge, düzen ve bileşen tokenları |
| `mockup/home.html` | Ana sayfa (bento grid) statik mockup'ı, masaüstü + 960px altı tek sütun |
| `mockup/tokens.html` | Tokenların görsel özeti |
| `newsletter-template.html` | Sabah bülteni maili: tablo düzen, inline CSS, 600px |

Örnek içerikler `[köşeli parantez]` içinde veya örnek veridir (skorlar, sayılar); gerçek veri değildir.

## Kararlar

- **Öncelik sırası:** hilal'in isteğiyle odak AI & Claude haberleri, tasarım haberleri ve günün UX ilkesi. NBA ve İstanbul ikinci planda, daha küçük kartlarda.
- **Ana sayfa düzeni (12 kolon bento):**
  1. AI & Claude (8 kolon, lila): günün manşeti + "Claude haberleri" ve "Güncel AI duyuruları" iki sütun.
  2. Günün UX ilkesi (4 kolon, siyah): büyük numara, ilke adı, tanım, "Bugün dene" önerisi.
  3. Tasarım: haberler ve ilham (8 kolon, beyaz): masonry ilham panosu + tasarım haberleri, okumalık, trend.
  4. İstanbul bugün (4 kolon): saat odaklı liste (konser, sinema, sergi) + filtre etiketleri + günün yazısı.
  5. NBA (4 kolon, kompakt): Houston Rockets "Dün gece" skor kutusu en üstte, diğer maçlar linkte.
  6. Okuma ilerlemesi ve kaydedilenler (4 + 4 kolon).
- **Font:** Urbanist (Google Fonts, Türkçe karakter destekli, geometrik ve hafif yuvarlak). Alternatif: Plus Jakarta Sans, Outfit.
- **Renk:** tek vurgu lila `#D7B9E6`, kontrast için siyah kartlar. Tüm metin çiftleri WCAG AA'yı geçer (`tokens.json` → `contrast_notes`).
- **Görseller:** içerik görseli yoksa iridesan, radyal geçişli soyut yer tutucular.

## frontend-developer için teslim notu

- Kartların tamamı tıklanabilir (`<a>`), sağ üstte 40px ↗ rozeti; hover'da 2px yukarı kalkma.
- 960px altında tüm kartlar 12 kolon (tek sütun), nav linkleri hamburger menüye gider.
- Durumlar: **boş** (bölümde bugün içerik yoksa kart "Bugün yeni bir şey yok" der ve dünkü arşive link verir), **yükleniyor** (kart iskeleti `line-soft` renginde), **hata** (kart içinde tek satır mesaj + "Kaynağa git" linki).
- Veri eşleşmesi: `ai.json` → AI kartı (`priority: 1` olan manşet), `uiux.json` → `haber`, `okuma`, `ilham`, `ilke` etiketlerine göre Tasarım ve UX ilkesi kartları, `nba.json` → Rockets ilk, `istanbul.json` → saat sırasıyla.

## Sonraki iterasyon

- Bölüm detay sayfaları, arşiv, koyu tema, mobil ekranlar.

## v0.2 (güncel kaynak)

Artık tek kaynak tıklanabilir prototip: https://claude.ai/artifact/61BbczBDHofBgB9N6M7pbU (repoda `prototype/index.html`). `mockup/` ve ilk canvas v0.1 olarak arşivde. Font Figtree'ye geçti, başlık büyüdü, haber sayısı arttı. İnceleme: `reviews/2026-12-05-prototip-v1.md`.

## v3 (güncel kaynak, 5 Aralık akşam)

Yeni yön: beyaz zemin, bölüm renkleri (lila AI, pembe Tasarım, sarı UX, limon İstanbul, siyah NBA), dev başlık içinde görsel hap'lar ve "hilal filtresi" görselleri. `prototype/index.html` masaüstü, mobil ve maili yan yana gösterir; `prototype/site.html` sitenin kendisi. Görseller `tools/render.py` ile üretildi. v2 `prototype-v2/` altında. İnceleme: `reviews/2026-12-05-prototip-v3.md`. `tokens.json` v3'e göre frontend aşamasında güncellenecek.
