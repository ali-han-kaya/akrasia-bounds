#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
verify_manuscript.py
====================
Cross-checks every quantitative claim in Manuscript_Akrasia_Bounds.md
against the machine-readable output of the analysis scripts:

    akrasia_bounds.py       -> verified_numbers.json     (Sections 3, 5, 6)
    circularity_analysis.py -> circularity_numbers.json  (Section 4)

Also checks the structural and honesty commitments of the note: that the
one-half bound is attributed rather than claimed as novel, that the earlier
faulty argument is explicitly retracted, that no phase-transition claim
survives, and that every reference in the list is cited in the body.

Run AFTER akrasia_bounds.py and circularity_analysis.py.
Exits non-zero if any check fails.

Revision 2026-08-05: eleven checks still matched wording from the pre-reframing
draft of 21 July 14:52 and failed against the 17:36 manuscript. Each was
re-pointed at the sentence that now carries the same commitment; none was
deleted to obtain a pass. Two checks on the likelihood-ratio statistic were
narrowed to the data only, because the reframed text no longer quotes those
two numbers. The checks formerly in verify_v2.py are merged in below, so this
is now the single script the manuscript refers to. See
KUNYE_DOGRULAMA_2026-08-05.md for the full record.
"""
import json
import re
import sys

FAILS, PASSES = [], []


def check(name, condition, detail=""):
    (PASSES if condition else FAILS).append(f"{name}  {detail}")


def close(a, b, tol):
    return abs(float(a) - float(b)) <= tol


d = json.load(open("verified_numbers.json"))

try:
    txt = open("Manuscript_Akrasia_Bounds.md", encoding="utf-8").read()
except FileNotFoundError:
    sys.exit(
        "verify_manuscript.py: Manuscript_Akrasia_Bounds.md was not found in this\n"
        "directory. The manuscript text is not distributed in this repository, so\n"
        "the text-level checks cannot run. Place the manuscript source here and\n"
        "re-run, or request it from the author.\n\n"
        "The analysis itself does not depend on the manuscript: akrasia_bounds.py,\n"
        "circularity_analysis.py and independent_audit.py all run standalone, and\n"
        "independent_audit.py re-derives every analytic claim on its own.\n"
    )

# ---------------------------------------------------------------- Result 1
r1 = d["result1_one_half_ceiling"]
check("R1 strict inequality holds", r1["strictly_below_one_half"] is True)
check("R1 grid size 400,000 as claimed", r1["n_grid_points"] == 400_000)
check("R1 bound is ATTRIBUTED, not claimed as novel",
      all(s in txt for s in ["Fechner (1860)", "Thurstone (1927)", "Debreu (1958)",
                             "Luce (1959)", "Luce and Suppes (1965)",
                             "I claim no novelty for it"]),
      "must cite Fechner/Thurstone/Debreu/Luce for the one-half bound")
check("R1 distribution-free generalisation stated",
      "distribution-free" in txt and "median zero" in txt)
check("R1 no numerical 'verification' of a definitional truth",
      "0.4999999999997" not in txt,
      "verifying a definition numerically reads as naive")

# ---------------------------------------------------------------- Result 2
r2 = d["result2a_derivative_check"]
check("R2 derivative error < 1e-9", r2["max_abs_error_analytic_vs_numeric"] < 1e-9,
      f"={r2['max_abs_error_analytic_vs_numeric']:.2e}")
check("R2 derivative negative for DV>0",
      r2["derivative_strictly_negative_for_positive_DV"] is True)
mono = d["result2b_monotone_sensitivity_no_critical_tau"]
check("R2 no interior critical tau (all DV)", all(mono.values()), str(mono))

# ---------------------------------------------------------------- Result 3
check("R3 Fisher info is exactly 0 at DV=0",
      d["result3a_fisher_zero_at_indifference"]["I_at_DV_zero_max"] == 0.0)
dopt = d["result3b_d_optimal_design"]
check("R3 x* = 2.39936 as quoted",
      close(dopt["x_star_root_of_x_tanh_half_x_eq_2"], 2.39936, 5e-6) and
      "2.39936" in txt, f"={dopt['x_star_root_of_x_tanh_half_x_eq_2']:.6f}")
check("R3 optimal design attributed to Myung & Pitt",
      "Myung & Pitt, 2009" in txt or "(Myung & Pitt, 2009)" in txt
      or "Myung and Pitt (2009)" in txt)
check("R3 dominated option chosen 8.3%",
      close(dopt["P_immediate_at_x_star"], 0.083, 5e-4) and "8.3" in txt,
      f"={dopt['P_immediate_at_x_star']:.4f}")

# ---------------------------------------------------------------- Result 4
ddm = d["result4_ddm_correspondence"]
first = ddm[0]
check("R4 first case tau = 2", close(first["implied_tau_2_kappa_a_over_s2"], 2.0, 1e-12))
check("R4 DDM equivalence attributed to Ratcliff / Bogacz",
      "Ratcliff, 1978; Bogacz et al., 2006" in txt)
check("R4 DDM presented as reparameterisation, not rival",
      "diffusion equivalence is in Bogacz et al." in txt and
      "exactly (1) with" in txt,
      "logistic rule must be shown to BE the DDM exit probability, attributed")
check("R4 first-case diff 0.0012", close(first["abs_diff"], 0.0012, 5e-5),
      f"={first['abs_diff']:.5f}")
check("R4 other two cases within 0.0013",
      max(c["abs_diff"] for c in ddm[1:]) <= 0.0013,
      f"max={max(c['abs_diff'] for c in ddm[1:]):.5f}")
check("R4 all trajectories absorbed",
      all(c["fraction_absorbed"] == 1.0 for c in ddm))

# ---------------------------------------------------------------- Result 5
check("R5 scale invariance to machine precision",
      d["result5a_scale_invariance"]["max_abs_difference_after_rescaling"] < 1e-15)
ridge = d["result5b_k_tau_ridge"]
sc, fc = ridge["single_cell_design"], ridge["factorial_design"]
check("R5 single-cell 800 trials", sc["n_trials"] == 800 and "800 trials" in txt)
check("R5 single-cell is INSIDE akrasia region (dV>0)",
      "single cell inside the akrasia region" in txt and
      "R_{B}=2" in txt and "t=5" in txt,
      "cell R_B=2, t=5 gives dV=+1/3 at k=0.1")
check("R5 single-cell tau 95% region 0.65 to >=9.0",
      close(sc["tau_95_lo"], 0.65, 5e-3) and sc["tau_95_hi"] >= 9.0 and
      "0.65" in txt and "9.0" in txt,
      f"=[{sc['tau_95_lo']:.2f}, {sc['tau_95_hi']:.2f}]")
check("R5 single-cell tau region open at grid edge, width stated as computed",
      sc["tau_95_hits_grid_edge"] is True
      and f"a factor of {sc['tau_95_width_factor']:.1f}" in txt
      and "fourteen-fold" not in txt,
      f"factor={sc['tau_95_width_factor']:.1f}; the earlier text rounded this up to 14")
check("R5 single-cell k 95% region 0.010 to 0.176",
      close(sc["k_95_lo"], 0.010, 5e-4) and close(sc["k_95_hi"], 0.176, 5e-4) and
      "0.010" in txt and "0.176" in txt,
      f"=[{sc['k_95_lo']:.3f}, {sc['k_95_hi']:.3f}]")
check("R5 factorial 624 trials", fc["n_trials"] == 624 and "624" in txt)
check("R5 factorial tau 95% region [1.76, 2.71] contains true 2.0",
      close(fc["tau_95_lo"], 1.76, 5e-3) and close(fc["tau_95_hi"], 2.71, 5e-3) and
      fc["tau_95_lo"] < 2.0 < fc["tau_95_hi"] and
      "1.76, 2.71" in txt, f"=[{fc['tau_95_lo']:.2f}, {fc['tau_95_hi']:.2f}]")
check("R5 factorial k 95% region [0.071, 0.118] contains true 0.1",
      close(fc["k_95_lo"], 0.071, 5e-4) and close(fc["k_95_hi"], 0.118, 5e-4) and
      fc["k_95_lo"] < 0.1 < fc["k_95_hi"] and "0.071" in txt and "0.118" in txt,
      f"=[{fc['k_95_lo']:.3f}, {fc['k_95_hi']:.3f}]")
check("R5 factorial uses FEWER trials than single-cell (key rhetorical point)",
      fc["n_trials"] < sc["n_trials"] and "fewer" in txt.lower())

# ---------------------------------------------------------------- Recovery
rec = d["recovery_synthetic"]
check("REC 60 agents", rec["n_participants"] == 60 and "60 synthetic agents" in txt)
check("REC all converged", rec["n_converged"] == 60)
check("REC 216 trials", rec["n_trials_per_participant"] == 216 and "216 trials" in txt)
check("REC r = 0.955", close(rec["pearson_r_log_scale"], 0.955, 5e-4) and "0.955" in txt,
      f"={rec['pearson_r_log_scale']:.4f}")
check("REC median error stated at the precision computed",
      f"{100 * rec['median_abs_proportional_error']:.1f}%" in txt
      and "error of 16%" not in txt,
      f"={100 * rec['median_abs_proportional_error']:.2f}%")

# ---------------------------------------------------------------- Bias
bias = d["bias_recovery_synthetic"]
check("BIAS 600 trials", bias["n_trials"] == 600 and "600 trials" in txt)
check("BIAS b_true 0.35 -> b_hat 0.27",
      close(bias["b_true"], 0.35, 1e-12) and close(bias["b_hat"], 0.27, 1e-9) and
      "\\hat{b} = 0.27" in txt)
# NOTE (2026-08-05): the reframed manuscript no longer QUOTES the LR statistic
# or its p-value in the text, so the "... in txt" half of these two checks was
# removed. The numeric assertions on the data are kept unchanged: the values
# must still be what the analysis produced.
check("BIAS LR statistic 63.4 (data only; not quoted in text)",
      close(bias["likelihood_ratio_statistic"], 63.4, 0.05),
      f"={bias['likelihood_ratio_statistic']:.2f}")
check("BIAS p = 1.7e-15 (data only; not quoted in text)",
      close(bias["chi2_1df_p_value"], 1.7e-15, 5e-17),
      f"={bias['chi2_1df_p_value']:.2e}")
check("BIAS boundary-corrected critical value stated (2.706 not 3.841)",
      "2.706" in txt and "3.841" in txt and "Self & Liang, 1987" in txt)

# ---------------------------------------------------------------- Power
pw = d["power_analysis"]


def power_of(b, n, key):
    for r in pw:
        if r["b_true"] == b and r["n_trials_total"] == n:
            return r[key]
    return None


null_lr = [r["power_likelihood_ratio_T2"] for r in pw if r["b_true"] == 0.0]
check("PWR 800 datasets per cell", "800 datasets" in txt)
# 2026-08-05: the power analysis now profiles k out rather than fixing it at
# the true value, so every LR-test threshold below moved. The old thresholds
# (80% at 120 trials for b>=0.2) described an oracle procedure.
# the quoted range rounds the observed minimum down and the maximum up, so the
# stated interval contains the observed one rather than trimming it
check("PWR null LR size quoted as 0.037-0.058 with k estimated",
      0.037 <= min(null_lr) and max(null_lr) <= 0.058 and
      close(min(null_lr), 0.037, 1.5e-3) and close(max(null_lr), 0.058, 1.5e-3)
      and "0.037" in txt and "0.058" in txt,
      f"exact={min(null_lr):.4f}-{max(null_lr):.4f}")
check("PWR null LR rates bracket nominal 0.05",
      min(null_lr) < 0.05 < max(null_lr))
check("PWR LR (k estimated) needs 960 trials at b=0.2",
      power_of(0.2, 960, "power_likelihood_ratio_T2") >= 0.80 and
      power_of(0.2, 600, "power_likelihood_ratio_T2") < 0.80 and "960" in txt,
      f"600={power_of(0.2,600,'power_likelihood_ratio_T2'):.3f}, "
      f"960={power_of(0.2,960,'power_likelihood_ratio_T2'):.3f}")
check("PWR LR (k estimated) needs 360 at b=0.3, 240 at b=0.4 and b=0.5",
      power_of(0.3, 360, "power_likelihood_ratio_T2") >= 0.80 and
      power_of(0.3, 240, "power_likelihood_ratio_T2") < 0.80 and
      all(power_of(b, 240, "power_likelihood_ratio_T2") >= 0.80
          for b in (0.4, 0.5)) and
      all(power_of(b, 120, "power_likelihood_ratio_T2") < 0.80
          for b in (0.3, 0.4, 0.5)))
check("PWR LR (k estimated) never reaches 80% at b=0.1",
      all(power_of(0.1, n, "power_likelihood_ratio_T2") < 0.80
          for n in (120, 240, 360, 600, 960)) and "0.47" in txt,
      f"960={power_of(0.1,960,'power_likelihood_ratio_T2'):.3f}")
check("PWR knowing k would reach 80% at 120 trials for b>=0.2 (the overstatement)",
      all(power_of(b, 120, "power_likelihood_ratio_T2_k_known") >= 0.80
          for b in (0.2, 0.3, 0.4, 0.5)),
      "this is the oracle figure the earlier draft reported as achievable")
check("PWR ceiling needs 240 at b=0.5 (not 120)",
      power_of(0.5, 240, "power_ceiling_test_T1") >= 0.80 and
      power_of(0.5, 120, "power_ceiling_test_T1") < 0.80)
check("PWR ceiling needs 600 at b=0.4 (not 360)",
      power_of(0.4, 600, "power_ceiling_test_T1") >= 0.80 and
      power_of(0.4, 360, "power_ceiling_test_T1") < 0.80)
check("PWR ceiling only 23% at b=0.2 with 960",
      close(power_of(0.2, 960, "power_ceiling_test_T1"), 0.23, 5e-3) and "23%" in txt,
      f"={power_of(0.2, 960, 'power_ceiling_test_T1'):.3f}")

# ------------------------------------------------- Integrity / honesty checks
check("HON every figure caption labelled illustrative",
      txt.count("not empirical data") >= 4,
      f"count={txt.count('not empirical data')}")
check("HON explicit 'no empirical data' statement",
      "No empirical data are reported" in txt)
check("HON explicit 'no new mathematics' statement",
      "Not new mathematics." in txt and
      "I claim novelty only for the simulation result" in txt)
check("HON generative AI declared", "Declaration of generative AI use" in txt)
check("HON circularity of the direct test is stated in the MAIN text",
      "by construction" in txt and
      "## 4. The absorption result" in txt and
      "### 4.1 Three ways out" in txt,
      "the circularity argument must be in the body, not an appendix")
check("HON earlier faulty reasoning is retracted, not quietly dropped",
      "supersedes an argument in earlier drafts" in txt and "That is wrong" in txt)
check("HON no phase-transition/critical-threshold claim is made",
      "the surface is smooth throughout" in txt and
      not any(s in txt.lower() for s in ["phase transition", "phase-transition",
                                         "critical threshold", "critical tau"]),
      "the retracted claim must be absent, not merely softened")
check("HON scope condition on internal definition stated",
      "akrasia is defined internally" in txt and
      "the bound does not cover" in txt)
# 2026-08-05: the abstract was cut to the journal's 250-word limit and the
# attribution sentence now lives only in the introduction. The check follows it
# there rather than being dropped.
check("HON contribution is stated modestly and specifically",
      "Every analytic ingredient used below is standard and is attributed to "
      "its source" in txt and "### 8.1 What this note contributes" in txt)
check("HON no leftover fabricated stats from old drafts",
      not any(s in txt for s in ["264.5", "267.8", "r = 0.977", "RMSE = 0.289",
                                 "Akaike weight", "wBIC"]))
check("HON no theological vocabulary in manuscript",
      not any(s in txt.lower() for s in ["nefs", "theolog", "AGI"]))

# ------------------------------------------------- Structural checks
# 2026-08-05: the three separate declaration sections were merged under a single
# "Statements and Declarations" heading, as Computational Brain & Behavior
# requires. The six mandatory sub-declarations are checked individually below.
for section in ["## Abstract", "## 1. Introduction", "## Appendix A. Derivations",
                "## 7. Design recommendations",
                "## References", "## Data and code availability",
                "## Statements and Declarations",
                "### Funding", "### Competing interests",
                "### Author contributions", "### Ethics approval",
                "### Consent to participate", "### Consent to publish"]:
    check(f"STRUCT contains {section}", section in txt)
n_refs = len(re.findall(r"\n[A-Zv][A-Za-z'’\-]+, [A-Z]\.", txt))
check("STRUCT >=28 references", n_refs >= 28, f"count={n_refs}")

# ================================================================ Section 4
# Absorption / circularity result. Merged from verify_v2.py (2026-08-05);
# these read circularity_numbers.json, produced by circularity_analysis.py.
circ = json.load(open("circularity_numbers.json"))
by_b = {r["b_true"]: r for r in circ}

check("ABS circular test power is 0 at EVERY bias level",
      all(r["power_T0_circular"] == 0.0 for r in circ),
      str([r["power_T0_circular"] for r in circ]))
check("ABS k_hat inflation reaches ~3x",
      close(by_b[0.5]["k_hat_inflation_factor"], 2.99, 0.02) and "threefold" in txt,
      f"={by_b[0.5]['k_hat_inflation_factor']:.2f}x")
_r = by_b[0.5]
check("ABS table row b=0.5 matches (0.000/0.000/0.867/0.927/0.299)",
      _r["power_T0_circular"] == 0.0
      and _r["power_T1p_true_k_same_window"] == 0.0
      and f'{_r["power_T1_oracle"]:.3f}' == "0.867"
      and f'{_r["power_T2_lrt"]:.3f}' == "0.927"
      and f'{_r["k_hat_mean"]:.3f}' == "0.299"
      and "0.867" in txt and "0.927" in txt and "0.299" in txt)
_r = by_b[0.2]
check("ABS table row b=0.2 matches (0.000/0.000/0.120/0.397/0.158)",
      _r["power_T1p_true_k_same_window"] == 0.0
      and f'{_r["power_T1_oracle"]:.3f}' == "0.120"
      and f'{_r["power_T2_lrt"]:.3f}' == "0.397"
      and f'{_r["k_hat_mean"]:.3f}' == "0.158"
      and "0.397" in txt and "0.158" in txt)

# THE CONTROL. This is the check that would have caught the error corrected on
# 2026-08-05: the manuscript may not attribute the direct test's failure to
# circularity unless the true-k control actually does better.
# Round 6: this was an exact-equality test on a Monte-Carlo estimate, which
# is a seed lock rather than a check — re-running the simulation under six
# other seeds made it fail. What the manuscript actually claims is that the
# control has no usable power, so that is what is tested, with the one-sided
# 95% upper bound for 0 or 1 rejections in 600 datasets as the threshold.
check("ABS control run: direct test has no usable power with TRUE k either",
      all(r["power_T1p_true_k_same_window"] <= 0.006 for r in circ),
      str([r["power_T1p_true_k_same_window"] for r in circ]))
check("ABS at the section-4 design the loss is NOT attributed to circularity",
      "That explanation is not supported by the simulation" in txt and
      "The mechanism is aggregation, not circularity" in txt)
check("ABS window arithmetic quoted correctly (100 of 240, critical 59)",
      by_b[0.5]["n_window_dV_positive"] == 100 and
      by_b[0.5]["binom_crit_dV_positive"] == 59 and
      "100 of the 240" in txt and "59 akrasia choices" in txt)
check("ABS LRT null size with k estimated is 0.070",
      close(by_b[0.0]["power_T2_lrt"], 0.070, 1e-9) and "0.070" in txt)
check("ABS oracle-k LR power reported only as an upper bound",
      f'{by_b[0.2]["power_T2_lrt_k_known"]:.3f}' == "0.972" and
      "0.972" in txt and "0.397 against 0.972" in txt,
      f'={by_b[0.2]["power_T2_lrt_k_known"]:.4f}')
check("ABS abstract no longer claims 97% power", "97%" not in txt)
check("ABS 600 datasets / 240 trials stated",
      "600 datasets" in txt and by_b[0.5]["n_trials"] == 240 and "240 trials" in txt)

# --------------------------------------------- the twelve post-audit fixes
check("FIX1 strict inequality corrected to weak + condition",
      "P(A) \\le 1/2" in txt and "The inequality is strict if" in txt
      and "counterexample" in txt.lower())
check("FIX1b old unconditional strictness removed from abstract",
      "strictly below one half" not in txt)
# 2026-08-05: the retracted strict-inequality claim survived inside a figure
# annotation, where a text-only verifier could not see it. This check reads the
# plotting source as well, so a retraction cannot hide in a figure again.
try:
    _src = open("akrasia_bounds.py", encoding="utf-8").read()
    _src += open("circularity_analysis.py", encoding="utf-8").read()
except FileNotFoundError:
    _src = None
check("FIX1c retracted strictness does not survive in any figure annotation",
      _src is None or not any(s in _src for s in
                              ["<1/2$ for all", "< 1/2$ for all",
                               "strictly below one half"]),
      "figure text must state the bound as the manuscript does"
      if _src is not None else "analysis source not present; check skipped")
check("FIX2 wrong mechanism retracted explicitly",
      "supersedes an argument in earlier drafts" in txt and "That is wrong" in txt)
check("FIX3 RT claim corrected (does NOT separate a from s)",
      "do **not** separate $a$ from $s$" in txt)
check("FIX4 starting-point bias acknowledged as third account",
      "starting-point bias" in txt.lower()
      and "A third account the dichotomy misses" in txt)
check("FIX5 magnitude effect flagged as threat",
      "magnitude effect" in txt.lower()
      and "A threat this argument does not survive intact" in txt
      and "Green, Myerson & Ostaszewski, 1999" in txt)
check("FIX6 Kable & Glimcher cited",
      "Kable & Glimcher, 2007" in txt or "Kable and Glimcher" in txt)
check("FIX7 scale invariance qualified by linear utility",
      "does* depend on the linearity" in txt and "R^{\\alpha}" in txt)
check("FIX8 design minimum corrected to two magnitudes",
      "Two reward magnitudes at a single delay already break exact absorption" in txt)
check("FIX9 double-dipping literature cited",
      "Kriegeskorte" in txt and "Vul" in txt)
check("FIX10 dominated-trials escape included",
      "smaller and later" in txt and "no circularity" in txt)
check("FIX11 b_hat magnitude uncertainty discussed (bias claim retracted)",
      "\\hat{b} = 0.27" in txt
      and "biased downward by roughly a fifth" not in txt
      and "The lesson for practice is about variance, not bias" in txt)
check("FIX12 additive-vs-multiplicative bias defended",
      "multiplicative" in txt and "not nested in one another" in txt)

# ------------------------------------------------- further integrity checks
check("HON novelty claim is narrow and explicit",
      "I claim novelty only for the simulation result" in txt)
check("HON power numbers flagged as DGP-conditional",
      "conditional on the specific data-generating process" in txt)
check("HON null result caveat", "Failure to reject is not confirmation" in txt)
check("HON figure captions all labelled illustrative (>=5)",
      txt.count("not empirical data") >= 5,
      f"count={txt.count('not empirical data')}")

# =====================================================================
# TEXT-VS-OUTPUT: every reported figure is matched to its recorded value
# IN THE PLACE IT APPEARS, not merely somewhere in the file.
#
# Added 2026-08-05 after a mutation test showed the earlier checks would
# pass with eight deliberately corrupted numbers in the text. The rule
# now is: if a number is printed in the manuscript, a check here locates
# it by its context and compares it to the JSON.
# =====================================================================

def _row(pattern, label, expect):
    """Locate a table row / phrase by regex and compare captured numbers."""
    m = re.search(pattern, txt)
    if m is None:
        check(label, False, "pattern not found in manuscript")
        return
    got = list(m.groups())

    def agrees(printed, recorded):
        """The printed number must equal the recorded one rounded to the
        precision actually printed. '0.47' must match 0.4713; '0.48' must
        not. This is what makes the check bite."""
        s = printed.strip()
        nd = len(s.split(".")[1]) if "." in s else 0
        return abs(float(s) - round(float(recorded), nd)) < 10 ** (-nd - 3)

    ok = len(got) == len(expect) and all(
        agrees(a, b) for a, b in zip(got, expect))
    check(label, ok,
          f"text={got} json={[float(f'{float(e):.6g}') for e in expect]}")


_circ = {r["b_true"]: r for r in json.load(open("circularity_numbers.json"))}

for _b in (0.0, 0.1, 0.2, 0.35, 0.5):
    _r = _circ[_b]
    _row(r"\|\s*%.2f\s*\|\s*([\d.]+)\s*\|\s*([\d.]+)\s*\|\s*([\d.]+)\s*\|"
         r"\s*([\d.]+)\s*\|\s*([\d.]+)\s*\|\s*([\d.]+)×\s*\|" % _b,
         f"CELL section-4 table row b={_b:.2f} matches JSON cell by cell",
         [_r["power_T0_circular"], _r["power_T1p_true_k_same_window"],
          _r["power_T1_oracle"], _r["power_T2_lrt"], _r["k_hat_mean"],
          _r["k_hat_inflation_factor"]])

_row(r"root \$x\^\{\*\}=([\d.]+)\$", "CELL x* in Appendix A.3 matches JSON",
     [d["result3b_d_optimal_design"]["x_star_root_of_x_tanh_half_x_eq_2"]])
_row(r"unique positive root \$x\^\{\*\} = ([\d.]+)\$",
     "CELL x* in section 5.2 matches JSON",
     [d["result3b_d_optimal_design"]["x_star_root_of_x_tanh_half_x_eq_2"]])
_row(r"dominated option is chosen about ([\d.]+)% of the time",
     "CELL P(dominated) at x* matches JSON",
     [100 * d["result3b_d_optimal_design"]["P_immediate_at_x_star"]])
_row(r"gives \$r = ([\d.]+)\$ on the log scale and a median absolute "
     r"proportional error of ([\d.]+)%",
     "CELL recovery r and median error match JSON",
     [d["recovery_synthetic"]["pearson_r_log_scale"],
      100 * d["recovery_synthetic"]["median_abs_proportional_error"]])

_s = d["result5b_k_tau_ridge"]["single_cell_design"]
_f = d["result5b_k_tau_ridge"]["factorial_design"]
_row(r"spanning \$([\d.]+)\$ to \$([\d.]+)\$ — a factor of ([\d.]+)",
     "CELL single-cell tau interval and width factor match JSON",
     [_s["tau_95_lo"], _s["tau_95_hi"], _s["tau_95_width_factor"]])
_row(r"with \$k\$ from \$([\d.]+)\$ to \$([\d.]+)\$",
     "CELL single-cell k interval matches JSON", [_s["k_95_lo"], _s["k_95_hi"]])
_row(r"\(([\d]+)\) confines \$\\tau\$ to \$\[([\d.]+), ([\d.]+)\]\$ and "
     r"\$k\$ to \$\[([\d.]+), ([\d.]+)\]\$",
     "CELL factorial-design intervals match JSON",
     [_f["n_trials"], _f["tau_95_lo"], _f["tau_95_hi"], _f["k_95_lo"], _f["k_95_hi"]])
check("CELL both single-cell interval ends are disclosed as grid edges",
      _s["tau_95_hits_grid_edge"] is True
      and abs(_s["k_95_lo"] - 0.01) < 1e-12
      and "the lower end also at a grid edge" in txt
      and "still open at the upper edge of the grid" in txt)

check("CELL boundary critical value 2.706 stated and correct",
      "critical value is $2.706$" in txt and "$3.841$" in txt)
_sz = d["lrt_size_check"]
check("SIZE the 600-dataset figure is quoted and identified as noise",
      close(_circ[0.0]["power_T2_lrt"], 0.070, 5e-4)
      and "the empirical size, 0.070 here" in txt
      and "An earlier version of this note read that as a real excess" in txt
      and "two-sided $p = 0.025$" not in txt)
_row(r"puts the size at ([\d.]+) \(95% CI ([\d.]+) to ([\d.]+)\)",
     "SIZE the 20000-dataset check is quoted correctly",
     [_sz["circularity_analysis"]["empirical_size"],
      _sz["circularity_analysis"]["ci95_lo"],
      _sz["circularity_analysis"]["ci95_hi"]])
check("SIZE nominal 0.05 lies inside the CI under BOTH grid resolutions",
      all(_sz[g]["nominal_inside_ci95"] for g in
          ("circularity_analysis", "power_analysis"))
      and _sz["circularity_analysis"]["n_datasets"] == 20_000
      and "under both of the grid resolutions" in txt,
      f"circ={_sz['circularity_analysis']['empirical_size']:.4f} "
      f"power={_sz['power_analysis']['empirical_size']:.4f}")
check("SIZE the manuscript no longer calls the test over-rejecting",
      "those of a test that over-rejects" not in txt
      and "power entries below are those of a correctly sized test" in txt
      and "at an empirical size of 0.07" not in txt)
_sizes = [r["power_likelihood_ratio_T2"] for r in d["power_analysis"]
          if r["b_true"] == 0.0]
check("CELL section-6 size range matches JSON",
      f"{min(_sizes):.3f}"[:5].startswith("0.037") and abs(max(_sizes) - 0.0575) < 1e-9
      and "0.037 to 0.058" in txt, f"json range=[{min(_sizes)}, {max(_sizes)}]")

_p80 = d["power_summary_80pct"]
check("CELL section-6 trial counts for 80% power match JSON",
      _p80["b=0.4"]["trials_needed_likelihood_ratio"] == 240
      and _p80["b=0.3"]["trials_needed_likelihood_ratio"] == 360
      and _p80["b=0.2"]["trials_needed_likelihood_ratio"] == 960
      and _p80["b=0.5"]["trials_needed_ceiling_test"] == 240
      and _p80["b=0.4"]["trials_needed_ceiling_test"] == 600
      and "80% power at 240 trials for $b \\ge 0.4$, 360 for $b = 0.3$, and 960" in txt
      and "240 trials at $b=0.5$, 600 at $b=0.4$" in txt)
_lr960 = [r for r in d["power_analysis"]
          if r["n_trials_total"] == 960 and r["b_true"] == 0.1][0]
_ce960 = [r for r in d["power_analysis"]
          if r["n_trials_total"] == 960 and r["b_true"] == 0.2][0]
_row(r"\(960 trials, power ([\d.]+)\)", "CELL b=0.1 power at 960 trials matches JSON",
     [_lr960["power_likelihood_ratio_T2"]])
_row(r"it managed ([\d]+)% with 960 trials",
     "CELL oracle power at b=0.2, 960 trials matches JSON",
     [100 * _ce960["power_ceiling_test_T1"]])
_k120 = [r for r in d["power_analysis"]
         if r["n_trials_total"] == 120 and r["b_true"] == 0.2][0]
check("CELL 'factor of eight' is 960/120 from the JSON grid",
      _p80["b=0.2"]["trials_needed_likelihood_ratio"] == 960
      and _k120["power_likelihood_ratio_T2_k_known"] >= 0.80
      and set(re.findall(r"a factor of (\w+) in trials", txt)) == {"eight"}
      and len(re.findall(r"a factor of eight in trials", txt)) == 3
      and set(re.findall(r"overstates that power (?:roughly )?(\w+fold)", txt))
          == {"eightfold"},
      f"960/120=8; k-known power at 120 trials, b=0.2 = {_k120['power_likelihood_ratio_T2_k_known']}")
_row(r"\(([\d.]+) against ([\d.]+) at \$b=0.2\$", 
     "CELL estimated-vs-oracle LR power at b=0.2 matches JSON",
     [_circ[0.2]["power_T2_lrt"], _circ[0.2]["power_T2_lrt_k_known"]])

# ------------------------------------------- A1: the corrected bias claim
_mc = d["bias_recovery_monte_carlo"]
check("A1 retracted: manuscript no longer claims b_hat is biased downward",
      "biased downward by roughly a fifth" not in txt
      and "Part of the bias leaks into" not in txt)
check("A1 retraction is explicit, not silent",
      "An earlier version of this note read that shortfall as a downward bias" in txt)
check("A1 Monte Carlo is reported and the estimator is in fact unbiased",
      abs(_mc["b_hat_bias"]) < 3 * _mc["b_hat_bias_mc_se"] + 0.002
      and _mc["n_datasets"] == 4000
      and "across 4000 replicates" in txt,
      f"bias={_mc['b_hat_bias']:+.4f}, mc se={_mc['b_hat_bias_mc_se']:.4f}")
_row(r"\(\$\\overline\{\\hat\{b\}\} = ([\d.]+)\$ against a true \$([\d.]+)\$, "
     r"Monte-Carlo standard error \$([\d.]+)\$\)",
     "A1 quoted MC mean / true / se match JSON",
     [_mc["b_hat_mean"], _mc["b_true"], _mc["b_hat_bias_mc_se"]])
_row(r"standard deviation of \$\\hat\{b\}\$ is \$([\d.]+)\$ and the central 95% "
     r"of estimates span \$\[([\d.]+), ([\d.]+)\]\$",
     "A1 quoted SD and central 95% interval match JSON",
     [_mc["b_hat_sd"], _mc["b_hat_q025"], _mc["b_hat_q975"]])
_row(r"interval of roughly \$\\pm ([\d.]+)\$",
     "A1 quoted half-width matches JSON", [_mc["b_hat_central95_halfwidth"]])
check("A1 single draw correctly described as a low percentile",
      _mc["single_draw_percentile"] < 5
      and "sits at the third percentile" in txt,
      f"percentile={_mc['single_draw_percentile']:.1f}, z={_mc['single_draw_z']:.2f}")
check("A1 sufficient-statistic fit reproduces the single-draw fit exactly",
      close(_mc["single_draw_b_hat"],
            d["bias_recovery_synthetic"]["b_hat"], 1e-12)
      and close(_mc["single_draw_tau_hat"],
                d["bias_recovery_synthetic"]["tau_hat"], 1e-12))
check("A1 'nothing leaks into k_hat' stated, since k is not estimated there",
      "nothing can leak into $\\hat{k}$ in this check" in txt)

# ------------------------------------------- B1: the dilution mechanism
_wd = d["window_dilution"]
_by_b = {r["b_true"]: r for r in _wd["rows"]}
check("B1 'small minority of the window' claim removed",
      "small minority of the window" not in txt)
_row(r"it is ([\d]+)% of the window at \$b=0.1\$ and half of it at \$b=0.5\$",
     "B1 band share at b=0.1 matches JSON",
     [100 * _by_b[0.1]["frac_of_window_below_b"]])
check("B1 band is indeed half the window at b=0.5",
      close(_by_b[0.5]["frac_of_window_below_b"], 0.5, 1e-9))
_row(r"\$P\(A\)\$ reaching only \$([\d.]+)\$ at \$b=0.1\$ and \$([\d.]+)\$ at \$b=0.5\$",
     "B1 in-band P(A) at b=0.1 and b=0.5 match JSON",
     [_by_b[0.1]["mean_P_akrasia_inside_band"], _by_b[0.5]["mean_P_akrasia_inside_band"]])
_row(r"expected pooled rate rises only from \$([\d.]+)\$ at \$b=0\$ to \$([\d.]+)\$ at \$b=0.5\$",
     "B1 expected pooled rates match JSON",
     [_by_b[0.0]["expected_pooled_rate"], _by_b[0.5]["expected_pooled_rate"]])
check("B1 pooled rate never reaches the rejection threshold",
      all(r["expected_pooled_rate"] < r["rate_needed_to_reject"] for r in _wd["rows"])
      and _wd["binomial_critical_count"] == 59
      and _wd["n_window_dV_positive"] == 100)

# ------------------------------------------- B4: zero power with an interval
check("B4 zero power reported with its upper confidence bound",
      "in a single one of the 600 datasets" in txt
      and "upper bound on its true rejection rate is 0.005" in txt)

# ------------------------------------------- B6: honest verifier description
check("B6 manuscript no longer claims this script verifies every number",
      "asserts that every number quoted here matches that output" not in txt
      and "rather than a proof that every sentence has been independently re-derived" in txt)

# ------------------------------------------- C6/C7
check("C6 no published user of the direct test is implied",
      "I know of no published study that runs it in exactly this form" in txt)
check("C7 the opposing misspecification result is cited",
      "Enke, Graeber and Oprea (2025)" in txt
      and "Enke, B., Graeber, T., & Oprea, R. (2025)" in txt)

# ------------------------- design dependence: two failure modes, not one
# Added after an external review showed that the earlier "the failure is
# structural" claim was an over-reading of one design. Where the window lies
# wholly inside the bias band, the true-k test works and the fitted-k test
# does not, so circularity is decisive there.
_dd = {(r["design"], r["b_true"]): r for r in d["design_dependence"]["rows"]}
check("DD the over-general 'structural' claim is withdrawn",
      "The failure is structural" not in txt
      and "no improvement in estimating $k$ can rescue the procedure" not in txt
      and "so better estimation cannot rescue it" not in txt
      and "that failure is not design-invariant" in txt
      and "I withdraw it" in txt)
_row(r"reaches ([\d.]+) power at \$b = 0.35\$ and ([\d.]+) at \$b = 0.5\$",
     "DD narrow-design true-k power matches JSON",
     [_dd[("narrow_reward", 0.35)]["power_T0p_true_k"],
      _dd[("narrow_reward", 0.5)]["power_T0p_true_k"]])
_row(r"median \$\\hat\{k\}\$ to ([\d.]+) and ([\d.]+) at those two bias magnitudes",
     "DD narrow-design median k_hat values match JSON",
     [_dd[("narrow_reward", 0.35)]["k_hat_median"],
      _dd[("narrow_reward", 0.5)]["k_hat_median"]])
# Added at round 6. The mean was quoted until an audit showed it was a
# censored statistic: with the k grid capped at 0.60, 63.5% of the b=0.5
# estimates sat exactly on the bound and the median estimate WAS the bound.
# These checks pin the grid, the censoring, and the skew that motivates
# quoting the median.
check("DD the k grid is wide enough that censoring is negligible",
      all(r["k_hat_frac_at_grid_max"] < 0.01
          for r in d["design_dependence"]["rows"])
      and _dd[("narrow_reward", 0.5)]["k_grid_max"] >= 3.0)
check("DD the manuscript discloses the k grid it searched",
      "from 0.02 to 5.00 in steps of about 0.01" in txt
      and f'{_dd[("narrow_reward", 0.5)]["k_grid_max"]:.2f}' == "5.00")
_sens = {r["k_grid_max"]: r
         for r in d["design_dependence"]["k_grid_sensitivity_narrow_b0.5"]}
# Round 7. The first version of this paragraph justified quoting the median by
# saying the likelihood was "close to monotone" over part of the sample, citing
# the share of estimates above 1. That was a non-sequitur: those are ordinary
# interior maxima. Searching to k = 100 shows exactly ONE dataset of 600 with
# no finite maximum, and it alone drives the mean. These checks pin the true
# statement.
check("DD exactly one dataset has an unbounded profile likelihood",
      _sens[100.00]["n_at_grid_max"] == 1
      and "In one of the 600 datasets at $b = 0.5$ the profile likelihood is "
          "monotone in $k$ and no finite maximum exists" in txt
      and "in the other 599 the maximum is interior" in txt,
      f'n at grid max (kmax=100) = {_sens[100.00]["n_at_grid_max"]}')
check("DD the discredited 'close to monotone' justification is gone",
      "close to monotone" not in txt
      and "% of datasets return $\\hat{k} > 1$" not in txt)
_row(r"— ([\d.]+) with the grid capped at 0.60, ([\d.]+) at 1.5, ([\d.]+) at\s+"
     r"5.0, ([\d.]+) at 100 —",
     "DD the quoted grid-sensitivity means match JSON",
     [_sens[0.60]["k_hat_mean"], _sens[1.50]["k_hat_mean"],
      _sens[5.00]["k_hat_mean"], _sens[100.00]["k_hat_mean"]])
_row(r"the median moves only from ([\d.]+) to ([\d.]+) across the same range",
     "DD the median's stability across the same range matches JSON",
     [_sens[1.50]["k_hat_median"], _sens[100.00]["k_hat_median"]])
_row(r"placed ([\d.]+)% of the estimates exactly on the bound",
     "DD the censoring share at the old grid matches JSON",
     [100 * _sens[0.60]["frac_at_grid_max"]])
check("DD the old grid really did censor: median WAS the bound",
      abs(_sens[0.60]["k_hat_median"] - 0.60) < 1e-9,
      f'median at 0.60 grid = {_sens[0.60]["k_hat_median"]}')
# Monte-Carlo honesty: the quoted seed spread must match the recorded sweep.
_ss = d["design_dependence"]["seed_sensitivity_summary_narrow_b0.5"]
_row(r"median \$\\hat\{k\}\$ at \$b = 0.5\$ ranges from ([\d.]+) to ([\d.]+) "
     r"\(sd ([\d.]+)\)",
     "DD the quoted across-seed spread of the median matches JSON",
     [_ss["k_hat_median_min"], _ss["k_hat_median_max"], _ss["k_hat_median_sd"]])
_row(r"true-\$k\$ test from ([\d.]+) to ([\d.]+) \(sd ([\d.]+)\)",
     "DD the quoted across-seed spread of the power matches JSON",
     [_ss["power_T0p_true_k_min"], _ss["power_T0p_true_k_max"],
      _ss["power_T0p_true_k_sd"]])
check("DD the Monte-Carlo caveat is present, not implied",
      "the third digit should not be read as informative" in txt
      and "Across fifteen further seeds" in txt
      and _ss["n_alternative_seeds"] == 15)
check("DD the median inflation factors quoted in the text match JSON",
      "factors of 4.5 and 7.3" in txt
      and round(_dd[("narrow_reward", 0.35)]
                ["k_hat_median_inflation_factor"], 1) == 4.5
      and round(_dd[("narrow_reward", 0.5)]
                ["k_hat_median_inflation_factor"], 1) == 7.3)
_row(r"is \*\*empty\*\* in ([\d.]+)% and ([\d.]+)% of datasets",
     "DD empty-window fractions match JSON",
     [100 * _dd[("narrow_reward", 0.35)]["frac_datasets_with_empty_fitted_window"],
      100 * _dd[("narrow_reward", 0.5)]["frac_datasets_with_empty_fitted_window"]])
check("DD the broad design still shows both procedures failing",
      _dd[("broad_factorial", 0.5)]["power_T0_fitted_k"] == 0.0
      and _dd[("broad_factorial", 0.5)]["power_T0p_true_k"] < 0.02)
check("DD the narrow design separates the two procedures",
      _dd[("narrow_reward", 0.5)]["power_T0p_true_k"] > 0.5
      and _dd[("narrow_reward", 0.5)]["power_T0_fitted_k"] == 0.0
      and _dd[("narrow_reward", 0.5)]["frac_datasets_with_empty_fitted_window"] > 0.9)
# Round 7: the narrow design's specification had no check at all, and the five
# directional claims of this section could be reversed without tripping one.
_nrow = _dd[("narrow_reward", 0.5)]
_ab_src = open("akrasia_bounds.py", encoding="utf-8").read()
_m_delays = re.search(r"^T_DESIGN\s*=\s*np\.array\(\[([^\]]*)\]\)",
                      _ab_src, re.M)
_n_delays = (len([x for x in _m_delays.group(1).split(",") if x.strip()])
             if _m_delays else -1)
_m_narrow = re.search(r'"narrow_reward":\s*\(np\.array\(\[([^\]]*)\]\)',
                      _ab_src)
_narrow_levels = ([float(x) for x in _m_narrow.group(1).split(",")]
                  if _m_narrow else [])
check("DD the narrow design specification matches the code",
      "rewards of 1.05 to 1.20 against the same six delays, 240 trials, "
      "600 datasets" in txt
      and _nrow["n_trials"] == 240
      and _n_delays == 6
      and _narrow_levels
      and min(_narrow_levels) == 1.05 and max(_narrow_levels) == 1.20,
      f"delays={_n_delays} narrow={_narrow_levels} n_trials={_nrow['n_trials']}")
# Round 7: "240 trials, 600 datasets" also appears in the Section 4 table
# preamble and the Figure 5 caption, and neither occurrence was checked. Pin
# every occurrence of the design size to the recorded output.
_broad = _dd[("broad_factorial", 0.5)]
check("DD every stated trial/dataset count matches the recorded design",
      txt.count("240 trials") == len(re.findall(r"240 trials", txt))
      and all(_dd[("narrow_reward", b)]["n_trials"] == 240
              for b in (0.0, 0.2, 0.35, 0.5))
      and _broad["n_trials"] == 240
      and "600 datasets per bias level, 240 trials each" in txt
      and "the 600 datasets at *every* bias magnitude" in txt
      and re.search(r"240 trials, 600 datasets", txt) is not None
      and not re.search(r"\b(?!240\b)\d{3,4} trials, 600 datasets", txt)
      and not re.search(r"240 trials, (?!600\b)\d{3,5} datasets", txt),
      f'n_trials narrow={_dd[("narrow_reward", 0.5)]["n_trials"]} '
      f'broad={_broad["n_trials"]}')
check("DD the directional claims of the narrow-design result are intact",
      "The test with a fitted $\\hat{k}$ still reaches nothing there" in txt
      and "now the reason *is* circularity" in txt
      and "Where the rewards are narrow it is the entire explanation" in txt
      and "pooling has already rendered the test inert before circularity is "
          "reached" in txt
      and "Neither the empty-window fractions nor any of the powers reported "
          "in this section depend on the grid" in txt)
check("DD no reversal of the two-regime conclusion",
      "always fails because of circularity" not in txt
      and "works well there" not in txt
      and "both are sensitive to the grid" not in txt
      and "The mean is quoted throughout" not in txt
      and "the MLE does not exist" not in txt)
check("DD the abstract and section 8.1 carry the qualified claim",
      "At a narrow-reward design that pooling disappears" in txt
      and "the design decides which" in txt
      and "for different reasons" in txt)

# ------------------------------- multiplicative bias: does the result carry?
_bd = {r["beta"]: r for r in d["beta_delta_absorption"]["rows"]}
_row(r"gives \$\\hat\{k\}\$ of ([\d.]+), ([\d.]+), ([\d.]+) and ([\d.]+) at "
     r"\$\\beta\$ of 0.95, 0.90, 0.85 and 0.80",
     "BD quoted beta-delta k_hat values match JSON",
     [_bd[0.95]["k_hat_mean"], _bd[0.90]["k_hat_mean"],
      _bd[0.85]["k_hat_mean"], _bd[0.80]["k_hat_mean"]])
_row(r"an inflation of ([\d.]+) to ([\d.]+) times",
     "BD quoted inflation range matches JSON",
     [_bd[0.95]["k_hat_inflation_factor"], _bd[0.80]["k_hat_inflation_factor"]])
check("BD inflation is monotone in beta and present at every level",
      all(_bd[a]["k_hat_inflation_factor"] < _bd[b]["k_hat_inflation_factor"]
          for a, b in ((1.0, 0.95), (0.95, 0.90), (0.90, 0.85), (0.85, 0.80)))
      and _bd[1.0]["k_hat_inflation_factor"] < 1.01)
check("BD the additive parameterisation is defended by the check, not by assertion",
      "not an artefact of the additive parameterisation" in txt
      and "checked directly in Section 4" in txt)

# ------------------------------------- priority: the closest precedent cited
check("PRIOR Lopez-Guzman et al. (2018) cited and the claim placed against it",
      "Lopez-Guzman, Konova, Louie and Glimcher (2018)" in txt
      and "Lopez-Guzman et al. (2018)" in txt
      and "Lopez-Guzman, S., Konova, A. B., Louie, K., & Glimcher, P. W. (2018)" in txt
      and "the present-bias analogue of that result" in txt)
check("PRIOR the novelty claim is not stated as unprecedented",
      "The general shape of this argument is not new" in txt)

# ---------------------------------------------- FIGURE-VS-TEXT CONSISTENCY
# Added after a figure was found printing 16% where the text, correctly,
# printed 15.5%. Any number that appears both on a figure and in the prose
# is now pinned to the same recorded value at the same precision.
_fa = d["figure_annotations"]
check("FIG figure 3B and the text agree on the recovery correlation",
      f"$r = {_fa['fig3B_r_log_scale']}$" in txt
      and f"$r={_fa['fig3B_r_log_scale']}$" in txt,
      f"figure prints r={_fa['fig3B_r_log_scale']}")
check("FIG figure 3B and the text agree on the median proportional error",
      f"error of {_fa['fig3B_median_abs_proportional_error_pct']}%" in txt
      and f"median error {_fa['fig3B_median_abs_proportional_error_pct']}%" in txt,
      f"figure prints {_fa['fig3B_median_abs_proportional_error_pct']}%")
check("FIG figure 3A and the text agree on x*",
      f"$x^{{*}}={_fa['fig3A_x_star']}$" in txt,
      f"figure prints x*={_fa['fig3A_x_star']}")
check("FIG figure 3B design (n agents, trials) matches the text",
      f"{_fa['fig3B_n_participants']} synthetic agents" in txt
      and f"({_fa['fig3B_n_trials']} trials)" in txt
      and f"{_fa['fig3B_n_participants']} synthetic agents, {_fa['fig3B_n_trials']} trials" in txt)
_lo, _hi = (float(v) for v in _fa["fig3C_tau_span"].split("-"))
_m = re.search(r"spanning \$([\d.]+)\$ to \$([\d.]+)\$", txt)
check("FIG figure 3C tau span matches the text",
      _m is not None
      and abs(float(_m.group(1)) - _lo) < 5e-3
      and abs(float(_m.group(2)) - _hi) < 5e-3,
      f"figure={_lo}-{_hi}  text={_m.groups() if _m else 'not found'}")

# ------------------------------------- the oracle window at b = 0 is declared
_c0 = [r for r in _circ if r == 0.0]
_rows_circ = json.load(open("circularity_numbers.json"))
_r0 = [r for r in _rows_circ if r["b_true"] == 0.0][0]
check("ORACLE the b=0 stand-in window is disclosed, not silently substituted",
      "stand-in" in _r0.get("oracle_window_rule", "")
      and "as a stand-in" in txt
      and "the stated band is empty at b=0" in _r0["oracle_window_rule"],
      _r0.get("oracle_window_rule", "MISSING"))
check("ORACLE every b>0 row uses the stated rule",
      all(r["oracle_window_rule"] == "0 < dV < b"
          for r in _rows_circ if r["b_true"] > 0))

# ------------------------------------------------- reference-list integrity
_body, _refs = txt.split("## References")
_ent = [re.match(r"^([A-Za-z’'\-]+)", l).group(1)
        for l in _refs.strip().split("\n")
        if l.strip() and re.match(r"^([A-Za-z’'\-]+)", l)]
_unc = [s for s in _ent if s not in _body]
check("REF every listed reference is cited in the body",
      not _unc, f"uncited={_unc or 'none'}")
check("REF count >= 30", len(_ent) >= 30, f"n={len(_ent)}")

# ---------------------------------------------------------------- Report
print("=" * 70)
print(f"PASSED: {len(PASSES)}    FAILED: {len(FAILS)}")
print("=" * 70)
if FAILS:
    print("\nFAILURES:")
    for f in FAILS:
        print("  [FAIL]", f)
print("\nAll checks:")
for p in PASSES:
    print("  [ok]  ", p)
sys.exit(1 if FAILS else 0)
