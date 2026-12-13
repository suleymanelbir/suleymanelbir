<p align="center">
  <img src="web/marka/kentnabzi-ikon-512.png" alt="KentNabzı" width="128">
</p>

<h1 align="center">KentNabzı</h1>

> 🔒 **Kaynak kod gizli bir depoda.** Bu sayfa yalnız tanıtım amaçlıdır; kurulum ve işletim ayrıntıları çıkarılmıştır.

<p align="center">
  Belediyeler için vatandaş uygulaması, yönetim paneli ve uydu tabanlı kent izleme platformu.<br>
  <b>Belediye başına ayrı kurulum · Veri belediyede kalır · Lisans ücreti yok · Açık veriyle çalışır</b>
</p>

<p align="center">
  <b>🇹🇷 Türkçe</b> · <a href="README.en.md">🇬🇧 English</a>
</p>

<p align="center">
  <img alt="Sürüm" src="https://img.shields.io/badge/APK-0.2.0-2563EB">
  <img alt="Platform" src="https://img.shields.io/badge/platform-Android%20%C2%B7%20Web%20(PWA)-3DDC84?logo=android&logoColor=white">
  <img alt="Python" src="https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white">
  <img alt="PostgreSQL" src="https://img.shields.io/badge/PostgreSQL%2016-PostGIS-4169E1?logo=postgresql&logoColor=white">
  <img alt="API" src="https://img.shields.io/badge/OpenAPI-3.1-6BA539?logo=openapiinitiative&logoColor=white">
  <img alt="Uydu" src="https://img.shields.io/badge/Sentinel-1%20%C2%B7%202-0B3D91">
  <img alt="Lisans" src="https://img.shields.io/badge/kod-%C3%B6zel-6B7280">
</p>

<p align="center">
  <a href="#-genel-bakış">Genel bakış</a> ·
  <a href="#-ekranlar">Ekranlar</a> ·
  <a href="#-vatandaş-uygulaması-cepte">Uygulama</a> ·
  <a href="#️-yönetim-paneli">Panel</a> ·
  <a href="#️-uydu-ile-kent-izleme">Uydu</a> ·
  <a href="#️-mimari">Mimari</a> ·
  <a href="#-güvenlik-ve-kvkk">Güvenlik</a>
</p>

---

## 🧭 Genel bakış

KentNabzı üç parçadan oluşur:

| Parça | Kimin için | Ne yapar |
|---|---|---|
| **Cepte uygulaması** (ör. *Malatya Cepte*, *Boyabat Cepte*) | Vatandaş | Soru sor, talep/şikâyet bildir, askı ilanı ve su kesintisi bildirimi al, afet modunda toplanma alanını çevrimdışı bul, otobüsle nasıl gideceğini öğren |
| **Yönetim paneli** | Belediye personeli | Talepleri birimlere ata, duyuru/ilan yayımla (ikinci yetkili onayıyla), anket ve etkinlik yönet, modül aç/kapat |
| **Kent Nabzı izleme** | İmar ve afet birimleri | Sentinel uydu verisiyle yeni yapılaşma adayları, zemin oturması, kent risk skoru, tarım alanı nem izleme |

Her belediye kendi markasıyla, kendi modül seçimiyle ve **kendi veritabanıyla** çalışır. Bir belediye ötekilerin verisine dokunmadan kendi sunucusuna taşınabilir; sözleşme bittiğinde verisi eksiksiz teslim edilir.

**Bugünkü kurulumlar**

| Belediye | Uygulama | Açık modül |
|---|---|---|
| Malatya Büyükşehir | Malatya Cepte | 48 |
| Battalgazi | Battalgazi Cepte | 50 |
| Yeşilyurt | Yeşilyurt Cepte | 49 |
| Boyabat (Sinop) | Boyabat Cepte | 44 |
| Gerze (Sinop) | Gerze Cepte | 46 |
| Örnek belediye (tanıtım) | Kent Cepte | 54 |

> Tanıtım kurulumları **DEMO** etiketlidir. Gerçek olmayan her veri ekranda kırmızı **ÖRNEK** damgası, gerçek veri ise **kaynak + tarih** taşır.

## 📱 Ekranlar

