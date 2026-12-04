<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/faber-hero-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="assets/faber-hero-light.svg" />
  <img alt="Faber — Written by models, read by people" src="assets/faber-hero-light.svg" width="100%" />
</picture>

<p><strong>A programming language designed to be written by language models and read by people — compiling one uniform source to CPUs, GPUs, and host languages.</strong></p>

<p>
  <a href="https://faberlang.github.io/proof/papers/00-introducing-faber.pdf"><img alt="Paper 00: Introducing Faber (PDF)" src="https://img.shields.io/badge/paper-Introducing%20Faber%20(PDF)-1f4e79?style=flat-square" /></a>
  <a href="https://github.com/faberlang/releases/releases/latest"><img alt="Latest Release" src="https://img.shields.io/github/v/release/faberlang/releases?style=flat-square&label=release&color=c48a3a" /></a>
  <a href="https://faberlang.dev"><img alt="Docs" src="https://img.shields.io/badge/docs-faberlang.dev-0284c7?style=flat-square" /></a>
  <a href="https://faberlang.dev/llms.txt"><img alt="llms.txt" src="https://img.shields.io/badge/agents-llms.txt-6366f1?style=flat-square" /></a>
  <a href="https://github.com/faberlang/faber"><img alt="License: MIT OR Apache-2.0" src="https://img.shields.io/badge/license-MIT%20%2F%20Apache--2.0-334155?style=flat-square" /></a>
</p>

<p>
  <a href="https://faberlang.github.io/proof/papers/00-introducing-faber.pdf"><strong>Paper 00 (PDF)</strong></a> ·
  <a href="#install"><strong>Install</strong></a> ·
  <a href="#the-ecosystem"><strong>Ecosystem</strong></a> ·
  <a href="#for-coding-agents"><strong>For Coding Agents</strong></a> ·
  <a href="https://faberlang.dev"><strong>Documentation</strong></a>
</p>

</div>

---

