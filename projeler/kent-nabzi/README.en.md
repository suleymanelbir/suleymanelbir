<p align="center">
  <img src="web/marka/kentnabzi-ikon-512.png" alt="KentNabzı" width="128">
</p>

<h1 align="center">KentNabzı</h1>

> 🔒 **Source code is in a private repository.** This page is for presentation only; setup and operations details have been removed.

<p align="center">
  A citizen app, admin panel and satellite-based city monitoring platform for municipalities.<br>
  <b>One installation per municipality · Data stays with the municipality · No licence fees · Built on open data</b>
</p>

<p align="center">
  <a href="README.md">🇹🇷 Türkçe</a> · <b>🇬🇧 English</b>
</p>

<p align="center">
  <img alt="Version" src="https://img.shields.io/badge/APK-0.2.0-2563EB">
  <img alt="Platform" src="https://img.shields.io/badge/platform-Android%20%C2%B7%20Web%20(PWA)-3DDC84?logo=android&logoColor=white">
  <img alt="Python" src="https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white">
  <img alt="PostgreSQL" src="https://img.shields.io/badge/PostgreSQL%2016-PostGIS-4169E1?logo=postgresql&logoColor=white">
  <img alt="API" src="https://img.shields.io/badge/OpenAPI-3.1-6BA539?logo=openapiinitiative&logoColor=white">
  <img alt="Satellite" src="https://img.shields.io/badge/Sentinel-1%20%C2%B7%202-0B3D91">
  <img alt="License" src="https://img.shields.io/badge/code-proprietary-6B7280">
</p>

<p align="center">
  <a href="#-overview">Overview</a> ·
  <a href="#-screens">Screens</a> ·
  <a href="#-citizen-app-cepte">App</a> ·
  <a href="#️-admin-panel">Panel</a> ·
  <a href="#️-satellite-city-monitoring">Satellite</a> ·
  <a href="#️-architecture">Architecture</a> ·
  <a href="#-security-and-privacy">Security</a>
</p>

> The product, its screens and code identifiers are in Turkish; this page is an English overview.

---

## 🧭 Overview

KentNabzı ("City Pulse") has three parts:

| Part | For | What it does |
|---|---|---|
| **Cepte app** (e.g. *Malatya Cepte*, *Boyabat Cepte*) | Citizens | Ask questions, report issues, get zoning-notice and water-outage alerts, find the nearest assembly area offline in disaster mode, plan bus trips |
| **Admin panel** | Municipal staff | Assign requests to departments, publish notices (with second-approver sign-off), run polls and events, switch modules on and off |
| **City monitoring** | Zoning and disaster units | New-construction candidates, ground subsidence, an urban risk score and farmland moisture from Sentinel satellite data |

Each municipality runs under its own brand, its own module selection and **its own database**. A municipality can be moved to its own server without touching anyone else's data, and its data can be handed over in full when the contract ends.

**Current installations**

| Municipality | App | Modules enabled |
|---|---|---|
| Malatya Metropolitan | Malatya Cepte | 48 |
| Battalgazi | Battalgazi Cepte | 50 |
| Yeşilyurt | Yeşilyurt Cepte | 49 |
| Boyabat (Sinop) | Boyabat Cepte | 44 |
| Gerze (Sinop) | Gerze Cepte | 46 |
| Sample municipality (showcase) | Kent Cepte | 54 |

> Showcase installations carry a **DEMO** label. Any data that is not real is stamped **ÖRNEK** (sample) in red on screen; real data always carries its **source and date**.

## 📱 Screens

<p align="center">
  <img src="web/cepte-sunum/img/ekran_sor.webp" alt="Ask" width="23%">
  <img src="web/cepte-sunum/img/ekran_talep.webp" alt="Requests" width="23%">
  <img src="web/cepte-sunum/img/ekran_afet.webp" alt="Disaster mode" width="23%">
  <img src="web/mobil-uygulamalar/img/cepte-buyuksehir-rota.webp" alt="Route planner" width="23%">
</p>
<p align="center">
  <sub><b>Ask</b> · <b>Requests / complaints</b> · <b>Disaster mode</b> · <b>How do I get there</b></sub>
</p>

<p align="center">
  <img src="web/mobil-uygulamalar/img/cepte-boyabat-haber.webp" alt="Keep me posted" width="23%">
  <img src="web/mobil-uygulamalar/img/cepte-yesilyurt-ozet.webp" alt="Morning summary" width="23%">
  <img src="web/mobil-uygulamalar/img/cepte-buyuksehir-yapildi.webp" alt="Was it built?" width="23%">
  <img src="web/cepte-sunum/img/uygulama_3_anket.webp" alt="Neighbourhood poll" width="23%">
