---
name: "noyalib"
short_name: "noyalib"
theme_color: "#ffffff"
title: "noyalib v0.0.38 — every dependency pinned, on every workflow"
description: "Release notes for noyalib v0.0.38: no unpinned npm command left in any workflow, registry probes verify tarballs by hash, and a fixture that uses most of YAML."
keywords: "noyalib v0.0.38, noyalib release notes, scorecard pinned dependencies, npm ci lockfile, branch protection"
author: "Sebastien Rousseau"
date: "2026-09-06"
news_publication_date: "2026-09-06"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "weekly"
copyright_year: "2026"
banner: "rosette"
banner_alt: "The noyalib rosette mark on a dark ground."
eyebrow: "Release · 6 September 2026"
headline: "noyalib v0.0.38"
lead: "The last unpinned commands leave the family's workflows. Registry probes now verify what they fetch by hash, and every satellite's main branch is protected the way the core's is."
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

v0.0.38 answers the open OpenSSF Scorecard findings across the family.
No library code changed; every crate moves together so that `=0.0.38`
names one known set.

## Fixed

- **No more `npm install` in any workflow.** The core's registry drift
  net fetches the exact declared version of each npm package, verifies
  the tarball against the sha512 the registry publishes, unpacks it by
  hand and checks that the package carries every file its entry module
  imports. The wasm and MCP releases assert the runner's npm supports
  OIDC trusted publishing instead of upgrading it. The VS Code
  extension builds with `npm ci` from a committed lockfile.
- **Satellite branch protection matches the core**: strict status
  checks, signed commits, code-owner review, conversation resolution,
  admins included.

## Also

- **An ultra-complex fixture through every crate.** A two-document
  configuration with anchors and merge keys at two depths, explicit tags
  including `!!pairs`, literal and folded block scalars and a sequence as
  a mapping key parses to exactly its expected JSON in the core, the CLI,
  the language server, the MCP server, the serde-yaml shim and the
  WebAssembly package; it is the [playground](/playground/)'s second
  example. Running it through `noyafmt` found three formatter defects
  around explicit keys and lone properties, fixed in the core.
- **Two diagnostics that name the mistake.** `!!!int` is refused with
  "did you mean `!!int`?", and an alias that names an anchor from an
  earlier document says where that anchor is defined and that anchors do
  not cross `---`.

## Upgrading

Bump every noyalib crate you use to `0.0.38`. Nothing else changes.
