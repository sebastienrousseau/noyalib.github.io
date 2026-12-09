---
name: "noyalib"
short_name: "noyalib"
theme_color: "#ffffff"
title: "Solutions — what noyalib does for each kind of YAML work"
description: "Read YAML into Rust structs, replace serde_yaml without source changes, format and validate in CI, edit in your editor or by an agent, parse in the browser."
keywords: "yaml rust solutions, serde yaml replacement, yaml formatter, yaml validator json schema, yaml language server, yaml mcp server, yaml webassembly"
author: "Sebastien Rousseau"
date: "2026-09-05"
news_publication_date: "2026-09-05"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "weekly"
copyright_year: "2026"
nav_solutions: "true"
banner: "getty-images-f9bcOaV5zbU"
banner_alt: "Looking up between financial district towers against a clear sky."
eyebrow: "Solutions"
headline: "Whatever you do with YAML. Done right."
lead: "Six ways to reach one parser, each aimed at a job people actually have."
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

## Read and write YAML in Rust

**Typed, fast, strict.** `from_str` reads a document into a struct through
serde, and `to_string` writes it back. It handles anchors, merge keys,
block scalars, custom tags and multi-document streams, and strict mode
names the field you probably meant.

Faster than every other pure-Rust YAML crate on every fixture measured.
The [benchmarks](https://github.com/sebastienrousseau/noyalib/blob/main/docs/BENCHMARKS.md)
name the host, the toolchain and the command.

[Read the developer docs](/docs/).

## Replace serde_yaml without touching your source

**One line, no source changes.** `serde_yaml` was archived in 2024.
`noyalib-serde-yaml` keeps its API, its error text and its behaviour.
Rename the package in Cargo.toml and you are done.

[See the one-line migration](/migration/).

## Format and validate in your build

**Fail the build, not the deploy.** `noyafmt` formats a tree in place, or
checks it and exits non-zero. `noyavalidate` checks a document against a
JSON Schema and fixes what it safely can. Signed binaries, a container, and
Homebrew, Scoop and AUR.

[Set up the command line](/docs/#cli).

## See problems in your editor

**Diagnostics as you type.** `noyalib-lsp` works with VS Code, Zed, Neovim
and any other client. It reports parse errors while you write, formats on
save and shows schema descriptions on hover.

[Configure your editor](/docs/#lsp).

## Let an AI agent edit YAML safely

**Byte-faithful edits.** `noyalib-mcp` gives an assistant three tools: read
a value, set it, update a document in a stream. Every write goes through the
lossless tree, so only the edited line changes and every comment stays.

[Set up the agent tooling](/mcp/).

## Parse in the browser or at the edge

**The same parser, in the tab.** `noyalib-wasm` parses, serialises,
validates and reads paths with no server and no network. The
[playground](/playground/) is this package, unchanged.

[Try it in the browser](/playground/).