<p align="center">
  <img src="web/cepte-sunum/img/ekran_sor.webp" alt="Sor" width="23%">
  <img src="web/cepte-sunum/img/ekran_talep.webp" alt="Talep" width="23%">
  <img src="web/cepte-sunum/img/ekran_afet.webp" alt="Afet modu" width="23%">
  <img src="web/mobil-uygulamalar/img/cepte-buyuksehir-rota.webp" alt="Nasıl giderim" width="23%">
</p>
<p align="center">
  <sub><b>Sor</b> · <b>Talep / şikâyet</b> · <b>Afet modu</b> · <b>Nasıl giderim</b></sub>
</p>

<p align="center">
  <img src="web/mobil-uygulamalar/img/cepte-boyabat-haber.webp" alt="Haberim Olsun" width="23%">
  <img src="web/mobil-uygulamalar/img/cepte-yesilyurt-ozet.webp" alt="Sabah özeti" width="23%">
  <img src="web/mobil-uygulamalar/img/cepte-buyuksehir-yapildi.webp" alt="Yapıldı mı?" width="23%">
  <img src="web/cepte-sunum/img/uygulama_3_anket.webp" alt="Mahalle anketi" width="23%">
</p>
<p align="center">
  <sub><b>Haberim Olsun</b> · <b>İdare için sabah özeti</b> · <b>Yapıldı mı?</b> · <b>Mahalle anketi</b></sub>
</p>

## 📲 Vatandaş uygulaması (Cepte)

Toplam **57 modül**. Hangi belediyede hangisinin açık olduğu tek bir kayıt defterinde tutulur (`config/moduller.json`); kodda açma/kapama yoktur.

### 💬 Sor ve bilgi
- **Sor (açılış ekranı):** sesli ya da yazılı soru, uygulama içi arama, adres akışı. "Atık pil nereye atılır", "en yakın nöbetçi eczane", "çöp ne zaman alınır" gibi soruları yanıtlar.
- **Nöbetçi eczane, otopark, taksi durağı, geri dönüşüm noktası, belediye lokantası, halk ekmek, tesisler, gezilecek yerler:** konuma göre en yakını, saat, ücret, telefon ve yol tarifiyle.
- **Hava durumu uyarıları** (Open-Meteo), **su analiz raporları**, **çöp toplama günleri**, **mahalle nüfusu**.
- **Belediye hakkında:** teşkilat, başkan ve meclis, bütçe ve faaliyet raporları, il/ilçe tarihçesi, sık sorulanlar.

### 🔔 Haberim olsun
- **Askı ilanı bildirimi:** takip edilen ada/parsel ya da mahalle için imar ilanı çıkınca bildirim. İlanlar belediyenin ilan sayfasından alınan gerçek kayıtlardır.
- **Su kesintisi uyarısı** (Malatya: MASKİ, gerçek), **Güzergâhım** (kayıtlı yolunuzun geçtiği mahallede kesinti/çalışma varsa uyarı), **"Bitti mi?"** (kesinti bitince takip edene sorulur).
- **Meclis'te mahallem** ve **ihale takibi:** belediye sitesinden gerçek kararlar ve ihaleler.
- **Belediyeden haberler**, **başkan mesajı**, **vefat ilanı ve taziye**.

### 🧾 Talep ve katılım
- **Talep / şikâyet:** fotoğraf ve konumla bildirim; aynı konuda 150 m içindeki açık talepler "benzer" olarak gösterilir; durum değişince vatandaşa bildirim gider.
- **Mahalledeki talepler:** açık ve son 30 günde çözülen talepler.
- **Başvurumu takip et:** masada açılan başvuruya kişisel veri olmadan takip koduyla bakılır.
- **Mahalle anketi** ve **katılımcı bütçe oylaması**, **etkinlik kaydı ve kapıda yoklama**, **randevu**, **muhtar kanalı**, **gönüllülük**, **hayvan sahiplendirme**, **sosyal hizmetler**.

### 🚨 Afet ve dayanışma
- **Afet modu:** belediyenin toplanma alanı listesi telefona kaydedilir, internet kesilse de en yakın alan gösterilir.
- **Yakınlara haber (çember)** ve **Bugün iyiyim:** gruplara SMS ile haber.
- **Kan ihtiyacı ilanı:** hastane teyidi ve ikinci yetkili onayıyla gönüllülere bildirilir.
- **Deprem tatbikatı.**

