# Fırsatopya Instagram otomatik pilotu: haftalık çalışma talimatı

Bu dosya, her hafta çalışan zamanlanmış görevin talimatıdır. Görev pazar akşamı çalışır ve gelecek haftanın Instagram paylaşımlarını hazırlayıp Metricool'da planlar.

## Sabitler

- Instagram hesabı: **@firsatopya** (Metricool marka/blogId: **8435441**)
- Kitle Türkiye'de. Saatleri **Europe/Istanbul** ile düşün. Metricool'a gönderirken `publicationDate.timezone` olarak `Europe/Istanbul` ver.
- Medya bu repoda `media/YYYY-MM-DD/` altında durur. Herkese açık adres:
  `https://raw.githubusercontent.com/caneersahin/firsatopya-social-media/main/media/...`
- Metricool ücretsiz planı: **ayda en fazla 20 paylaşım.** Planlamadan önce `getScheduledPosts` ile bu ay yayınlanan ve planlanan paylaşımları say; sınırı aşma.

## Haftalık plan (4 paylaşım; ay toplamı 20'ye tamamlanır)

| Gün | Saat (TR) | Tür | İçerik |
|---|---|---|---|
| Pazartesi | 20:30 | Carousel (POST) | **Bu hafta bitenler**: Pazartesi–Pazar arasında biten, farklı kategorilerden 6 kampanya |
| Salı | 20:30 | REEL | **Kategori Reels**: haftanın kategorisi (sırayla: Market → Yeme & İçme → Seyahat → Hat & İnternet → Giyim → Elektronik → Eğlence & Kültür) |
| Perşembe | 20:30 | REEL | **İkinci kategori Reels** (sıradaki kategori) ya da güncel bir konu (yılbaşı, maaş günü, tatil, okul) |
| Cuma | 19:00 | REEL | **Hafta sonu Reels**: yeme-içme, eğlence, seyahat karışık |

**Ayı 20'ye tamamlama:** Metricool ücretsiz planı ayda 20 yayın sayar (yalnız yayınlananlar; ay başında sıfırlanır). Her çalışmada bu ay yayınlanan + planlanan paylaşımları say. Ayın kalan haftalarına 4'er paylaşım düşüldükten sonra hâlâ boşluk varsa, boşluğu şu sırayla doldur: (1) ayın son 3 günü içinde **Ay sonu Reels**'i (20:30), (2) Çarşamba 20:30 ek bir Carousel ("Bu hafta yeni gelenler" ya da bir kategori listesi), (3) Pazar 20:30 ek bir Reels. Aynı güne en fazla 2 paylaşım; iki paylaşım arasında en az 3 saat. **Toplam asla 20'yi geçmesin.**

**Story:** Story de Metricool'da paylaşım sayılabilir; hakkı Story'ye harcama. Kullanıcıya özette "Reels'i yayınlandıktan sonra hikâyende paylaş" hatırlatması yap (elle, sayılmaz).

## Adımlar

1. **Kampanyaları topla.** Sitedeki güncel listeyi al:
   - `https://firsatopya.com/?liste=bitiyor` (bugün, yarın, bu hafta bitenler)
   - Kategori ve marka sayfaları: `https://firsatopya.com/marka/<slug>` (ör. `turk-telekom`, `akbank-axess`, `turkcell`, `garanti-bonus`), `https://firsatopya.com/markalar`
   - `https://firsatopya.com/llms.txt` (güncel sayılar, günün fırsatları)
   Her kampanya için başlık, kaynak, kazanç ve son günü not et. **Uydurma kampanya yok; sadece sitede gördüğünü kullan.**
