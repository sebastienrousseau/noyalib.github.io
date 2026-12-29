# Changelog

All notable changes to noyalib.com.

## [Unreleased]

### Changed

- The Cloudflare Workers say what they are: `noyalib` is now `noyalib-site` and
  `noyalib-preview` is now `noyalib-site-preview`. The route and the site are
  unchanged.
- Hosted on Cloudflare Workers static assets (`wrangler.jsonc`,
  `deploy-cloudflare.yml`): a preview Worker on workers.dev for feat/**
  pushes and `noyalib` on noyalib.com from main. /404 answers 404, not
  a soft 200, and ssg's `_headers` file is no longer published (the
  zone sets the response headers).
- GitHub Pages retired: pages.yml becomes quality-gate.yml (build and
  every gate on pull requests, no deploy), and the CNAME file and the
  .nojekyll marker are gone.
- Built with ssg 0.0.77, pinned in `mise.toml` and installed in CI from
  the release archive checked against its SHA-256.
- The favicon and touch icon load from cloudcdn.pro.
- `/security.txt` and `/.well-known/security.txt` carry RFC 9116 fields
  (ssg wrote an empty file).
- `make theme-sync` and a CI job tie `web/_layouts/` to the anonymous
  "syntax" theme in ssg-themes.github.io; the layouts name no product,
  and every brand string is front matter kept in `web/site-keys.toml`
  (`scripts/site-keys.py` writes it into each page and `make web`
  checks it).
- WCAG 2.2 AAA colour on the palette the page actually renders: text
  7:1 and borders 3:1 in light and dark, with the brand's indigo hue,
  and a Display P3 block for the accent and focus colours. The unused
  token sets (brand.css, the status colours) are gone, so the contrast
  gate reads what is painted. The axe gate adds the AAA contrast rule.
- A three-state colour control (system, light, dark), 44px targets
  throughout, the masthead wraps at 200% text, and the search button
  sits in the header rather than over it.
- The playground's stylesheet folds into the one site stylesheet and
  its examples load from `wasm/examples.json`; the engine still loads
  only on the playground page, on first use.
- Highlighted brackets lost 100px of stray padding they took from the
  page's `.section` class.
- The ai-plugin manifest is no longer published: it named an OpenAPI
  document that does not exist and a contact address that receives no
  mail.
- `docs/WEBSITE-RUNBOOK.md` records the WEBSITE-STANDARD checks.
- The site names noyalib 0.0.65: `VERSION`, the lossless-edit and
  migration snippets, the `=0.0.65` shim pin and the playground example.
  The playground bundle is noyalib-wasm 0.0.65 from npm, checked against
  the registry's integrity hash and its SLSA provenance attestation.

### Dependencies

- puppeteer-core 25.18.1 -> 25.19.0 (#73); CodeQL 4.39.5 (#70); the
  shared noyalib workflows at the v0.0.65 release (#69, #71, #72).

- Browser-check tooling for `make gates`: axe-core 4.14.0 -> 4.14.1
  (#66) and puppeteer-core 25.16.0 -> 25.18.1 (#65). Not shipped with
  the site.

## [0.0.63] - 2026-11-20

### Changed

- Site version bumped to the v0.0.63 release; install snippets, the
  migration pin and the playground example follow, with a release note
  for v0.0.63. The playground bundle is noyalib-wasm 0.0.63 from npm.

## [0.0.62] - 2026-11-17

### Changed

- Site version bumped to the v0.0.62 release (from 0.0.57: the site
  skipped 0.0.58 to 0.0.60); install snippets, the migration pin and the
  playground example follow; a release note for v0.0.62 that summarises
  v0.0.58 to v0.0.60. The playground bundle is noyalib-wasm 0.0.62 from
  npm.
- CodeQL `init` and `analyze` 4.39.3 (#53, #54).

## [0.0.57] - 2026-10-09

### Changed

- Site version bumped to the v0.0.57 release; install snippets, the
  migration pin and the playground example follow; a release note for
  v0.0.57. The playground bundle is noyalib-wasm 0.0.57 from npm.

## [0.0.56] - 2026-10-08

### Changed

- Site version bumped to the v0.0.56 release; install snippets, the
  migration pin and the playground example follow; a release note for
  v0.0.56. The playground bundle is noyalib-wasm 0.0.56 from npm.

## [0.0.55] - 2026-10-08

### Changed

- Site version bumped to the v0.0.55 release; install snippets, the
  migration pin and the playground example follow; a release note for
  v0.0.55 that links the security advisories. The playground bundle is
  noyalib-wasm 0.0.55 from npm.

## [0.0.54] - 2026-10-07

### Changed

- Site version bumped to the v0.0.54 release; install snippets, the
  migration pin and the playground example follow; a release note for
  v0.0.54. The playground bundle is noyalib-wasm 0.0.54 from npm.
- The MCP page and the docs describe v0.0.54: the file tools confined to
  a root (`--root`), strict parsing by default (`--profile`), and the
  CLI's `--strict` and atomic writes.

## [0.0.53] - 2026-10-06

### Changed

- Site version bumped to the v0.0.53 release; install snippets, the
  migration pin and the playground example follow; a release note for
  v0.0.53. The playground bundle is noyalib-wasm 0.0.53 from npm.
- The footer reads "© 2026 Sebastien Rousseau", with the name linked
  to https://sebastienrousseau.com/ (`rel="author"`), on every page.
- The site builds with the latest ssg (0.0.66) instead of a pinned
  0.0.56. ssg now copies, minifies and fingerprints the layout scripts
  itself, so the build no longer copies or minifies them; the theme
  bootstrap is inlined from the fingerprinted file the page names.
  Two ssg defects are worked around after the build until they are fixed
  upstream: its fingerprint pass appends `integrity`/`crossorigin` to
  every quoted asset path, including inside JSON-LD and on `<meta>` and
  `<img>` (`scripts/fix-sri-spill.py` strips them where invalid), and
  its JS minifier collapses whitespace inside string literals
  (`scripts/restore-scripts.py` puts the site's scripts back from
  source and recomputes their SHA-384 integrity).
- The search trigger's accessible name now includes the shortcut badge
  it shows ("Search ⌘K" or "Search Ctrl K"), which axe-core 4.14 checks
  under WCAG 2.5.3 Label in Name.

## [0.0.43] - 2026-09-08

### Changed

- Site version bumped to the v0.0.43 release; install snippets, the
  migration pin and the playground example follow; a release note for
  v0.0.43. The playground bundle is noyalib-wasm 0.0.43 from npm.

## [0.0.42] - 2026-09-08

### Changed

- Site version bumped to the v0.0.42 release; install snippets, the
  migration pin and the playground example follow; a release note for
  v0.0.42. The playground bundle is noyalib-wasm 0.0.42 from npm.

## [0.0.41] - 2026-09-07

### Changed

- Site version bumped to the v0.0.41 release; install snippets, the
  migration pin and the playground example follow; a release note for
  v0.0.41. The playground bundle is noyalib-wasm 0.0.41 from npm.
- The pages workflow follows the September GitHub Actions bumps,
  cherry-picked from Dependabot with authorship intact.

## [0.0.40] - 2026-09-07

### Changed

- Site version bumped to the v0.0.40 release; install snippets, the
  migration pin and the playground example follow; a release note for
  v0.0.40. The playground bundle is noyalib-wasm 0.0.40 from npm.

## [0.0.39] - 2026-09-07

### Changed

- Site version bumped to the v0.0.39 release; install snippets, the
  migration pin and the playground example follow; a release note for
  v0.0.39. The playground bundle is noyalib-wasm 0.0.39 from npm.

### Added

- **The site checks its own conformance claim.** `make suite` starts the
  same server the browser gates use, runs every case of the official
  yaml-test-suite through the WebAssembly bundle under `/wasm/` (the
  bytes a visitor's browser downloads), and fails if the result differs
  from the number on the conformance page: 382 of 382, with 24
  multi-document cases outside `parseJson`, which is single-document.
  The suite comes from the noyalib core at the tag `VERSION` names.
- **The playground bundle must be the published package.**
  `make wasm-provenance` fetches
  `@sebastienrousseau/noyalib-wasm` at this release's version, verifies
  the tarball against the hash the npm registry publishes, and fails
  unless the two vendored files are byte-identical to it. Two earlier
  releases vendored local builds while the npm package was broken;
  nothing on the site would have caught that.

## [0.0.38] - 2026-09-06

### Changed

- The conformance page and the home page name and link the official
  yaml-test-suite; the conformance page describes the stream property and
  the ultra-complex fixture. The playground gains a second example, that
  fixture's second document, which projects onto JSON exactly.
- Site version bumped to the v0.0.38 release; install snippets, the
  migration pin and the playground example follow; a release note for
  v0.0.38. The playground bundle is noyalib-wasm 0.0.38 from npm.

## [0.0.37] - 2026-09-06

### Changed

- Site version bumped to the v0.0.37 release; install snippets, the
  migration pin and the playground example follow; a release note for
  v0.0.37. The playground bundle is noyalib-wasm 0.0.37 from npm.

## [0.0.36] - 2026-09-06

### Changed

- Site version bumped to the v0.0.36 release; install snippets, the
  migration pin and the playground example follow; a release note for
  v0.0.36. The playground bundle is noyalib-wasm 0.0.36 from npm.

## [0.0.35] - 2026-09-06

### Changed

- Site version bumped to the v0.0.35 release; install snippets, the
  migration pin and the playground example follow; a release note for
  v0.0.35. The playground bundle is noyalib-wasm 0.0.35 from npm.

### Changed

- The brand from cloudcdn.pro: the rosette mark in the header and as the
  touch icon, the wordmark purple as the accent, the official social image.
- Photograph banners on every page (the askiso set, licensed to the
  maintainer) behind the scrim; the rosette as a signature in the hero.
- A product-led home page: statement band with three pillars, the six-
  product lineup, capability chapters with code proofs, use-case cards,
  a "Ready for 2027" evidence block and the one-line migration.
- Every masthead rewritten in a short declarative register; the family
  page carries a tech-specs table; the readability band widened to
  ease 55 to 85 for that register.
- The search trigger aligns with the content column on wide screens.

## [0.0.34] - 2026-09-05

### Changed

- Site version bumped to the v0.0.34 release; install snippets, the
  migration pin and the playground example follow. The playground bundle
  is the published noyalib-wasm 0.0.34 npm package.
- Release note for v0.0.34.

### Changed

- Rebuilt on the ssg configuration file and a curated theme: a base layout
  with a strict content security policy and structured data, a five-category
  navigation with one action, a six-column footer, a metrics band and a
  consistent masthead on every page.
- Seventeen pages written from the repositories' own documents: solutions,
  migration, playground, developer docs, ecosystem, MCP, conformance,
  security, FAQ, about, news, contact, legal and the 404.
- The playground runs the published noyalib-wasm bundle in the page, with
  YAML to JSON and back.
- No third-party requests: the Google Fonts and animation stylesheets are
  gone, the design uses the system font stack.
- Real quality gates on every push and deploy: readability, search metadata,
  sitemap, internal links, WCAG 2.2 AA with axe-core in every theme
  combination, reflow, focus order, terminal swap and the browser console.
- Agent discovery: agents.txt, mcp.json and ai-plugin.json at the root.
- RSS, Atom and JSON feeds, a news sitemap, and NewsArticle and FAQPage
  structured data read back from the built pages.

### Fixed

- The previous site's addresses (getting-started, suite, rust-ecosystem,
  benchmarks, use-cases, tags) forward to their new pages instead of 404.
- The old deploy workflow, which uploaded a directory that no longer
  exists, is removed; the Website workflow is the only deploy.

### Removed

- The tag pages that leaked other projects' tags, the hand-patched build
  script, the root index.html with noyalib.github.io canonicals, and the
  quality-gate workflow that installed tools it never ran.

## [0.0.33] - 2026-09-05

### Changed

- Site version bumped to the v0.0.33 release; the demo switched to the real
  engine through `parseJson`.
