# Breadcrumb

Narvi as-built reconciliation pointer for this repo. Written by the Narvi as-built hobbit
(Vikunja #1078, 2026-07-22). See also the topology diagram: [`topology.drawio`](topology.drawio).

```yaml
object: robotunderlord            # app-code repo: Django source for the robotunderlord.com public brand hub
netbox:
  # Live NetBox query attempted 2026-07-22 (http://192.168.11.26:8080/api/ipam/services/?q=robotunderlord)
  # and returned an API auth-format error against the vault-stored token — UNVERIFIED, not confirmed
  # absent. Re-check token format (Bearer vs Token header) before trusting either way.
  services_query: "UNVERIFIED (2026-07-22) — /api/ipam/services/?q=robotunderlord, auth rejected"
  devices_query: "UNVERIFIED (2026-07-22) — /api/dcim/devices/?q=robotunderlord, auth rejected"
librenms: UNVERIFIED — not checked this pass (public-namespace k8s workload, not a host/SNMP target)
vault:
  secret_paths:
    - secret/... DJANGO_SECRET_KEY  # sourced into k8s Secret robotunderlord-env (path itself not read this pass)
  note: "README states real secrets come from env/Vault, never committed — confirmed by absence of
         secrets in-repo; the k8s Secret robotunderlord-env has exactly one key, DJANGO_SECRET_KEY
         (verified live via kubectl, key names only, values not read)."
redbook:
  - repo:robotunderlord (this repo's docs, now ingested)
  - repo:bigfolk-public/docs/service-definition.md   # the actual Helm-chart DEPLOY repo — separate from this app-code repo
  - repo:bigfolk-public/docs/design.md
  - repo:bigfolk-public/docs/migration-runbook.md    # GitHub Actions "deploy" workflow -> helm upgrade --install robotunderlord . -n public
  - repo:bigfolk-ci/docs/migration-runbook.md         # ghcr-pull secret provisioning pattern referenced by the deploy
  - 11-projects/robotunderlord-growth-strategy.md
  - 11-projects/robotunderlord-slate.md
  - 16-audit/middle-earth-asbuilt-audit-2026-07-21.md
deploys:
  mechanism: "Helm chart + GitHub Actions 'deploy' workflow, both living in the SEPARATE repo
              bigfolk-public (helm upgrade --install robotunderlord . -n public --create-namespace).
              This repo (robotunderlord) only builds the Django app image; it has no Helm chart of
              its own (ci.yml calls the central validate gate with chart_dir: \"\", confirming
              intent) and no build/push-to-ghcr workflow in .forgejo or .github — that step is
              presumed to live in bigfolk-public/bigfolk-ci's pipeline, NOT verified this pass."
  live_state_2026-07-22: |
    VERIFIED via kubectl (KUBECONFIG=~/.kube/theshire.yaml) against the live TheShire cluster
    (control-plane 192.168.11.201):
      - namespace public, Helm release "public" (chart robotunderlord-0.1.0, app-version latest)
      - Deployment robotunderlord: 3/3 ready, nodeSelector amd64, spread across bree/oldforest/staddle
      - image ghcr.io/erdmann79/robotunderlord:latest (imagePullPolicy IfNotPresent, ghcr-pull secret)
      - env: DB_ENGINE=sqlite, DB_NAME=/app/db/db.sqlite3 (emptyDir volume, NOT persistent — a pod
        reschedule loses the sqlite DB; matches README's stated Postgres-on-Erebor future-upgrade
        framing, but the emptyDir-non-persistence detail was previously undocumented)
      - initContainer runs `python manage.py migrate --noinput` before the app container starts
      - livenessProbe/readinessProbe both GET /healthcheck.html:8000 -- confirmed passing (3/3 Running)
      - Service robotunderlord-lb: MetalLB LoadBalancer, pool vlan5-main, VIP 192.168.11.101
      - curl --resolve robotunderlord.com:443:10.28.7.7 https://robotunderlord.com/healthcheck.html
        -> HTTP 200 (live, 2026-07-22)
      - dig @192.168.11.11 robotunderlord.com / www.robotunderlord.com -> 10.28.7.7 (matches doc)
    NOTE: the "OLD k3s cluster (192.168.11.206)" language in bigfolk-public's docs appears STALE --
    192.168.11.206 (oldforest) is now a NODE inside the same unified TheShire cluster reached via
    192.168.11.201, per the Shire cluster migration plan. Out of scope to fix here (separate repo);
    flagged for the bigfolk-public reconcile pass.
host_or_node: "TheShire k3s cluster, namespace public -- workload floats across bree/oldforest/staddle
               (amd64 nodeSelector); NOT a fixed host. Public ingress via cirith-ungol off-site edge
               (Oracle VyOS + IPsec) -> VIP 10.28.7.7 (VLAN7 macvlan on theshire-ha_proxy pod, NOT
               MetalLB) -> ha_proxy routes robotunderlord.com backend to the pod."
related_repos:
  - bigfolk-public       # THE deploy repo: Helm chart, GitHub Actions build+deploy pipeline, live k8s spec
  - bigfolk-ci           # ghcr-pull secret provisioning pattern (referenced by bigfolk-public's deploy)
  - bigfolk-hass         # pattern reference this README explicitly cites for the on-VLAN service shape
  - forge-workflows      # robotunderlord/forge-workflows -- central validate.yml this repo's ci.yml calls
as_built_verified: "2026-07-22"
ci_status: "GREEN (assumed) -- forge .forgejo/workflows/ci.yml calls the central
            robotunderlord/forge-workflows validate.yml reusable (yamllint+ruff+pydocstyle+gitleaks);
            github .github/workflows/lint.yml mirrors the same checks inline. Both trigger on
            push:[main] + pull_request + workflow_dispatch (no main-vs-master mismatch, the estate-wide
            #1080 pattern). Actual forge run status UNVERIFIED this pass -- no forge API token
            available to this session; github Actions run history UNVERIFIED (gh cli unauthenticated,
            no GH_TOKEN in env at check time). Local ruff/pydocstyle not re-run this pass (repo was
            already groomed green as of the prior commit 3f0d2c7)."
```

## What this repo is (as-built, verified 2026-07-22)

The **application source** for the public `robotunderlord.com` brand hub — a small Django app
(portfolio + profiles). It is **not** the deploy repo: the Helm chart, the GitHub Actions
build/push/deploy pipeline, and the live k8s spec all live in the separate `bigfolk-public` repo
(see `related_repos` above), following the fleet's one-service/one-repo/one-Helm-chart convention.
This repo's own `.forgejo`/`.github` workflows are lint-only (`chart_dir: ""`).

## Open item for the human (not fixed here, by design)

`portfolio/models.py` and this repo's README both state the security invariant that **internal**
links must point at a `*.int.robotunderlord.com` hostname (LAN-only resolution) — "never a raw IP" —
so the LAN boundary holds even for a logged-in user off-network. `portfolio/management/commands/
seed_hub.py`'s `INTERNAL_LINKS` seeds one entry, **WireTap**, at `https://call.robotunderlord.com/` —
a **public** hostname (confirmed via `dig @192.168.11.11 call.robotunderlord.com` → `10.28.7.7`, the
same public DMZ VIP as the main site; `curl --resolve call.robotunderlord.com:443:10.28.7.7 …` → live
`HTTP 200`). This breaks the stated invariant in the code that defines it — whether that's a doc bug
(the invariant is too strict) or a real gap (WireTap should be gated separately, or the link should
move to a `.int` name) is a product/security call left for Eric. Not changed in this pass.
