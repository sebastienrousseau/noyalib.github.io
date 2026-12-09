---
name: "noyalib"
short_name: "noyalib"
theme_color: "#ffffff"
title: "noyalib v0.0.53: green on Rust 1.99"
description: "Release notes for noyalib v0.0.53: every parser budget now applies to typed targets (GHSA-4xcc-23fx-w2wj), and the family stays green on Rust 1.99."
keywords: "noyalib v0.0.53, parser budgets, streaming deserializer, GHSA-4xcc-23fx-w2wj, rust 1.99, clippy assert_is_empty, rustdoc module docs, jsonschema 0.58"
author: "Sebastien Rousseau"
date: "2026-10-06"
news_publication_date: "2026-10-06"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "weekly"
copyright_year: "2026"
banner: "rosette"
banner_alt: "The noyalib rosette mark on a dark ground."
eyebrow: "Release · 6 October 2026"
headline: "noyalib v0.0.53"
lead: "The streaming deserializer now charges every parser budget for typed targets. Rust 1.99 reached stable between releases and brought two new checks; every crate in the family passes them."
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

Rust 1.99 landed on the stable channel after v0.0.52 shipped. The
family's gates run clippy with the pedantic set and rustdoc in strict
mode, so two additions in that toolchain turned the core red: a lint
on bare `is_empty` assertions, and a change in how rustdoc resolves
links in module docs that were split across two files. This release
keeps every crate green under both and refreshes the dependency set.
It also closes a gap in how the parser budgets were applied.

## Fixed

- **Every parser budget now applies to typed targets.** A struct
  target with a default-shaped configuration is served by the
  streaming deserializer, and that path never read `max_events`,
  `max_nodes`, `max_total_scalar_bytes`, `max_merge_keys` or the alias
  ratio. Tightening them changed nothing for `from_str::<T>`, while the
  `Value` loaders honoured them. One charge point now mirrors the
  loaders, and nine cross-path parity tests pin the two paths to the
  same breach on the same input. The default document-length, depth
  and alias caps were always enforced on every path, so no input was
  unbounded; the gap affected callers who had tightened the other
  budgets against hostile input. Tracked as
  [GHSA-4xcc-23fx-w2wj](https://github.com/sebastienrousseau/noyalib/security/advisories/GHSA-4xcc-23fx-w2wj),
  severity low.

## Added

- **A complexity baseline.** Clippy measures lines per function and
  cognitive complexity against a committed list of the functions over
  a ceiling today; a CI job fails when one joins the list or grows,
  and the list may only shrink.

## Changed

- **Dependencies refreshed.** The core moves to jsonschema 0.58,
  smallvec 1.16.2 and rustix 1.1.5, the CI actions move to current
  pins, and the cargo-vet exemptions are regenerated to match.
- **Module docs in one place.** The `cst` and `fmt` module docs lived
  half on the `pub mod` line and half in the module file. rustdoc 1.99
  merges those and resolves every link in the crate root, so three
  links were reported as redundant with no location to point at. Each
  module now carries its own docs, and the links resolve where they
  are written.
- **Assertions say what they expected.** Every bare `is_empty`
  assertion in the test suites now prints the value it found, which is
  what the new clippy lint asks for and a better failure message
  anyway.

## Upgrading

Bump every noyalib crate you use to `0.0.53`. No public API changed
shape; the API-breakage check against v0.0.52 passes.
