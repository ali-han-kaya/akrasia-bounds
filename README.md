# Fitting a Noise-Only Model to Biased Choice Data Inflates the Discount Rate

Reproducibility package for the methodological note *"Fitting a Noise-Only Model to Biased Choice Data Inflates the Discount Rate: Identifiability Limits and Design Recommendations for Intertemporal Choice"* by Ali Han Kaya.

**This note contains no new mathematics.** Every analytic ingredient is standard and attributed in the manuscript: the one-half bound is the defining property of Fechnerian models (Fechner 1860; Debreu 1958; Luce 1959), the Fisher information of the logistic rule is textbook, and the diffusion-model equivalence is in Bogacz et al. (2006). The contribution is the assembly, the observation that the direct test of the bound is circular, and the design recommendations that follow.

**This repository contains no empirical data.** Every figure and every number in the manuscript comes from either closed-form mathematics or explicitly seeded synthetic simulation.

## First five minutes

Three commands, in this order, run from the cloned directory. The first needs no third-party packages at all.

```bash
git clone https://github.com/ali-han-kaya/akrasia-bounds.git   # ~6 s
cd akrasia-bounds
```

### 1. Check the manuscript against the code — no dependencies, under 0.1 s

```bash
python3 verify_manuscript.py
```

Expected: exit code 0 and, at the top of the output,

```
======================================================================
PASSED: 183    FAILED: 0
======================================================================
```

followed by 183 lines that each read `  [ok]` (two leading spaces), 188 lines in total. This script imports only `json`, `re` and `sys`, so it runs on a bare interpreter with no `numpy`, no `matplotlib` and no virtual environment — verified in a venv containing no packages at all — and it also passes on Python 3.9.6.

### 2. Re-derive the mathematics by independent methods — `numpy` only, about 3 s

```bash
python3 independent_audit.py
```

Expected: exit code 0, eight numbered sections (`[1]` … `[8]`) with 22 checks, every check reading `[PASS]`, and near the end, on line 44 of 45,

```
INDEPENDENT AUDIT COMPLETE — failures: 0
```

immediately followed by one final separator line of `=`. Nothing here is imported from `akrasia_bounds.py`, so agreement is not an artefact of a shared implementation.

### 3. Regenerate the figures and the number records — about 65 s

```bash
python3 akrasia_bounds.py
```

Expected: exit code 0 and, as the last two lines,

```
Figures written: Figure1_model_and_ceiling.png Figure2_geometry_and_diagnostic.png Figure3_identifiability.png Figure4_power.png
Numbers written: verified_numbers.json
```

That is four figures and one JSON record; the fifth figure and the second record come from the optional step below. This is the only step that needs `matplotlib`:

```bash
python3 -m pip install -r requirements.txt   # numpy==2.5.5, matplotlib==3.11.2
```

