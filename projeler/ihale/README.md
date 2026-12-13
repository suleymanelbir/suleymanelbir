# ihale

> 🔒 **Kaynak kod gizli bir depoda.** Bu sayfa yalnız tanıtım amaçlıdır; kurulum ve işletim ayrıntıları çıkarılmıştır.

Firmanın iş kollarına uyan kamu ihalelerini EKAP'ta otomatik bulur, ilan
metninden triyaj eder, elektrik dağıtım şirketlerinin (EDAŞ) ve organize
sanayi bölgelerinin (OSB) kendi ihale sayfalarını okur, geçmiş sonuç
ilanlarından rakip istihbaratı çıkarır; elle indirilen ihale dokümanlarını
ayrıştırır ve (opsiyonel bir LLM anahtarı varsa) gereksinim uyum analizi
üretir. Hepsi tek bir web arayüzünde.

Canlı: **https://ihale.elbirbot.web.tr**

Adım adım kurulum için: **kurulum.txt**.
Tasarım kararları ve ölçüm sonuçları: docs/ekap-kesif.md.

---

## Ne yapar

**Keşif (otomatik).** Uygulama EKAP'ın kamuya açık arama servislerini
günde bir (ve istendiğinde) sorgular — hem ihale hem **doğrudan temin** kanalında — ve iş
kollarınıza uyanları bir gelen kutusuna düşürür. İhalelerin ilan metnini de
çeker; açık ihale usulünde bu metin *"Katılım ve yeterlik kriterleri"*
bölümünün tamamını içerdiği için teklif verip vermeme kararı çoğu zaman hiçbir
belge indirmeden verilebilir.

**Kendimiz yazabilir miyiz?** İstenen yazılımın hazır ürün/lisans satışı mı
yoksa sıfırdan yazılacak bir geliştirme işi mi olduğunu ilan metninden ayıklar
ve gerekçesini gösterir. 1.180 ihalelik gerçek koşumda 21 "yazabiliriz"
çıkardı — belediye web sitesi/mobil uygulama, EBYS, kent bilgi sistemi, CBS
yazılımı gibi.

**EDAŞ ve OSB kanalı.** Elektrik dağıtım şirketleri 4734'e tabi değil ama
EPDK yönetmeliği ilanı kendi sitelerinde yayımlamaya zorluyor. Beş EDAŞ ve
yedi OSB sayfası düzenli okunuyor; ilk koşumda "Zafiyet Tarama ve Yönetim
Yazılımı", "Güvenlik Duvarı Kural Optimizasyon Yazılımı" ve "BT ve OT
Sistemleri İçin Yazılım Geliştirme" çıktı — hiçbiri EKAP'ta yok.

**Rakip istihbaratı.** Geçmiş sonuç ilanlarını okuyup teklif öncesi soruları
cevaplar: bu işi kim kazanıyor, medyan kırım kaç, karşınıza kaç firma çıkıyor,
ihale mevcut yükleniciye göre yazılmış olabilir mi. Her metrik kaç kayıttan
hesaplandığını gösterir.

**Belge analizi (elle).** İhale dokümanının tamamı EKAP'ta CAPTCHA arkasında;
araç o korumaya hiç dokunmaz. İhaleyi kendi EKAP hesabınızla açıp zip'i
indirirsiniz, araç ondan sonrasını otomatikleştirir: iç içe zip, metin
katmanı olmayan taranmış PDF için OCR (Tesseract, Türkçe), eski `.doc`
(LibreOffice ile dönüştürme), `.docx`, HTML. LLM anahtarı varsa gereksinim
listesi ve ürün uyum skoru çıkarılır.

## Web arayüzü

| Sekme | İçerik |
|---|---|
| 🔎 **Keşif** | Otomatik bulunan ihalelerin gelen kutusu; karar (ilgilen / ele), "Şimdi tara", "EDAŞ tara" |
| ⚡ **Canlı Arama** | EKAP'a anlık sorgu, kayıt tutmadan |
| 💻 **Yazabileceklerimiz** | Kendi yazabileceğimiz yazılım işleri, puan ve gerekçesiyle |
| 📊 **İstihbarat** | Geçmiş sonuçlardan pazar ve rakip analizi, "Geçmişi tara" |
| 🏷️ **İş Kolları** | Anahtar kelime / dışlama kelimesi yönetimi |
| 📁 **Belge Analizi** | Zip yükleme ve ayrıştırılmış belgeler, gereksinim analizi |

## Mimari

