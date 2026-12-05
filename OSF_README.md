# Fitting a Noise-Only Model to Biased Choice Data Inflates the Discount Rate

Code and generated numbers for the methodological note of the same title.

**Ali Han Kaya**
Berlin School of Mind and Brain, Humboldt-Universität zu Berlin
ORCID: [0009-0007-4742-9962](https://orcid.org/0009-0007-4742-9962)

---

## What this is

The note reports two simulation results and their design consequences.

**First:** when a noise-only model is fitted to choices generated with a present
bias, maximum likelihood absorbs the bias by inflating the estimated discount
rate — up to threefold at the magnitudes simulated.

**Second:** the natural test of the Fechnerian one-half bound has **zero** power
against every bias magnitude simulated, and it fails for two different reasons
depending on the design. At a broad factorial design a control supplying the
true discount rate also has zero power, because the window pools a weak local
excess against a much larger deficit; circularity is not what costs the power
there. At a narrow-reward design that pooling disappears, the same control
recovers most of the power, and the runnable test still has none because
absorption empties the window it computes. There circularity is the whole of
it. Two earlier versions of this work each stated one half of this as the
whole; both are recorded below.

**No empirical data are reported.** Everything here is simulation. Every number quoted in the
manuscript is produced by the scripts below, and `verify_manuscript.py` checks
the quantities it has been given checks for against that output at the precision
printed. Its coverage is partial and should not be overstated: a deliberate
mutation test of the manuscript found that most individual numerals can be
altered without tripping a check, in-text citation years and section
cross-references are not covered at all, and the script compares the text to
the recorded JSON rather than re-deriving that JSON from the code. It is a
regression guard against known failure modes, not a proof that every sentence
has been independently re-derived; `independent_audit.py` is what re-derives
the analytic content.

---

## Files

| File | What it does |
|---|---|
| `akrasia_bounds.py` | Main analysis. Produces `verified_numbers.json` and Figures 1–4. |
| `circularity_analysis.py` | Section 4 absorption/circularity result. Produces `circularity_numbers.json` and Figure 5. |
| `independent_audit.py` | Re-derives every analytic claim by **deliberately different methods** — 60-digit decimal arithmetic, Fisher information from the empirical variance of the score, and the backward Kolmogorov equation instead of Monte Carlo. Imports nothing from the other scripts. |
| `verify_manuscript.py` | Regression checks of the manuscript text against the two JSON files: 183 checks. These compare the quantities they have checks for to their recorded values at the precision printed, forbid the manuscript from attributing the direct test's failure to circularity unless the true-parameter run actually does better, and assert that every claim retracted in revision survives nowhere in the text. Coverage is partial — see the note above — and they are a guard against known failure modes, not a proof that every sentence has been independently re-derived; `independent_audit.py` is what re-derives the analytic content, and it covers the closed-form results only, not the simulation results of Sections 4 to 6. |
| `verified_numbers.json` | Machine-readable record of the main results. |
| `circularity_numbers.json` | Machine-readable record of the Section 4 results. |
| `Figure1`–`Figure5` `.png` | 300 dpi, colour-blind safe. |

---

## Requirements

Python 3.9+, `numpy`, `matplotlib`. Nothing else.

```
pip install numpy matplotlib
```

## How to run

Order matters — the verifier reads what the first two scripts write.

```
python3 akrasia_bounds.py
python3 circularity_analysis.py
python3 independent_audit.py
python3 verify_manuscript.py
```

`verify_manuscript.py` needs `Manuscript_Akrasia_Bounds.md` in the same
directory to check the text-level claims.

## What you should see

All four scripts exit `0`.

```
independent_audit.py    INDEPENDENT AUDIT COMPLETE — failures: 0
verify_manuscript.py    PASSED: 183   FAILED: 0
```

The scripts are deterministic: reruns reproduce `verified_numbers.json`,
`circularity_numbers.json` and all five figures **byte for byte**. Last
confirmed on a clean container, 5 August 2026.

If anything fails, that is a real discrepancy and I would like to know:
ali.han.kaya@student.hu-berlin.de

---

## Note on an earlier draft

This work has been corrected five times, and every correction is recorded
rather than quietly absorbed.

**Round one.** Earlier versions presented the one-half bound as a new
proposition. It is not: it is the defining property of Fechnerian
(strong-utility) models, going back to Fechner (1860) and Thurstone (1927) and
standard after Debreu (1958) and Luce (1959). The current note attributes it
and claims no novelty for it. An earlier draft also derived the absorption
result by faulty reasoning; that argument is explicitly retracted and replaced
in Section 4 of the current text.

**Round two, 5 August 2026.** Before submission, an adversarial review was
commissioned with the specific brief of constructing the control conditions the
work had not run. It found two errors, both flattering to the original:

1. The nested likelihood-ratio test had been evaluated at the *true* discount
   rate rather than estimating it, which made it an oracle procedure and
   overstated its power substantially (0.972 against 0.397 at a bias of 0.2).
   The test now profiles the discount rate out under both hypotheses; the
   oracle figure is retained in the output as an explicitly labelled upper
   bound.
2. The direct test's zero power had been attributed to circularity, on the
   basis of a comparison between two procedures that differed in two respects
   at once. The missing control — true discount rate, same window rule — also
   yields zero power, so the circularity account is not supported. The failure
   is structural.

Neither error was caught by `verify_manuscript.py`, because a verifier can only
check the claims its author thought to make. A check has since been added that
fails if the manuscript attributes the power loss to circularity while the
control run says otherwise.

**Round three, 5 August 2026.** A second adversarial review, run immediately
before submission, found one more error and one weakness.

1. Section 4.2 had read a single simulated dataset, in which the bias estimate
   came in below its true value, as evidence that the estimator is biased
   downward. It is not: across 4000 replicates at the same design the estimator
   is unbiased to within Monte-Carlo error, and the draw the manuscript quoted
   sits at the third percentile of the sampling distribution. The claim is
   retracted; the section now reports the sampling variability, which is the
   quantity a study actually needs. The Monte Carlo is in `akrasia_bounds.py`
   and its output is in `verified_numbers.json`.
2. The verifier was weaker than the manuscript claimed. With deliberately wrong
   numbers injected into the text, eight of ten passed undetected, because the
   checks mostly compared the JSON to constants hard-coded in the verifier
   rather than the manuscript to the JSON. Each reported quantity is now matched
   to its recorded value at the precision printed, and the numbers annotated on
   the figures are pinned to the same values; twenty such injections are now all
   caught. Smaller corrections in the same round: a confidence-region width
   rounded up from 13.8 to "at least fourteen", a grid-edge truncation disclosed
   on one side of an interval but not the other, a figure printing an error
   summary to a coarser precision than the text, and the oracle window used at
   a bias of zero, where the stated rule gives an empty band, now recorded
   explicitly as a stand-in.

**Round four, 5 August 2026.** The package was given to nine independent
language models with a brief to attack it. No error survived that had not
already been found, but three things came back and were acted on.

1. The size of the likelihood-ratio test. Round three had reported 0.070 at
   the Section 4 design and called it a real excess over the nominal 0.05.
   That was the same mistake round three had just corrected elsewhere: reading
   one small simulation as a fact. `lrt_size_check()` in `akrasia_bounds.py`
   now runs 20000 datasets under both grid resolutions used here and returns
   0.050 in each. The manuscript says so and the earlier claim is retracted.
2. Whether the absorption result depends on the additive bias parameterisation.
   `beta_delta_absorption()` answers it directly: fitting the noise-only model
   to quasi-hyperbolic data inflates the discount rate by 1.14 to 1.78 times as
   beta falls from 0.95 to 0.80. The mechanism transfers; the numbers are
   specific to each form.
3. Priority. Lopez-Guzman et al. (2018, *PLOS ONE* 13(1): e0191357) show that
   omitting risk attitudes from a hyperbolic model distorts estimated discount
   rates and can be misread as an individual difference in impulsivity. That is
   the same argument in a different variable. It is now cited and the framing
   is narrowed to the present-bias analogue plus the failure of the diagnostic.

**Round five, 5 August 2026.** The package was given to a second set of
language models, this time with code execution and a brief to break it. Three
of their claims did not survive checking: that the k grid caps the inflation
factor (widening it to 2.0 changes k_hat by 0.0001), that the results are
seed-dependent (seven seeds give inflation 2.99 to 3.03 and zero power for the
direct test in every one), and that allowing negative bias values raises the
test's size to 0.72 (that edit evaluates the null at the grid's first point,
-0.3, instead of at zero; corrected, the size is 0.107, which is what theory
gives for an unconstrained parameter at a critical value of 2.706).

