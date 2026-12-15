<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/faber-hero-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="assets/faber-hero-light.svg" />
  <img alt="Faber — Single-source systems and GPU computing" src="assets/faber-hero-light.svg" width="100%" />
</picture>

<p><strong>Statically typed language for systems and GPU code. One binary compiles the same <code>.fab</code> source to native CPU, Apple Metal, and NVIDIA PTX — with no CUDA toolkit.</strong></p>

<p>
  <a href="https://faberlang.org"><img alt="Website" src="https://img.shields.io/badge/web-faberlang.org-16325b?style=flat-square" /></a>
  <a href="https://faberlang.org/papers/"><img alt="Technical Papers" src="https://img.shields.io/badge/papers-10%20published-0f6e6e?style=flat-square" /></a>
  <a href="https://github.com/faberlang/releases/releases/latest"><img alt="Latest Release" src="https://img.shields.io/github/v/release/faberlang/releases?style=flat-square&label=release&color=16325b" /></a>
  <a href="https://huggingface.co/faberlang"><img alt="Hugging Face" src="https://img.shields.io/badge/datasets-Hugging%20Face-465264?style=flat-square" /></a>
  <a href="https://faberlang.org/llms.txt"><img alt="llms.txt" src="https://img.shields.io/badge/agents-llms.txt-0f6e6e?style=flat-square" /></a>
  <a href="https://github.com/faberlang/faber"><img alt="License: MIT OR Apache-2.0" src="https://img.shields.io/badge/license-MIT%20%2F%20Apache--2.0-465264?style=flat-square" /></a>
</p>

<p>
  <a href="https://faberlang.org/papers/00-introducing-faber/"><strong>Paper 00</strong></a> ·
  <a href="https://faberlang.org/papers/01-single-source-gpu-scaling/"><strong>Paper 01 (GPU Scaling)</strong></a> ·
  <a href="https://faberlang.org/papers/"><strong>All Papers</strong></a> ·
  <a href="#install"><strong>Install</strong></a> ·
  <a href="#the-ecosystem"><strong>Ecosystem</strong></a> ·
  <a href="#for-coding-agents"><strong>For Coding Agents</strong></a>
</p>

</div>

---

