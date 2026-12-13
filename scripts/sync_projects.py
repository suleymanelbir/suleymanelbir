#!/usr/bin/env python3
"""Gizli depolardaki README'leri profil reposuna tanıtım olarak kopyalar.

Kullanım:  python3 scripts/sync_projects.py      (sonra: git diff, git push)
Kaynak her zaman projenin kendi README'sidir; burada elle düzenleme yapma,
ayıklama kurallarını aşağıdaki PROJECTS tablosuna yaz.
"""
import re, shutil, sys
from pathlib import Path

HOME = Path.home() / "projects"
REPO = Path(__file__).resolve().parent.parent
OUT = REPO / "projeler"
OVR = Path(__file__).resolve().parent / "overrides"

NOTE = {
    "tr": "> 🔒 **Kaynak kod gizli bir depoda.** Bu sayfa yalnız tanıtım amaçlıdır; "
          "kurulum ve işletim ayrıntıları çıkarılmıştır.",
    "en": "> 🔒 **Source code is in a private repository.** This page is for "
          "presentation only; setup and operations details have been removed.",
}

# slug, kaynak klasör, başlık, tek satır özet, düşürülecek başlıklar (regex), düşürülecek satırlar (regex)
PROJECTS = [
    dict(slug="arabam-nerede", src="arabam_nerede", title="Arabam Nerede",
         about="Park yeri, araç dosyası ve masraf takibi (Android)",
         drop=[r"Geliştirme", r"Yayın", r"Development", r"Release"],
         drop_lines=[r'href="#[^"]*-(geliştirme|yayın|development|release)"']),
    dict(slug="kent-nabzi", src="kent_nabzi", title="KentNabzı",
         about="Uydu verisiyle kent izleme ve belediye uygulamaları",
         drop=[r"Geliştirme", r"Kurulum ve yayın", r"Development", r"Installation and release"],
         drop_lines=[r'href="#[^"]*-(geliştirme|kurulum-ve-yayın|development|installation-and-release)"']),
    dict(slug="veilo", src="veilo", title="Veilo", override=True,
         about="Self-hosted, uçtan uca şifreli kurumsal mesajlaşma"),
    dict(slug="veilo-gateway", src="veilo-gateway", title="Veilo MFA Gateway",
         about="Kurum içi MFA sunucusu (donanım bağlı OTP doğrulama)",
         drop=[r"ISO appliance", r"Repository layout"]),
    dict(slug="veilo-authenticator", src="authenticator", title="Veilo Authenticator",
         about="Çevrimdışı, donanım destekli Android 2FA",
         drop=[r"Build", r"Layout"]),
    dict(slug="radar", src="radar", title="RADAR",
         about="Saldırı tespiti, korelasyon ve otomatik tepki (SOAR)",
         drop=[r"Dokümanlar", r"Hızlı Başlangıç"], drop_lines=[r"CLAUDE\.md"]),
    dict(slug="repo-analyzer", src="githup", title="Repo Analyzer",
         about="GitHub depolarını güvenlik açısından tarayan araç",
         drop=[r"Çalıştırma", r"Kural eklemek"], drop_lines=[r"/etc/nginx", r"/home/"]),
    dict(slug="ihale", src="ihale", title="İhale",
         about="Kamu ihalelerini toplayan ve analiz eden sistem",
         drop=[r"İçindekiler", r"Hızlı kurulum", r"Ayarlar", r"Geliştirme", r"Dağıtım"]),
    dict(slug="git-macerasi", src="git_game", title="Git Macerası",
         about="Git'i terminalde öğreten Türkçe web oyunu",
         drop=[r"Geliştirme", r"Yayınlama", r"Yeni seviye", r"Tarayıcı konsolundan"]),
    dict(slug="tecvid-okulu", src="tecvid-okulu", title="Tecvid Okulu", override=True,
         about="Tecvid öğrenme, dinleme ve sınav uygulaması"),
]

# Yayına çıkmaması gereken kalıplar; biri bile bulunursa betik durur.
BLOCK = [
    (r"\b(?!127\.0\.0\.1\b)(?!0\.0\.0\.0\b)(?:\d{1,3}\.){3}\d{1,3}\b", "IP adresi"),
    (r"/home/\w+", "ev dizini"),
    (r"ssh\s+-p", "ssh komutu"),
    (r"-----BEGIN", "anahtar"),
    (r"[\w.+-]+@gmail\.com", "e-posta"),
    (r"restic-password|ADMIN_PANEL_PASSWORD|/etc/\w+/\w*(?:password|secret|key)", "sır dosyası"),
    (r"tailscale|tailnet", "iç ağ"),
]

