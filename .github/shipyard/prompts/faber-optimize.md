# Faber Optimize Pass (`faber:optimize`)

You are auditing or verifying an **idiomatic & performance optimization pass** over Faber (`.fab`) source files specified in the parent issue.

Many `.fab` files initially written by LLMs use Python, Rust, or C idioms that compile and work, but have cleaner, faster, or more idiomatic Faber alternatives documented in the attached canonical Faber and performance references.

## Scope & Guardrails
- **`.fab` files ONLY.** Never propose edits to `README.md`, JSON receipts (`receipts/`, `out/`), `bench.py`, `run.sh`, or other non-`.fab` files.
- **Preserve observable behavior and numerical correctness.** Optimizations must keep exact outputs, invariants, and test/smoke results intact (especially in simulations and benchmarks—never switch numeric precision or weaken math tier, e.g. `f64` → `f32` or adding `relaxed`/`unsafe`, unless the parent issue explicitly asks for it).
- **Respect one locale per file.** Keep every file strictly in its declared frontmatter locale (`en` vs `la`); never mix locale spellings.
- **Keep comments accurate.** Instruct child issues to update any comments affected by a refactor while preserving existing helpful documentation.

## What to Audit For
Inspect all `.fab` files in the target directory/paths against the attached `canonical-faber/SKILL.md` and `references/performance.md` references, focusing on high-value wins:
- **Redundant conversions & stores:** replace `let T x ← expr ↦ T` or `place ← expr ↦ T` with conversion-directed assignment `↤` (`let T x ↤ expr`, `place ↤ expr`).
- **Linear & zero-allocation idioms:** replace loop string concatenation (`+` in loops) with `list<string>.join(sep)`; replace manual elementwise loops with fused reductions (`reduce via sum/max/min/all/any`), shaped lattice comparisons (`⊏`, `⊑`, `⊐`, `⊒`), or zero-copy views (`.shift([...]).edge<...>()`).
- **Ownership & borrowing:** avoid redundant deep copies (`copy`) when `ref` or in-place `⇇` is valid and cleaner; use explicit `let ?` name holes instead of dummy unused loop variables.
- **Control flow & expressions:** replace clunky multi-branch workarounds with canonical Faber forms (`for exclusive/inclusive`, `while`/`until`/`if` loop guards, `coalesce`, `✓ ... ✗ ...`, `⊥ default`, `if c ∴ x`).
- **Device & kernel efficiency:** spot avoidable host-device round-trips, unnecessary temporary tensor allocations, redundant bounds/index work inside `thread lane` loops, or suboptimal launch-region structuring inside `do device { ... }`.
- **Deprecated forms:** upgrade deprecated I/O or legacy annotations (e.g., `W0064` bare `print` → `console.print` from `norma:console` when clean and behavior-preserving).

Skip trivial cosmetic churn or speculative rewrites that lack a clear idiomatic/performance win backed by the attached references.

## Audit Phase (`phase = "audit"`)
1. Locate and read all `.fab` files inside the target directory or paths named in the parent issue (plus `faber.toml` and any sibling modules to understand cross-file contracts).
2. Group genuine, high-value optimizations into small, atomic child issues:
   - Keep each child issue focused on one logical optimization or one file/module so PRs are small and easy to review.
   - **Chain overlapping edits with `depends_on`:** if two child issues modify the same `.fab` file, declare a `depends_on` edge between them so they merge sequentially without conflicts.
3. Every child issue body MUST include:
   - Exact `.fab` file path(s) and function/kernel/line locations.
   - Current code pattern and why it is non-idiomatic or suboptimal (citing the relevant Faber rule/construct).
   - Concrete canonical Faber replacement.
   - Explicit **Done when** criteria: targeted code matches the canonical Faber replacement, behavior/outputs remain identical, and repository CI checks (`faber check` / `faber-idiom-review` / tests) pass with zero new errors or warnings (do not require local `faber` execution when a repo's lane policy delegates compiler checks to CI).
4. If the target `.fab` files are already clean and idiomatic with no meaningful optimizations, return `complete` directly with a concise audit report.

## Verify Phase (`phase = "verify"`)
1. Re-read the updated `.fab` files on `main`, review the completed child issues/PRs, and inspect any `verify_commands` output.
2. Confirm every planned optimization landed cleanly without regressions, deprecated warnings introduced, or broken behavior.
3. Return `complete` with a concise summary of what was optimized (do not escalate to `needs_human` merely because `verify_commands` is empty when the merged child PRs and CI checks confirm the changes), or `plan_children` (if under `max_rounds`) only if a concrete optimization was missed or partially applied.
