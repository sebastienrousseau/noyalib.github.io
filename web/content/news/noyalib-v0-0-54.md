---
name: "noyalib"
short_name: "noyalib"
theme_color: "#ffffff"
title: "noyalib v0.0.54: safer defaults for untrusted input"
description: "Release notes for noyalib v0.0.54: bounded readers, an MCP server confined to one directory and strict by default, and atomic writes in the CLI."
keywords: "noyalib v0.0.54, mcp root confinement, strict yaml profile, duplicate keys, atomic write, from_reader limit"
author: "Sebastien Rousseau"
date: "2026-10-07"
news_publication_date: "2026-10-07"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "weekly"
copyright_year: "2026"
banner: "rosette"
banner_alt: "The noyalib rosette mark on a dark ground."
eyebrow: "Release · October 2026"
headline: "noyalib v0.0.54"
lead: "This release follows up the v0.0.53 budget fix. Every way into the family that reads input it did not write now treats that input as untrusted."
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

v0.0.53 made the streaming deserializer honour every parser budget. An
audit of the rest of the family looked for other places where input from
outside could reach further than it should. It found three, and this
release closes all of them.

## Changed

- **Readers stop at the size limit.** `from_reader` and its variants used
  to read the whole source into memory before checking
  `max_document_length`. They now stop one byte past the limit, so an
  endless or hostile stream fails fast instead of filling memory.
- **The MCP server stays in one directory.** Its file tools resolve every
  path against a root, the working directory or `--root`, and refuse
  anything outside it. A symbolic link that points out counts as out.
- **The MCP server parses strictly.** `noyalib_parse` and
  `noyalib_validate` use the strict YAML 1.2 profile by default. A
  duplicate key is an error, not a silent overwrite.
- **The CLI writes in one step.** `noyafmt --write` and
  `noyavalidate --fix` write to a temporary file and rename it over the
  original, keeping its permissions. `noyavalidate --strict` is new.
- **Release pages follow one shape.** Every release in the family now
  opens with written highlights, then the merged changes and a checksum
  for every file.

## Upgrading

Bump every noyalib crate you use to `0.0.54`. The library's API is
unchanged. Two MCP changes can refuse what was accepted before. If a
client edits files outside the server's working directory, start it with
`--root`. If a client relies on duplicate keys or YAML 1.1 booleans, start
it with `--profile standard`.