2. **Seç.** Her paylaşım için:
   - Kampanyanın son günü, **paylaşım gününden en az 1 gün sonra** olsun (carousel'deki "bu hafta bitenler" hariç; orada son gün paylaşım gününe eşit veya sonrası olabilir).
   - Kategorileri karıştır; aynı kaynaktan en fazla 2 kampanya.
   - Başlıkları kısa ve doğru yaz (en fazla ~40 karakter). Kazancı sitede yazdığı gibi kullan ("%20 indirim", "250 TL puan", "6 taksit").
3. **JSON yaz** (`content/YYYY-MM-DD-<ad>.json`). Alanlar:
   - Ortak: `slug` (dosya adıyla aynı), `items` (her biri: `source`, `initial` (kaynağın baş harfi), `color` (renk tablosundan), `category`, `title`, `gain`, `deadline` ("Son gün 5 Aralık" ya da "Yarın son gün"), `urgent` (true/false)), `note` ("Kampanyalar <tarih>'de firsatopya.com'da yer alanlardan örneklerdir. Koşullar değişebilir.")
   - Carousel: `cover` {`kicker` (ör. "1–7 Aralık"), `title` (2 satırlık dizi), `subtitle`}, `header`, isteğe bağlı `cta.title` (3 satır). 6 kampanya ver (3+3 slayt).
   - Reel: `hook` ve `hook2` (her biri 2 satırlık dizi, satır başına ≤ 18 karakter), `query` (arama kutusuna yazılacak kelime, ≤ 14 karakter), `chip` (kategori adı), `end` (3 satır), `music_seed` (her videoda farklı bir sayı). 5 kampanya ver; hepsi telefon listesinde, ilki bildirimde görünür.
   - Reel kapağı (isteğe bağlı) `cover`: {`title` (2 satırlık dizi, satır başına ≤ 15 karakter; yoksa `hook` kullanılır), `kicker` (yoksa `chip`), `subtitle` (yoksa "5 güncel kampanya")}. Kapak profil ızgarasında görünen resimdir; başlık konuyu net söylesin (ör. ["Kahve", "kampanyaları"], ["Hafta sonu", "fırsatları"]).
4. **Üret.** `python3 tools/render.py carousel content/<dosya>.json` ve `python3 tools/render.py reel content/<dosya>.json`. Çıktılar `out/` altında. Reel komutu `out/<slug>-cover.jpg` kapağını da üretir ve videonun ilk 0,5 saniyesi bu kapaktır (Instagram profil ızgarasında ilk kareyi gösterir; boş mavi kare olmasın).
5. **Kontrol et.** Her carousel slaytını, her Reels kapağını (`-cover.jpg`) ve her Reels'ten 4 kareyi (0 sn, 2.5 sn, 9.5 sn, 17 sn) aç ve bak: taşan yazı, boş kart, yanlış tarih yok mu? **0. saniyedeki kare kapakla aynı olmalı.** Kapağın ortadaki 1080×1440 alanı (y 240–1680) profil ızgarasında görünür; başlık ve kartlar bu alanın içinde olmalı.
6. **Yayınla.** Çıktıları (Reels kapağı `-cover.jpg` dahil) `media/YYYY-MM-DD/` altına kopyala, commit'le ve `main`'e push'la (commit mesajı Türkçe, kısa). Push'tan sonra raw adresinin açıldığını `curl -sI` ile doğrula.
7. **Planla.** Metricool `createScheduledPost`:
   - Carousel: `instagramData.type = "POST"`, `media` = slayt adresleri sırayla.
   - Reels: `instagramData.type = "REEL"`, `showReelOnFeed: true`. TRIAL_REEL kullanma (hesap küçükken normal Reels profilde kalır, daha iyi).
   - Reels kapağı: `createScheduledPost` şemasında kapak / küçük resim alanı varsa (kapak resmi adresi ya da kapak karesinin milisaniyesi gibi) kapağı ver: adres olarak `-cover.jpg`'nin raw adresi, milisaniye olarak `0`. Böyle bir alan yoksa bir şey yapma; videonun ilk karesi zaten kapaktır. Planladıktan sonra `getScheduledPosts` ile kapağın kaydedildiğini kontrol et.
   - `autoPublish: true`, `draft: false`, `providers: [{"network":"instagram"}]`.
8. **Özet.** Görevin son mesajında kullanıcıya Türkçe, kısa bir özet ver: hangi gün, saat, tür, açıklamanın ilk satırı, Metricool `plannerUrl`'leri. "İtirazın varsa Metricool'dan silebilir ya da bana yazabilirsin" de.
9. **Yorum listesi (isteğe bağlı, sadece öneri).** Kullanıcının elle yorum yapabileceği 5 paylaşım önerisi ve her biri için doğal, reklamsız bir yorum taslağı. Asla kendin yorum yapma.

## Açıklama (caption) kuralları

- Türkçe, "sen" dili, samimi ve sakin. İlk satır merak uyandıran bir kanca olsun.
- Fırsatopya **satış yapmaz**: "uygulamadan satın al" deme; "bul, kaydet, kaçırma; katılım kampanyanın kendi sayfasında".
- Kullanılabilir iddialar: ücretsiz, reklamsız, kart numaran istenmez, 50'den fazla kaynak, günde iki kez güncellenir, bitmeden hatırlatma.
- Kullanma: "Türkiye'nin en büyük", "bütün kampanyalar", "X TL kazandırır", banka/marka ile iş birliği izlenimi.
- Sonunda: `firsatopya.com · iPhone'da App Store'da` ve 5–7 hashtag (#firsatopya #kampanya #indirim #tasarruf + konuya göre 2–3 tane). "Kaydet" veya "arkadaşına gönder" çağrısı ekle.
- Emoji az ve yerinde (0–2 tane).

## Renk tablosu (kaynak rozetleri)

Garanti BBVA Bonus `#0f766e` · Yapı Kredi World `#7e22ce` · İş Bankası Maximum `#6d28d9` · Akbank Axess `#7c3aed` · Akbank `#be123c` · QNB CardFinans `#9333ea` · VakıfBank Worldcard `#c2410c` · Ziraat Bankkart `#15803d` · Halkbank/Paraf `#0369a1` · Enpara `#7c3aed` · ING `#ea580c` · Mastercard `#ea580c` · TROY `#0e7490` · Turkcell `#a16207` · Vodafone `#dc2626` · Türk Telekom `#1d4ed8` · Pegasus `#c2410c` · Enuygun `#0e7490` · Obilet `#be123c` · Etstur `#0369a1` · MediaMarkt `#b91c1c` · Petrol Ofisi `#b91c1c` · McDonald's `#ca8a04` · diğerleri `#334155`

## Yasaklar

- Banka/marka logosu, gerçek kart görseli yok (şablonlar baş harf rozeti kullanır).
- Başka hesaplara otomatik yorum, beğeni, takip yok.
- Ayda 20 paylaşım sınırını aşma.
- Kullanıcının diğer GitHub repolarına dokunma; sadece bu repo.