Those are the versions the shipped files were generated with, pinned in [`requirements.txt`](requirements.txt) and described under [Requirements](#requirements). In a fresh environment the first run also prints `Matplotlib is building the font cache; this may take a moment.` to stderr; that is harmless and does not affect the output files.

### Optional fourth command: prove the outputs are byte-identical — about 4 s

```bash
python3 circularity_analysis.py
git status --short
```

Expected end of `circularity_analysis.py`:

```
Figure: Figure5_circularity.png
Numbers: circularity_numbers.json
```

and `git status --short` printing **nothing**, which means all five figures and both JSON records are byte-for-byte unchanged and no untracked files appeared.

**Total: about 75 s of compute** for all four scripts (clone ~6 s; pinned install ~5 s with a warm pip cache) — under two minutes on a laptop.

### If your `python3` is older than 3.12

```bash
python3 -V
```

If that reports 3.11 or earlier, step 1 still runs unchanged — it needs no third-party packages and passes on 3.9.6 — so you can read the 183 checks immediately. For steps 2 and 3, use Python 3.12 or newer, the floor `numpy==2.5.5` sets:

- **Homebrew (macOS):** `brew install python@3.12`, then call `python3.12` explicitly.
- **uv:** `uv venv --python 3.12 .venv && source .venv/bin/activate`
- **conda:** `conda create -n akrasia python=3.12 && conda activate akrasia`

Then install the pinned versions from step 3 (`python3 -m pip install -r requirements.txt`). Without the pins, `pip` resolves older `numpy`/`matplotlib`; the plots stay visually identical, but the JSON records have been verified to reproduce byte for byte only on the pinned versions.

## Contents

### The manuscript

| File | Description |
|---|---|
| `Manuscript_Akrasia_Bounds.pdf` | The compiled note, as circulated. |
| `Manuscript_Akrasia_Bounds.md` | Source text (Pandoc Markdown). Edit here. |
| `Manuscript_Akrasia_Bounds.tex` | LaTeX source, generated from the `.md`. `preamble.tex` is included by it. |
| `Manuscript_Akrasia_Bounds.docx` | Word version, submitted alongside the `.tex` when a journal asks for it. |
| `preamble.tex` | LaTeX preamble used by `Manuscript_Akrasia_Bounds.tex`. |

### Code

| File | Description |
|---|---|
| `akrasia_bounds.py` | Single self-contained script. Derives, numerically verifies, and plots every quantitative claim in Results 1–4. Writes four figures plus `verified_numbers.json`. |
| `circularity_analysis.py` | Produces `Figure5_circularity.png` and `circularity_numbers.json`: the absorption result and the power comparison between the direct test and the nested likelihood-ratio test. |
| `test_circularity.py` | Simulation with three assertions: reruns the circular procedure on biased data, prints a power table (`b_true` against power and mean `k_hat`), then exits non-zero if any bias level gives the circular test power above 0.05, if mean `k_hat` stops rising with `b_true`, or if it does not reach twice `k_true` at `b_true = 0.5`. |
| `verify_manuscript.py` | Cross-check: asserts that every number quoted in the manuscript matches the script's output, that standard results are attributed rather than claimed, and that no synthetic result is described as empirical. 183 checks. Exits 0 when all pass. |
| `independent_audit.py` | Adversarial re-derivation of every analytic claim using deliberately *different* methods (60-digit decimal arithmetic; Fisher information from the empirical variance of the score; the diffusion exit probability from the backward Kolmogorov ODE rather than Monte Carlo; ternary search rather than root-finding). Imports nothing from `akrasia_bounds.py`, so agreement is not an artefact of a shared implementation. |
| `Makefile` | `make verify` runs the four scripts and then asserts that the regenerated figures and JSON records are byte-identical to the committed ones; `make deps` installs the pins. |
| `requirements.txt` | Pinned dependencies: `numpy==2.5.5`, `matplotlib==3.11.2`. |
| `requirements.lock` | The exact resolved environment the outputs were regenerated in — Python 3.14.6 plus all eleven packages, hash-pinned and platform-universal (`uv pip compile --universal --generate-hashes`). |

### Verified numbers

| File | Description |
|---|---|
| `verified_numbers.json` | Machine-readable record of all verified quantities, written by `akrasia_bounds.py`. |
| `circularity_numbers.json` | Machine-readable record of the absorption and power results, written by `circularity_analysis.py`. |

### Figures

| File | Description |
|---|---|
| `Figure1_model_and_ceiling.png` | The model and the one-half ceiling. |
| `Figure2_geometry_and_diagnostic.png` | Hyperbolic level sets; the noise-versus-bias diagnostic window. |
| `Figure3_identifiability.png` | Fisher information, parameter recovery, the *k*–τ ridge. |
| `Figure4_power.png` | Monte-Carlo power of the ceiling test versus the nested likelihood-ratio test. |
| `Figure5_circularity.png` | The absorption result and the failure of the direct test. |

### Documentation

| File | Description |
|---|---|
| `OSF_README.md` | Project-page description, as uploaded to OSF. |
| `Cover_Letter_CBB.md` | Cover letter to the editor. |
| `KUNYE_DOGRULAMA_2026-08-05.md` | Reference-identity verification record: all 32 references checked against OpenAlex (25 by DOI) and publisher pages (7 without a DOI); 32/32 correct. |

### Licence and citation

| File | Description |
|---|---|
| `LICENSE` | MIT licence, covering the code and the JSON records. |
| `LICENSE-CC-BY-4.0.txt` | Creative Commons Attribution 4.0 International, covering the manuscript text and the figures. |
| `LICENSE-SCOPE.md` | Which licence applies to which file. |
| `CITATION.cff` | Machine-readable citation metadata (Citation File Format 1.2.0). |

## Requirements

Python 3.12+ — the floor set by `numpy==2.5.5`; `matplotlib==3.11.2` would also run on 3.11 — with `numpy` 2.5.5 and `matplotlib` 3.11.2. Both versions are pinned in [`requirements.txt`](requirements.txt):

```bash
python3 -m pip install -r requirements.txt
```

The shipped outputs were regenerated under Python 3.14.6; the whole resolved set — that interpreter's eleven packages — is fixed in [`requirements.lock`](requirements.lock), resolved for every platform and hash-pinned with `uv pip compile --universal --generate-hashes`. `python3 -m pip install -r requirements.lock` (or `uv pip install -r requirements.lock`) installs exactly that set instead of the two direct pins, verifying each file against its sha256.

No other dependencies — in particular, no `scipy`: root-finding, maximum-likelihood estimation, and the exact binomial tail are implemented directly. `verify_manuscript.py` needs neither package, so its 183 checks run on a bare interpreter.

The figures and JSON records shipped here were generated by the scripts in this directory with Python 3.14.6, `numpy` 2.5.5 and `matplotlib` 3.11.2 — the complete set is in [`requirements.lock`](requirements.lock). Regenerating from a clean copy of this directory in that environment reproduces all five figures and both JSON records byte for byte. Under a different `matplotlib` version the plotted content is unchanged but the rendered pixel dimensions may shift by a few pixels.

The [`Makefile`](Makefile) gives one command for all of it, about 75 s in total — the four scripts listed under [Reproducing everything](#reproducing-everything), in the same order:

```bash
make verify
```

It runs `verify_manuscript.py`, `independent_audit.py`, `akrasia_bounds.py` and `circularity_analysis.py`, then fails unless `git status --porcelain` is empty — that is, unless all five figures and both JSON records came back byte for byte. `make deps` installs the pins; pass a different interpreter with `make verify PYTHON=python3.14`.

## Reproducing everything

Run from this directory, so that `verify_manuscript.py` finds the manuscript and the two JSON records beside it, and the plotting scripts write their outputs here.

```bash
python3 akrasia_bounds.py         # ~65 s; writes Figures 1-4 + verified_numbers.json
python3 circularity_analysis.py   # ~4 s; writes Figure 5 + circularity_numbers.json
python3 verify_manuscript.py      # 183 checks; exits 0 if all pass
python3 independent_audit.py      # re-derives the mathematics by other means
python3 test_circularity.py       # optional; ~16 s; writes nothing; asserts power <= 0.05
```

All simulation randomness comes from `SEED = 20260721`, declared at the top of `akrasia_bounds.py` and repeated in `circularity_analysis.py`; re-running within the same software environment reproduces `verified_numbers.json` byte for byte. `test_circularity.py` is the exception: it seeds its own generator with `4242`, so its table is identical from run to run, but nothing in it comes from `SEED`. Across `numpy` versions the last one or two significant digits of a few floating-point entries can differ; every manuscript number is far above that tolerance, which is why `verify_manuscript.py` passes under both.

## Main results verified

1. **The one-half bound (standard, attributed).** In any random-utility model whose noise difference has median zero, `P(choose against own valuation) < 1/2`. Distribution-free: it survives Gaussian, heavy-tailed, heteroscedastic and magnitude-dependent noise. This is the Fechnerian property, not a new result.
2. **The direct test of the bound is circular.** When `k` is estimated from the same choices, maximum likelihood places the indifference point where choice proportions cross one half, so the bound cannot be violated by construction. Use the nested likelihood-ratio test instead.
3. **Smooth crossover, no critical threshold.** Level sets are rectangular hyperbolae `τ·ΔV = const`; `P(A)` is real-analytic in τ and `|∂P/∂τ|` has no interior maximum.
4. **Identifiability.** Per-trial Fisher information `I(τ) = ΔV²·P(1−P)` is exactly zero at the indifference point, is maximised at `τ·ΔV = x* = 2.39936` (the unique positive root of `x·tanh(x/2) = 2`), and degrades as `1/τ²`. τ is not scale-free: rescaling rewards by *c* and τ by *1/c* leaves the likelihood invariant (verified to 2.2e-16).
5. **Design beats sample size.** At a single reward-by-delay cell the likelihood is *exactly* constant along `τ·ΔV(k) = const`, so `k` and `τ` are not jointly identified. 800 trials on such a design leave the joint 95% region for τ spanning 0.65 to at least 9.0; a factorial design with only 624 trials confines it to [1.76, 2.71].
6. **Drift-diffusion equivalence (standard, attributed).** `τ = 2κa/s²` exactly, as in Bogacz et al. (2006). Verified two ways: Monte-Carlo simulation of the diffusion matches to within 0.0013, and numerical solution of the backward Kolmogorov equation matches to 1e-6.
7. **Power.** The nested likelihood-ratio test reaches 80% power at 120 trials for present bias `b ≥ 0.2`; the direct test attains only 23% power at `b = 0.2` even with 960 trials. Under the null the likelihood-ratio test holds nominal size (0.033–0.059 against 0.05), using the boundary-corrected critical value 2.706 rather than 3.841.

## Licence

Code and the JSON records: MIT — see `LICENSE`.
Manuscript text and figures: CC BY 4.0 — see `LICENSE-CC-BY-4.0.txt`.
`LICENSE-SCOPE.md` lists which licence applies to which file.

## Citation

Kaya, A. H. (2026). *Fitting a noise-only model to biased choice data inflates the discount rate: Identifiability limits and design recommendations for intertemporal choice.* Preprint. [DOI to be inserted]

Machine-readable metadata is in `CITATION.cff`.
