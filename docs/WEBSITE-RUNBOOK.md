# noyalib.com Website Runbook

Domain: noyalib.com · Repository: sebastienrousseau/noyalib.github.io · Worker: noyalib
Last verified: 2026-12-08

Part 2 of `WEBSITE-STANDARD.md` with the placeholders filled in. Output
directory: `web/public`. Contact:
<https://github.com/sebastienrousseau/noyalib/security/advisories/new>.
Policy: <https://github.com/sebastienrousseau/noyalib/security/policy>.
Retired paths: `/getting-started/` to `/docs/`; `/suite/`,
`/rust-ecosystem/`, `/tags/` to `/ecosystem/`; `/benchmarks/` to
`/conformance/`; `/use-cases/` to `/solutions/`; `/documentation` to the
API docs.

## 1. Hosting and deploy
- [x] Workers named by product and type
  (2026-12-29: `noyalib` is now `noyalib-site` and `noyalib-preview` is now
  `noyalib-site-preview`; earlier entries use the old names.)
- [x] wrangler config: preview and env.production, route noyalib.com/*
  (2026-12-08: `wrangler.jsonc`; `noyalib-preview` deployed from
  feat/v0.0.66, `curl -sI https://noyalib-preview.team-rousseau-account.workers.dev/` 200)
- [x] not_found_handling 404-page; html_handling auto-trailing-slash
  (2026-12-08, preview: `/no-such-page` 404, `/404` and `/404/` 404 with
  the site's page via `worker/notFound.js`, `/faq` 307 to `/faq/`)
- [x] Deploy workflow: preview on pull requests, production from main
  (`deploy-cloudflare.yml`: dry run of both environments on pull
  requests, preview on feat/** pushes, production on main)
- [x] Deploy token created by the owner and stored as a secret
  (2026-12-08: `gh secret list` shows CLOUDFLARE_API_TOKEN and
  CLOUDFLARE_ACCOUNT_ID, set 2026-12-05; the preview deploy used them)
- [ ] GitHub Pages kept as fallback until one release has shipped.
  Pending: the release PR retires the Pages workflow; the Pages site is
  deleted by `/tmp/noyalib.github.io/finish-release.sh` only after the
  live domain is verified on the Worker.

## 2. Cloudflare zone
- [ ] DNSSEC on, DS at registrar, AD returned. 2026-12-08:
  `dig +dnssec noyalib.com @1.1.1.1` returns no `ad` flag. Pending: owner
  zone script (DS record at the registrar).
- [x] Apex and www proxied; verification records DNS-only (2026-12-08:
  apex and www resolve to Cloudflare 104.21.20.144 / 172.67.192.248; the
  Google verification is a TXT record)
- [x] SPF -all, DMARC reject, null MX, empty DKIM (2026-12-08: `v=spf1 -all`,
  `p=reject`, MX `0 .`, `*._domainkey` `v=DKIM1; p=`)
- [x] CAA (2026-12-08: letsencrypt.org, pki.goog, ssl.com, digicert.com,
  comodoca.com)
- [x] Full (strict), TLS >= 1.2, TLS 1.3, Always HTTPS, HTTPS rewrites
  (zone baseline applied 2026-12-06; `http://noyalib.com/` 301 to https)
- [x] HSTS 12 months, includeSubDomains, preload (2026-12-08:
  `strict-transport-security: max-age=31536000; includeSubDomains; preload`);
  preload list submission not checked
- [ ] Redirect 1: retired paths, ordered first. Pending: owner zone
  script `/tmp/noyalib.github.io/zone-noyalib.sh` (today each retired
  path is a 200 noindex page with a meta refresh).
- [ ] Redirect 2: www to apex, one hop, both schemes. 2026-12-08:
  `http://www.noyalib.com/faq/?q=1` takes two hops (301 to https www,
  then 301 to the apex). Pending: owner zone script.
- [ ] Redirect 3: /index.html to directory. Pending: owner zone script
  (the Worker answers 307).
- [ ] Redirect 4: trailing slash. Pending: owner zone script (the Worker
  answers 307).
- [ ] Security headers rule, CSP covering every third-party host.
  2026-12-08: the rule sets HSTS, nosniff, Referrer-Policy,
  Permissions-Policy and X-Frame-Options DENY but no CSP header; each page
  carries its own CSP meta (`img-src` allows cloudcdn.pro). Pending:
  owner zone script adds `frame-ancestors 'none'; base-uri 'self';
  object-src 'none'`.
- [x] Cache rule for fingerprinted assets ("Cache Static Assets" rule,
  css/js/wasm/images; zone audit 2026-12-06)
- [x] WAF managed rules and the scanner/method block rule ("Block Exploit
  Scanners and Unsafe HTTP Methods"; zone audit 2026-12-06)
- [ ] Rate limit, log read after one week. Rule present (zone audit
  2026-12-06); log not yet read.
- [x] Bot Fight Mode off, no AI-crawler block, Email Obfuscation off (zone
  baseline 2026-12-06)
- [ ] security.txt: Contact, Policy, Expires. The site publishes the RFC
  9116 file at both paths (preview 2026-12-08: 200, five fields, Expires
  2027-12-31), but Cloudflare's managed security.txt answers
  `/.well-known/security.txt` on the domain with an old mail contact.
  Pending: owner zone script turns it off.

## 3. Build
- [x] ssg at the latest release, pinned in mise (2026-12-08: `gh release
  list -R sebastienrousseau/static-site-generator --limit 1` is 0.0.77;
  `mise.toml` `"cargo:ssg" = "0.0.77"`; CI checks the archive SHA-256
  4e2633b0...a55452)
- [x] Post-build script idempotent; drops unpublished outputs (`make web`
  starts from an empty `web/public` and drops `_headers`, `CNAME`,
  `.nojekyll`, nested sitemaps and ssg caches)
- [x] No development host in the output (2026-12-08: `grep -rlE
  '127\.0\.0\.1|localhost' web/public` matches only /mcp/ and the search
  index, where the prose says noyalib-mcp's HTTP transport binds to
  127.0.0.1; no URL points at a development host)

## 4. Pages and SEO
- [x] Canonical, og:url, hreflang, sitemap and links use /x/ (`make seo`,
  `make sitemap-check`, `make links`: 40 pages, 0 problems, 2365
  references, 0 broken)
- [x] Titles <= 60, descriptions 110 to 160, unique (`make seo`, 40 pages,
  no problems; the gate's own floor for descriptions is 70)
- [x] One h1 per page (`make seo`)
- [x] noindex on 404, thank-you and retired pages; not in the sitemap
  (`make sitemap-check`: /404/ and the six retired paths excluded as
  noindex)
- [x] JSON-LD valid (ssg audit and `scripts/faq-schema.py`,
  `scripts/article-schema.py` during `make web`)
- [x] llms.txt (34 pages listed)
- [ ] Every external link 200; forms post to real endpoints. No forms.
  External links not re-checked in this release.
- [ ] Image alt, width and height; social cards. Alt text checked by
  `make seo`; the banner photography and social card are still served
  from this origin, pending their upload to cloudcdn.pro.

## 5. Search consoles
- [ ] Google Search Console verified; sitemap submitted; old ones removed.
  Pending: owner (a google-site-verification TXT record exists).
- [ ] Bing Webmaster Tools verified; sitemap submitted. Pending: owner.
- [ ] Ahrefs Webmaster Tools verified; site audit run. Pending: owner.
- [ ] Fixed issues sent for validation after the release. Pending: owner.

## 6. Release
- [ ] feat/v0.0.66 pull request, preview checked, merged. Preview checked
  2026-12-08 (see Log); PR and merge pending:
  `/tmp/noyalib.github.io/finish-release.sh`.

## 7. Verification (live domain, after deploy)
- [ ] Every check in WEBSITE-STANDARD.md section 7 passes. Pending:
  production deploy and the owner zone script.

## Log
- 2026-12-08: preview `noyalib-preview.team-rousseau-account.workers.dev`
  from feat/v0.0.66: `/` 200; `/no-such-page`, `/404`, `/404/` 404;
  all 33 sitemap URLs 200 with no noindex; `/wasm/noyalib_wasm_bg.wasm`
  200 `application/wasm`; `scripts/suite-conformance.mjs` against the
  preview: 382 of 382 yaml-test-suite cases through the served bundle;
  `web/tests/console.mjs` against the preview: no console error except
  the 404 page's own 404 status; favicon and touch icon from cloudcdn.pro;
  `/_headers` 404.
- 2026-12-08: `make web` with ssg 0.0.77 and every `make gates` target
  pass with NOYALIB_REQUIRE_BROWSER=1; ssg WCAG report 0 issues.
