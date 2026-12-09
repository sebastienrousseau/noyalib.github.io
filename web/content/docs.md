---
name: "noyalib"
short_name: "noyalib"
theme_color: "#ffffff"
title: "Developer docs — install and use noyalib"
description: "Install the library, the CLI, the language server, the MCP server and the WebAssembly build, with a ten-line example for each and links to the reference."
keywords: "noyalib docs, noyalib install, noyafmt, noyavalidate, noyalib-lsp setup, noyalib-mcp setup, noyalib-wasm npm, rust yaml example"
author: "Sebastien Rousseau"
date: "2026-09-05"
news_publication_date: "2026-09-05"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "weekly"
copyright_year: "2026"
nav_docs: "true"
banner: "datagrid-purple"
banner_alt: "Lines of code and data rendered as a violet grid."
eyebrow: "Developer docs"
headline: "Ten lines to your first parse."
lead: "Every product, what it needs, and how it fits your project, your build, your editor and your assistant."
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

## Install the library

```toml
[dependencies]
noyalib = "0.0.65"
```

noyalib needs Rust 1.86 or newer and builds on every tier-1 platform. With
`default-features = false` and the `std` feature it drops to five runtime
dependencies; without `std` it builds for `no_std` targets with `alloc`.

## Read and write

```rust
use noyalib::{from_str, to_string, Value};

let value: Value = from_str("name: api\nports: [8080, 8443]\n")?;
assert_eq!(value["ports"][1], Value::from(8443));

let text = to_string(&value)?;
```

For typed data, derive `serde::Deserialize` on a struct and call the same
`from_str`. `from_str_strict` adds typo detection: an unknown field is an
error that names the closest known one. `load_all` reads a multi-document
stream, and `Spanned<T>` records where each value came from.

The [user guide](https://sebastienrousseau.github.io/noyalib/manual/) walks
through every feature. The [API reference](https://docs.rs/noyalib) is on
docs.rs.

## Edit without losing anything

```rust
use noyalib::cst::parse_document;

let mut doc = parse_document("# release\nversion: 0.0.41\n")?;
doc.set("version", "0.0.63")?;
assert_eq!(doc.to_string(), "# release\nversion: 0.0.63\n");
```

The lossless tree keeps comments, blank lines and indentation. It can rename
a key, move an item, add an entry in the file's own style, and replace an
alias with the anchored content. This is the API behind the editor and the
MCP server.

<h2 id="cli">Format and validate on the command line</h2>

```bash
cargo install noya-cli --locked
noyafmt --check config/
noyavalidate deploy.yaml --schema schema.json
```

Both binaries exit non-zero on a problem, so a broken manifest fails the
build. `noyavalidate --strict` also rejects duplicate keys and odd
indentation. `noyafmt --write` and `noyavalidate --fix` replace a file in
one step, so an interrupted run never leaves it half written. Signed tarballs for Linux, macOS and Windows are attached to every
[release](https://github.com/sebastienrousseau/noya-cli/releases), and
`ghcr.io/sebastienrousseau/noya-cli` runs them in a container. Homebrew,
Scoop and the AUR carry the same binaries.

<h2 id="lsp">Get diagnostics in your editor</h2>

```bash
cargo install noyalib-lsp --locked
```

Point your editor at the `noyalib-lsp` binary. The
[editor guide](https://sebastienrousseau.github.io/noyalib-lsp/manual/) has
the settings for VS Code, Zed and Neovim. You get parse errors as you type,
formatting on save, and the description from a JSON Schema when you hover a
key. Multi-document files are understood.

<h2 id="mcp">Give an AI agent safe YAML edits</h2>

```bash
npx @sebastienrousseau/noyalib-mcp
```

No Rust toolchain is needed; the wrapper downloads the signed binary for your
platform. Add it to your client's server list and the assistant gains six
tools: read, set and multi-document set on files, and parse, edit and
validate on text it sends. The [MCP page](/mcp/) has the client
configurations.

<h2 id="wasm">Parse in the browser</h2>

```bash
npm install @sebastienrousseau/noyalib-wasm
```

```js
import init, { parseJson, stringify } from "@sebastienrousseau/noyalib-wasm";
await init();
const data = parseJson("name: api\nport: 8080\n");
const yaml = stringify(data);
```

`parseJson` returns plain JSON data; `parse` keeps custom tags. There are
also `validateJson`, `getPath`, `merge` and a lossless `WasmDocument`. The
[playground](/playground/) runs this bundle.

## Where next

- [The manual](https://sebastienrousseau.github.io/noyalib/manual/) for every feature in order.
- [Frequently asked questions](/faq/) for the short answers.
- [Conformance evidence](/conformance/) for what is measured on every change.