HEAD = re.compile(r"^(#{1,6})\s+(.*)$")
IMG = re.compile(r'(?:src="|\]\()(?!https?:|#|mailto:)([^")\s]+\.(?:png|jpe?g|gif|webp|svg))', re.I)
LINK = re.compile(r'(?<!!)\[([^\]]+)\]\((?!https?:|#|mailto:)([^)\s]+)\)')


def strip(text, drop, drop_lines):
    out, skip_level, in_code = [], None, False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            in_code = not in_code
        m = None if in_code else HEAD.match(line)
        if m:
            level = len(m.group(1))
            if skip_level is not None and level <= skip_level:
                skip_level = None
            if skip_level is None and any(re.search(d, m.group(2)) for d in drop):
                skip_level = level
        if skip_level is not None:
            continue
        if any(re.search(d, line) for d in drop_lines):
            continue
        out.append(line)
    return "\n".join(out).rstrip() + "\n"


def add_note(text, lang):
    lines = text.splitlines()
    for i, l in enumerate(lines):
        if l.startswith("# ") or l.lstrip().startswith("<h1"):
            # <h1> bloğu ya da # başlık: sonrasındaki ilk boş satıra ekle
            j = i + 1
            if l.lstrip().startswith("<"):
                while j < len(lines) and lines[j].strip():
                    j += 1
            lines[j:j] = ["", NOTE[lang]]
            return "\n".join(lines) + "\n"
    return NOTE[lang] + "\n\n" + text


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    problems = []
    for p in PROJECTS:
        src, dst = HOME / p["src"], OUT / p["slug"]
        dst.mkdir(parents=True)
        if p.get("override"):
            files = {"README.md": (OVR / f'{p["slug"]}.md').read_text()}
        else:
            files = {f.name: f.read_text() for f in sorted(src.glob("README*.md"))}
        for name, text in files.items():
            lang = "en" if ".en." in name else "tr"
            if not p.get("override"):
                text = strip(text, p.get("drop", []), p.get("drop_lines", []))
                text = re.sub(r" ·\n(\s*</p>)", r"\n\1", text)  # menünün sonunda kalan ayraç
            for rel in sorted(set(IMG.findall(text))):
                s = src / rel
                if s.is_file():
                    (dst / rel).parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(s, dst / rel)
                else:
                    problems.append(f'{p["slug"]}/{name}: görsel yok: {rel}')
            # Kopyalanmayan dosyalara giden göreli bağlantılar düz metne döner
            text = LINK.sub(lambda m: m.group(0) if m.group(2).split("#")[0] in files
                            else m.group(1), text)
            text = add_note(text, lang)
            for i, line in enumerate(text.splitlines(), 1):
                for pat, why in BLOCK:
                    if re.search(pat, line, re.I):
                        problems.append(f'{p["slug"]}/{name}:{i}: {why}: {line.strip()[:100]}')
            (dst / name).write_text(text)

    rows = ["<!-- projeler:start -->", "## 📚 Proje tanıtımları", "",
            "Kodları gizli depolarda duran projelerin ayrıntılı tanıtım sayfaları:", "",
            "| Proje | Konu |", "|---|---|"]
    for p in PROJECTS:
        rows.append(f'| [{p["title"]}](projeler/{p["slug"]}/README.md) | {p["about"]} |')
    rows.append("<!-- projeler:end -->")
    readme = REPO / "README.md"
    r = readme.read_text()
    block = "\n".join(rows)
    if "<!-- projeler:start -->" in r:
        r = re.sub(r"<!-- projeler:start -->.*?<!-- projeler:end -->", lambda _: block, r, flags=re.S)
    else:
        r = r.replace("## 🛠️ Çalıştığım teknolojiler", block + "\n\n## 🛠️ Çalıştığım teknolojiler", 1)
    readme.write_text(r)

    if problems:
        print("YAYINLAMA! Ayıklanması gereken satırlar:", *problems, sep="\n  ")
        sys.exit(1)
    print(f"Tamam: {len(PROJECTS)} proje -> {OUT.relative_to(REPO)}/")


if __name__ == "__main__":
    main()
