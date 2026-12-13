# Veilo MFA Gateway

> 🔒 **Kaynak kod gizli bir depoda.** Bu sayfa yalnız tanıtım amaçlıdır; kurulum ve işletim ayrıntıları çıkarılmıştır.

> Part of the [Veilo](https://veilo.tr) ecosystem. Companion server product to
> [Veilo Authenticator](https://github.com/suleymanelbir/veilo-authenticator); the mobile
> app's v0.5 "enterprise connected" milestone is developed alongside Gateway 1.0.

A self-hosted multi-factor authentication server for organisations that run
Veilo Authenticator on managed Android devices. It validates one-time passwords for
VPNs, SSH, web applications and directory logins, enrols tokens centrally, and, uniquely,
verifies that the secret behind each token really lives in the phone's secure hardware.

**Status: milestone 0.1 closed (core + RADIUS proven, docs/LAB-0.1.md); 0.2 sprints 1–4 done on the Gateway side — `veilo-api` runs in the lab stack with multi-tenant API keys, realm scoping (docs/LAB-SPRINT2.md), the versioned organisation policy with MDM exports (docs/LAB-SPRINT3.md), QR enrolment with Veilo extensions and a server-rendered console (docs/LAB-SPRINT4.md); the Enterprise flavour of the app is the remaining half of sprint 4. Private repository until milestone 0.2 is complete (see D-07).** See docs/ROADMAP.md and
docs/ARCHITECTURE.md. Decisions and open questions are tracked in
docs/DECISIONS.md.

## What it will do (1.0)

- **Validate** TOTP / HOTP codes over RADIUS and a REST API, with user resolution from
  LDAP / Active Directory or a local database.
- **Enrol centrally**: an administrator creates a token for a user; the user scans a QR
  code with Veilo Authenticator and the token is active, hardware-bound, in seconds.
- **Attest hardware**: Veilo Authenticator (network edition) submits the Android Key
  Attestation chain for the token's key. Gateway verifies it against Google's roots and
  records whether the key sits in StrongBox, the TEE, or software. Policy can refuse
  anything but hardware.
- **Challenge-response**: for high-value logins Gateway issues a nonce; the phone signs it
  with a non-exportable device key and the user confirms with number matching. No SMS, no
  push-provider dependency.
- **Report**: which devices run which app version, under which organisation policy, with
  which key level. The visibility the offline v0.4 app could not give the administrator.
- **Serve several organisations** from one installation: the data model is multi-tenant
  from the first migration, and a single-organisation deployment is simply one tenant.
- **Ship** as a Docker Compose stack and a `.deb` for Ubuntu LTS, with an admin console.

## What it deliberately is not

- Not an identity provider. It does not issue SAML assertions or OIDC tokens; it plugs into
  the IdP, VPN or PAM stack you already run.
- Not a cloud service. Nothing leaves your network; there is no Veilo-hosted component.
- Not a replacement for the public Veilo Authenticator. The Play Store edition stays
  offline by construction; only **Veilo Authenticator Enterprise**, the separate network
  build flavour, talks to Gateway.

## Architecture in one paragraph

Gateway is a thin, opinionated layer around an established open-source OTP core.
The core (privacyIDEA is the candidate; see DECISIONS.md) owns token
storage, user resolvers, RADIUS and the generic validation API. The Veilo layer owns
everything that is specific to the Veilo app: attestation verification, the device
registry, signed challenge-response, enrolment QR codes carrying Veilo extensions, policy
reporting and the admin console. The two talk over a private REST API, which keeps the
licences separate and lets the core be upgraded independently.

## Licence

**Proprietary — all rights reserved** (D-25, 2026-11-18). See `LICENSE`, the draft EULA in
`docs/EULA.md` (production use up to 25 active users free) and `NOTICE` for the third-party
and copyleft components: privacyIDEA (unmodified, AGPL-3.0), `veilo-pi-token/` and the core
image's `wsgi.py` (AGPL-3.0-or-later, source ships with the Software). Source code review is
available under NDA on request: partner@veilo.tr.
