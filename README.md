# hilal-update

Her sabah güne hazır başlamak için kişisel günlük dashboard.

## Ne yapacak?

Her sabah (İstanbul saatiyle, varsayılan 07:00) kısa bir **bülten maili** gelir. Mailin altındaki **"Tümünü gör"** butonu, aynı içeriğin detaylı halini gösteren, GitHub Pages'te yayınlanan siteye götürür.

Bölümler:

- **AI & Claude:** yapay zekâdaki günlük gelişmeler, Claude ve Anthropic güncellemeleri
- **UI/UX:** trendler, okumalık yazılar ve görsel bir inspiration board
- **NBA:** dün geceki skorlar, highlights, puan durumu ve haberler
- **İstanbul kültür-sanat:** günün konserleri, sinema gösterimleri, sergiler, etkinlikler ve yazılar

## Agent takımı

İçeriği ve ürünü, `.claude/agents/` altındaki Claude Code agent'ları hazırlar:

| Agent | Görevi |
| --- | --- |
| `orchestrator` | Takım lideri; günlük akışı başlatır, araştırmacıları paralel çalıştırır |
| `ai-claude-researcher` | AI ve Claude haberleri → `ai.json` |
| `uiux-trend-researcher` | UI/UX trendleri ve ilham görselleri → `uiux.json` |
| `nba-researcher` | NBA skorları, highlights, haberler → `nba.json` |
| `istanbul-culture-researcher` | İstanbul kültür-sanat etkinlikleri → `istanbul.json` |
| `editor` | İçeriği doğrular, birleştirir; site verisi ve bülten mailini üretir |
| `creative-director` | Görsel yön ve marka dili; tasarım incelemesi ve son onay |
| `ux-designer` | Bilgi mimarisi, akışlar, durumlar, erişilebilirlik |
| `ui-designer` | Design system, ekranlar, tıklanabilir prototip, bülten şablonu |
| `frontend-developer` | Siteyi kodlar (statik, GitHub Pages) |
| `automation-engineer` | Sabah akışı, yayınlama ve mail gönderimi otomasyonu |

Araştırmacıların ortak JSON formatı: [`docs/ortak-icerik-formati.md`](docs/ortak-icerik-formati.md)

## Klasör yapısı (planlanan)

```
.claude/agents/        agent tanımları
docs/                  ortak format ve proje notları
design/                tasarım tokenları, wireframe'ler, bülten şablonu
content/YYYY-MM-DD/    günün içerikleri (ai, uiux, nba, istanbul, daily.json, newsletter.html)
```

## Görsel yön

Referans: [Pinterest pini](https://tr.pinterest.com/pin/1145462486512009748/). Kırık beyaz zemin, siyah metin, lila vurgu ve siyah kartlar, bento grid, geometrik grotesk font, siyah pill butonlar. Ayrıntılar `creative-director` agent'ında. Her tasarım turu creative director → UX → UI → inceleme sırasıyla bu üç rolden geçer.

## Durum

- [x] Agent takımı
- [ ] Tasarım: prototip v3 (modern, temiz, canlı) `design/prototype/`, hilal'in geri bildirimi bekleniyor
- [ ] Site
- [ ] Günlük içerik akışı
- [ ] Sabah bülten maili ve otomasyon