### 🚌 Ulaşım
- **Otobüs saati ve durak** (Malatya: MOTAŞ, gerçek), **Nasıl giderim** (aktarmalı, ücretli rota), **minibüs/dolmuş saatleri** (Sinop ilçeleri).
- **Varınca haber ver:** durak verisi olmayan ilçelerde engelsiz yolculuk için varış uyarısı.
- GTFS çıktısı (`scripts/58_gtfs.py`).

### 🌾 Uydudan
- **Tarlam · su durumu:** Sentinel-2 NDMI ile tarla nemi.
- **Yapıldı mı?:** belediye yatırımının uydudaki izi.

## 🗂️ Yönetim paneli

- **Giriş:** kişisel parola (PBKDF2) + doğrulama kodu (TOTP) + hatalı deneme sayacı. Bir hesap birden çok panele bağlanabilir.
- **Talep yönetimi:** birime atama, durum, mahalle ısı haritası, Excel dışa aktarım.
- **İçerik yayını:** duyuru, encümen kararı, kan ilanı, vefat ilanı, sık sorulanlar. Hassas içerik **ikinci yetkili onayı** olmadan yayına çıkmaz.
- **Bildirim:** gece sessiz saatte bekletme, önemli bildirim için yüksek öncelik.
- **Muhtar önerileri**, **anket ve bütçe oylaması sonuçları**, **etkinlik yoklaması**, **"Bitti mi?" sonuçları**.
- **Modül yönetimi:** panelden açılan/kapatılan modül, dakikalık uygulayıcıyla (`scripts/64_yonetim_uygula.py`) yeniden üretilip yayımlanır.
- **İdare için sabah özeti:** her sabah önceki günün ilanları, talepleri, kesintileri.

<p align="center">
  <img src="web/cepte-sunum/img/panel_2_yoklama.webp" alt="Panel: yoklama" width="80%"><br>
  <img src="web/cepte-sunum/img/panel_4_bitti_mi.webp" alt="Panel: Bitti mi?" width="80%">
</p>

## 🛰️ Uydu ile kent izleme

Avrupa Uzay Ajansı'nın açık Sentinel verisiyle, lisans ücreti olmadan, tek sunucuda çalışır. Konya merkez (Selçuklu, Meram, Karatay) ile başladı, Malatya merkezde (152 mahalle) sürüyor.

- **Yıllık yapılaşma haritası** ve **aylık yeni yapılaşma aday listesi** (Sentinel-2). Ruhsat kayıtlarıyla karşılaştırıldığında ruhsatsız yapı adayları temel aşamasında görülür.
- **Zemin oturması** (Sentinel-1 InSAR, 2019–2026).
- **Kent Risk Skoru:** faya yakınlık, eğim, dere yatağı ve zemin oturması; ağırlıklar belediyenin önceliğine göre ayarlanır.
- **Saha ekibi için karekodlu görev fişi**, aday listesinin Excel dışa aktarımı.
- **Hafriyat/moloz döküm adayları**, **baraj gölü su yüzeyi** izleme.
- **Doğrulama:** Malatya'da hava fotoğrafı bulunan 54 adayın %74'ü gerçek yeni yapı ya da şantiye çıktı (%95 GA %61–84). Konya'da ilk 100 adayda %81.

> Risk skoru bir önceliklendirme aracıdır; hiçbir yapının güvenliği hakkında yargı içermez. Karar zemin etüdü ve yerinde incelemeyle verilir.

## 🏗️ Mimari

```
              ┌──────────────── Vatandaş ────────────────┐
              │  Cepte uygulaması: Android (TWA) · PWA    │
              └──────────────┬───────────────────────────┘
                             │ HTTPS (Cloudflare → nginx)
 ┌───────────────────────────┴──────────────────────────────────┐
 │ nginx: statik JSON/GeoJSON (Last-Modified) · güvenlik başlıkları│
 │        /v1 → yalnız 127.0.0.1'de dinleyen Python servisleri  │
 └──┬─────────┬──────────┬─────────┬──────────┬────────┬────────┘
    │ yonetim │  talep   │ bildirim│  hesap   │  rota  │ edevlet
    └────┬────┴────┬─────┴────┬────┴─────┬────┴────┬───┘ okuma…
         ▼         ▼          ▼          ▼         ▼
   PostgreSQL 16 + PostGIS (belediye başına kn_<m>)  ──►  yayin_istek (outbox)
                                                          │ geçici dosya + rename
                                                          ▼
                                             statik JSON (vatandaş ekranları)
```

