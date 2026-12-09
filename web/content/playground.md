---
name: "noyalib"
short_name: "noyalib"
theme_color: "#ffffff"
title: "Playground — run the YAML parser in your browser"
description: "Paste YAML and see the JSON the parser produces, then turn it back. The published noyalib-wasm bundle runs inside your tab; nothing is uploaded."
keywords: "yaml to json online, yaml parser online, yaml playground, yaml validator browser, noyalib wasm"
author: "Sebastien Rousseau"
date: "2026-09-05"
news_publication_date: "2026-09-05"
layout: "playground"
language: "en-GB"
schema: "page"
changefreq: "weekly"
copyright_year: "2026"
nav_playground: "true"
banner: "getty-images-dqHskSJDfe4"
banner_alt: "Lines of code and data rendered as a grid."
eyebrow: "noyalib-wasm"
headline: "The parser. In your browser."
lead: "The published WebAssembly build, unchanged, running in this tab. Paste a document. See exactly what the library sees. Nothing leaves your machine."
logo: "/images/mark-96.webp"
favicon: "https://cloudcdn.pro/noyalib/v1/favicon.ico"
touch_icon: "https://cloudcdn.pro/noyalib/v1/icons/180x180.png"
social_image: "https://noyalib.com/images/social-card.png"
image_origin: "https://cloudcdn.pro"
org_description: "Open-source YAML 1.2 tooling for Rust: a parser and serialiser with serde integration, a drop-in serde_yaml replacement, a CLI, a language server, an MCP server and a WebAssembly build."
repo_url: "https://github.com/sebastienrousseau/noyalib"
package_url: "https://crates.io/crates/noyalib"
api_url: "https://docs.rs/noyalib"
manual_url: "https://sebastienrousseau.github.io/noyalib/manual/"
owner: "Sebastien Rousseau"
owner_url: "https://sebastienrousseau.com/"
release: "NOYALIB_RELEASE"
licence: "Apache-2.0 or MIT"
legal_note: "YAML is a specification of the YAML project. noyalib is an independent open-source project."
assurance_data_title: "Your YAML never leaves your machine."
assurance_data: "The library, the command line and the editor tools run locally, and the browser playground runs inside your tab. There is no noyalib-operated service that could receive a document."
assurance_input_title: "Built to be handed untrusted input."
assurance_input: "No unsafe code, bounded nesting, alias budgets and size limits by default, and fuzzing and Miri on every change."
assurance_licence_title: "Open source, permissively licensed."
assurance_licence: "Apache-2.0 or MIT, at your option, with no account, API key or licence server."
playground_engine: "wasm/noyalib_wasm.js"
playground_examples: "wasm/examples.json"
playground_engine_name: "noyalib-wasm"
playground_format: "YAML"
foot_link_1_label: "MCP server"
foot_link_1_url: "/mcp/"
foot_link_2_label: "Governance"
foot_link_2_url: "https://github.com/sebastienrousseau/noyalib/blob/main/GOVERNANCE.md"
foot_link_3_label: "Contributing"
foot_link_3_url: "https://github.com/sebastienrousseau/noyalib/blob/main/CONTRIBUTING.md"
foot_link_4_label: "Security policy"
foot_link_4_url: "https://github.com/sebastienrousseau/noyalib/blob/main/SECURITY.md"
foot_link_5_label: "OpenSSF Best Practices"
foot_link_5_url: "https://www.bestpractices.dev/projects/13057"
---

## What you are looking at

The engine on this page is the `@sebastienrousseau/noyalib-wasm` package from
npm, at the release named in the footer. It is the same parser the Rust
library, the command line, the editor and the AI agent use. Nothing you paste
leaves your browser.

"Convert to JSON" calls `parseJson`, which strips custom tags and returns
plain data, exactly what the official test suite expects. "Back to YAML"
calls `stringify` on the result. Comments and anchors are not part of the
data model, so they do not survive the round trip; the lossless editor in the
library is the tool for that.

## Things to try

- Paste a document with an anchor and a merge key, and watch the alias
  resolve.
- Write `0x2A`, `1.23e-4` and `no`, and see which are numbers and which are
  strings under YAML 1.2.
- Leave a key with no value and see it come back as `null`.
- Paste something invalid, such as an unclosed flow sequence, and read the
  error.

## Use it in your own page

```bash
npm install @sebastienrousseau/noyalib-wasm
```

```js
import init, { parseJson } from "@sebastienrousseau/noyalib-wasm";
await init();
console.log(parseJson("greeting: hello\n"));
```

The [developer docs](/docs/#wasm) cover the rest of the API.