```
                    ┌──────────────────────────── app (Go, tek ikili) ───────────────────────────┐
 EKAP arama API ───▶│ discovery.Scanner  (saatlik)  ─┐                                           │
 EKAP sonuç ilanı ─▶│ discovery.IntelCollector (6 sa)├─▶ classify (iş kolu + "yazabilir miyiz") │
 EDAŞ/OSB siteleri ▶│ discovery.EDASCollector (2 sa) ┤                     │                     │
 Resmî Gazete ─────▶│ discovery.RGCollector  (6 sa)  ┘                     │                     │
                    │                                                      ▼                     │
 data/incoming/*.zip│ watcher (30 sn) ─▶ extract (pdftotext/OCR/.doc) ─▶ llmclient (opsiyonel)   │
                    │                                                      │                     │
                    │ httpapi  ◀── gömülü web arayüzü (static/)            ▼                     │
                    └──────────────────────────────────────────────── PostgreSQL 16 ─────────────┘
```

| Paket | Görev |
|---|---|
| `main.go` | Ayarları okur, bileşenleri başlatır, HTTP sunucusunu açar |
| `internal/ekap` | EKAP'ın kamuya açık arama, doğrudan temin ve sonuç ilanı servisleri |
| `internal/discovery` | Keşif taraması, rakip istihbaratı toplayıcısı, EDAŞ/OSB toplayıcısı |
| `internal/classify` | İş kolu eşleştirme (Türkçe katlama) ve "yazabilir miyiz" puanlaması |
| `internal/sites` | EDAŞ ve OSB sayfalarının listesi ve HTML ayrıştırıcıları |
| `internal/watcher` | `data/incoming/` dizinini izler, yeni zip'leri işler |
| `internal/extract` | Zip açma, PDF/DOC/DOCX/HTML metin çıkarımı, OCR |
| `internal/llmclient` | Anthropic API ile gereksinim çıkarımı ve uyum skoru (opsiyonel) |
| `internal/pg` | Bağlantı, şema (açılışta otomatik), sorgular |
| `internal/httpapi` | JSON API ve `static/` altındaki gömülü web arayüzü |

Web arayüzü (`internal/httpapi/static/`) Go ikilisine `go:embed` ile
gömülüdür; ayrı bir web sunucusu ya da derleme adımı yoktur.

Çalışma ortamı iki konteynerdir (`docker-compose.yml`):

- **postgres** — `postgres:16-alpine`, veriler `pgdata` adlı Docker
  volume'ünde, dışarıya port açmaz.
- **app** — Go ikilisi + `poppler-utils`, `tesseract-ocr` (Türkçe),
  `libreoffice`. Varsayılan olarak yalnız `127.0.0.1:8080`'de dinler;
  dışarıya nginx üzerinden açılır.

## İş kolları

Filtrelemenin birimi ürün değil, firmanın **teslim edebildiği iş**. Varsayılan
iş kolları ilk açılışta veritabanına eklenir ve arayüzün **İş Kolları**
sekmesinden düzenlenebilir:

| Altyapı | Yazılım & güvenlik | Bilgisayarcı işleri |
|---|---|---|
| Sunucu & Donanım Bakım-Onarım | Yazılım & Uygulama Geliştirme | Bilgisayar & Çevre Birimi Satışı |
| Sanallaştırma & Bulut | Siber Güvenlik / SIEM | Yazıcı, Tarayıcı & Sarf Malzeme |
| Yedekleme & Felaket Kurtarma | KVKK / Veri Koruma Uyumu | Teknik Servis & Onarım |
| Ağ & Sistem Altyapı | Kimlik & Ayrıcalıklı Erişim | Kameralı Güvenlik Sistemleri |
| Sunucu & Ağ İzleme/Yönetim Yazılımı | Kurumsal SSO / Federe Kimlik Yönetimi | Endüstriyel Otomasyon & Uzaktan İzleme |
| | Mobil Cihaz Yönetimi (MDM) | |
| | Kurumsal Güvenli Mesajlaşma & Video İletişim | |
| | Çok Faktörlü Kimlik Doğrulama (2FA/MFA) | |

Her iş kolunun anahtar kelimeleri ve **dışlama kelimeleri** vardır.
Dışlamalar en az anahtar kelimeler kadar önemlidir: "güvenlik" tek başına
yüzlerce "özel güvenlik personeli" ihalesi getirir.

Bu ayrım gerçek bir kaybı kapatıyor: araç yalnız üç ürüne bakarken EGM'nin
sunucu + veri depolama bakım ihalesini "bilişim sektörüne uygun değil" diye
elemişti — oysa sunucu bakımı firmanın ana işi.