> [!TIP]
> **Read the introductory technical paper:** [**Paper 00 — *Introducing Faber: A Post-Keyboard Language for Automated Authorship and Human Review* (PDF)**](https://faberlang.github.io/proof/papers/00-introducing-faber.pdf) · [All technical papers](https://faberlang.github.io/proof/) · [LaTeX source & verified examples](https://github.com/faberlang/proof/tree/main/papers/00-introducing-faber)

> [!WARNING]
> **Experimental through version 1.** The language changes constantly, and
> breaking changes ship in minor releases. Pin an exact version and read the
> [release notes](https://github.com/faberlang/releases/releases) before
> upgrading.

<table>
<tr>
<td width="50%" valign="top">
<img src="assets/icon-glyphs.svg" width="28" height="28" align="left" alt="" />

**&nbsp; One Glyph, One Meaning**

<br/>

`←` stores, `→` returns, `⇥` is the error channel, `↦` converts, `≡`/`≢` compare, `·` is matrix product. Built on uniform, mechanical rules models can predict without guessing.

</td>
<td width="50%" valign="top">
<img src="assets/icon-math.svg" width="28" height="28" align="left" alt="" />

**&nbsp; Exact Math, Explicit Width**

<br/>

Arithmetic happens in the ether; width policies (`wrapping`, `saturating`, `trapping`) apply once at the store. Tensor shapes live in the type system.

</td>
</tr>
<tr>
<td width="50%" valign="top">
<img src="assets/icon-targets.svg" width="28" height="28" align="left" alt="" />

**&nbsp; One Language, Many Targets**

<br/>

Targets implement Faber; Faber does not bend to its targets. Official binaries compile from a reference interpreter and readable C to Rust, Go, TypeScript, Metal, and CUDA.

</td>
<td width="50%" valign="top">
<img src="assets/icon-agents.svg" width="28" height="28" align="left" alt="" />

**&nbsp; First-Class for Coding Agents**

<br/>

Ships with [`llms.txt`](https://faberlang.dev/llms.txt), [`install.md`](https://faberlang.dev/install.md), and a remote [GitMCP](https://gitmcp.io/faberlang/faber) server so agents start from verified language rules.

</td>
</tr>
</table>

## Install

Prebuilt `faber` binaries for **macOS (Apple silicon)** and **Linux (x86_64)**
include every code generator, not only the ones in the public source:

```sh
curl -fsSL https://raw.githubusercontent.com/faberlang/faber/main/install.sh | sh
```

<details>
<summary>Homebrew, version pinning, and updates</summary>

**Homebrew (macOS Apple silicon / Linux x86_64)**
```sh
brew install faberlang/tap/faber
```

**Pin an exact release or custom prefix**
```sh
curl -fsSL https://raw.githubusercontent.com/faberlang/faber/main/install.sh \
  | sh -s -- --version <version> --prefix "$HOME/.local"
```

**Check, update, or switch installed versions**
```sh
faber update --check
faber update                 # Update to the latest stable release
faber update --edge          # Update to the rolling edge build
faber versions
```

</details>

## The Ecosystem

### Core & Distribution

| Repository | Role | Notes |
| --- | --- | --- |
| [**faberlang/faber**](https://github.com/faberlang/faber) | Public compiler front end, reference runner, Norma standard library, grammar, locale packs, and corpus | `MIT OR Apache-2.0` · does not accept pull requests |
| [**faberlang/releases**](https://github.com/faberlang/releases) | Official prebuilt `faber` binaries (all targets) & release notes | macOS (`aarch64`) and Linux (`x86_64`) |
| [**faberlang/homebrew-tap**](https://github.com/faberlang/homebrew-tap) | Homebrew tap (`faberlang/tap/faber`) | Updated automatically per release |
| [**faberlang/faberlang.dev**](https://github.com/faberlang/faberlang.dev) | Website, language reference, and target maturity matrix | Live at [faberlang.dev](https://faberlang.dev) |

### Libraries, Workloads & Tooling

Each repository's README states its own maturity and status.

| Repository | Focus |
| --- | --- |
| [**faberlang/gradus**](https://github.com/faberlang/gradus) | JAX-shaped autograd and ML library (gradients, losses, optimizers, NN, Metal/GGUF kernels, training) |
| [**faberlang/proof**](https://github.com/faberlang/proof) | Technical paper series ([Paper 00](https://faberlang.github.io/proof/papers/00-introducing-faber.pdf)), real-world Faber workloads, simulations, ML inference/training, and CPU/GPU benchmarks |
| [**faberlang/triga**](https://github.com/faberlang/triga) | Graphics and geometry library |
| [**faberlang/tela**](https://github.com/faberlang/tela) | UI and view library with browser seam (DOM, Canvas2D) |
| [**faberlang/tree-sitter-faber**](https://github.com/faberlang/tree-sitter-faber) | Tree-sitter grammar and editor syntax highlighting |

## For Coding Agents

The Faber CLI embeds installable Faber skills alongside these resources.

| Entry point | Purpose |
| --- | --- |
| [**faberlang.dev/llms.txt**](https://faberlang.dev/llms.txt) | Canonical writing guide an agent should read before authoring `.fab` source |
| [**faberlang.dev/install.md**](https://faberlang.dev/install.md) | Machine-readable install route for agents and CI runners |
| [**GitMCP (`faberlang/faber`)**](https://gitmcp.io/faberlang/faber) | Remote MCP server at `https://gitmcp.io/faberlang/faber` for any MCP client |
| [**DeepWiki**](https://deepwiki.com/faberlang/faber) | Third-party machine-generated wiki of `faber` *(where it disagrees with [faberlang.dev](https://faberlang.dev), the site wins)* |

<details>
<summary>Archived & superseded repositories</summary>

- [**faber-1.x**](https://github.com/faberlang/faber-1.x) — Held Faber 1.0 through 1.12. Archived; its version tags were carried into `faber` so pinned 1.x projects keep resolving.
- [**norma**](https://github.com/faberlang/norma) and [**hosts**](https://github.com/faberlang/hosts) — Archived and superseded. The standard library now lives inside `faber` (`lib/norma`).

</details>
