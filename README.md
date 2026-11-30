# firsatopya-social-media

Fırsatopya'nın Instagram içerikleri: şablonlar, üretim araçları ve yayınlanan medya.

- `templates/`: Carousel (1080×1350) ve Reels (1080×1920) şablonları; JSON ile beslenir.
- `tools/render.py`: JSON → carousel görselleri / müzikli Reels videosu.
- `tools/music.py`: Koddan üretilen, telifsiz fon müziği (seed başına farklı).
- `tools/fonts/`: Plus Jakarta Sans ve JetBrains Mono (SIL Open Font License).
- `content/`: Her paylaşımın JSON verisi.
- `media/`: Instagram'a giden dosyalar (Metricool buradan çeker).
- `AUTOPILOT.md`: Haftalık otomatik çalışmanın talimatı.

Kurulum: `pip install playwright numpy scipy soundfile`, `ffmpeg`, Chrome/Chromium.
