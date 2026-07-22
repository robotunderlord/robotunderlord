<!-- Service-repo badge row. Forge is CI home: action badges point at forge.robotunderlord.com
     (the github mirror runs no Forgejo reusable - those badges would read empty/red). lint/ruff/
     pydocstyle all resolve to the ONE central validate gate the forge ci.yml calls. No docsite in
     this repo (no mkdocs), so no docs badge. No build artifact pipeline and not ArgoCD-managed
     (helm-upgrade deploy path), so no build / argocd badge. Host-only badges do NOT apply - this is
     a service repo. -->
![lint](https://forge.robotunderlord.com/robotunderlord/robotunderlord/actions/workflows/ci.yml/badge.svg)
![ruff](https://forge.robotunderlord.com/robotunderlord/robotunderlord/actions/workflows/ci.yml/badge.svg)
![pydocstyle](https://forge.robotunderlord.com/robotunderlord/robotunderlord/actions/workflows/ci.yml/badge.svg)
![version](https://img.shields.io/badge/version-0.1.0-blue)

# robotunderlord

The public **robotunderlord.com** brand hub — a small Django site that fronts Eric's
DIY / salvage / homelab maker channel. One public one-page hub (projects, a "Now Filming"
episode slot, offerings, and external links) plus a thin members layer (login + profiles)
for a **logged-in-only services index**.

## Service definition

The four facts every service in the fleet declares (see also `docs/topology.drawio`):

| Fact | Value |
|---|---|
| **VIP** | `10.28.7.7` — the **public DMZ ingress VIP** (VLAN7 macvlan on the `theshire-ha_proxy` pod, **NOT** MetalLB). Public `robotunderlord.com` arrives via the `cirith-ungol` off-site edge (Oracle VyOS + IPsec) and terminates here, then `ha_proxy` routes the `robotunderlord.com` backend to the pod. |
| **Real server** | `robotunderlord` Django pod — **gunicorn on `:8000`** — in the **`public` (DMZ) namespace** on the **Shire k3s** cluster. DB = **sqlite** (the `public` namespace is DMZ-walled off from `192.168.x`, so it cannot reach Erebor's Postgres; `DB_ENGINE=postgresql` is the future upgrade once a punched-through path exists). Liveness probe: `GET /healthcheck.html`. |
| **Service DNS** | `robotunderlord.com` + `www.robotunderlord.com` — **PUBLIC DNS.** This is the one public-facing service in the fleet, distinct from the internal `*.int.robotunderlord.com` names it links to. |
| **Public vs internal** | **PUBLIC-FACING.** The one-page hub is served anonymously to the internet. The **members layer** (login / profiles / the internal-links index) is gated to authenticated users; internal links are only added to the page context for logged-in users and point at `*.int.robotunderlord.com` (LAN-only), so the LAN boundary holds even for an off-network logged-in user. |

Pattern reference: `bigfolk-hass` (the fleet's on-VLAN service template). Where `bigfolk-hass` is
**INTERNAL / LAN-only**, this repo is the fleet's **PUBLIC-FACING** counterpart.

**This is the app-code repo, not the deploy repo.** The Helm chart, the build/push/deploy pipeline
and the live k8s spec all live in the separate `bigfolk-public` repo (one-service/one-repo/one-chart
convention) — see [`docs/breadcrumb.md`](docs/breadcrumb.md) for the as-built reconcile, the live
cluster state as verified 2026-07-22, and an open internal-links invariant question left for Eric.

## Layout

```
manage.py             # Django entrypoint
sandbox/              # project package — settings, root urls, wsgi/asgi
  urls.py             # / (hub) · /admin · /accounts/* · /profile · /healthcheck.html
portfolio/            # the public hub app
  models.py           # Project · Link (public/internal) · Episode · Offering
  views.py            # HomeView — one-page hub; internal links gated to auth users
  management/commands/seed_hub.py   # idempotent seed of the canonical content
profiles/             # member accounts app (Profile + self-registration form)
templates/            # base + registration templates
Dockerfile            # python:3.12-slim → gunicorn on :8000, /healthcheck.html probe
docker-compose.yml    # local run (web service, .env-driven)
```

## Public / internal split

`Link.visibility` is `public` or `internal`. **Internal links are added to the page
context ONLY for authenticated users**, so they are never rendered into anonymous HTML.
Internal links must point at `*.int.robotunderlord.com` hostnames (which resolve on-LAN
only) — never a raw IP — so the LAN-only boundary holds even for a logged-in user
off-network.

## Run locally

```bash
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
export DJANGO_SECRET_KEY=dev-only-not-a-real-secret
python manage.py migrate
python manage.py seed_hub          # load the canonical branded content
python manage.py runserver
```

Real secrets come from the environment (`DJANGO_SECRET_KEY`, DB settings) — never
committed. In the lab, values are sourced from Vault, not from files in this repo.

## Linting

Linting is not hand-rolled here. **Forge is CI home:** `.forgejo/workflows/ci.yml`
calls the **central reusable `validate.yml`** from `robotunderlord/forge-workflows`
(yamllint + ruff + pydocstyle + gitleaks) — that is what the badges above point at. The
github-hosted `.github/workflows/lint.yml` is a thin **mirror** running the same checks
inline (GitHub cannot `uses:` a Forgejo reusable). Run the Python gate locally:

```bash
ruff check .
pydocstyle --convention=pep257 .
```

Config (ruff + pydocstyle, plus the version) lives in `pyproject.toml`. Django's
auto-generated `migrations/` are excluded from both.

## Versioning

This repo follows the fleet semver standard. The canonical version is
`[project].version` in `pyproject.toml`.

- **0.x.y** — pre-production (current: **0.1.0**)
- **1.0.0** — bumped when it goes to production

The `version` badge above reflects the current version.
