<p align="center">
  <img src="docs/play_store/feature_graphic_en_1024x500.png" alt="Arabam Nerede" width="100%">
</p>

<h1 align="center">Arabam Nerede: Parking &amp; Car Care</h1>

> 🔒 **Source code is in a private repository.** This page is for presentation only; setup and operations details have been removed.

<p align="center">
  <i>"Arabam Nerede" means "Where's my car?" in Turkish.</i><br>
  Save your parking spot, find your car; keep your car's whole file in your pocket.<br>
  <b>Free · No ads · No account · Data stays on the phone</b>
</p>

<p align="center">
  <a href="README.md">🇹🇷 Türkçe</a> · <b>🇬🇧 English</b>
</p>

<p align="center">
  <img alt="Version" src="https://img.shields.io/badge/version-1.11.0%2B14-2563EB">
  <img alt="Platform" src="https://img.shields.io/badge/platform-Android-3DDC84?logo=android&logoColor=white">
  <img alt="Flutter" src="https://img.shields.io/badge/Flutter-Dart%203-02569B?logo=flutter&logoColor=white">
  <img alt="Status" src="https://img.shields.io/badge/Google%20Play-closed%20testing-F59E0B?logo=googleplay&logoColor=white">
  <img alt="License" src="https://img.shields.io/badge/code-proprietary-6B7280">
</p>

<p align="center">
  <a href="#-screens">Screens</a> ·
  <a href="#-features">Features</a> ·
  <a href="#-privacy">Privacy</a> ·
  <a href="#-architecture">Architecture</a>
</p>

---

## 📱 Screens

<table>
  <tr>
    <td align="center"><img src="docs/play_store/screenshots_en/1.png" width="180"><br><sub>Find your car</sub></td>
    <td align="center"><img src="docs/play_store/screenshots_en/2.png" width="180"><br><sub>One-tap parking</sub></td>
    <td align="center"><img src="docs/play_store/screenshots_en/3.png" width="180"><br><sub>Compass</sub></td>
    <td align="center"><img src="docs/play_store/screenshots_en/4.png" width="180"><br><sub>Car file &amp; reminders</sub></td>
  </tr>
  <tr>
    <td align="center"><img src="docs/play_store/screenshots_en/5.png" width="180"><br><sub>Yearly cost</sub></td>
    <td align="center"><img src="docs/play_store/screenshots_en/6.png" width="180"><br><sub>Sale report</sub></td>
    <td align="center"><img src="docs/play_store/screenshots_en/7.png" width="180"><br><sub>QR transfer</sub></td>
    <td></td>
  </tr>
</table>

---

## ✨ Features

<table>
<tr><td width="50%" valign="top">

### 🅿️ Parking
- One-tap parking record: location, floor, note, photo
- Walking route and an **offline compass** back to the car
- Paid-parking timer: reminder before it runs out, extend
- Parking suggestion when the car's Bluetooth disconnects
- Saved places (home, work), home-screen widget, shortcuts

</td><td width="50%" valign="top">

### 📂 The car's file
- Inspection, compulsory insurance, comprehensive cover, road tax, licence: reminders **30 / 15 / 7 / 1 days** ahead
- Periodic service and mileage-based service prediction, oil card
- Read the odometer with the camera (ML Kit)
- Policies, invoices, documents: photo / PDF archive
- Traffic fines and bridge/motorway toll tracking, discount deadline alerts

</td></tr>
<tr><td valign="top">

### 💰 Costs &amp; selling
- Fuel, service, tax and parking expenses
- **Yearly cost**, cost per km, category breakdown
- **Fuel consumption chart** (full tank to full tank, L/100 km)
- Excel / PDF expense report
- **Share for sale:** service history, body condition, invoices; VIN and engine number **masked** in the PDF

</td><td valign="top">

### 🛡️ Safety
- Accident guide, emergency calls, accident record (damaged-part diagram)
- Stolen-car report: photo, VIN/engine number and last location in one tap
- Unlimited cars, saved places and history
- Turkish and English interface

</td></tr>
</table>

> All features are currently **permanently free** (`kAllFeaturesFree = true`, `lib/core/pro.dart`). A paid tier, if any, will only cover new features.

