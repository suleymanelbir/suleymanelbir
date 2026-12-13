# Repo Analyzer (githup)

> 🔒 **Kaynak kod gizli bir depoda.** Bu sayfa yalnız tanıtım amaçlıdır; kurulum ve işletim ayrıntıları çıkarılmıştır.

Kendi projelerini güvenlik açısından tarayan, yerel çalışan web aracı. Eğitim ve kontrol amaçlıdır.

📖 **Ayrıntılı kullanım kılavuzu:** docs/KULLANIM.md

## Arayüz kullanımı
- **Ana sayfa:** iki sekme var. *Bu bilgisayarda ara* (yalnızca admin) `GITHUP_ROOTS` altındaki proje klasörlerini kart olarak listeler; karta tıklamak taramayı hemen başlatır. *GitHub'da ara* ya `owner/repo` (veya github.com adresi) yazınca tek repoyu, ya da öneri konularından birine tıklayınca ya da kendi konunu yazınca (`trading bot` → `trading-bot`) en popüler repoları tarar.
- **Sonuç sayfası:** üstteki kutu başlık, dosya yolu, kanıt ve kural kodunda arar (yazarken otomatik uygulanır). Seviye ve kategori seçimi tek tıkla, sayılarıyla birlikte gelir; git geçmişi/güncel dosya ayrımı ve yanlış alarmları gösterme seçenekleri vardır. Adres: `/scans/<id>?q=...&severity=HIGH&category=...&source=history`.

## GitHub aramasını daraltma (Gelişmiş seçenekler)
Konu kutusunun altındaki *Gelişmiş seçenekler*: anahtar kelime, dil (Python, Go, …), en az yıldız (10/100/1000/10000), son güncelleme (30/90/365 gün), son N günde açılanlar (30/90/180/365; yükselen projeler), sıralama (yıldız / son güncelleme / fork) ve sayfa (1–5; sonraki sayfa aynı aramanın başka repolarını tarar). Konu seçmeden yalnızca anahtar kelimeyle de aranır. Değerler izinli listelerden doğrulanır; serbest metin yalnızca anahtar kelimedir (`:` kabul edilmez, sorgu enjeksiyonu yok). Arama her zaman `fork:false archived:false`.

## Repo künyesi, karşılaştırma, favoriler, kayıtlı aramalar
Konu/anahtar kelime taramalarında sonuç sayfasında **Repo karşılaştırması** çıkar: yıldız, fork, dil, lisans, son push, README özeti, bulgu sayıları, bağımlılık açığı, puan ve proje hijyeni (test, CI, Docker, LICENSE, SECURITY.md, doküman, paket tanımı, kilit dosyası; dosya ağacından, ek API isteği olmadan). Markdown çıktısı: `/scans/<id>/repos.md`. **Favoriler** (`/favorites`) kullanıcıya özel "sonra incele" listesi + nottur. Admin, bir aramayı **Aramayı zamanla** ile kaydedebilir: listeye yeni giren repolar Telegram'dan bildirilir (ilk çalıştırma referans listeyi kaydeder). Ayrıntı: docs/KULLANIM.md §5.2 d–f.

## Öğrenme desteği
Her bulgu çözümle birlikte *gerçek hayatta ne olur*, *güvenli kullanım örneği* ve *öğrenmek için aranacak konular* gösterir (`rules/learn/notes.yml`; 42 kuralın hepsinde var). Keşif sonuçlarında repo satırı *Nasıl çalışıyor?* kartı açar: diller, altyapı, katman zinciri (API → Kuyruk → Worker → Veritabanı) ve teknoloji başına öğrenme ipuçları (sezgisel tahmin, ek API isteği yok). Ayrıca indirilen kod örnekleminden **kod kalitesi puanı** (fonksiyon uzunluğu/karmaşıklığı, docstring, tip ipucu, hata yönetimi, test oranı) ve düzeltme önerileri çıkar (`app/quality.py`).

## Kendi özel repoların
*GitHub'da ara* sekmesindeki **Özel repolarım** bölümü (yalnızca admin) token sahibinin kendi özel repolarını listeler; tıklayınca taranır (`/discover/own`). Gereken: `~/.config/githup/env` içine `GITHUB_TOKEN=...` (fine-grained token, yalnızca ilgili repolar, izinler: *Contents: read* ve *Metadata: read*), sonra `systemctl --user restart githup`. Dosyalar `api.github.com/contents` ile okunur; token başka hosta gitmez. Başkasının özel reposu taranmaz (sahip, token sahibi olmalı). Bu modda secret kuralları da açıktır (açık repo keşfinde kapalı kalır). Liste 60 sn önbelleğe alınır.

## Zamanlanmış taramalar ve Telegram bildirimi (yalnızca admin)
Üst menüde **Zamanlanmış taramalar** (`/schedules`): yerel klasör, açık GitHub reposu ya da kendi özel reponu 6 saat / 12 saat / günlük / haftalık aralıkla otomatik tara. Önceki taramaya göre **yeni** çıkan (yanlış alarm olmayan) bulgu seçtiğin eşiği (*yeni HIGH* / *yeni MEDIUM ve üstü* / *bildirim yok*) aşarsa Telegram'a mesaj gider; tarama hata verirse de haber gelir. Mesajda yalnızca kural kodu ve dosya yolu vardır, kanıt metni gönderilmez. Kurulum: `~/.config/githup/env` içine `GITHUP_TG_TOKEN=...` ve `GITHUP_TG_CHAT=...` (opsiyonel `GITHUP_PUBLIC_URL=...`), `systemctl --user restart githup`; sayfadaki *Telegram test mesajı gönder* düğmesiyle dene. Taramalar sırayla çalışır; zamanlayıcı uygulama içinde bir arka plan thread'idir (servis kapalıyken tarama yapılmaz, açılınca vadesi gelenler çalışır).

