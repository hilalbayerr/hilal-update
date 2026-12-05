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
      "summary": "1-2 cümlelik Türkçe özet (bülten için)",
      "details": "3-6 cümlelik Türkçe açıklama (site için)",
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
