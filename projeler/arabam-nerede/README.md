<p align="center">
  <img src="docs/play_store/feature_graphic_1024x500.png" alt="Arabam Nerede" width="100%">
</p>

<h1 align="center">Arabam Nerede: Park ve Bakım</h1>

> 🔒 **Kaynak kod gizli bir depoda.** Bu sayfa yalnız tanıtım amaçlıdır; kurulum ve işletim ayrıntıları çıkarılmıştır.

<p align="center">
  Park yerini kaydet, aracını bul; aracının bütün dosyası cebinde.<br>
  <b>Ücretsiz · Reklamsız · Hesapsız · Veriler telefonda</b>
</p>

<p align="center">
  <b>🇹🇷 Türkçe</b> · <a href="README.en.md">🇬🇧 English</a>
</p>

<p align="center">
  <img alt="Sürüm" src="https://img.shields.io/badge/s%C3%BCr%C3%BCm-1.11.0%2B14-2563EB">
  <img alt="Platform" src="https://img.shields.io/badge/platform-Android-3DDC84?logo=android&logoColor=white">
  <img alt="Flutter" src="https://img.shields.io/badge/Flutter-Dart%203-02569B?logo=flutter&logoColor=white">
  <img alt="Durum" src="https://img.shields.io/badge/Google%20Play-kapal%C4%B1%20test-F59E0B?logo=googleplay&logoColor=white">
  <img alt="Lisans" src="https://img.shields.io/badge/kod-%C3%B6zel-6B7280">
</p>

<p align="center">
  <a href="#-ekranlar">Ekranlar</a> ·
  <a href="#-özellikler">Özellikler</a> ·
  <a href="#-gizlilik">Gizlilik</a> ·
  <a href="#-mimari">Mimari</a>
</p>

---

## 📱 Ekranlar

<table>
  <tr>
    <td align="center"><img src="docs/play_store/screenshots_tr/1.png" width="180"><br><sub>Aracını bul</sub></td>
    <td align="center"><img src="docs/play_store/screenshots_tr/2.png" width="180"><br><sub>Tek dokunuşla park</sub></td>
    <td align="center"><img src="docs/play_store/screenshots_tr/3.png" width="180"><br><sub>Pusula</sub></td>
    <td align="center"><img src="docs/play_store/screenshots_tr/4.png" width="180"><br><sub>Araç dosyası ve hatırlatmalar</sub></td>
  </tr>
  <tr>
    <td align="center"><img src="docs/play_store/screenshots_tr/5.png" width="180"><br><sub>Yıllık maliyet</sub></td>
    <td align="center"><img src="docs/play_store/screenshots_tr/6.png" width="180"><br><sub>Satış raporu</sub></td>
    <td align="center"><img src="docs/play_store/screenshots_tr/7.png" width="180"><br><sub>QR ile aktarım</sub></td>
    <td></td>
  </tr>
</table>

> İngilizce ekranlar: `docs/play_store/screenshots_en/`

---

## ✨ Özellikler

<table>
<tr><td width="50%" valign="top">

### 🅿️ Park
- Tek dokunuşla park kaydı: konum, kat, not, fotoğraf
- Yürüyüş rotası ve **internetsiz pusula** ile araca dönüş
- Ücretli park sayacı: süre bitmeden hatırlatma, uzatma
- Bluetooth bağlantısı kopunca otomatik park önerisi
- Kayıtlı yerler (ev, iş), ana ekran widget'ı, kısayollar

</td><td width="50%" valign="top">

### 📂 Aracın dosyası
- Muayene, trafik sigortası, kasko, MTV, ehliyet/ruhsat: **30 / 15 / 7 / 1 gün kala** hatırlatma
- Periyodik bakım ve km'ye göre bakım tahmini, yağ kartı
- Kilometre sayacını kameradan okuma (ML Kit)
- Poliçe, fatura, belge: fotoğraf / PDF arşivi
- Trafik cezası ve köprü-otoyol geçiş takibi, indirim süresi uyarısı

</td></tr>
<tr><td valign="top">

### 💰 Masraf ve satış
- Yakıt, bakım, vergi, otopark masrafları
- **Yıllık maliyet**, km başına maliyet, kategori dağılımı
- **Yakıt tüketimi grafiği** (depodan depoya, L/100 km)
- Excel / PDF masraf raporu
- **Satış için paylaş:** bakım geçmişi, kaporta durumu, faturalar; şasi ve motor no **maskeli** PDF

</td><td valign="top">

### 🛡️ Güvenlik
- Kaza anı rehberi, acil aramalar, kaza kaydı (hasarlı parça çizimi)
- Çalıntı ihbarı: fotoğraf, şasi/motor no ve son konum tek dokunuşla
- Sınırsız araç, kayıtlı yer ve geçmiş
- Türkçe ve İngilizce arayüz

</td></tr>
</table>