---

## 🔒 Privacy

| | |
|---|---|
| 👤 **Account** | None. No name, e-mail or phone number. |
| ☁️ **Server** | None. Data lives in an on-device SQLite database. |
| 📢 **Ads / tracking** | None. No analytics SDK. |
| 🔐 **Backup** | Encrypted file (AES-256-GCM), saved wherever the user chooses. |
| 📲 **New phone** | QR-code transfer over the local network. |
| 🗺️ **Map** | MapTiler (OpenStreetMap data); only map tiles are downloaded. |
| 📍 **Location** | Only while the app is open; no background location. |

Privacy policy: <https://suleymanelbir.github.io/projeler/arabamnerede-gizlilik.html>

<details>
<summary><b>Android permissions and why</b></summary>

| Permission | Why |
|---|---|
| `ACCESS_FINE_LOCATION`, `ACCESS_COARSE_LOCATION` | Save the parking spot, guide back to the car (foreground only) |
| `INTERNET` | Map tiles and walking route |
| `POST_NOTIFICATIONS` | Inspection, insurance, service and parking-time reminders |
| `SCHEDULE_EXACT_ALARM` | Paid-parking timer that fires on time |
| `RECEIVE_BOOT_COMPLETED` | Restore reminders after a reboot |
| `BLUETOOTH`, `BLUETOOTH_CONNECT` | Parking suggestion when leaving the car's Bluetooth |
| Camera (runtime) | Odometer reading, QR transfer |

</details>

---

## 🏗️ Architecture

```mermaid
flowchart LR
  UI["features/<br>screens (Flutter)"] --> ST["Riverpod<br>state"]
  ST --> RP["data/repositories"]
  RP --> DB[("SQLite<br>sqflite")]
  ST --> SV["services/<br>cost · report · backup · notifications"]
  SV --> DB
  SV --> EXT["Map: MapTiler<br>Route: OSRM"]
  SV --> OUT["PDF · Excel · share"]
```

| Layer | Technology |
|---|---|
| UI | Flutter (Material 3), `flutter_map` 8 |
| State | `flutter_riverpod` 3 |
| Data | `sqflite`, `shared_preferences` |
| Notifications | `flutter_local_notifications`, `timezone` |
| Documents / reports | `pdf`, `excel`, `share_plus` |
| Vision | `google_mlkit_text_recognition` (odometer), `mobile_scanner` + `qr_flutter` |
| Encryption | `cryptography` (AES-256-GCM) |
| Location | `geolocator` |

<details>
<summary><b>Folder layout</b></summary>

```text
lib/
├── core/            # settings, localisation (tr/en), map tiles, version, remote flags
├── data/
│   ├── models/      # vehicle, parking, expense, service, document, accident, toll/fine ...
│   └── repositories/
├── services/        # cost & fuel series, sale report, backup, QR transfer,
│                    # notifications, routing, mileage estimate, odometer OCR, billing
└── features/
    ├── home/        # map + parking record
    ├── parking/  compass/  places/  tracker/
    ├── vehicles/    # vehicle profile, share for sale
    ├── services/    # maintenance, oil card
    ├── expenses/    # expenses, yearly cost, fuel chart
    ├── documents/  road/  accident/  history/  stats/
    └── settings/  onboarding/  about/  pro/
test/                # 14 test files (cost, reports, backup crypto, transfer, OCR ...)
docs/play_store/     # store graphics, listing texts, release checklist
```

</details>

> Path and purpose of every file (in Turkish): `docs/DOSYA_YAPISI.md`

---

## 📋 Status

- [x] v1.11.0+14 built: fuel consumption chart, share for sale (masked VIN), MapTiler map
- [x] Google Play closed testing
- [ ] Production release (12 testers × 14 days requirement)
- [ ] Replace the demo OSRM server used for walking routes with a permanent service

---

<p align="center">
  <sub>This is not an official government app; for e-Devlet and HGS/OGS queries it only links to the official pages.</sub><br>
  <sub>© 2026 Süleyman Elbir · All rights reserved.</sub>
</p>