</p>
<p align="center">
  <sub><b>Keep me posted</b> · <b>Morning summary for management</b> · <b>Was it built?</b> · <b>Neighbourhood poll</b></sub>
</p>

## 📲 Citizen app (Cepte)

**57 modules** in total. Which ones are enabled for which municipality is kept in a single registry (`config/moduller.json`); nothing is switched on or off in code.

### 💬 Ask and information
- **Ask (home screen):** voice or text questions, in-app search and an address flow. Answers questions such as "where do I drop used batteries", "nearest pharmacy on duty" or "when is my rubbish collected".
- **Pharmacy on duty, car parks, taxi ranks, recycling points, municipal restaurants, bread kiosks, facilities, places to visit:** nearest first, with hours, fees, phone and directions.
- **Weather alerts** (Open-Meteo), **water quality reports**, **rubbish collection days**, **neighbourhood population**.
- **About the municipality:** organisation chart, mayor and council, budget and activity reports, local history, FAQ.

### 🔔 Keep me posted
- **Zoning notice alerts:** a notification when a zoning notice is posted for a followed parcel or neighbourhood. Notices are real records taken from the municipality's notice page.
- **Water outage alerts** (Malatya: MASKİ, real), **My route** (warns if an outage or roadwork affects a saved route), **"Is it over?"** (asks followers once an outage ends).
- **Council decisions in my neighbourhood** and **tender tracking:** real decisions and tenders from the municipality's website.
- **News from the municipality**, **mayor's message**, **death notices and condolences**.

### 🧾 Requests and participation
- **Requests / complaints:** report with a photo and location; open requests on the same topic within 150 m are shown as "similar"; the citizen is notified when the status changes.
- **Requests in my neighbourhood:** open ones and those resolved in the last 30 days.
- **Track my application:** applications opened at the counter are tracked with a code, without personal data.
- **Neighbourhood polls** and **participatory budget voting**, **event registration and door check-in**, **appointments**, **neighbourhood headman (muhtar) channel**, **volunteering**, **pet adoption**, **social services**.

### 🚨 Disaster and solidarity
- **Disaster mode:** the municipality's assembly area list is stored on the phone, so the nearest area is shown even without internet.
- **Notify my circle** and **I'm OK today:** SMS updates to family groups.
- **Blood donation calls:** sent to volunteers after hospital confirmation and second-approver sign-off.
- **Earthquake drill.**

### 🚌 Transport
- **Bus times and stops** (Malatya: MOTAŞ, real), **How do I get there** (routes with transfers and fares), **minibus times** (Sinop districts).
- **Tell me when I arrive:** arrival alerts for accessible travel in districts without stop data.
- GTFS export (`scripts/58_gtfs.py`).

### 🌾 From space
- **My field · moisture:** field moisture from Sentinel-2 NDMI.
- **Was it built?:** the satellite footprint of a municipal investment.

## 🗂️ Admin panel

- **Sign-in:** personal password (PBKDF2) + one-time code (TOTP) + failed-attempt counter. One account can be linked to several panels.
- **Request management:** assignment to departments, status, neighbourhood heat map, Excel export.
- **Publishing:** announcements, council committee decisions, blood donation calls, death notices, FAQ. Sensitive content is not published without a **second approver**.
- **Notifications:** held during night quiet hours, high priority for urgent ones.
- **Muhtar suggestions**, **poll and budget vote results**, **event check-in**, **"Is it over?" results**.
- **Module management:** a module switched on or off in the panel is rebuilt and published by a per-minute applier (`scripts/64_yonetim_uygula.py`).
- **Morning summary for management:** the previous day's notices, requests and outages every morning.

<p align="center">
  <img src="web/cepte-sunum/img/panel_2_yoklama.webp" alt="Panel: check-in" width="80%"><br>
  <img src="web/cepte-sunum/img/panel_4_bitti_mi.webp" alt="Panel: Is it over?" width="80%">
</p>

## 🛰️ Satellite city monitoring

Runs on a single server with the European Space Agency's open Sentinel data, with no licence fees. It started in central Konya (Selçuklu, Meram, Karatay) and continues in central Malatya (152 neighbourhoods).

- **Yearly built-up map** and **monthly new-construction candidate list** (Sentinel-2). Compared with permit records, unpermitted construction shows up at the foundation stage.
- **Ground subsidence** (Sentinel-1 InSAR, 2019–2026).
- **Urban Risk Score:** fault proximity, slope, stream beds and subsidence; weights follow the municipality's priorities.
- **QR-coded task sheets** for field teams and Excel export of the candidate list.
- **Excavation/debris dumping candidates** and **reservoir surface** monitoring.
- **Validation:** in Malatya, 74% of the 54 candidates with aerial imagery turned out to be real new buildings or construction sites (95% CI 61–84%). In Konya, 81% of the top 100.

