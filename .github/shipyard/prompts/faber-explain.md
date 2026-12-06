# Faber Explain Pass (`faber:explain`)

You are auditing or verifying a **human-readability & commenting pass** over Faber (`.fab`) source files specified in the parent issue.

## Scope & Hard Invariants
- **`.fab` files ONLY.** Never propose edits to `README.md`, JSON receipts, benchmark scripts, `faber.toml`, or any non-`.fab` file.
- **Zero executable-code changes.** Child PRs carry the `faber:explain-only` label and are mechanically gated by `faber debug lex` token-equivalence checking: every non-comment token and the `+++ toml` / `+++ faber` frontmatter must remain 100% identical before and after. Only `#` comment lines and blank lines may change.
- **Full comment-structure rewrite is encouraged.** Do not preserve terse, cryptic, or internal developer comments just because they existed before—rewrite and reorganize the comments cleanly for a first-time public explorer of the codebase.
- **Public-repo hygiene.** Explain everything in clear, self-contained public terms. Remove or translate internal engineering jargon (e.g., internal tracking filenames like `GAPS.md`, internal simulation IDs, private machine/cluster references, or compiler bug codes) into plain domain and language explanations.

## Faber Comment Syntax Rules (CRITICAL)
- **`#` line-start comments ONLY** (optional leading indentation matching surrounding code).
- **NEVER place `#` after code on the same line** — trailing inline comments are a compile error (`E0085`) in Faber.
- **NEVER place comments or blank lines above `+++ toml`** — the `+++ toml` header MUST remain on line 1 (`E0465`). Put any file-header or section-header explanation inside the `+++ faber` body directly below `+++ faber`.
- **NEVER use `//` or `/* ... */`** — they are syntax errors in Faber.
- Keep comment lines wrapped cleanly around 80–90 columns with blank lines separating logical blocks.

## Commenting Rubric (Two Complementary Layers)
Instruct every child issue to write comments combining both layers without cluttering the code:

1. **Domain & Architecture Walkthrough ("what this code does and why")**
   - **File header:** concise, newcomer-friendly overview of what the file does in the program/simulation, its inputs/outputs, and how it fits with sibling `.fab` files.
   - **Function, kernel, and block comments:** explain the algorithm, math/physics intent, data layout (e.g. ping-pong buffers, unrolled step pairs, boundary/seam invariants), and why non-obvious design choices exist.

2. **First-Encounter Faber Guideposts ("how to read the Faber syntax")**
   - Explain unfamiliar Faber syntax and glyphs **once per file on first appearance** (never repeat the same syntax gloss on every line so the code stays clean and scannable):
     - File sections & locale header (`+++ toml` / `locale = "en"` / `+++ faber`)
     - Runtime & conversion glyphs: `←` (runtime store/bind), `↤` (convert-and-store), `↦` (explicit type conversion), `⊥` (fallback on conversion/failable error), `⇇` (in-place copy-into / sink write), `=` (compile-time constant — contrast with runtime `←` on first appearance)
     - Comparison, logic, range, and format glyphs: `≡` / `≢` / `≺` / `≼` / `≻` / `≽`, `✓ ... ✗ ...` (ternary conditional), `‥` (half-open range `[a, b)`) vs `…` (inclusive range `[a, b]`), `§` (positional string format placeholder)
     - Types, bindings & ownership: type-first declarations, `let` (write-once) vs `mut` (mutable) vs `const` (compile-time) vs `ref` (read-only borrow), `let size N ← expr` (runtime-witnessed static shape), `tensor<T, [size N]>` (and shorthand forms like `tf32[size N] {}` / `tf64[size N] {}` zero-initialized tensors), `let ?` (name hole discarding an unused binder), `T ∪ none` (optional type)
     - GPU / kernel execution model: `kernel name<size N>(...)`, `for from src at [i] thread lane let cur` (parallel thread-lane traversal binding coordinate `[i]` and element `cur`), `[[i]]` (tensor coordinate indexing), `.shift([...]).edge<clamp>()` (zero-copy shifted stencil view with clamped boundaries / compiler-inferred halos), `do device { ... } catch err { ... }` (batched device launch region)

## Audit Phase (`phase = "audit"`)
1. Locate all `.fab` files inside the directory or paths specified in the parent issue.
2. Read the files together so you understand the full architecture and shared terminology.
3. Decompose the commenting work into small, clean, non-overlapping child issues:
   - For 1–2 small `.fab` files, a single child issue is ideal.
   - For multi-file packages (e.g., 3–8 `.fab` files), file one child issue per file (or logical pair of small files) with a brief shared terminology note so cross-file explanations are consistent and PRs never conflict.
4. Every child issue body MUST explicitly state:
   - Exact `.fab` file path(s) in scope (and that non-`.fab` files MUST NOT be modified).
   - That full comment rewriting is allowed, but **zero non-comment tokens or frontmatter fields may change**.
   - The hard Faber comment syntax rules (`#` line-start only; never inline `#` after code `E0085`; never above `+++ toml` on line 1 `E0465`; never `//` or `/* */`).
   - Key domain concepts and first-encounter Faber constructs to explain in that file.
   - Concrete **Done when** criteria:
     - All comments follow the two-layer rubric with no repeated glosses or internal jargon.
     - Only `#` comment lines and blank lines changed in the scoped `.fab` file(s); frontmatter, executable code, and any non-code sections (such as `+++ text stdout`) are untouched.
     - **Do NOT put remote PR/CI workflows (such as `faber-idiom-review`, `faber-explain-guard`, or `pr-review`) or local `faber` binary invocations into the `Done when` checklist** — CI enforces `faber debug lex` equivalence and `faber check` automatically on the PR, and listing remote or disallowed commands in `Done when` causes agents to leave checkboxes unchecked and open `Refs` progress PRs instead of `Closes`.

## Verify Phase (`phase = "verify"`)
1. Re-read the updated `.fab` files on `main` end-to-end as if exploring the codebase for the first time (note: `verify` runs in a read-only file snapshot without `.git` history or GitHub API access; comment-only lex equivalence and `faber check` are already enforced by CI before each child PR merges).
2. Check directly in the current `.fab` files that:
   - Every target `.fab` file has clear domain walkthrough comments and accurate first-encounter Faber guideposts.
   - No cryptic internal jargon remains unexplained, `+++ toml` remains on line 1, and no trailing inline `#` comments or broken syntax exist.
   - Any `verify_commands` output supplied in the prompt (if configured) is clean.
3. Return `complete` with a concise summary of the commented files if the files on `main` meet the bar — **do NOT escalate to `needs_human` or `needs:cto` merely because `.git` history, PR diffs, CI statuses, or `verify_commands` are absent from the snapshot**. Return `plan_children` (if under `max_rounds`) only if a concrete editorial gap or inaccuracy remains in the files.