One claim did survive, and it was the important one. The earlier conclusion
that the direct test's failure is "structural" and that "no improvement in
estimating k can rescue the procedure" was an over-reading of a single design.
`design_dependence()` in `akrasia_bounds.py` shows why. In a narrow-reward
design every trial with DV > 0 already lies inside the band where the bias can
act, pooling has nothing to dilute, and the test supplied with the true k
recovers 0.415 power at b = 0.35 and 0.785 at b = 0.5. The test with a fitted
k still gets nothing, because absorption inflates k_hat far enough that the
window computed from it is empty in 96.5% and 99.8% of datasets. So the
direct test fails in both regimes but for different reasons, and only in the
second is circularity what costs the power. The manuscript now says this, and
the general claim is withdrawn.

**Round six, 9 August 2026.** The package assembled in round five had not
itself been read by anyone: it was built to hold the response to round five,
after the reviewers had reported. A sixth pass was run over it. Two things came
back.

1. Round five was wrong to dismiss the grid objection, and the dismissal is
   above in this file. A reviewer had said the k grid caps the inflation
   factor; round five checked that on the broad factorial design, where
   widening the grid moves k_hat by 0.0001, and recorded the claim as refuted.
   The objection was about the design where the estimate is actually pushed
   hard. In the narrow-reward design with the grid capped at 0.60, **63.5% of
   the b = 0.5 estimates sat exactly on the bound and the median estimate was
   the bound itself**. The quoted values 0.44 and 0.55 were means of a censored
   distribution and were artefacts of where the search stopped.
   `design_dependence()` now searches to 5.00 at the same spacing and records
   the grid, the censoring share, and the skew. The manuscript quotes the
   median — 0.449 and 0.729 against a true 0.10, factors of 4.5 and 7.3 —
   because the mean is not grid-stable here: over part of the sample the
   likelihood is close to monotone in k, so 25.7% of datasets return k_hat > 1
   and the sample mean keeps rising as the grid is widened while the median
   settles. **[Round seven: the reason given in this sentence is wrong — see
   below. The values 0.449 and 0.729 are not affected.]** None of the powers or
   empty-window fractions in Section 4 depend on the grid, and the broad-design
   result, including the headline threefold inflation, is unchanged.