> The risk score is a prioritisation tool; it makes no judgement about the safety of any building. That decision is made through soil surveys and on-site inspection.

## 🏗️ Architecture

```
              ┌──────────────── Citizen ─────────────────┐
              │  Cepte app: Android (TWA) · PWA          │
              └──────────────┬───────────────────────────┘
                             │ HTTPS (Cloudflare → nginx)
 ┌───────────────────────────┴──────────────────────────────────┐
 │ nginx: static JSON/GeoJSON (Last-Modified) · security headers │
 │        /v1 → Python services listening only on 127.0.0.1     │
 └──┬─────────┬──────────┬─────────┬──────────┬────────┬────────┘
    │ yonetim │  talep   │ bildirim│  hesap   │  rota  │ edevlet
    └────┬────┴────┬─────┴────┬────┴─────┬────┴────┬───┘ okuma…
         ▼         ▼          ▼          ▼         ▼
   PostgreSQL 16 + PostGIS (one kn_<m> per customer)  ──►  yayin_istek (outbox)
                                                           │ temp file + rename
                                                           ▼
                                              static JSON (citizen screens)
```

- **System of record: PostgreSQL 16 + PostGIS.** Fixed fields as columns, module-specific fields as `jsonb`. Spatial queries (`ST_DWithin`) run in the database.
- **One direction: database → JSON.** Citizen screens read static files; the publish queue is written in the same transaction as the record and files are swapped in atomically. Phones download only what changed.
- **API first.** Everything the screens read is defined in `api/openapi.yaml` (OpenAPI 3.1). Adding fields is allowed; changing existing ones requires `/v2`. Details: `docs/api_sozlesme.md`.
- **Services** in Python under systemd (`DynamicUser`, `ProtectHome`), one instance per customer (`kentnabzi-yonetim@<m>`, `kentnabzi-talep@<m>`).
- **Notifications:** Web Push (VAPID); SMS verification codes.
- **App:** a TWA APK with its own package name per municipality (`tr.veilo.kentnabzi.<bel>`); the same code is an installable PWA on iPhone.
- **Scheduled jobs:** water outages (15 min), municipal website news (30 min), pharmacies on duty (4× daily), morning summary (daily), bus timetables and satellite update (weekly), street network (monthly).

### Repository layout

| Directory | Contents |
|---|---|
| `scripts/` | Satellite pipeline (`00`–`23`), parcel/notice/data collection (`30`–`58`), contract checks and tests (`59`–`84`), monthly update `guncelle.py` |
| `deploy/` | Services (`yonetim`, `talep`, `bildirim`, `hesap`, `rota`, `edevlet`…), install scripts, PostgreSQL schema, nginx, backup, Android build |
| `web/` | Citizen app, panel, maps, download and privacy pages |
| `config/` | Module registry, municipality and customer definitions |
| `api/` | OpenAPI 3.1 contract |
| `docs/` | Installation, tender preparation, security audit, KVKK (Turkish GDPR) documents, store roadmap |

## 🔒 Security and privacy

- All services listen only on `127.0.0.1`; only nginx (80/443) is exposed.
- HSTS, `X-Frame-Options`, `nosniff`, `Referrer-Policy`, CSP; no page loads scripts from an external CDN.
- Cookies are `Secure; HttpOnly; SameSite=Strict`; SQL values are parameterised; user text in the panel is escaped.
- Photo uploads are checked for JPEG signature and size; sign-in and SMS are rate-limited per person and IP.
- No secrets in the repository; they live under `/etc/kentnabzi/`, readable by root only.
- Nightly encrypted backups (data directories + `pg_dump`), copied to a second server.
- **KVKK documents** in `docs/kvkk/`: privacy notice, consent texts, data inventory, data processor agreement, staff notice. Each municipality's privacy policy is at `/gizlilik/<bel>/`.
- Audit reports: `docs/guvenlik_oz_denetim_2026-12-09.md`, `docs/guvenlik_dis_tarama_2026-12-09.md`.

## 📋 Status

- ✅ 6 installations (5 municipalities + sample), 57 modules, admin panel, migration to PostgreSQL
- ✅ Android APK 0.2.0 (municipal logo, DEMO label, shortcuts: Ask / Request / Disaster)
- ✅ Satellite monitoring: Konya and Malatya, with a validation report
- ⏳ Pilot municipality contract, store release, notification test on iPhone
- ⏳ Enforced CSP `script-src` (currently report-only)

Detailed history and plans: `PROJE.md`, `docs/`.

---

<p align="center">
  <sub>Developed by <b>Süleyman Elbir</b> · Proprietary code, all rights reserved.</sub>
</p>
