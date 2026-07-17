[![lint](https://github.com/robotunderlord/robotunderlord/actions/workflows/lint.yml/badge.svg)](https://github.com/robotunderlord/robotunderlord/actions/workflows/lint.yml)
![ruff](https://github.com/robotunderlord/robotunderlord/actions/workflows/lint.yml/badge.svg)
![pydocstyle](https://github.com/robotunderlord/robotunderlord/actions/workflows/lint.yml/badge.svg)
![version](https://img.shields.io/badge/version-0.1.0-blue)

# robotunderlord

The public **robotunderlord.com** brand hub — a small Django site that fronts Eric's
DIY / salvage / homelab maker channel. One public one-page hub (projects, a "Now Filming"
episode slot, offerings, and external links) plus a thin members layer (login + profiles)
for a **logged-in-only services index**.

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

Linting is not defined here — CI (`.github/workflows/lint.yml`) calls the **central
reusable `validate.yml`** from `robotunderlord/forge-workflows` (yamllint + ruff +
pydocstyle + gitleaks). Run the Python gate locally:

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
