---
name: "noyalib"
short_name: "noyalib"
theme_color: "#ffffff"
title: "About — who builds noyalib and why"
description: "noyalib is built by Sebastien Rousseau with contributors. Why it exists, how it is run, and what it will and will not do."
keywords: "about noyalib, sebastien rousseau, noyalib maintainer, noyalib governance"
author: "Sebastien Rousseau"
date: "2026-09-05"
news_publication_date: "2026-09-05"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "weekly"
copyright_year: "2026"
nav_about: "true"
banner: "francais-a-londres-b07tX5xgZ5U-unsplash"
banner_alt: "The Royal Exchange in the City of London, seen from the street."
eyebrow: "About"
headline: "Who builds noyalib"
lead: "One maintainer, contributors, and a rule that every crate ships together."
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

## Why it exists

In March 2024 the crate most Rust projects used to read YAML was archived.
Thousands of builds kept depending on it, and the forks that appeared kept
its code and its gaps. noyalib started from the specification instead. The
goal was a parser that passes the official test suite with no skips, has no
unsafe code, and can be handed untrusted input without a crash.

The second goal was reach. A parser is only useful where people meet YAML,
and that is the editor, the build, the browser and, increasingly, an AI
agent. So the same parser ships as a language server, a command line, a
WebAssembly module and an MCP server, all at one version.

## Who

noyalib is maintained by [Sebastien Rousseau](https://sebastienrousseau.com/),
who also maintains a family of Rust crates and the
[AskISO](https://askiso.io/) ISO 20022 toolchain. Contributors are credited
in each release and in the repository history.

## How it is run

Decisions are made in the open on GitHub. The
[governance document](https://github.com/sebastienrousseau/noyalib/blob/main/GOVERNANCE.md)
says who can merge and how a disagreement is settled. The
[contributing guide](https://github.com/sebastienrousseau/noyalib/blob/main/CONTRIBUTING.md)
says what a pull request needs. Every commit is signed, every release is
signed and attested, and every gate that guards a release is in the
repository where anyone can read it.

Releases move by one patch number at a time, and all six crates move
together. There is no roadmap to a 1.0 that would let the version number say
more than the test suite does.

## What it will not do

noyalib does not round-trip comments through a typed struct, because the
YAML data model has no comments. It does not silently accept a document that
breaks a limit. It does not phone home, from the library, the tools or this
website. When another tool fits a job better, the
[README](https://github.com/sebastienrousseau/noyalib#when-not-to-use-noyalib)
says so.

## Get in touch

Questions go to [Discussions](https://github.com/sebastienrousseau/noyalib/discussions),
bugs to the issue tracker of the crate concerned, and security reports to
the private channel in the
[security policy](https://github.com/sebastienrousseau/noyalib/blob/main/SECURITY.md).
The [contact page](/contact/) lists all three.