## Veri kaynakları

| Kaynak | Ne alınır | Sıklık |
|---|---|---|
| EKAP ihale araması | İlan listesi + ilan metni | günde 1 + elle |
| EKAP doğrudan temin | 22/d alımları | günde 1 + elle |
| EKAP sonuç ilanları | Kazanan, teklif sayısı, yaklaşık maliyet, kırım | günde 1 |
| EDAŞ siteleri | UEDAŞ, Akdeniz, Başkent, AYEDAŞ, Toroslar | 120 dk |
| OSB siteleri | ASO 1. OSB, Konya, Sinop, Samsun, Ordu, İkitelli, Eskişehir | 120 dk |
| `data/incoming/` | Elle indirilen ihale zip'leri | 30 sn |

EKAP'a istekler en az 3 sn arayla gider; art arda 5 sorgu yanıtsız kalırsa
tarama durur. Saatlik taramalar 2026'da sunucu IP'sinin KİK tarafından
engellenmesine yol açtı, sıklık bu yüzden günde bire indirildi. Her sekmenin
üstündeki bant son taramanın başarılı olup olmadığını ve verinin en son ne
zaman güncellendiğini gösterir.

Araç yalnızca kamuya açık sayfaları okur; giriş, CAPTCHA ya da oturum
gerektiren hiçbir şeye dokunmaz.

## Veritabanı

Şema uygulama her açıldığında `CREATE TABLE IF NOT EXISTS` ile kurulur;
ayrı bir migration adımı yoktur.

| Tablo | İçerik |
|---|---|
| `tenders` | Elle yüklenen zip'lerden oluşan ihaleler |
| `tender_documents` | Ayrıştırılmış belgeler ve metinleri (tam metin arama dizini) |
| `requirement_extractions` | LLM gereksinim analizi sonuçları |
| `business_lines` | İş kolları, anahtar ve dışlama kelimeleri |
| `seeded_lines` | Hangi varsayılan iş kolunun eklendiği (silineni geri getirmemek için) |
| `discovered_tenders` | Keşfedilen ihaleler, eşleşen iş kolları, karar, "yazabilir miyiz" puanı |
| `discovery_runs` | Tarama koşumlarının kaydı |
| `tender_results` | Sonuç ilanları (rakip istihbaratı) |
| `intel_scanned` | İstihbarat için incelenmiş ihaleler |

## HTTP API

Tümü JSON döner. Web arayüzü bu uçları kullanır.

| Uç | Açıklama |
|---|---|
| `GET /api/healthz` | Sağlık kontrolü |
| `GET /api/tenders`, `GET /api/tenders/{id}` | Belge analizi listesi / ayrıntı |
| `POST /api/upload` | Zip yükleme (en fazla 200 MB) |
| `GET /api/discovery/tenders`, `/api/discovery/tenders/{id}` | Keşif gelen kutusu / ayrıntı; `POST …/{id}/decision`, `…/{id}/notes` karar ve not |
| `GET/POST /api/discovery/lines`, `DELETE /api/discovery/lines/{id}` | İş kolları |
| `GET /api/discovery/stats` | Keşif istatistikleri |
| `POST /api/discovery/scan` | Keşfi hemen çalıştır |
| `POST /api/discovery/reassess` | "Yazabilir miyiz" sınıflandırmasını kayıtlı tüm ihalelerde yeniden çalıştır |
| `POST /api/discovery/edas` | EDAŞ/OSB taramasını hemen çalıştır |
| `GET /api/search` | EKAP canlı arama |
| `GET /api/intel/report`, `/results`, `/counts` | İstihbarat raporu ve ham sonuçlar |
| `POST /api/intel/collect` | İstihbarat turunu hemen çalıştır |

> Uygulamanın kendi kimlik doğrulaması yoktur. İnternete açarken nginx'te
> parola (basic auth) veya IP kısıtlaması koyun — bkz. kurulum.txt.

## Sınırlar

- İhale dokümanları otomatik indirilmez (CAPTCHA); zip'i elle indirip
  bırakmanız gerekir.
- EKAP servisleri belgesizdir; davranışları ölçülerek çıkarıldı ve
  değişebilir. Ayrıntı: docs/ekap-kesif.md.
- EDAŞ/OSB sayfaları sitelerin HTML yapısına bağlıdır; bir site
  tasarımını değiştirirse o kaynağın ayrıştırıcısı güncellenmelidir.
- Uygulamanın kullanıcı/rol sistemi yoktur; erişim nginx'te kısıtlanır.