> Bütün özellikler şimdilik **kalıcı olarak ücretsiz** (`kAllFeaturesFree = true`, `lib/core/pro.dart`). Ücretli katman olursa yalnız yeni özellikler için açılır.

---

## 🔒 Gizlilik

| | |
|---|---|
| 👤 **Hesap** | Yok. Ad, e-posta, telefon istenmez. |
| ☁️ **Sunucu** | Yok. Veriler cihazdaki SQLite veritabanında. |
| 📢 **Reklam / izleme** | Yok. Analitik SDK'sı yok. |
| 🔐 **Yedek** | Şifreli dosya (AES-256-GCM), kullanıcının seçtiği yere. |
| 📲 **Telefon değiştirme** | Yerel ağ üzerinden QR kodlu aktarım. |
| 🗺️ **Harita** | MapTiler (OpenStreetMap verisi); yalnız harita karoları indirilir. |
| 📍 **Konum** | Yalnız uygulama açıkken; arka plan konumu yok. |

Gizlilik politikası: <https://suleymanelbir.github.io/projeler/arabamnerede-gizlilik.html>

<details>
<summary><b>Android izinleri ve gerekçeleri</b></summary>

| İzin | Neden |
|---|---|
| `ACCESS_FINE_LOCATION`, `ACCESS_COARSE_LOCATION` | Park yerini kaydetmek, araca yol göstermek (yalnız ön planda) |
| `INTERNET` | Harita karoları ve yürüyüş rotası |
| `POST_NOTIFICATIONS` | Muayene, sigorta, bakım, park süresi hatırlatmaları |
| `SCHEDULE_EXACT_ALARM` | Ücretli park sayacının zamanında uyarması |
| `RECEIVE_BOOT_COMPLETED` | Telefon yeniden başlayınca hatırlatmaları yeniden kurmak |
| `BLUETOOTH`, `BLUETOOTH_CONNECT` | Araç Bluetooth'undan ayrılınca park önerisi |
| Kamera (çalışma anında) | Km sayacı okuma, QR aktarım |

</details>

---

## 🏗️ Mimari

```mermaid
flowchart LR
  UI["features/<br>ekranlar (Flutter)"] --> ST["Riverpod<br>durum"]
  ST --> RP["data/repositories"]
  RP --> DB[("SQLite<br>sqflite")]
  ST --> SV["services/<br>maliyet · rapor · yedek · bildirim"]
  SV --> DB
  SV --> EXT["Harita: MapTiler<br>Rota: OSRM"]
  SV --> OUT["PDF · Excel · paylaş"]
```

| Katman | Teknoloji |
|---|---|
| Arayüz | Flutter (Material 3), `flutter_map` 8 |
| Durum | `flutter_riverpod` 3 |
| Veri | `sqflite`, `shared_preferences` |
| Bildirim | `flutter_local_notifications`, `timezone` |
| Belge / rapor | `pdf`, `excel`, `share_plus` |
| Görüntü | `google_mlkit_text_recognition` (km okuma), `mobile_scanner` + `qr_flutter` |
| Şifreleme | `cryptography` (AES-256-GCM) |
| Konum | `geolocator` |

<details>
<summary><b>Klasör yapısı</b></summary>

```text
lib/
├── core/            # ayarlar, yerelleştirme (tr/en), harita karoları, sürüm, uzaktan bayraklar
├── data/
│   ├── models/      # araç, park, masraf, bakım, belge, kaza, geçiş/ceza ...
│   └── repositories/
├── services/        # maliyet & yakıt serisi, satış raporu, yedek, QR aktarım,
│                    # bildirim, rota, km tahmini, km OCR, ödeme
└── features/
    ├── home/        # harita + park kaydı
    ├── parking/  compass/  places/  tracker/
    ├── vehicles/    # araç profili, satış için paylaş
    ├── services/    # bakım, yağ kartı
    ├── expenses/    # masraflar, yıllık maliyet, yakıt grafiği
    ├── documents/  road/  accident/  history/  stats/
    └── settings/  onboarding/  about/  pro/
test/                # 14 test dosyası (maliyet, rapor, yedek şifreleme, aktarım, OCR ...)
docs/play_store/     # mağaza görselleri, metinler, yayın kontrol listesi
```

</details>

> Tüm dosyaların yolu ve görevi: `docs/DOSYA_YAPISI.md`

---

## 📋 Durum

- [x] v1.11.0+14 derlendi: yakıt tüketimi grafiği, satış için paylaş (maskeli şasi no), MapTiler harita
- [x] Google Play kapalı test
- [ ] Üretim yayını (12 test kullanıcısı × 14 gün şartı)
- [ ] Yürüyüş rotası için demo OSRM sunucusu yerine kalıcı servis

---

<p align="center">
  <sub>Bu uygulama resmi bir devlet uygulaması değildir; e-Devlet ve HGS/OGS sorguları için yalnızca resmi sayfalara bağlantı verir.</sub><br>
  <sub>© 2026 Süleyman Elbir · Tüm hakları saklıdır.</sub>
</p>
