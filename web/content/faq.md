---
name: "noyalib"
short_name: "noyalib"
theme_color: "#ffffff"
title: "Frequently asked questions — noyalib"
description: "Short answers about noyalib: how it compares with serde_yaml and its forks, what it does with comments, tags and YAML 1.1, and how fast it is."
keywords: "noyalib faq, serde_yaml vs noyalib, yaml comments rust, yaml 1.1 norway problem, yaml custom tags rust"
author: "Sebastien Rousseau"
date: "2026-09-05"
news_publication_date: "2026-09-05"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "weekly"
copyright_year: "2026"
nav_faq: "true"
banner: "mesh-dark"
banner_alt: "A soft gradient in the brand's blues and purples."
eyebrow: "Questions"
headline: "Frequently asked questions"
lead: "The short answers. Each links to the longer one where there is more to say."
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

## Choosing it

### Is noyalib a drop-in replacement for serde_yaml?

Yes, through `noyalib-serde-yaml`. Rename the package in Cargo.toml and keep
every call site. The [migration page](/migration/) shows the one line and the
three behaviours that differ.

### How is it different from the serde_yaml forks?

The forks kept the original code and its gaps. noyalib was written from the
specification and passes all 406 official test cases with no skips. It has
no unsafe code, documented limits for untrusted input, a lossless editor and
a language server, an MCP server and a WebAssembly build that share the
parser.

### How fast is it?

Faster than every other pure-Rust YAML crate on every deserialise fixture
measured, by 1.1 to 2 times, and 3 to 4 times faster at serialising than the
closest maintained fork. The
[benchmarks](https://github.com/sebastienrousseau/noyalib/blob/main/docs/BENCHMARKS.md)
disclose the host, toolchain and command.

### What does it need?

Rust 1.86 or newer. It builds on Linux, macOS and Windows, and for `no_std`
targets with an allocator. The default profile has eight runtime
dependencies; the minimal profile has five.

## Using it

### Does it keep comments?

Through the lossless editor, yes: `cst::Document` reproduces the source byte
for byte and rewrites only what you change. Through the typed API, no. The
YAML data model has no comments, so no library can round-trip them through a
struct.

### What happens to custom tags?

They are kept. `from_str::<Value>` returns a tagged value with the tag name
and the payload. A typed deserialise ignores the tag, and `untag` strips
every tag for a plain JSON view. The WebAssembly `parseJson` does the same.

### Does it handle the Norway problem?

By default `no` is a string, as YAML 1.2 requires. A YAML 1.1 preset turns
on the old rules for booleans, octal numbers and sexagesimal values when a
legacy file needs them.

### Can it read several documents from one file?

Yes. `load_all` returns every document in a stream, and the parallel parser
splits large streams across threads. The language server and the CLI
understand multi-document files too.

## Trusting it

### Is it safe on untrusted input?

That is the design goal. Nesting depth, alias count, node count and input
size are capped by default, and each cap is an error rather than a crash.
There is no unsafe code, and fuzzing and Miri run on every change. The
[security page](/security/) has the details.

### Who maintains it?

Sebastien Rousseau, with contributors. The six crates release together at
one version. The [about page](/about/) says more, and the
[governance document](https://github.com/sebastienrousseau/noyalib/blob/main/GOVERNANCE.md)
says how decisions are made.

### What licence is it under?

Apache-2.0 or MIT, at your option, for every crate.