## Kullanıcı yönetimi (web)
Admin için **Kullanıcılar** sayfası (`/admin/users`): kullanıcı ekle (isteğe bağlı yönetici), parola değiştir (açık oturumlar düşer), 2FA sıfırla, kilit aç. Kendi 2FA'nı buradan sıfırlayamazsın (CLI kullan). CLI komutları aynen geçerlidir.

## Güvenlik tasarımı
- Sadece `127.0.0.1`'e bağlanır; yalnızca `GITHUP_ROOTS` altındaki klasörler taranır.
- Git geçmişi için yalnızca salt okunur `git log/ls-files/check-ignore` çağrılır; repo yapılandırması (fsmonitor, hooks, harici diff) komut satırından devre dışı bırakılır.
- Dosyalar sadece okunur; symlink izlenmez, 1 MB üstü ve ikili dosyalar atlanır.
- Secret değerleri hiçbir yere yazılmaz: kanıt maskelidir (`AKIA******OP`).
- Satıra `# githup:ignore` yazarak yanlış alarmı kalıcı atlayabilirsin.

## Aşama 2 özellikleri
- Git geçmişi taraması (silinmiş commit'lerdeki secret), `.gitignore`/izlenen `.env` farkındalığı (ignore edilmiş `.env` uyarı vermez).
- Taramalar arası karşılaştırma (yeni/çözülen/devam eden), yanlış alarm işaretinin taramalar arası taşınması.
- Dışa aktarma: `/scans/<id>/export.md` ve `.json`.

## Aşama 3 özellikleri
- Bağımlılık taraması: `requirements*.txt` (yalnızca `==` ile sabitlenmişler sorgulanır), `package-lock.json` (yoksa `package.json`, sürüm yaklaşık). Sürüm sabitlenmemiş paketler ayrıca uyarılır.
- Açıklar OSV.dev'den alınır; seviye advisory'deki derecelendirmedir (belirtilmemişse MEDIUM), düzeltme sürümü bu sürümden büyük en küçük `fixed` değeridir.
- **Gizlilik:** OSV'ye yalnızca paket adı + sürüm gider. İnternet yoksa tarama çökmez, notla bildirilir.
- Docker/compose kuralları: `ADD http`, `curl | sh`, `privileged`, docker.sock, tüm arayüzlere açık DB portu, `network_mode: host`, gömülü secret, etiketsiz imaj.
- Ek manifestler: `pyproject.toml` (PEP 621 + Poetry), `Pipfile`, `Pipfile.lock`, `poetry.lock`, `yarn.lock` (v1/berry), `go.mod`. Lock dosyaları kesin sürüm verir; `pyproject`/`Pipfile`'da yalnızca `==`/tam sürüm sabitlenmiş sayılır, kalanı "sabitlenmemiş" uyarısı olur. `go.mod`'da `+incompatible` sürümler atlanır.

## Aşama 4 özellikleri
- Ana sayfada **GitHub sektör keşfi**: bir topic'in en çok yıldızlı (en çok 10) açık reposu taranır. Repo klonlanmaz; GitHub API ile manifest/Dockerfile/compose dosyaları (en çok 15) ve kod dosyaları (`*.py`, `*.js`, `*.ts`; en çok 25, 200 KB altı; `tests/`, `vendor/`, `dist/`, `*.min.js` vb. hariç) okunur, geçici klasörde taranıp silinir.
- **Secret kuralları kapalı**; başkasının reposunda gizli bilgi aranmaz veya saklanmaz. Bulgular `owner/repo/yol` önekiyle tek taramada toplanır.
- `GITHUB_TOKEN` (opsiyonel) yalnızca `api.github.com`'a gider; dosyalar `raw.githubusercontent.com`'dan token'sız alınır. Ağ/oran sınırı hatası taramayı çökertmez, notla bildirilir.

## Aşama 5 özellikleri
- `rules/trading.yml`: trading bot riskleri (kategori `trading`): canlı mod varsayılan açık, TLS doğrulaması kapalı, hız limiti kapalı, piyasa emri, float para, yüksek kaldıraç. Secret kuralları (borsa API anahtarı) zaten Aşama 1'de var.
- Kural mantığı sezgiseldir (regex); yanlış alarmı `# githup:ignore` ile atla. Kurallar yorum satırlarını atlar; TRD004 yalnızca emir çağrısı/`type: market` biçimlerini yakalar. Keşif taraması kod dosyalarını da çektiği için TRD ve config kuralları keşifte çalışır (secret kategorisi hâlâ kapalı); kapsam repo başına ilk 25 kod dosyasıyla sınırlıdır, tam kapsam yerel taramadadır.

## Yol haritası
Planlanan madde kalmadı.

## Giriş (parola + authenticator) ve çok kullanıcı
- Kayıt yok; hesapları yalnızca yönetici açar: `.venv/bin/python -m app.cli create-user <ad> [--admin]` (ayrıca `set-password`, `reset-2fa`, `unlock`, `list-users`).
- İlk girişte QR ile authenticator kurulur ve 10 kurtarma kodu gösterilir (bir kez). Sonraki girişler: parola → 6 haneli kod.
- 5 hatalı denemede hesap 15 dk kilitlenir; aynı TOTP kodu ikinci kez kullanılamaz; oturum 8 saat.
- Yetki: yalnızca `admin` yerel klasör taraması yapar; diğer kullanıcılar sadece GitHub keşfi yapar ve yalnızca kendi taramalarını görür.
