---
name: "noyalib"
short_name: "noyalib"
theme_color: "#ffffff"
title: "noyalib v0.0.42: the editor extension ships"
description: "Release notes for noyalib v0.0.42: the VS Code extension is bundled, carries an icon and a licence, and the release can now publish it to the Marketplace."
keywords: "noyalib v0.0.42, vs code yaml extension, noyalib lsp, yaml language server"
author: "Sebastien Rousseau"
date: "2026-09-08"
news_publication_date: "2026-09-08"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "weekly"
copyright_year: "2026"
banner: "rosette"
banner_alt: "The noyalib rosette mark on a dark ground."
eyebrow: "Release · 8 September 2026"
headline: "noyalib v0.0.42"
lead: "The VS Code extension was built on every push and then went nowhere. It now has a path to the Marketplace."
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

The language server has shipped a VS Code extension for several
releases. It was built on every push and uploaded as a build artefact,
which meant anyone who wanted it had to find a CI run, download a file
and install it by hand. Nothing ever published it. A Marketplace token
on its own would not have helped, because no step existed to use one.

## Fixed

- **The release can publish it.** A job in the language server's
  release workflow builds the extension on a tag, refuses to publish
  when the manifest and the tag disagree about the version, and
  tolerates a version already on the Marketplace so a re-run is safe.
- **The extension is bundled.** It shipped its whole dependency tree:
  322 files, 465 KB. It is now 9 files and 121 KB.
- **It has a licence the packager can see.** The repository carries
  `LICENSE-APACHE` and `LICENSE-MIT`, but the packaging tool only looks
  for `LICENSE`, `LICENSE.md` or `LICENSE.txt`, so the listing would
  have shown no licence at all.
- **It has an icon**, rather than a grey placeholder.

Nothing in the library changed. Every crate moves to 0.0.42 so the
family stays on one version.

## Installing it today

Until the listing goes live, the language server is one command away:

```sh
cargo install noyalib-lsp --locked
```

and the packaged extension is attached to every CI run.

## Upgrading

Bump every noyalib crate you use to `0.0.42`. No public API changed
shape.
