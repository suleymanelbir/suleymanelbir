# Git Macerası

> 🔒 **Kaynak kod gizli bir depoda.** Bu sayfa yalnız tanıtım amaçlıdır; kurulum ve işletim ayrıntıları çıkarılmıştır.

Öğrencilerin Git ve GitHub'ı bir hikâye içinde, gerçek bir terminalde komut yazarak öğrendiği web tabanlı oyun.

- Terminal (xterm.js) ana arayüzdür; yanında canlı bir commit grafiği ve "Üç Alan" paneli (çalışma dizini / sahne / depo) vardır.
- Git motoru tarayıcıda çalışır (isomorphic-git + lightning-fs). Sunucu gerekmez, her şey statik dosyadır.
- Git çıktıları gerçek git gibi İngilizce, hikâye ve açıklamalar Türkçe.

## Dünyalar

| # | Dünya | Konu | Durum |
|---|---|---|---|
| 1 | Zaman Makinesi | init, config, add, commit, status, diff, log | hazır (7 seviye + boss) |
| 2 | Paralel Evrenler | branch, switch, merge, çakışma | hazır (6 seviye + boss) |
| 3 | Geri Alma | restore, amend, reset, revert, stash, reflog | hazır (7 seviye + boss) |
| 4 | Bulut | remote, push, fetch, pull, clone | hazır (6 seviye + boss) |
| 5 | Takım | issue, fork, pull request, review (gh) | hazır (7 seviye + boss) |
| 6 | Fabrika | GitHub Actions, CI, secret, dal koruması | hazır (6 seviye + boss) |
| 7 | Gerçek Dünya | .gitignore, tag, show, token güvenliği, sıfırdan proje | hazır (4 seviye + boss) |

## Öğretici katman

Her seviyenin ek öğretici içeriği `src/levels/learn.ts` içinde, seviye kimliğine bağlıdır: komut anatomisi, "gerçek hayatta neden gerekli", sık hatalar ve seviye sonu özeti. Sözlük terimleri `src/levels/glossary.ts` içindedir. Kolay modda terminal çıktısının altına Türkçe açıklamalar `src/explain.ts` ile eklenir. Yeni bir seviye yazarken `learn.ts` ve gerekirse `glossary.ts` de güncellenmelidir.

Uzak depo (bulut) taklidi: aynı tarayıcı dosya sisteminde `/uzak/...` altında ikinci bir depo olarak durur, nesneler iki depo arasında kopyalanır, ağ yoktur.

GitHub taklidi: `src/git/github.ts`. Issue ve pull request bilgisi "asıl depodaki" `.git/GAME_GH` dosyasında durur. `gh` komutları (issue, pr, repo fork) buradan çalışır. Oyunun hakemi (seviyenin `rubric` kuralları) PR'ı otomatik inceler, onaylarsa bakımcı olarak birleştirir. Asıl depo `.git/GAME_READONLY` ile salt okunur yapılır, bu yüzden öğrenci fork etmek zorunda kalır.

## Çocuklar ve aileler için

Git Macerası tamamen eğitim amaçlıdır; eğlenirken öğrenmek için hazırlandı. Şiddet, reklam, sohbet, hesap ya da satın alma yoktur. Komutlar tarayıcıdaki sahte bir klasörde çalışır, gerçek dosyalara dokunmaz. İlerleme yalnızca kullanıcının tarayıcısında saklanır. Oyun içindeki `usta`, `usta komut`, `usta neden` ve `nedir <terim>` komutları ile "Usta'ya sor" düğmesi her adımda yardım sağlar.

## Mini sınav ve sertifika

Her seviye bitince, o seviyenin komut açıklamalarından otomatik üretilen üç şıklı bir mini sınav sorulur (ceza yok, yıldızı etkilemez). Bir dünyanın bütün seviyeleri bitirilir ve mini sınavların en az %70'i doğru cevaplanırsa o dünyanın başarı sertifikası açılır. Yedi sertifika tamamlanınca "Usta Sertifikası" kazanılır. Sertifika yazdırılabilir ya da PDF kaydedilebilir. Sertifikadaki ad yalnızca öğrencinin tarayıcısında saklanır.
