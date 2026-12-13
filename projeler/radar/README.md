# RADAR — Realtime Attack Detection And Response

> 🔒 **Kaynak kod gizli bir depoda.** Bu sayfa yalnız tanıtım amaçlıdır; kurulum ve işletim ayrıntıları çıkarılmıştır.

Birden çok sunucuya ve veri merkezine dağılmış altyapıyı **tek merkezden izleyen** güvenlik
platformu. Saldırıları gerçek zamanlı tespit eder, risk puanı verir, MITRE ATT&CK'e eşler ve
gerekirse **otomatik tepki** verir. Bulut bağımlılığı yoktur: internetsiz (air-gapped) ağlarda da
çalışır. Bütün işlevler API üzerinden kullanılabilir ve birden çok müşteri ya da iş birimine
(multi-tenant) hizmet verir.

Tanıtım sayfası: [radar.veilo.tr](https://radar.veilo.tr/)

## Kimler için

| Kullanıcı | RADAR'da ne yapar |
|---|---|
| SOC analisti | Alarm triyajı, olay zaman çizelgesi, saldırı zinciri görünümü, ATT&CK ısı haritası |
| Sistem yöneticisi | Agent kurulumu, sunucu sağlığı, log ve dosya bütünlüğü izleme durumu |
| Güvenlik yöneticisi (CISO) | Müşteri bazlı özet raporlar, risk eğilimi, SLA metrikleri |
| DevOps / entegratör | REST ve GraphQL API, webhook, dış SOAR entegrasyonu |
| Nöbetçi (mobil) | Push alarm, hızlı triyaj, kritik aksiyonlara onay ya da ret |

## Neler yapar

### 📥 Veri toplama
- Sunuculara kurulan hafif **Go agent**: log toplama, dosya bütünlüğü izleme (FIM), süreç ve oturum olayları, kurulu paket envanteri, dinleyen portlar, giden trafik sayaçları. Linux ve Windows sunucu desteği.
- Ağ tarafında Suricata ve Zeek, konteyner tarafında Falco, uç nokta sorgulama için osquery entegrasyonu.
- Agent kurulamayan cihazlar için Syslog, CEF ve JSON alımı.

### 🔍 Tespit
- **İmza tabanlı:** Sigma kuralları (log) ve Suricata kuralları (ağ).
- **Davranışsal:** istatistiksel temel çizgi ve ML ile anomali (alışılmadık giriş saati, olay hacmi, veri çıkışı).
- **Tuzak (deception):** honeypot ve honeytoken'lar; tuzağa dokunan her şey yüksek öncelikli alarm olur.
- **Tehdit istihbaratı:** MISP'ten gelen IP, alan adı ve hash göstergeleriyle canlı eşleştirme.
- **Zafiyet yönetimi:** agent'ın raporladığı paket envanteri OSV veritabanıyla karşılaştırılır; her zafiyet takip kaydı ve SLA ile izlenir.
- **Yapılandırma denetimi:** beklenmeyen açık portlar ve sertleştirme eksikleri.

### 🔗 Korelasyon ve risk
- Olaylar IP, sunucu ve kullanıcı bazında birleştirilip **saldırı zinciri** çıkarılır.
- Çapraz sunucu kuralları (ör. "aynı IP üç farklı sunucuda görüldü").
- Kural ve ML sinyallerinden **0–100 risk puanı** ve önem derecesi.
- Her tespit bir MITRE ATT&CK tekniğine eşlenir.

### ⚡ Tepki (SOAR)
- YAML tabanlı playbook'lar: tetikleyici → koşul → aksiyon zinciri.
- Aksiyonlar: IP engelleme, hız sınırlama, sunucu izolasyonu, hesap kilitleme, bildirim (Telegram, ntfy, e-posta, Teams), vaka açma.
- Kritik aksiyonlar web ya da mobil üzerinden **insan onayı** bekleyebilir.

### 🔐 Erişim yönetimi (zero-trust PAM)
- Sunucu ve veritabanı erişimi talep ve onayla açılır, süre dolunca agent erişimi kendiliğinden kapatır.
- Bağlı kullanıcının komutları kaydedilir; "kim onayladı" ve "kim ne yaptı" tek bir denetim izinde birleşir.

### 📊 Sunum
- Web paneli: canlı radar görünümü, alarm listesi, zaman çizelgesi, ATT&CK ısı haritası, vaka yönetimi.
- Müşteri bazlı günlük, haftalık ve aylık PDF/HTML raporlar.
- Flutter mobil uygulama: alarm akışı, push bildirim, triyaj, playbook onayı. Sertifika sabitleme ve biyometrik kilit içerir.

## Mimari

```
 Sunum      Web paneli (React) · Mobil (Flutter) · Grafana (isteğe bağlı)
    │
 API        REST (OpenAPI 3.1) · GraphQL · WebSocket/SSE · OIDC + rol tabanlı yetki
    │
 Analiz     Korelasyon · Risk puanlama · ATT&CK eşleme · SOAR · Raporlama · Tehdit istihbaratı
    │
 Olay hattı Alım → NATS JetStream → Normalleştirme → Zenginleştirme → Tespit (Sigma, IOC, ML)
    │
 Toplama    RADAR agent (Go) · Suricata · Zeek · Falco · osquery
            Edge collector: bağlantı koparsa yerelde biriktirir, gelince gönderir (mTLS)
    │
 Depolama   OpenSearch (olaylar, alarmlar) · PostgreSQL (yapılandırma, vakalar) · MinIO (arşiv)
```

- Çekirdek servisler **Go** ile yazıldı: tek binary, düşük bellek, internetsiz ortama kolay dağıtım. ML puanlayıcı Python ile yazıldı.
- Yalnız açık kaynak bileşenler kullanılır (Kafka yerine NATS, Elastic yerine OpenSearch).
- Bütün trafik mTLS ile korunur; sırlar kasada tutulur; API'de hız sınırı ve denetim kaydı vardır.

## Hedefler

| Ölçüt | Hedef |
|---|---|
| Olaydan alarma gecikme | ≤ 5 sn (P95) |
| İşlem hacmi | Site başına ≥ 5.000, merkezde ≥ 50.000 olay/sn (yatay ölçek) |
| Saklama | 7 gün sıcak · 90 gün ılık · 1 yıl+ soğuk arşiv (otomatik) |
| Agent kaynak kullanımı | ≤ 100 MB RAM · %2 CPU |
| Kurulum | Tek sunucuda Docker Compose ile ≤ 30 dk; küme için k3s + Helm |

Kurulum yolları: tek sunucu (Docker Compose), Ansible ile agent filosu, internetsiz kurulum paketi
(tüm imajlar, kural setleri ve istihbarat anlık görüntüsü tek dosyada) ve Helm.

## Durum

Geliştirme fazlarının tamamı (0–6) bitti ve kabul kriterlerini geçti. Kasım 2026'da üretim
hazırlığı tamamlandı; sistem pilot ortamda çalışıyor.