2. Two verification defects. `verify_manuscript.py` tested a Monte-Carlo power
   estimate for exact equality with zero, which is a seed lock rather than a
   check — re-running the simulation under six other seeds made it fail. It now
   tests against the one-sided upper bound the manuscript actually claims. And
   the manuscript's own description of what the verifier does was too strong;
   both it and this file now state the coverage limits found by mutation
   testing.

**Round seven, 9 August 2026.** The round-six package was itself given to a
hostile reviewer with code execution. All of Section 4's numbers reproduced
independently, the tau grid was checked and is not censored, and determinism
held byte for byte. One substantive error came back, in the paragraph round six
had just written.

1. The stated reason for quoting the median was wrong. Round six had written
   that "the likelihood is close to monotone in k" over part of the sample and
   offered the share of estimates above 1 as evidence. That is a non-sequitur:
   searching to k = 100 shows those are ordinary interior maxima. **Exactly one
   dataset of the 600** has a monotone profile and no finite maximum, and that
   single dataset is what drives the mean — extending the search from 5 to 100
   moves the sample mean from 0.87 to 1.12 and the median from 0.729 to 0.730.
   The manuscript now says this instead, which is both true and a stronger
   statement. The reported values 0.449 and 0.729 are unchanged.
2. The three-digit precision was not defensible. Everything in Section 4 is a
   Monte-Carlo estimate from 600 datasets. `design_dependence()` now runs
   fifteen further seeds and records them: the median k_hat at b = 0.5 ranges
   over [0.674, 0.749] (sd 0.021) and the true-k power over [0.732, 0.782]
   (sd 0.014). The manuscript quotes that spread and says the third digit
   should not be read as informative.

Smaller items from the same round: the narrow design's specification (rewards,
trial count, dataset count) had no check and now has one; five directional
claims in the new Section 4 could be reversed without tripping anything and now
cannot; a stale `.tex` export still carrying the round-five numbers was
regenerated; and the check count quoted here, in the manuscript and in the cover
letter was corrected.

The round-five and round-six entries above are left as written, with these
corrections attached, rather than edited to look as though each objection had
been handled correctly the first time.

## Licence

Code: MIT. Figures and text: CC-BY 4.0.
