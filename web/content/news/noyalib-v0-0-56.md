---
name: "noyalib"
short_name: "noyalib"
theme_color: "#ffffff"
title: "noyalib v0.0.56: no value too deep to drop"
description: "Release notes for noyalib v0.0.56: a nesting ceiling on every path, early max_events refusal, the MCP npm wrapper, and CVE requests for the advisories."
keywords: "noyalib v0.0.56, yaml nesting limit, max_events, serde_yaml duplicate field, noyalib-mcp npx, cve"
author: "Sebastien Rousseau"
date: "2026-10-08"
news_publication_date: "2026-10-08"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "weekly"
copyright_year: "2026"
banner: "rosette"
banner_alt: "The noyalib rosette mark on a dark ground."
eyebrow: "Release · October 2026"
headline: "noyalib v0.0.56"
lead: "This release closes the last open items of the v0.0.54 security audit and ships the MCP server on npm."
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

## What changed

v0.0.55 fixed every finding of the audit. A few hardening items were
left open because the obvious fix would have broken the public API.
This release closes them without that break.

## Fixed

- **No value too deep to drop.** Dropping, cloning, printing or
  serializing a value recurses once per level. Nesting is now capped at
  256 levels on every path, even when `max_depth` is raised, and a value
  read from another serde format stops there too, so none of those
  operations can overflow a small thread stack.
- **`max_events` holds before buffering.** A key inside a flow mapping
  may be any length, so the scanner used to tokenise a long one whole
  before the event budget could refuse it. It now stops as soon as the
  backlog proves the document is over budget.
- **The serde_yaml shim matches upstream on repeated struct fields.** It
  now refuses ``duplicate field `k` `` as serde_yaml 0.9 does.
- **The MCP server is on npm.** `npx @sebastienrousseau/noyalib-mcp`
  downloads the binary for your platform and runs it only if its
  checksum matches the one published with the package.

## Security advisories

The fourteen advisories published for noyalib, noyalib-mcp,
noyalib-wasm and noya-cli have CVE requests filed with GitHub. Each
advisory page shows its CVE once it is assigned.

## Upgrading

Bump every noyalib crate you use to `0.0.56`. Input nested deeper than
256 levels is now refused whatever `max_depth` says, and the serde_yaml
shim refuses documents that repeat a struct field. The VS Code
extension needs VS Code 1.91 or later.
