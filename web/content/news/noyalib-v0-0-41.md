---
name: "noyalib"
short_name: "noyalib"
theme_color: "#ffffff"
title: "noyalib v0.0.41: dependency bumps and a look back"
description: "Release notes for noyalib v0.0.41: the September GitHub Actions bumps across the family, and a look at the three defects the corpus tests caught in v0.0.40."
keywords: "noyalib v0.0.41, yaml formatter correctness, yaml serialiser tags, dependency updates"
author: "Sebastien Rousseau"
date: "2026-09-07"
news_publication_date: "2026-09-07"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "weekly"
copyright_year: "2026"
banner: "rosette"
banner_alt: "The noyalib rosette mark on a dark ground."
eyebrow: "Release · 7 September 2026"
headline: "noyalib v0.0.41"
lead: "A routine dependency release, and a good moment to say what the previous one actually fixed."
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

v0.0.41 carries the September GitHub Actions updates across all seven
repositories, cherry-picked from Dependabot with authorship intact so
the family moves together rather than drifting one repository at a
time. No library code changed.

## What v0.0.40 fixed, and how

The previous release began as a version bump and became a correctness
release, because a coverage gate refused to pass. Closing that gap
meant running a corpus of twenty hand-written edge-case documents
through every entry point instead of only the parser. Three defects
came out of it, and each one silently changed what a document meant:

- **A mapping used as an explicit key was torn apart.** The lines under
  `? a: 1` were written at the outer indent, so they became entries of
  the surrounding mapping, and the value bound to that key was dropped.
- **A keep-chomped block scalar grew.** A block scalar's token carries
  the indentation of the line after it, so the formatter ended a line
  holding nothing but spaces. A `|+` scalar counts a blank line as
  content, so the value gained a newline every time the file was
  formatted.
- **A tag introduced by `%TAG` did not survive being written out.** It
  is held as a bare URI, and the serialiser wrote it as it stood, so
  reading the output back gave a plain scalar and the tag was gone.

All three are fixed. More usefully, the corpus now runs on every push:
every document that parses must survive the formatter and the
serialiser and come back as the same value, and the parallel and
streaming readers must agree with the batch loader on all 351 files of
the official test suite.

A test suite that only asks "does it parse" will not find any of this.

## Upgrading

Bump every noyalib crate you use to `0.0.41`.
