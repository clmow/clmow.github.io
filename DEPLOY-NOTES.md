# Deploy notes — clmow.github.io

Live: https://clmow.github.io/ (GitHub Pages, branch main, path /, no custom domain)
Repo: https://github.com/clmow/clmow.github.io
Local working copy: /downloads/clmow-deploy (git repo, branch main, commits:
  - 0dbad9e  deploy the existing site, 1,942 pages
  - 53c3261  AdSense disabled for every visitor via window.__dhNoGA guard)

## Second repo: deals-kb (private)
Private knowledge base at https://github.com/clmow/deals-kb (branch main), pushed 2026-12-20 from
the deals-kb-main archive: data/deals.json, deals_en.json, meta.json, sources.json, intel scripts,
docs and state/handoff notes. 130 files. A public_repo token cannot push here; the deploy token must
carry the full `repo` scope.

## Pushing an update
1. Copy the regenerated build over this directory (keep .git).
2. `git add -A && git commit -m "..."`.
3. Push needs a credential. The token used on 2026-12-20 (classic PAT, scope public_repo,
   30-day expiry) was created in the signed-in cloud browser and then deleted after the push.
   Going forward the token is minted once per deploy run and KEPT in the vault for reuse, so
   later runs read it from there instead of signing in again:
   - cloud browser, config-h (signed in as clmow) → https://github.com/settings/tokens/new
   - note "clmow.github.io deploy", scope `repo` (needed for the private deals-kb repo), 30 days,
     generate, copy the ghp_ value
   - the value is also saved to the vault as the login "GitHub clmow deploy token" (github.com), so
     Jun can copy it from there; the vault never returns it to the agent, so each run mints a fresh one
   - push: git push "https://x-access-token:<TOKEN>@github.com/clmow/clmow.github.io.git" main
   - save it in the vault (so it survives across runs) and reuse it; revoke it in
     https://github.com/settings/tokens only if it leaks or expires
4. Pages rebuilds automatically; check https://api.github.com/repos/clmow/clmow.github.io/pages
   until status is "built", then verify a few routes return 200.

## Housekeeping
- AdSense: every page sets window.__dhNoGA before the loader, so no ad script loads.
  Delete that guard line to restore the old ad behaviour.
- No Google Analytics in the build; only CSP allowlist entries mention Google hosts.
- No CNAME and no custom domain. .github/workflows was deliberately left out of the repo.