- **Asıl kayıt PostgreSQL 16 + PostGIS.** Sabit alanlar sütun, modüle özgü alanlar `jsonb`. Konum sorguları (`ST_DWithin`) veritabanında.
- **Tek yön: veritabanı → JSON.** Vatandaş ekranları statik dosya okur; yayın kuyruğu kayıtla aynı işlemde yazılır, dosya atomik olarak yerine konur. Telefon yalnız değişeni indirir.
- **API önce.** Ekranların okuduğu her şey `api/openapi.yaml` (OpenAPI 3.1) sözleşmesinde. Alan eklemek serbest, var olanı değiştirmek `/v2` gerektirir. Ayrıntı: `docs/api_sozlesme.md`.
- **Servisler** Python, systemd altında (`DynamicUser`, `ProtectHome`); belediye başına ayrı örnek (`kentnabzi-yonetim@<m>`, `kentnabzi-talep@<m>`).
- **Bildirim:** Web Push (VAPID); SMS doğrulama kodu.
- **Uygulama:** her belediye için ayrı paket adıyla TWA APK (`tr.veilo.kentnabzi.<bel>`), aynı kod iPhone'da ana ekrana eklenebilir PWA.
- **Zamanlanmış işler:** su kesintisi (15 dk), belediye sitesi haberleri (30 dk), nöbetçi eczane (günde 4), sabah özeti (her gün), otobüs çizelgesi ve uydu güncellemesi (haftalık), sokak ağı (aylık).

### Dizin yapısı

| Dizin | İçerik |
|---|---|
| `scripts/` | Uydu hattı (`00`–`23`), parsel/ilan/veri toplama (`30`–`58`), sözleşme ve sınamalar (`59`–`84`), aylık güncelleme `guncelle.py` |
| `deploy/` | Servisler (`yonetim`, `talep`, `bildirim`, `hesap`, `rota`, `edevlet`…), kurulum betikleri, PostgreSQL şeması, nginx, yedek, Android derleme |
| `web/` | Vatandaş uygulaması, panel, harita, indirme ve gizlilik sayfaları |
| `config/` | Modül kayıt defteri, belediye ve müşteri tanımları |
| `api/` | OpenAPI 3.1 sözleşmesi |
| `docs/` | Kurulum, ihale hazırlığı, güvenlik denetimi, KVKK belgeleri, mağaza yol haritası |

## 🔒 Güvenlik ve KVKK

- Bütün servisler yalnız `127.0.0.1`'de dinler; dışa yalnız nginx (80/443) açıktır.
- HSTS, `X-Frame-Options`, `nosniff`, `Referrer-Policy`, CSP; hiçbir sayfa dış CDN'den betik yüklemez.
- Çerezler `Secure; HttpOnly; SameSite=Strict`; SQL değerleri parametreli; panelde kullanıcı metinleri kaçışlı.
- Fotoğraf yüklemede JPEG imza ve boyut denetimi; SMS ve girişte kişi/IP başına sınır.
- Sırlar repoda yok; `/etc/kentnabzi/` altında, yalnız root okur.
- Gece şifreli yedek (veri dizinleri + `pg_dump`), ikinci sunucuya kopya.
- **KVKK belgeleri** `docs/kvkk/`: aydınlatma metni, açık rıza metinleri, veri envanteri, veri işleyen sözleşmesi, personel aydınlatması. Her belediyenin gizlilik politikası `/gizlilik/<bel>/` adresinde.
- Denetim raporları: `docs/guvenlik_oz_denetim_2026-12-09.md`, `docs/guvenlik_dis_tarama_2026-12-09.md`.

## 📋 Durum

- ✅ 6 kurulum (5 belediye + örnek), 57 modül, yönetim paneli, PostgreSQL'e taşıma
- ✅ Android APK 0.2.0 (belediye logolu, DEMO etiketli, kısayollar: Sor / Talep / Afet)
- ✅ Uydu izleme: Konya ve Malatya, doğrulama raporuyla
- ⏳ Pilot belediye sözleşmesi, mağaza yayımı, iPhone'da bildirim denemesi
- ⏳ Gerçek CSP `script-src` (gözlem kipinde)

Ayrıntılı geçmiş ve planlar: `PROJE.md`, `docs/`.

---

<p align="center">
  <sub>Geliştiren: <b>Süleyman Elbir</b> · Kod özeldir, tüm hakları saklıdır.</sub>
</p>