> [!TIP]
> **Start with the technical papers:** [**Paper 00 — *Introducing Faber***](https://faberlang.org/papers/00-introducing-faber/) · [**Paper 01 — *Single-Source GPU Computing from Laptop to 8× B300***](https://faberlang.org/papers/01-single-source-gpu-scaling/) · [Browse all 10 published papers](https://faberlang.org/papers/)

> [!WARNING]
> **Experimental through version 1.** Minor releases ship fast as syntax and compiler internals evolve; stability starts at 2.0. Pin an exact version and read the [release notes](https://github.com/faberlang/releases/releases) before upgrading.

<table>
<tr>
<td width="50%" valign="top">
<img src="assets/icon-glyphs.svg" width="28" height="28" align="left" alt="" />

**&nbsp; One Sign, One Job**

<br/>

`←` assigns, `→` returns, `⇥` carries errors, `↦` converts, `≡`/`≢` compare, `·` is matrix product. Zero globally reserved keywords across fourteen sealed reader locales.

</td>
<td width="50%" valign="top">
<img src="assets/icon-math.svg" width="28" height="28" align="left" alt="" />

**&nbsp; Destination-Owned Numerics**

<br/>

Exact host integer intermediates; explicit 64-bit kernel envelope; single-application store policies (`trapping`, `saturating`, `wrapping`) and parameterized `float[S, E, M]`.

</td>
</tr>
<tr>
<td width="50%" valign="top">
<img src="assets/icon-targets.svg" width="28" height="28" align="left" alt="" />

**&nbsp; Laptop to 8× B300**

<br/>

Unchanged `.fab` kernels compile directly to Apple Metal MSL, NVIDIA PTX, and Cranelift native CPU — plus Rust, C, Go, TypeScript, Python, Swift, and WebAssembly host emitters.

</td>
<td width="50%" valign="top">
<img src="assets/icon-agents.svg" width="28" height="28" align="left" alt="" />

**&nbsp; Built for Coding Agents**

<br/>

The `faber` binary embeds version-matched skills (`faber skill`), stdlib docs (`faber doc`), diagnostics (`faber explain`), built-in `faber lsp` / `faber mcp serve`, and a runnable reference corpus alongside [`llms.txt`](https://faberlang.org/llms.txt).

</td>
</tr>
</table>

## Install

Official prebuilt `faber` binaries ship for **macOS (Apple Silicon)** and **Linux (`x86_64`)** via Homebrew, npm/npx, and uv/PyPI (with a shell installer backup). See [faberlang.org/start/](https://faberlang.org/start/) for a complete walkthrough.

**Homebrew (recommended — installs `faber`, `fsh`, and `faber-device-runtime`)**
```sh
brew install faberlang/tap/faber
```

**npm / npx (`faber` and `fsh`)**
```sh
npx faberlang --version
npm install -g faberlang
```

**uv / PyPI (`faberlang` and `fsh`)**
```sh
uvx faberlang --version
uv tool install faberlang
```

<details>
<summary>Shell installer backup, external emitters, and updates</summary>

**Shell installer (backup — installs `faber`, `fsh`, and `faber-device-runtime` into `~/.faber/`)**
```sh
curl -fsSL https://raw.githubusercontent.com/faberlang/faber/main/install.sh | sh
```

Pass `--version <X.Y.Z>` or `--prefix "$HOME/.local"` to `sh -s -- ...` to pin a version or choose a custom install directory.

**Install external host/GPU emitter plugins & verify your toolchain**
```sh
faber update --with-emitters all
faber doctor
```

**Check, update, or switch installed versions**
```sh
faber update --check
faber update                 # Update to the latest stable release
faber versions
```

</details>

## The Ecosystem

### Core & Distribution

| Repository | Role | Notes |
| --- | --- | --- |
| [**faberlang/faber**](https://github.com/faberlang/faber) | Primary public compiler, native Cranelift runtime, Norma standard library (60 modules), EBNF grammar, 14 locale packs, corpus, and pure-Faber emitters | `MIT OR Apache-2.0` |
| [**faberlang/releases**](https://github.com/faberlang/releases) | Official prebuilt `faber` binaries, device runtime, external emitter plugins, and SHA-256 checksums | macOS (`arm64`) and Linux (`x86_64`) |
| [**faberlang/homebrew-tap**](https://github.com/faberlang/homebrew-tap) | Homebrew tap (`faberlang/tap/faber`) | Updated per release |
| [**faberlang/faberlang.dev**](https://github.com/faberlang/faberlang.dev) | Website, technical paper pages, and agent documentation | Live at [faberlang.org](https://faberlang.org) |

### Papers, Benchmarks, Libraries & Tooling

| Repository | Focus |
| --- | --- |
| [**faberlang/proof**](https://github.com/faberlang/proof) | Technical paper series ([10 published papers](https://faberlang.org/papers/)), verification probes, benchmarks, and Hugging Face dataset exporters |
| [**faberlang/demos**](https://github.com/faberlang/demos) | Pinned, self-contained hardware demos (M1/M5 Max, RTX 5070, 2× A100, 8× B300) and metered receipts |
| [**faberlang/gradus**](https://github.com/faberlang/gradus) | Pure-Faber ML and quantization library (`120` modules, zero FFI, `784` kernels, `30` quantization codecs) |
| [**faberlang/redigo**](https://github.com/faberlang/redigo) | Source-rewriting tool (`faber-rewrite`) converting existing programs into editable Faber |
| [**faberlang/triga**](https://github.com/faberlang/triga) | Graphics and geometry library |
| [**faberlang/tela**](https://github.com/faberlang/tela) | UI/view library and browser seam (DOM, Canvas2D) |
| [**faberlang/tree-sitter-faber**](https://github.com/faberlang/tree-sitter-faber) | Tree-sitter grammar and editor syntax highlighting |
| [**huggingface.co/faberlang**](https://huggingface.co/faberlang) | Reproducible benchmark datasets (CC-BY-4.0), starting with [`paper-01-gpu-scaling`](https://huggingface.co/datasets/faberlang/paper-01-gpu-scaling) |

## For Coding Agents

The installed `faber` binary carries version-matched documentation (`faber skill list`, `faber doc norma`, `faber corpus search`, `faber explain`) plus built-in `faber lsp` and `faber mcp serve`. Web bootstrap entry points:

| Entry point | Purpose |
| --- | --- |
| [**faberlang.org/install.md**](https://faberlang.org/install.md) | Machine-readable install route for agents and CI runners |
| [**faberlang.org/llms.txt**](https://faberlang.org/llms.txt) | Compact agent index and CLI-first onboarding map |
| [**faberlang.org/agents/index.md**](https://faberlang.org/agents/index.md) | Web writing guide and fetch list |
| [**faberlang.org/for-agents/**](https://faberlang.org/for-agents/) | Overview of the offline compiler loop and embedded agent tooling |
