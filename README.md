<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# noyalib.com

The website for [noyalib](https://github.com/sebastienrousseau/noyalib), the
YAML 1.2 library for Rust, and its five companion crates. Built with
[ssg](https://crates.io/crates/ssg), served from Cloudflare Workers static
assets at <https://noyalib.com>.

## Build

```bash
mise install        # ssg, at the version mise.toml and CI pin
make web            # web/public
make serve          # http://127.0.0.1:8899
```

`make web` runs ssg over `web/content` with the `web/_layouts` theme, then
finishes the site: minified stylesheets, the vendored WebAssembly bundle for
the playground, inlined theme bootstrap allowed by hash, FAQ and article
structured data, the sitemap, the news sitemap, the agent manifests at the
root, the 404 page and the release stamp from `VERSION`.

## Gates

Every check the deploy runs, against the build:

```bash
npm ci --ignore-scripts   # browser-check tooling, from package-lock.json
make gates
```

| Gate | What it refuses |
|---|---|
| `readability` | A page outside Flesch ease 55 to 75 or grade 5 to 9 |
| `seo` | A title over 60 or under 15 characters, a description over 160 or under 70, a missing canonical, a missing image alt, a duplicate title |
| `sitemap-check` | A built page missing from the sitemap, or a noindex page listed in it |
| `links` | Any internal reference that does not resolve in the build |
| `a11y-axe` | Any WCAG 2.2 AA failure axe-core finds in a real browser, in every theme combination |
| `reflow` | Horizontal overflow at phone widths |
| `focus-order` | A tab order that disagrees with what is painted |
| `terminal-swap` | Layout shift when a shell block becomes a terminal |
| `web-console` | Any browser console error or warning |
| ssg accessibility report | Any issue the generator's own WCAG pass reports |

The browser checks skip when Chrome or puppeteer is absent; CI sets
`NOYALIB_REQUIRE_BROWSER` so they fail there instead.

## Layout

```
web/ssg.toml          site configuration
web/content/          one Markdown file per page; news/ for release notes
web/_layouts/         the "syntax" theme from ssg-themes.github.io, byte for byte:
                      base, header, footer, index, page, playground, 404,
                      styles.css (tokens, light/dark/P3, AAA) and the scripts
web/site-keys.toml    the brand front matter every page carries (the theme
                      names no product); scripts/site-keys.py --write syncs it
web/static/           the site's own images and logo, copied into the build
web/wasm/             the published noyalib-wasm bundle the playground runs,
                      and examples.json for its two example buttons
web/tests/            browser checks (puppeteer + axe-core)
scripts/              build finishing steps and the text gates
VERSION               the noyalib release the site names
```

## Releasing

When the crates release, bump `VERSION`, re-vendor `web/wasm/` from the
matching npm package (see `web/wasm/README.md`), add a release note under
`web/content/news/`, and merge. Every gate runs on the pull request; the
merge deploys the `noyalib-site` Worker (`deploy-cloudflare.yml`), and feat/**
pushes deploy a preview to noyalib-site-preview.team-rousseau-account.workers.dev.

## Licence

Apache-2.0 or MIT, at your option. The layouts in `web/_layouts/` are the
syntax theme, MIT, from ssg-themes.github.io.
