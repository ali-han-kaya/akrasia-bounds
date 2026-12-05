#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
akrasia_bounds.py
=================
Analytic and numerical companion code for:

    "Noise Is Not Enough: Analytic Bounds on Stochastic-Choice
     Accounts of Akrasia in Intertemporal Choice"

This script derives, verifies numerically, and plots every quantitative
claim made in the manuscript. It contains NO empirical data. Every number
it produces comes from either (a) closed-form mathematics or (b) explicitly
seeded synthetic simulation. Figures produced by this script are labelled
accordingly.

Dependencies: numpy, matplotlib only (no scipy).
Reproducibility: all randomness flows from SEED below.

Author: Ali Han Kaya
Licence: MIT
"""

import json
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt

SEED = 20260721
rng_global = np.random.default_rng(SEED)

# ----------------------------------------------------------------------
# Plot style: colour-blind safe (Okabe-Ito) + print-safe defaults
# ----------------------------------------------------------------------
OI = {
    "black":   "#000000",
    "orange":  "#E69F00",
    "skyblue": "#56B4E9",
    "green":   "#009E73",
    "yellow":  "#F0E442",
    "blue":    "#0072B2",
    "verm":    "#D55E00",
    "purple":  "#CC79A7",
}

mpl.rcParams.update({
    "figure.dpi": 120,
    "savefig.dpi": 300,
    "font.size": 9,
    "axes.titlesize": 10,
    "axes.labelsize": 9,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "legend.frameon": False,
    "legend.fontsize": 8,
    "xtick.labelsize": 8,
    "ytick.labelsize": 8,
    "figure.facecolor": "white",
    "savefig.bbox": "tight",
})

RESULTS = {}  # every verified number lands here and is dumped to JSON


# ======================================================================
# 1. MODEL PRIMITIVES
# ======================================================================

def sigmoid(x):
    """Numerically stable logistic function."""
    x = np.asarray(x, dtype=float)
    out = np.empty_like(x)
    pos, neg = x >= 0, x < 0
    out[pos] = 1.0 / (1.0 + np.exp(-x[pos]))
    ex = np.exp(x[neg])
    out[neg] = ex / (1.0 + ex)
    return out


def hyperbolic_value(reward, delay, k):
    """Mazur (1987) hyperbolic discounting: V = R / (1 + k*t)."""
    return reward / (1.0 + k * np.asarray(delay, dtype=float))


def delta_v(R_A, t_A, R_B, t_B, k):
    """Value conflict DV = V_B - V_A. DV > 0 => delayed option is
    subjectively superior BY THE AGENT'S OWN discount function."""
    return hyperbolic_value(R_B, t_B, k) - hyperbolic_value(R_A, t_A, k)


def p_immediate(dv, tau, bias=0.0):
    """P(choose immediate option A).

    Noise-only model (bias = 0):   P(A) = 1 / (1 + exp(tau * DV))
    Noise + present-bias (b > 0):  P(A) = 1 / (1 + exp(tau * (DV - b)))

    `bias` is an additive boost, in reward units, applied to the
    immediate option's subjective value.
    """
    return sigmoid(-np.asarray(tau, dtype=float) * (np.asarray(dv, dtype=float) - bias))


def p_akrasia(dv, tau, bias=0.0):
    """P(akrasia) = P(choose A AND DV > 0). Undefined (0) where DV <= 0."""
    dv = np.asarray(dv, dtype=float)
    return np.where(dv > 0, p_immediate(dv, tau, bias), 0.0)


# ======================================================================
# 2. RESULT 1 - THE ONE-HALF CEILING
# ======================================================================
# Claim: for the noise-only model, for every tau > 0 and every DV > 0,
#        P(akrasia) = sigmoid(-tau*DV) < 1/2, strictly.
#        The supremum 1/2 is approached only as tau -> 0+ (or DV -> 0+)
#        and is never attained. Hence noise alone cannot make an agent
#        MORE likely than chance to act against its own valuation.

def verify_one_half_ceiling(n=400_000):
    """Brute-force verification over a wide (DV, tau) grid."""
    rng = np.random.default_rng(SEED + 1)
    dv = 10 ** rng.uniform(-6, 2, n)      # DV in [1e-6, 100], all > 0
    tau = 10 ** rng.uniform(-6, 3, n)     # tau in [1e-6, 1000], all > 0
    p = p_immediate(dv, tau)
    return {
        "max_P_akrasia_observed": float(p.max()),
        "strictly_below_one_half": bool(np.all(p < 0.5)),
        "n_grid_points": int(n),
    }


# ======================================================================
# 3. RESULT 2 - ISO-AKRASIA GEOMETRY, AND THE ABSENCE OF A PHASE TRANSITION
# ======================================================================
# (a) Iso-akrasia contours. P(A) = p  <=>  tau * DV = ln((1-p)/p).
#     So level sets in the (DV, tau) plane are rectangular hyperbolae
#     tau = c(p) / DV. There is no critical tau; the "boundary" is a
#     family of smooth curves indexed by the criterion p.
#
# (b) No phase transition. P(A)(tau) = sigmoid(-tau*DV) is real-analytic
#     on tau in (0, inf) for every fixed DV: it has derivatives of all
#     orders and no non-analytic point. A phase transition in the
#     statistical-mechanics sense requires non-analyticity in the
#     thermodynamic limit. Therefore the model exhibits a smooth
#     crossover, NOT a phase transition.
#
# (c) Sensitivity. dP(A)/dtau = -DV * P(A) * (1 - P(A)).
#     |dP/dtau| is monotonically DECREASING in tau on (0, inf) for
#     DV > 0, so there is no interior "critical" tau at which the
#     system is maximally fragile: fragility is greatest at tau -> 0.

def iso_akrasia_tau(dv, p):
    """tau such that P(akrasia) = p at a given DV."""
    return np.log((1.0 - p) / p) / np.asarray(dv, dtype=float)


def dP_dtau_analytic(dv, tau):
    p = p_immediate(dv, tau)
    return -np.asarray(dv, dtype=float) * p * (1.0 - p)


def verify_derivative(h=1e-6):
    """Check the closed-form derivative against central differences."""
    rng = np.random.default_rng(SEED + 2)
    dv = rng.uniform(0.05, 3.0, 20_000)
    tau = rng.uniform(0.05, 8.0, 20_000)
    num = (p_immediate(dv, tau + h) - p_immediate(dv, tau - h)) / (2 * h)
    ana = dP_dtau_analytic(dv, tau)
    return {
        "max_abs_error_analytic_vs_numeric": float(np.max(np.abs(num - ana))),
        "derivative_strictly_negative_for_positive_DV": bool(np.all(ana < 0)),
    }


def verify_monotone_sensitivity():
    """|dP/dtau| should be strictly decreasing in tau for DV > 0
    (i.e. no interior peak => no 'critical tau')."""
    tau = np.linspace(1e-3, 20, 20_000)
    out = {}
    for dv in (0.1, 0.5, 1.0, 2.0):
        s = np.abs(dP_dtau_analytic(np.full_like(tau, dv), tau))
        out[f"DV={dv}"] = bool(np.all(np.diff(s) < 0))
    return out


# ======================================================================
# 4. RESULT 3 - FISHER INFORMATION AND OPTIMAL DESIGN
# ======================================================================
# For a single binary choice at value conflict DV, with linear predictor
# eta = -tau*DV and p = sigmoid(eta):
#
#     I(tau) = (d eta / d tau)^2 * p (1 - p) = DV^2 * p (1 - p)
#
# Consequences:
#   * I(tau) = 0 at DV = 0. A trial at the indifference point carries
#     ZERO information about tau (the choice is 50/50 whatever tau is).
#     This corrects a natural but incorrect intuition.
#   * At fixed DV, I decreases in tau: deterministic agents are hard to
#     measure.
#   * Writing x = tau*DV, I = g(x)/tau^2 with g(x) = x^2 sigmoid(x) sigmoid(-x).
#     g is maximised at the unique positive root x* of  x*tanh(x/2) = 2.
#     So the D-optimal design places trials at |DV| = x*/tau, and even
#     then precision degrades as 1/tau^2.

def fisher_information_tau(dv, tau):
    p = p_immediate(dv, tau)
    return np.asarray(dv, dtype=float) ** 2 * p * (1.0 - p)


def _bisect(f, lo, hi, tol=1e-14, maxit=300):
    flo, fhi = f(lo), f(hi)
    if flo * fhi > 0:
        raise ValueError("bisection: root not bracketed")
    for _ in range(maxit):
        mid = 0.5 * (lo + hi)
        fmid = f(mid)
        if fmid == 0 or (hi - lo) < tol:
            return mid
        if flo * fmid < 0:
            hi, fhi = mid, fmid
        else:
            lo, flo = mid, fmid
    return 0.5 * (lo + hi)


def d_optimal_x():
    """Unique positive root of x*tanh(x/2) = 2, i.e. argmax of
    g(x) = x^2 * sigmoid(x) * sigmoid(-x)."""
    f = lambda x: x * np.tanh(x / 2.0) - 2.0
    x_star = _bisect(f, 1e-9, 20.0)
    # independent check by direct grid maximisation of g
    xs = np.linspace(1e-6, 20, 4_000_001)
    g = xs ** 2 * sigmoid(xs) * sigmoid(-xs)
    x_grid = float(xs[np.argmax(g)])
    return {
        "x_star_root_of_x_tanh_half_x_eq_2": float(x_star),
        "x_star_by_grid_maximisation": x_grid,
        "agreement_abs_diff": float(abs(x_star - x_grid)),
        "P_immediate_at_x_star": float(sigmoid(-x_star)),
        "g_at_x_star": float(x_star ** 2 * sigmoid(x_star) * sigmoid(-x_star)),
    }


def verify_fisher_zero_at_indifference():
    tau = np.linspace(0.05, 10, 1000)
    return {
        "I_at_DV_zero_max": float(np.max(fisher_information_tau(np.zeros_like(tau), tau))),
    }


# ======================================================================
# 5. RESULT 4 - EXACT CORRESPONDENCE WITH THE DRIFT-DIFFUSION MODEL
# ======================================================================
# For a two-boundary Wiener diffusion with constant drift v, symmetric
# absorbing boundaries at +/- a, unbiased start point, and diffusion
# coefficient s, the probability of hitting the LOWER boundary is
#
#     P(lower) = 1 / (1 + exp(2 v a / s^2))
#
# Let the drift be proportional to value conflict, v = kappa * DV, and
# let the lower boundary correspond to choosing the immediate option.
# Then
#
#     P(A) = 1 / (1 + exp(2 kappa a DV / s^2))
#
# which is exactly the softmax choice rule with
#
#     tau = 2 * kappa * a / s^2
#
# So tau is not a competitor to the DDM: it is a reparameterisation of
# the DDM's boundary-to-noise ratio. This is verified below by direct
# Monte-Carlo simulation of the diffusion process.

def ddm_choice_probability_simulated(dv, kappa, a, s, dt=1e-3, n_sims=20_000,
                                     max_steps=60_000, seed=SEED + 3):
    """Monte-Carlo estimate of P(hit lower boundary) for a Wiener diffusion.

    Euler-Maruyama integration of dx = v dt + s dW with absorbing
    boundaries at +/- a and x(0) = 0.
    """
    rng = np.random.default_rng(seed)
    v = kappa * dv
    x = np.zeros(n_sims)
    alive = np.ones(n_sims, dtype=bool)
    hit_lower = np.zeros(n_sims, dtype=bool)
    sqdt = s * np.sqrt(dt)
    idx = np.arange(n_sims)
    live_idx = idx.copy()
    for _ in range(max_steps):
        if live_idx.size == 0:
            break
        x[live_idx] += v * dt + sqdt * rng.standard_normal(live_idx.size)
        xl = x[live_idx]
        lo_mask = xl <= -a
        up_mask = xl >= a
        hit_lower[live_idx[lo_mask]] = True
        alive[live_idx[lo_mask | up_mask]] = False
        live_idx = live_idx[~(lo_mask | up_mask)]
    return float(hit_lower.sum() / n_sims), float(1.0 - alive.mean())


def verify_ddm_correspondence():
    out = []
    for dv, kappa, a, s in [(0.5, 1.0, 1.0, 1.0),
                            (1.0, 1.0, 0.8, 1.0),
                            (0.3, 2.0, 1.2, 1.4)]:
        tau = 2.0 * kappa * a / s ** 2
        analytic = float(sigmoid(-tau * dv))
        simulated, frac_done = ddm_choice_probability_simulated(dv, kappa, a, s)
        out.append({
            "DV": dv, "kappa": kappa, "a": a, "s": s,
            "implied_tau_2_kappa_a_over_s2": tau,
            "softmax_analytic_P_A": analytic,
            "ddm_monte_carlo_P_A": simulated,
            "abs_diff": abs(analytic - simulated),
            "fraction_absorbed": frac_done,
        })
    return out


# ======================================================================
# 6. ESTIMATION MACHINERY (pure numpy MLE)
# ======================================================================

def loglik(choices, dv, tau, bias=0.0, eps=1e-12):
    p = np.clip(p_immediate(dv, tau, bias), eps, 1 - eps)
    return float(np.sum(choices * np.log(p) + (1 - choices) * np.log(1 - p)))


def fit_tau_known_k(choices, dv, lo=1e-4, hi=1e3):
    """MLE for tau with DV (hence k) treated as known.
    The log-likelihood is strictly concave in tau, so the score is
    monotone decreasing and bisection on the score is exact."""
    def score(tau):
        p = p_immediate(dv, tau)
        return -float(np.sum((choices - p) * dv))
    s_lo, s_hi = score(lo), score(hi)
    if s_lo < 0:      # optimum at or below lower bound
        return lo, np.nan
    if s_hi > 0:      # optimum at or above upper bound
        return hi, np.nan
    tau_hat = _bisect(score, lo, hi, tol=1e-12)
    p = p_immediate(dv, tau_hat)
    obs_info = float(np.sum(p * (1 - p) * dv ** 2))
    se = float(1.0 / np.sqrt(obs_info)) if obs_info > 0 else np.nan
    return float(tau_hat), se


def fit_k_tau(choices, R_A, t_A, R_B, t_B, k_grid, tau_grid):
    """Profile the 2-D likelihood over a (k, tau) grid. Returns the grid
    of log-likelihoods and the argmax. Used to expose the k-tau ridge."""
    LL = np.empty((len(k_grid), len(tau_grid)))
    for i, k in enumerate(k_grid):
        dv = delta_v(R_A, t_A, R_B, t_B, k)
        for j, tau in enumerate(tau_grid):
            LL[i, j] = loglik(choices, dv, tau)
    i, j = np.unravel_index(np.argmax(LL), LL.shape)
    return LL, float(k_grid[i]), float(tau_grid[j])


def fit_tau_bias(choices, dv, tau_grid, bias_grid):
    """Grid MLE for the noise+bias model."""
    LL = np.empty((len(tau_grid), len(bias_grid)))
    for i, tau in enumerate(tau_grid):
        for j, b in enumerate(bias_grid):
            LL[i, j] = loglik(choices, dv, tau, b)
    i, j = np.unravel_index(np.argmax(LL), LL.shape)
    return float(LL[i, j]), float(tau_grid[i]), float(bias_grid[j])


# ======================================================================
# 7. SYNTHETIC PARAMETER RECOVERY
# ======================================================================
# NOTE: this is a SYNTHETIC recovery exercise. It establishes that tau is
# statistically identifiable under a stated design. It is NOT an empirical
# result and makes no claim about human data.

# Design. Rewards are normalised so that R_A = 1; this matters, because
# tau carries units of 1/reward and is therefore NOT scale-free (Result 5).
R_A_DESIGN, T_A_DESIGN = 1.0, 0.0
RB_DESIGN = np.array([1.2, 1.5, 2.0, 3.0])
T_DESIGN = np.array([1.0, 3.0, 7.0, 14.0, 30.0, 60.0])
K_TRUE = 0.10


def build_design(R_B_levels=RB_DESIGN, t_levels=T_DESIGN, reps=9):
    R_B = np.repeat(np.tile(R_B_levels, len(t_levels)), reps)
    t_B = np.repeat(np.repeat(t_levels, len(R_B_levels)), reps)
    return R_B, t_B


def parameter_recovery(n_participants=60, reps=9, seed=SEED + 4):
    rng = np.random.default_rng(seed)
    R_B, t_B = build_design(reps=reps)
    dv = delta_v(R_A_DESIGN, T_A_DESIGN, R_B, t_B, K_TRUE)
    n_trials = len(dv)

    tau_true = 10 ** rng.uniform(np.log10(0.3), np.log10(8.0), n_participants)
    tau_hat, se_hat = np.empty(n_participants), np.empty(n_participants)
    for i, tt in enumerate(tau_true):
        p = p_immediate(dv, tt)
        choices = (rng.random(n_trials) < p).astype(float)
        tau_hat[i], se_hat[i] = fit_tau_known_k(choices, dv)

    ok = np.isfinite(tau_hat)
    r_log = float(np.corrcoef(np.log(tau_true[ok]), np.log(tau_hat[ok]))[0, 1])
    r_raw = float(np.corrcoef(tau_true[ok], tau_hat[ok])[0, 1])
    rmse_log = float(np.sqrt(np.mean((np.log(tau_hat[ok]) - np.log(tau_true[ok])) ** 2)))
    rmse_raw = float(np.sqrt(np.mean((tau_hat[ok] - tau_true[ok]) ** 2)))
    # median absolute proportional error, an interpretable accuracy summary
    mape = float(np.median(np.abs(tau_hat[ok] - tau_true[ok]) / tau_true[ok]))
    return {
        "tau_true": tau_true, "tau_hat": tau_hat, "se_hat": se_hat,
        "n_trials_per_participant": int(n_trials),
        "n_participants": int(n_participants),
        "n_converged": int(ok.sum()),
        "pearson_r_log_scale": r_log,
        "pearson_r_raw_scale": r_raw,
        "rmse_log_scale": rmse_log,
        "rmse_raw_scale": rmse_raw,
        "median_abs_proportional_error": mape,
        "k_true": K_TRUE,
        "design": "4 reward magnitudes x 6 delays, R_A = 1 (normalised)",
    }


# ======================================================================
# 8. RESULT 5 - THE k-tau TRADE-OFF AND SCALE DEPENDENCE OF tau
# ======================================================================
# (a) Scale dependence. tau appears only in the product tau*DV, and DV
#     scales linearly with reward magnitude. Multiplying all rewards by
#     c > 0 and dividing tau by c leaves every choice probability
#     unchanged. tau is therefore meaningful ONLY relative to a fixed
#     reward scale, and tau values are not comparable across studies
#     that use different payoff magnitudes.
#
# (b) k-tau trade-off. At a SINGLE (R_B, t) cell the data provide one
#     choice proportion, hence one number, while (k, tau) are two
#     parameters: they are not jointly identified. A design that varies
#     BOTH delay and reward magnitude breaks the degeneracy.

def verify_scale_invariance():
    rng = np.random.default_rng(SEED + 5)
    dv = rng.uniform(-2, 2, 10_000)
    tau = rng.uniform(0.1, 5, 10_000)
    c = 3.7
    return {
        "max_abs_difference_after_rescaling":
            float(np.max(np.abs(p_immediate(dv, tau) - p_immediate(c * dv, tau / c)))),
    }


def k_tau_ridge(single_cell=False, seed=SEED + 6, reps=200):
    """Joint (k, tau) log-likelihood surface, with either a degenerate
    single-cell design or the full factorial design."""
    rng = np.random.default_rng(seed)
    if single_cell:
        # The cell is chosen INSIDE the akrasia region: at k = 0.1 this
        # gives dV = +1/3 > 0, so the demonstration sits where the paper's
        # subject matter lives. (A cell with dV < 0 would show the same
        # ridge but would be off-topic, since akrasia is undefined there.)
        R_B = np.full(reps * 4, 2.0)
        t_B = np.full(reps * 4, 5.0)
    else:
        R_B, t_B = build_design(reps=int(reps / 8) + 1)
    dv_true = delta_v(R_A_DESIGN, T_A_DESIGN, R_B, t_B, K_TRUE)
    tau_true = 2.0
    choices = (rng.random(len(dv_true)) < p_immediate(dv_true, tau_true)).astype(float)

    k_grid = np.linspace(0.01, 0.45, 160)
    tau_grid = np.linspace(0.15, 9.0, 160)
    LL, k_hat, tau_hat = fit_k_tau(choices, R_A_DESIGN, T_A_DESIGN, R_B, t_B,
                                   k_grid, tau_grid)

    # ------------------------------------------------------------------
    # The point estimate is NOT the right summary here. Under a degenerate
    # design the likelihood is flat along a ridge, so the argmax is simply
    # whichever ridge point sampling noise happened to favour, and quoting
    # it invites over-interpretation. The honest summary is the extent of
    # the joint 95% confidence region (2 df => Delta logL > -2.996).
    # ------------------------------------------------------------------
    rel = LL - LL.max()
    inside = rel > -2.996
    tau_in = np.repeat(tau_grid[None, :], len(k_grid), axis=0)[inside]
    k_in = np.repeat(k_grid[:, None], len(tau_grid), axis=1)[inside]
    tau_lo, tau_hi = float(tau_in.min()), float(tau_in.max())
    grid_frac = float(inside.mean())

    return {"LL": LL, "k_grid": k_grid, "tau_grid": tau_grid,
            "k_hat": k_hat, "tau_hat": tau_hat,
            "k_true": K_TRUE, "tau_true": tau_true,
            "n_trials": int(len(dv_true)),
            "tau_95_lo": tau_lo, "tau_95_hi": tau_hi,
            "tau_95_width_factor": tau_hi / tau_lo,
            "k_95_lo": float(k_in.min()), "k_95_hi": float(k_in.max()),
            "frac_of_grid_inside_95_region": grid_frac,
            "tau_95_hits_grid_edge": bool(tau_hi >= tau_grid[-1] - 1e-9)}


# ======================================================================
# 9. NOISE VERSUS BIAS: IS THE BIAS PARAMETER IDENTIFIED?
# ======================================================================
# Claim: a present-bias term b cannot be absorbed into the discount rate k
# provided the design varies BOTH reward magnitude and delay, because
#   R_B/(1+kt) - R_B/(1+k't)  depends on (R_B, t) whereas b does not.
# Verified below by recovering b from synthetic noise+bias data.

def binom_tail_greater(successes, n, p0):
    """Exact upper-tail binomial p-value, P(X >= successes | n, p0),
    computed with log-gamma to stay stable for large n. No scipy."""
    from math import lgamma, log, exp
    if successes <= 0:
        return 1.0
    lp0, lq0 = log(p0), log(1.0 - p0)
    total = 0.0
    for x in range(int(successes), int(n) + 1):
        lc = lgamma(n + 1) - lgamma(x + 1) - lgamma(n - x + 1)
        total += exp(lc + x * lp0 + (n - x) * lq0)
    return float(min(total, 1.0))


def bias_recovery(b_true=0.35, tau_true=3.0, reps=25, seed=SEED + 7):
    rng = np.random.default_rng(seed)
    R_B, t_B = build_design(reps=reps)
    dv = delta_v(R_A_DESIGN, T_A_DESIGN, R_B, t_B, K_TRUE)
    choices = (rng.random(len(dv)) < p_immediate(dv, tau_true, b_true)).astype(float)

    tau_grid = np.linspace(0.2, 12, 240)
    bias_grid = np.linspace(-0.3, 1.0, 261)
    ll_full, tau_hat, b_hat = fit_tau_bias(choices, dv, tau_grid, bias_grid)
    ll_null, tau_null = -np.inf, np.nan
    for tau in tau_grid:
        v = loglik(choices, dv, tau, 0.0)
        if v > ll_null:
            ll_null, tau_null = v, tau

    lr_stat = 2 * (ll_full - ll_null)          # ~chi2(1) under the null
    # chi2(1) upper-tail p-value = erfc(sqrt(stat/2)); implemented via
    # the complementary error function from numpy's math module.
    from math import erfc, sqrt
    p_value = erfc(sqrt(max(lr_stat, 0.0) / 2.0))

    # ------------------------------------------------------------------
    # The ceiling test is POINTWISE, not pooled. Averaging over the whole
    # DV > 0 region dilutes the violation, because the bias only pushes
    # P(A) above 1/2 in the narrow window 0 < DV < b. This is a design
    # constraint, not a weakness of the bound, and the manuscript states
    # it explicitly.
    # ------------------------------------------------------------------
    pos = dv > 0
    window = (dv > 0) & (dv < b_true)
    beyond = dv >= b_true

    pooled_rate = float(choices[pos].mean())
    window_rate = float(choices[window].mean()) if window.any() else float("nan")
    beyond_rate = float(choices[beyond].mean()) if beyond.any() else float("nan")
    n_win = int(window.sum())
    k_win = int(choices[window].sum())
    p_window = binom_tail_greater(k_win, n_win, 0.5) if n_win else float("nan")

    return {
        "b_true": b_true, "b_hat": b_hat,
        "tau_true": tau_true, "tau_hat": tau_hat,
        "n_trials": int(len(dv)),
        "loglik_noise_plus_bias": ll_full,
        "loglik_noise_only": ll_null,
        "likelihood_ratio_statistic": float(lr_stat),
        "chi2_1df_p_value": float(p_value),
        "pooled_akrasia_rate_all_DV_positive": pooled_rate,
        "pooled_rate_exceeds_one_half": bool(pooled_rate > 0.5),
        "diagnostic_window_0_to_b": {
            "n_trials_in_window": n_win,
            "akrasia_rate_in_window": window_rate,
            "exceeds_one_half_ceiling": bool(window_rate > 0.5),
            "exact_binomial_p_vs_one_half": p_window,
        },
        "akrasia_rate_beyond_b": beyond_rate,
        "note": ("Pooling across the whole DV>0 region dilutes the ceiling "
                 "violation; the test must be applied pointwise, in the "
                 "window 0 < DV < b, which requires dense sampling just "
                 "above each participant's indifference point."),
    }


# ======================================================================
# 9a. HOW WELL IS b ESTIMATED?  (Monte Carlo, not a single draw)
# ======================================================================
# An earlier version of this manuscript read the single-dataset estimate
# returned by bias_recovery() above (b_hat = 0.27 against a true 0.35) as
# evidence that the estimator is biased downward. That inference is not
# available from one realisation. The Monte Carlo below settles it: at
# this design the estimator is essentially unbiased but imprecise, and
# the single draw quoted above is a low-percentile realisation.
#
# The likelihood depends on the data only through the per-cell counts of
# immediate choices, so the replicates are simulated and fitted on that
# sufficient statistic. This is exact, not an approximation: it returns
# the same grid maximum as fitting the full trial vector, and is checked
# against bias_recovery() in the returned record.

def _binom_crit(n, alpha=0.05):
    """Smallest count whose exact upper binomial tail is <= alpha."""
    for c in range(n, -1, -1):
        if binom_tail_greater(c, n, 0.5) > alpha:
            return c + 1
    return 0


def bias_recovery_mc(b_true=0.35, tau_true=3.0, reps=25, n_datasets=4000,
                     seed=SEED + 9, eps=1e-12):
    """Sampling distribution of (tau_hat, b_hat) at the Section 4.2 design."""
    R_B, t_B = build_design(reps=reps)
    dv_full = delta_v(R_A_DESIGN, T_A_DESIGN, R_B, t_B, K_TRUE)
    dv_cell, inverse = np.unique(dv_full, return_inverse=True)
    n_per_cell = np.bincount(inverse).astype(float)

    tau_grid = np.linspace(0.2, 12, 240)
    bias_grid = np.linspace(-0.3, 1.0, 261)
    TAU, BIAS = np.meshgrid(tau_grid, bias_grid, indexing="ij")
    TAU, BIAS = TAU.ravel(), BIAS.ravel()                       # (G,)
    P = np.clip(sigmoid(-TAU[:, None] * (dv_cell[None, :] - BIAS[:, None])),
                eps, 1 - eps)                                   # (G, n_cell)
    LOG_P, LOG_Q = np.log(P), np.log1p(-P)

    p_true = p_immediate(dv_cell, tau_true, b_true)
    rng = np.random.default_rng(seed)

    tau_hat = np.empty(n_datasets)
    b_hat = np.empty(n_datasets)
    CHUNK = 250
    for start in range(0, n_datasets, CHUNK):
        stop = min(start + CHUNK, n_datasets)
        S = rng.binomial(n_per_cell.astype(int), p_true,
                         size=(stop - start, len(dv_cell))).astype(float)
        LL = S @ LOG_P.T + (n_per_cell[None, :] - S) @ LOG_Q.T   # (m, G)
        best = np.argmax(LL, axis=1)
        tau_hat[start:stop] = TAU[best]
        b_hat[start:stop] = BIAS[best]

    # Cross-check: the sufficient-statistic fit reproduces the full-vector
    # fit of bias_recovery() on the same single dataset.
    rng_chk = np.random.default_rng(SEED + 7)
    ch = (rng_chk.random(len(dv_full))
          < p_immediate(dv_full, tau_true, b_true)).astype(float)
    S_chk = np.bincount(inverse, weights=ch)
    ll_chk = S_chk @ LOG_P.T + (n_per_cell - S_chk) @ LOG_Q.T
    j = int(np.argmax(ll_chk))

    lo, hi = np.percentile(b_hat, [2.5, 97.5])
    return {
        "b_true": b_true, "tau_true": tau_true,
        "n_trials": int(len(dv_full)), "n_datasets": int(n_datasets),
        "b_hat_mean": float(b_hat.mean()),
        "b_hat_median": float(np.median(b_hat)),
        "b_hat_sd": float(b_hat.std(ddof=1)),
        "b_hat_bias": float(b_hat.mean() - b_true),
        "b_hat_bias_mc_se": float(b_hat.std(ddof=1) / np.sqrt(n_datasets)),
        "b_hat_bias_pct_of_true": float(100 * (b_hat.mean() - b_true) / b_true),
        "b_hat_q025": float(lo), "b_hat_q975": float(hi),
        "b_hat_central95_halfwidth": float((hi - lo) / 2),
        "tau_hat_mean": float(tau_hat.mean()),
        "tau_hat_sd": float(tau_hat.std(ddof=1)),
        "tau_hat_bias": float(tau_hat.mean() - tau_true),
        "single_draw_b_hat": float(BIAS[j]),
        "single_draw_tau_hat": float(TAU[j]),
        "single_draw_percentile": float(100 * (b_hat <= BIAS[j]).mean()),
        "single_draw_z": float((BIAS[j] - b_hat.mean()) / b_hat.std(ddof=1)),
        "note": ("The estimator is unbiased to within Monte-Carlo error; the "
                 "single draw reported by bias_recovery() is a low-percentile "
                 "realisation, not evidence of bias. Note also that k is held "
                 "at its true value throughout this check, so nothing can "
                 "'leak into k_hat' here."),
    }


# ======================================================================
# 9b. WHY POOLING THE DV > 0 WINDOW DESTROYS THE DIRECT TEST
# ======================================================================
# The direct test asks whether the akrasia rate exceeds 1/2 in the window
# DV > 0. A present bias b lifts P(A) above 1/2 only where DV < b. The
# question is whether that sub-band is (a) rare, or (b) common but weak.
# The answer is (b): at b = 0.5 it is half the window, but P(A) inside it
# only reaches ~0.70, and it is averaged against a large deficit outside.

def window_dilution(tau_true=3.0, b_values=(0.0, 0.1, 0.2, 0.35, 0.5),
                    reps=10, alpha=0.05):
    R_B, t_B = build_design(reps=reps)
    dv = delta_v(R_A_DESIGN, T_A_DESIGN, R_B, t_B, K_TRUE)
    pos = dv > 0
    n_window = int(pos.sum())
    crit = next(c for c in range(n_window + 1)
                if binom_tail_greater(c, n_window, 0.5) <= alpha)
    rows = []
    for b in b_values:
        p = p_immediate(dv, tau_true, b)
        band = pos & (dv < b)
        rows.append({
            "b_true": float(b),
            "frac_of_window_below_b": float(band.sum() / n_window),
            "mean_P_akrasia_inside_band": (float(p[band].mean())
                                           if band.any() else float("nan")),
            "mean_P_akrasia_outside_band": float(p[pos & ~band].mean()),
            "expected_pooled_rate": float(p[pos].mean()),
            "rate_needed_to_reject": float(crit / n_window),
        })
    return {
        "n_trials": int(len(dv)),
        "n_window_dV_positive": n_window,
        "binomial_critical_count": int(crit),
        "rows": rows,
        "note": ("The band where the bias can lift P(A) above 1/2 is not a "
                 "small minority of the window at larger b; it is the "
                 "weakness of the excess inside it, pooled against the "
                 "deficit outside, that costs the test its power."),
    }


# ======================================================================
# 9c. IS THE BOUNDARY-CORRECTED TEST CORRECTLY SIZED AT THIS DESIGN?
# ======================================================================
# The Section 4 run (600 datasets) returned an empirical size of 0.070.
# An earlier version of this manuscript reported that as a real excess over
# the nominal 0.05. It is not: 600 datasets give a standard error of about
# 0.009, and a second run of the same design at 800 datasets returned 0.046.
# The check below settles it with enough replicates to make the answer
# unambiguous, and is deliberately run under BOTH grid resolutions used
# elsewhere in this repository, so that a difference between them would be
# visible rather than being absorbed into "sampling noise".

def lrt_size_check(n_datasets=20_000, reps=10, tau_true=3.0,
                   crit=2.705543, seed=SEED + 10, eps=1e-12):
    """Empirical size of the boundary-corrected LR test of b = 0.

    The likelihood depends on the data only through the per-cell counts, so
    the replicates are simulated and fitted on that sufficient statistic.
    """
    R_B, t_B = build_design(reps=reps)
    dv_full = delta_v(R_A_DESIGN, T_A_DESIGN, R_B, t_B, K_TRUE)
    cells, inverse = np.unique(dv_full, return_inverse=True)
    n_per = np.bincount(inverse).astype(float)
    # the cell VALUES move with k, but the cell STRUCTURE does not
    R_B_cell = R_B[np.unique(inverse, return_index=True)[1]]
    t_B_cell = t_B[np.unique(inverse, return_index=True)[1]]

    k_grid = np.linspace(0.02, 0.60, 60)
    grids = {
        "circularity_analysis": (np.linspace(0.3, 12.0, 45),
                                 np.linspace(0.0, 0.9, 31)),
        "power_analysis": (np.linspace(0.3, 12.0, 36),
                           np.linspace(0.0, 0.8, 33)),
    }
    p_null = p_immediate(delta_v(R_A_DESIGN, T_A_DESIGN, R_B_cell, t_B_cell,
                                 K_TRUE), tau_true, 0.0)
    out = {}
    for name, (tau_grid, bias_grid) in grids.items():
        LP, LQ, is_null = [], [], []
        for k in k_grid:
            d = delta_v(R_A_DESIGN, T_A_DESIGN, R_B_cell, t_B_cell, k)
            T, B = np.meshgrid(tau_grid, bias_grid, indexing="ij")
            P = np.clip(sigmoid(-T.ravel()[:, None]
                                * (d[None, :] - B.ravel()[:, None])),
                        eps, 1 - eps)
            LP.append(np.log(P)); LQ.append(np.log1p(-P))
            is_null.append(np.tile(bias_grid == 0.0, (len(tau_grid), 1)).ravel())
        LP = np.concatenate(LP); LQ = np.concatenate(LQ)
        is_null = np.concatenate(is_null)

        rng = np.random.default_rng(seed)
        rej = 0
        for start in range(0, n_datasets, 400):
            m = min(400, n_datasets - start)
            S = rng.binomial(n_per.astype(int), p_null,
                             size=(m, len(cells))).astype(float)
            LL = S @ LP.T + (n_per[None, :] - S) @ LQ.T
            lr = 2 * (LL.max(axis=1) - LL[:, is_null].max(axis=1))
            rej += int((lr > crit).sum())
        size = rej / n_datasets
        se = float(np.sqrt(size * (1 - size) / n_datasets))
        out[name] = {
            "n_datasets": int(n_datasets), "rejections": int(rej),
            "empirical_size": size, "mc_standard_error": se,
            "ci95_lo": size - 1.96 * se, "ci95_hi": size + 1.96 * se,
            "nominal_inside_ci95": bool(size - 1.96 * se <= 0.05
                                        <= size + 1.96 * se),
            "n_tau_grid": int(len(tau_grid)), "n_bias_grid": int(len(bias_grid)),
        }
    out["note"] = ("At 20000 datasets the size is indistinguishable from the "
                   "nominal 0.05 under both grid resolutions. The 0.070 "
                   "reported by the 600-dataset Section 4 run is sampling "
                   "noise, not a real excess; an earlier version of this "
                   "manuscript claimed otherwise.")
    return out


# ======================================================================
# 9d. DOES THE ABSORPTION RESULT SURVIVE A MULTIPLICATIVE BIAS?
# ======================================================================
# The manuscript models present bias additively, in reward units. The
# standard economic form is quasi-hyperbolic: a multiplicative weight beta
# on every delayed reward. The two are not nested, and a referee is entitled
# to ask whether the headline result is an artefact of the parameterisation.
# It is not: fitting a noise-only model to beta-delta data inflates k_hat in
# the same direction and by a comparable amount.

def beta_delta_absorption(beta_values=(1.0, 0.95, 0.90, 0.85, 0.80),
                          tau_true=3.0, reps=10, n_datasets=600,
                          seed=SEED + 11, eps=1e-12):
    """Noise-only hyperbolic fit to quasi-hyperbolic (beta-delta) data."""
    R_B, t_B = build_design(reps=reps)
    n = len(R_B)
    k_grid = np.linspace(0.02, 0.60, 60)
    tau_grid = np.linspace(0.3, 12.0, 45)
    # noise-only log-likelihood grid, precomputed over (k, tau)
    LP, LQ, KK = [], [], []
    for k in k_grid:
        d = delta_v(R_A_DESIGN, T_A_DESIGN, R_B, t_B, k)
        P = np.clip(p_immediate(d[None, :], tau_grid[:, None]), eps, 1 - eps)
        LP.append(np.log(P)); LQ.append(np.log1p(-P))
        KK.append(np.full(len(tau_grid), k))
    LP = np.concatenate(LP); LQ = np.concatenate(LQ); KK = np.concatenate(KK)

    rows = []
    rng = np.random.default_rng(seed)
    for beta in beta_values:
        # quasi-hyperbolic values: immediate undiscounted, delayed weighted
        V_B = beta * hyperbolic_value(R_B, t_B, K_TRUE)
        dv_qh = V_B - hyperbolic_value(R_A_DESIGN, T_A_DESIGN, K_TRUE)
        p = p_immediate(dv_qh, tau_true)
        k_hat = np.empty(n_datasets)
        for start in range(0, n_datasets, 200):
            m = min(200, n_datasets - start)
            C = (rng.random((m, n)) < p[None, :]).astype(float)
            LL = C @ LP.T + (1 - C) @ LQ.T
            k_hat[start:start + m] = KK[np.argmax(LL, axis=1)]
        rows.append({
            "beta": float(beta),
            "k_true": float(K_TRUE),
            "k_hat_mean": float(k_hat.mean()),
            "k_hat_sd": float(k_hat.std(ddof=1)),
            "k_hat_inflation_factor": float(k_hat.mean() / K_TRUE),
            "n_datasets": int(n_datasets), "n_trials": int(n),
        })
    return {
        "rows": rows,
        "note": ("Fitting the noise-only hyperbolic model to quasi-hyperbolic "
                 "data inflates k_hat monotonically as beta falls, in the same "
                 "direction as the additive case. The absorption result is "
                 "therefore not an artefact of the additive parameterisation, "
                 "though the numerical inflation factors are specific to each."),
    }


# ======================================================================
# 9e. THE DIRECT TEST FAILS FOR TWO DIFFERENT REASONS
# ======================================================================
# Section 4 shows that at the factorial design used there, the direct test
# has no power whether k is fitted or known, and attributes this to the
# pooling of the DV > 0 window. An earlier version of this manuscript drew
# the general conclusion that the failure is "structural" and that no
# improvement in estimating k could rescue the procedure. That
# generalisation is false, and the code below is what refutes it.
#
# In a narrow-reward design every trial with DV > 0 already lies inside the
# band 0 < DV < b, so there is nothing for pooling to dilute. The test with
# the true k then works. The test with a fitted k does not, and the reason
# is not dilution but absorption: k_hat inflates so far that the window
# DV(k_hat) > 0 is empty, and a test with no trials in its window cannot
# reject anything. In that regime the entire loss is attributable to having
# fitted k on the same data, which is exactly circularity.

def design_dependence(b_values=(0.0, 0.2, 0.35, 0.5), n_datasets=600,
                      tau_true=3.0, reps=10, alpha=0.05, seed=SEED + 12,
                      k_max=5.00, k_points=500):
    # The k grid is searched to k_max = 5.00 rather than the 0.60 used
    # elsewhere. At the narrow-reward design the estimate is pushed far
    # enough that a 0.60 bound censors it: at b = 0.5, 63.5% of estimates
    # landed exactly on that bound and the median estimate WAS the bound.
    # The grid spacing (~0.01) is unchanged; only the range is wider.
    designs = {
        "broad_factorial": (RB_DESIGN, T_DESIGN),
        "narrow_reward": (np.array([1.05, 1.10, 1.15, 1.20]), T_DESIGN),
    }
    k_grid = np.linspace(0.02, k_max, k_points)
    tau_grid = np.linspace(0.3, 12.0, 45)
    rows = []
    for dname, (rb, tt) in designs.items():
        R_B, t_B = build_design(R_B_levels=rb, t_levels=tt, reps=reps)
        dv_true = delta_v(R_A_DESIGN, T_A_DESIGN, R_B, t_B, K_TRUE)
        pos = dv_true > 0
        n_win_true = int(pos.sum())
        crit_true = _binom_crit(n_win_true, alpha) if n_win_true else None
        wins = [delta_v(R_A_DESIGN, T_A_DESIGN, R_B, t_B, k) > 0 for k in k_grid]
        n_wins = [int(w.sum()) for w in wins]
        crits = [_binom_crit(n, alpha) if n else None for n in n_wins]

        for b in b_values:
            rng = np.random.default_rng(seed + int(round(b * 100)))
            p = p_immediate(dv_true, tau_true, b)
            C = (rng.random((n_datasets, len(dv_true))) < p[None, :]).astype(float)

            best = np.full(n_datasets, -np.inf)
            best_i = np.zeros(n_datasets, dtype=int)
            for i, k in enumerate(k_grid):
                d = delta_v(R_A_DESIGN, T_A_DESIGN, R_B, t_B, k)
                P = np.clip(p_immediate(d[None, :], tau_grid[:, None]),
                            1e-12, 1 - 1e-12)
                ll = C @ np.log(P).T + (1 - C) @ np.log1p(-P).T
                m = ll.max(axis=1)
                upd = m > best
                best = np.where(upd, m, best)
                best_i = np.where(upd, i, best_i)
            k_hat = k_grid[best_i]

            rej_fitted, empty = 0, 0
            for j in range(n_datasets):
                nw = n_wins[best_i[j]]
                if nw == 0:
                    empty += 1
                    continue
                if C[j][wins[best_i[j]]].sum() >= crits[best_i[j]]:
                    rej_fitted += 1
            rej_true = (int(np.sum(C[:, pos].sum(axis=1) >= crit_true))
                        if n_win_true else 0)

            rows.append({
                "design": dname, "b_true": float(b),
                "n_trials": int(len(dv_true)),
                "n_window_true_k": n_win_true,
                "frac_of_window_inside_band": (float((dv_true[pos] < b).mean())
                                               if n_win_true else float("nan")),
                "power_T0_fitted_k": rej_fitted / n_datasets,
                "power_T0p_true_k": rej_true / n_datasets,
                "k_hat_mean": float(k_hat.mean()),
                "k_hat_inflation_factor": float(k_hat.mean() / K_TRUE),
                "k_hat_median": float(np.median(k_hat)),
                "k_hat_median_inflation_factor": float(
                    np.median(k_hat) / K_TRUE),
                "k_hat_frac_above_1": float((k_hat > 1.0).mean()),
                "k_hat_frac_above_3": float((k_hat > 3.0).mean()),
                "k_hat_frac_at_grid_max": float(
                    (k_hat >= k_grid[-1] - 1e-12).mean()),
                "k_grid_min": float(k_grid[0]),
                "k_grid_max": float(k_grid[-1]),
                "k_grid_points": int(len(k_grid)),
                "mean_window_size_at_k_hat": float(
                    np.mean([n_wins[i] for i in best_i])),
                "frac_datasets_with_empty_fitted_window": empty / n_datasets,
            })
    # Grid-sensitivity record for the narrow design at b = 0.5. The mean is
    # not grid-stable there (the likelihood is close to monotone in k over
    # part of the sample); the median is. These are the numbers quoted in the
    # paragraph of Section 4 that explains why the median is reported.
    sens = []
    rb_n, tt_n = designs["narrow_reward"]
    R_B_n, t_B_n = build_design(R_B_levels=rb_n, t_levels=tt_n, reps=reps)
    dv_n = delta_v(R_A_DESIGN, T_A_DESIGN, R_B_n, t_B_n, K_TRUE)
    for kmax, npts in ((0.60, 60), (1.50, 150), (3.00, 300), (5.00, 500),
                       (100.00, 10000)):
        kg = np.linspace(0.02, kmax, npts)
        tg = np.linspace(0.3, 12.0, 45)
        rng_s = np.random.default_rng(seed + 50)
        Cs = (rng_s.random((n_datasets, len(dv_n)))
              < p_immediate(dv_n, tau_true, 0.5)[None, :]).astype(float)
        bst = np.full(n_datasets, -np.inf)
        bi = np.zeros(n_datasets, dtype=int)
        for i, k in enumerate(kg):
            dd_ = delta_v(R_A_DESIGN, T_A_DESIGN, R_B_n, t_B_n, k)
            P = np.clip(p_immediate(dd_[None, :], tg[:, None]),
                        1e-12, 1 - 1e-12)
            ll = Cs @ np.log(P).T + (1 - Cs) @ np.log1p(-P).T
            m = ll.max(axis=1)
            u = m > bst
            bst = np.where(u, m, bst)
            bi = np.where(u, i, bi)
        kh_s = kg[bi]
        sens.append({
            "k_grid_max": float(kmax),
            "k_hat_mean": float(kh_s.mean()),
            "k_hat_median": float(np.median(kh_s)),
            "frac_at_grid_max": float((kh_s >= kg[-1] - 1e-12).mean()),
            "n_at_grid_max": int((kh_s >= kg[-1] - 1e-12).sum()),
        })

    # Seed-sensitivity record for the same cell. Everything in this section is
    # a Monte-Carlo estimate from 600 datasets; the third digit is not
    # informative and the manuscript says so, using these numbers.
    seed_rows = []
    kg_s = np.linspace(0.02, k_max, k_points)
    tg_s = np.linspace(0.3, 12.0, 45)
    pos_n = dv_n > 0
    crit_n = _binom_crit(int(pos_n.sum()), alpha) if pos_n.sum() else None
    LLc = []
    for k in kg_s:
        d_ = delta_v(R_A_DESIGN, T_A_DESIGN, R_B_n, t_B_n, k)
        LLc.append(np.clip(p_immediate(d_[None, :], tg_s[:, None]),
                           1e-12, 1 - 1e-12))
    p_n = p_immediate(dv_n, tau_true, 0.5)
    for sd in (1, 2, 7, 42, 99, 123, 777, 999, 2718, 31337,
               55555, 80808, 90909, 123456, 654321):
        rg = np.random.default_rng(sd)
        Cx = (rg.random((n_datasets, len(dv_n))) < p_n[None, :]).astype(float)
        bst = np.full(n_datasets, -np.inf)
        bidx = np.zeros(n_datasets, dtype=int)
        for i, P in enumerate(LLc):
            ll = Cx @ np.log(P).T + (1 - Cx) @ np.log1p(-P).T
            m = ll.max(axis=1)
            u = m > bst
            bst = np.where(u, m, bst)
            bidx = np.where(u, i, bidx)
        seed_rows.append({
            "seed": int(sd),
            "k_hat_median": float(np.median(kg_s[bidx])),
            "power_T0p_true_k": float(
                int(np.sum(Cx[:, pos_n].sum(axis=1) >= crit_n)) / n_datasets),
        })
    _sm = np.array([r["k_hat_median"] for r in seed_rows])
    _sp = np.array([r["power_T0p_true_k"] for r in seed_rows])
    seed_summary = {
        "n_alternative_seeds": len(seed_rows),
        "k_hat_median_min": float(_sm.min()),
        "k_hat_median_max": float(_sm.max()),
        "k_hat_median_sd": float(_sm.std(ddof=1)),
        "power_T0p_true_k_min": float(_sp.min()),
        "power_T0p_true_k_max": float(_sp.max()),
        "power_T0p_true_k_sd": float(_sp.std(ddof=1)),
    }

    return {
        "rows": rows,
        "k_grid_sensitivity_narrow_b0.5": sens,
        "seed_sensitivity_narrow_b0.5": seed_rows,
        "seed_sensitivity_summary_narrow_b0.5": seed_summary,
        "note": ("Two distinct failure modes. In the broad factorial design "
                 "the window pools a weak excess against a large deficit and "
                 "both procedures fail, so circularity is not what costs the "
                 "power there. In the narrow-reward design the whole window "
                 "lies inside the band, pooling is harmless, and the true-k "
                 "test works; the fitted-k test still fails because absorption "
                 "empties its window. Circularity is decisive in the second "
                 "regime and irrelevant in the first."),
    }


# ======================================================================
# 9f. POWER ANALYSIS FOR THE PRE-REGISTERED DESIGN
# ======================================================================
# Two candidate tests of the noise-only account:
#   T1 (ceiling test): pointwise binomial test that the akrasia rate in
#       the window 0 < DV < b exceeds 1/2. Conceptually direct, but it
#       throws away every trial outside the window.
#   T2 (nested model comparison): likelihood-ratio test of b = 0 against
#       b free, using all trials.
# The simulation below quantifies how much more powerful T2 is, and
# returns the sample size each test needs for 80% power.

def _grid_loglik_matrix(choices_matrix, dv, tau_grid, bias_grid, eps=1e-12):
    """Log-likelihood of every dataset at every (tau, bias) grid point.

    choices_matrix : (M, n_trials) array of 0/1
    returns        : (M, G) array, G = len(tau_grid) * len(bias_grid)
    """
    TAU, BIAS = np.meshgrid(tau_grid, bias_grid, indexing="ij")
    TAU, BIAS = TAU.ravel(), BIAS.ravel()                      # (G,)
    P = sigmoid(-TAU[:, None] * (dv[None, :] - BIAS[:, None]))  # (G, n)
    P = np.clip(P, eps, 1 - eps)
    return choices_matrix @ np.log(P).T + (1 - choices_matrix) @ np.log1p(-P).T


def power_analysis(tau_true=3.0, b_values=(0.0, 0.1, 0.2, 0.3, 0.4, 0.5),
                   reps_list=(5, 10, 15, 25, 40), n_datasets=800,
                   alpha=0.05, seed=SEED + 8):
    """Monte-Carlo power for T1 (ceiling) and T2 (likelihood ratio)."""
    rng = np.random.default_rng(seed)
    tau_grid = np.linspace(0.3, 12.0, 36)
    bias_grid = np.linspace(0.0, 0.8, 33)
    crit_lr = 2.705543  # chi2(1), one-sided 0.05 for a boundary-constrained b>=0

    out = []
    for reps in reps_list:
        R_B, t_B = build_design(reps=reps)
        dv = delta_v(R_A_DESIGN, T_A_DESIGN, R_B, t_B, K_TRUE)
        n_trials = len(dv)
        for b in b_values:
            p = p_immediate(dv, tau_true, b)
            C = (rng.random((n_datasets, n_trials)) < p[None, :]).astype(float)

            # ---- T1: pointwise ceiling test in the window 0 < DV < b
            if b > 0:
                win = (dv > 0) & (dv < b)
            else:  # under the null there is no window; use a matched-width band
                win = (dv > 0) & (dv < 0.3)
            n_win = int(win.sum())
            if n_win > 0:
                succ = C[:, win].sum(axis=1)
                # exact one-sided binomial critical value at level alpha
                crit = n_win
                for kk in range(n_win, -1, -1):
                    if binom_tail_greater(kk, n_win, 0.5) > alpha:
                        crit = kk + 1
                        break
                power_T1 = float(np.mean(succ >= crit))
            else:
                n_win, power_T1 = 0, float("nan")

            # ---- T2: likelihood-ratio test of b = 0, with k a FREE nuisance
            # parameter. Earlier versions evaluated the likelihood at the true
            # k, which made this an oracle test and overstated its power by a
            # wide margin (0.972 vs 0.397 at b=0.2 in the Section 4 design).
            # See DENETIM_2026-08-05.
            k_grid_pw = np.linspace(0.02, 0.60, 60)
            ll_full = np.full(n_datasets, -np.inf)
            ll_null = np.full(n_datasets, -np.inf)
            for k_try in k_grid_pw:
                dv_k = delta_v(R_A_DESIGN, T_A_DESIGN, R_B, t_B, k_try)
                L = _grid_loglik_matrix(C, dv_k, tau_grid, bias_grid)
                L = L.reshape(n_datasets, len(tau_grid), len(bias_grid))
                ll_full = np.maximum(ll_full, L.max(axis=(1, 2)))
                ll_null = np.maximum(ll_null, L[:, :, 0].max(axis=1))
            lr = 2 * (ll_full - ll_null)
            power_T2 = float(np.mean(lr > crit_lr))

            # the same test with k known, kept only as an upper bound
            LLk = _grid_loglik_matrix(C, dv, tau_grid, bias_grid)
            LLk = LLk.reshape(n_datasets, len(tau_grid), len(bias_grid))
            power_T2_known_k = float(np.mean(
                2 * (LLk.max(axis=(1, 2)) - LLk[:, :, 0].max(axis=1)) > crit_lr))

            out.append({
                "reps_per_cell": reps, "n_trials_total": n_trials,
                "b_true": b, "tau_true": tau_true,
                "n_trials_in_window": n_win,
                "power_ceiling_test_T1": power_T1,
                "power_likelihood_ratio_T2": power_T2,
                "power_likelihood_ratio_T2_k_known": power_T2_known_k,
            })
    return out


def trials_for_80_power(power_rows, target=0.80):
    """Smallest tested design reaching `target` power, per test and per b."""
    summary = {}
    for b in sorted({r["b_true"] for r in power_rows}):
        rows = sorted([r for r in power_rows if r["b_true"] == b],
                      key=lambda r: r["n_trials_total"])
        t1 = next((r["n_trials_total"] for r in rows
                   if r["power_ceiling_test_T1"] >= target), None)
        t2 = next((r["n_trials_total"] for r in rows
                   if r["power_likelihood_ratio_T2"] >= target), None)
        summary[f"b={b}"] = {
            "trials_needed_ceiling_test": t1,
            "trials_needed_likelihood_ratio": t2,
            "max_tested_trials": rows[-1]["n_trials_total"],
        }
    return summary


# ======================================================================
# 10. FIGURES
# ======================================================================
ILLUS = ("Illustrative simulation of model behaviour - "
         "not empirical data.")


def figure1(path="Figure1_model_and_ceiling.png"):
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.0))

    # ---- Panel A: values and value conflict across delay
    ax = axes[0]
    t = np.linspace(0, 60, 600)
    R_A, R_B, k = 1.0, 2.0, 0.10
    V_A = np.full_like(t, R_A)
    V_B = hyperbolic_value(R_B, t, k)
    dv = V_B - V_A
    t_ind = (R_B - R_A) / (k * R_A)

    ax.axhline(0, color="0.75", lw=0.8, zorder=1)
    ax.fill_between(t, 0, dv, where=(dv > 0), color=OI["orange"], alpha=0.18,
                    lw=0, label="akrasia possible ($\\Delta V>0$)")
    ax.plot(t, V_A, color=OI["black"], ls="--", lw=1.4, label="$V_A=R_A$ (immediate)")
    ax.plot(t, V_B, color=OI["blue"], lw=1.8, label="$V_B=R_B/(1+kt)$ (delayed)")
    ax.plot(t, dv, color=OI["verm"], lw=1.8, label="$\\Delta V=V_B-V_A$")
    ax.plot([t_ind], [0], "o", color=OI["black"], ms=5, zorder=5)
    ax.annotate("indifference\n$\\Delta V=0$", xy=(t_ind, 0), xytext=(t_ind + 6, 0.55),
                fontsize=7.5, ha="left",
                arrowprops=dict(arrowstyle="->", lw=0.8, color=OI["black"]))
    ax.set_xlabel("Delay $t$ (arbitrary time units)")
    ax.set_ylabel("Subjective value")
    # Keep panel titles short: a long title here overruns the axes box and
    # collides with panel B's title once tight_layout packs the figure.
    ax.set_title("A  Value conflict, internally defined", loc="left")
    ax.set_xlim(0, 60); ax.set_ylim(-0.55, 2.15)
    ax.legend(loc="upper right", fontsize=7, handlelength=1.6,
              borderpad=0.2, labelspacing=0.3)

    # ---- Panel B: the one-half ceiling
    ax = axes[1]
    tau = np.linspace(1e-3, 8, 2000)
    for dvv, col in zip([0.1, 0.3, 0.7, 1.5], [OI["purple"], OI["skyblue"],
                                               OI["green"], OI["blue"]]):
        ax.plot(tau, p_immediate(np.full_like(tau, dvv), tau), color=col, lw=1.7,
                label=f"$\\Delta V={dvv}$")
    ax.axhline(0.5, color=OI["verm"], ls="--", lw=1.5)
    ax.fill_between([0, 8], 0.5, 1.0, color=OI["verm"], alpha=0.11, lw=0)
    # 2026-08-05: this annotation asserted the STRICT inequality unconditionally,
    # which Section 3 retracts: the general result is the weak inequality, and
    # strictness needs an extra condition (satisfied by the logistic curves shown
    # here, but not in general). The figure now states the bound as the text does.
    ax.text(4.0, 0.74, "unreachable by noise alone\n"
                       "$P(\\mathrm{akrasia})\\leq 1/2$ whenever the noise has median zero\n"
                       "(strict for the logistic rule shown; see Section 3)",
            ha="center", va="center", fontsize=7.5, color=OI["verm"])
    ax.set_xlabel("Decision determinism $\\tau$ (inverse temperature)")
    ax.set_ylabel("$P(\\mathrm{akrasia})$")
    ax.set_title("B  The one-half ceiling", loc="left")
    ax.set_xlim(0, 8); ax.set_ylim(0, 1.0)
    ax.legend(loc="center right", fontsize=7.5)

    fig.text(0.005, -0.055, ILLUS, fontsize=7, style="italic", color="0.35")
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)
    return path


def figure2(path="Figure2_geometry_and_diagnostic.png"):
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.0))

    # ---- Panel A: iso-akrasia hyperbolae
    ax = axes[0]
    dv = np.linspace(0.01, 2.0, 500)
    tau = np.linspace(0.05, 8.0, 500)
    DV, TAU = np.meshgrid(dv, tau)
    P = p_immediate(DV, TAU)
    im = ax.pcolormesh(DV, TAU, P, cmap="viridis", vmin=0, vmax=0.5,
                       shading="auto", rasterized=True)
    levels = [0.05, 0.1, 0.2, 0.35]
    cs = ax.contour(DV, TAU, P, levels=levels, colors="white", linewidths=1.0)
    # place labels along a diagonal so none is clipped at a panel edge
    manual = [(tv, float(iso_akrasia_tau(tv, lv)))
              for lv, tv in zip(levels, [0.62, 0.80, 1.15, 1.70])]
    ax.clabel(cs, inline=True, fontsize=7, fmt="%.2f", manual=manual)
    cb = fig.colorbar(im, ax=ax, pad=0.02)
    cb.set_label("$P(\\mathrm{akrasia})$", fontsize=8)
    cb.ax.tick_params(labelsize=7)
    ax.set_xlabel("Value conflict $\\Delta V>0$")
    ax.set_ylabel("Decision determinism $\\tau$")
    ax.set_title("A  Level sets are hyperbolae $\\tau\\,\\Delta V=$ const\n"
                 "(a smooth crossover, not a phase transition)", loc="left")

    # ---- Panel B: noise versus bias - the diagnostic window
    ax = axes[1]
    dv = np.linspace(-1.0, 1.5, 700)
    for tt, col, ls in zip([1.0, 3.0, 8.0],
                           [OI["skyblue"], OI["blue"], OI["black"]],
                           ["-", "-", "-"]):
        ax.plot(dv, p_immediate(dv, tt), color=col, ls=ls, lw=1.6,
                label=f"noise only, $\\tau={tt:g}$")
    b = 0.4
    ax.plot(dv, p_immediate(dv, 3.0, bias=b), color=OI["verm"], lw=2.0, ls="--",
            label=f"noise + bias, $\\tau=3$, $b={b}$")
    ax.axhline(0.5, color="0.6", lw=0.8)
    ax.axvline(0, color="0.6", lw=0.8)
    ax.fill_between([0, b], 0.5, 1.0, color=OI["verm"], alpha=0.16, lw=0)
    # 2026-08-05: this panel used to be titled "a falsification test that noise
    # cannot pass", which promotes exactly the direct test that Section 4 shows
    # to be inert and Recommendation 5 tells the reader never to run. The
    # geometry is right; the framing as a usable test was not.
    ax.annotate("$0<\\Delta V<b$: only a bias\ncan lift $P$ above one half here\n"
                "— but testing this directly\nhas no power (Section 4)",
                xy=(b * 0.55, 0.63), xytext=(1.02, 0.80),
                fontsize=7.2, ha="center", va="center", color=OI["verm"],
                arrowprops=dict(arrowstyle="->", lw=0.9, color=OI["verm"]))
    ax.set_xlabel("Value conflict $\\Delta V$")
    ax.set_ylabel("$P(\\mathrm{choose\\ immediate})$")
    ax.set_title("B  Where a bias, and only a bias, can show", loc="left")
    ax.set_xlim(-1.0, 1.6); ax.set_ylim(0, 1.02)
    ax.legend(loc="lower left", fontsize=7, handlelength=1.8,
              borderpad=0.2, labelspacing=0.3)

    fig.text(0.005, -0.055, ILLUS, fontsize=7, style="italic", color="0.35")
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)
    return path


def figure3(rec, ridge_full, ridge_single, dopt,
            path="Figure3_identifiability.png"):
    fig, axes = plt.subplots(1, 3, figsize=(9.6, 3.0))

    # ---- Panel A: Fisher information
    ax = axes[0]
    x = np.linspace(0, 12, 1500)
    g = x ** 2 * sigmoid(x) * sigmoid(-x)
    ax.plot(x, g, color=OI["blue"], lw=1.9)
    xs = dopt["x_star_root_of_x_tanh_half_x_eq_2"]
    ax.axvline(xs, color=OI["verm"], ls="--", lw=1.2)
    ax.plot([0], [0], "o", color=OI["black"], ms=5)
    ax.annotate(f"D-optimal\n$x^*={xs:.3f}$", xy=(xs, dopt["g_at_x_star"]),
                xytext=(xs + 2.2, dopt["g_at_x_star"] * 0.85), fontsize=7.5,
                arrowprops=dict(arrowstyle="->", lw=0.8, color=OI["verm"]))
    ax.annotate("$I=0$ at the\nindifference point", xy=(0, 0), xytext=(1.4, 0.30),
                fontsize=7.5, arrowprops=dict(arrowstyle="->", lw=0.8,
                                              color=OI["black"]))
    ax.set_xlabel("$x=\\tau\\,\\Delta V$")
    ax.set_ylabel("$\\tau^2 I(\\tau) = x^2\\,\\sigma(x)\\,\\sigma(-x)$")
    ax.set_title("A  Per-trial Fisher information for $\\tau$", loc="left")
    ax.set_xlim(0, 12); ax.set_ylim(0, 0.9)

    # ---- Panel B: parameter recovery (synthetic)
    ax = axes[1]
    tt, th = rec["tau_true"], rec["tau_hat"]
    lim = (0.2, 12)
    ax.plot(lim, lim, color=OI["black"], ls="--", lw=1.0, label="identity")
    ax.errorbar(tt, th, yerr=rec["se_hat"], fmt="o", ms=3.6,
                color=OI["blue"], ecolor="0.72", elinewidth=0.8, capsize=0,
                label="recovered $\\hat\\tau\\pm$SE")
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlim(*lim); ax.set_ylim(*lim)
    ax.set_xlabel("True $\\tau$")
    ax.set_ylabel("Recovered $\\hat\\tau$")
    ax.set_title("B  Recovery, $k$ known (synthetic)", loc="left")
    ax.text(0.04, 0.95,
            f"$n$={rec['n_participants']} simulated agents\n"
            f"{rec['n_trials_per_participant']} trials each\n"
            f"$r$={rec['pearson_r_log_scale']:.3f} (log scale)\n"
            f"median $|$error$|$={100*rec['median_abs_proportional_error']:.1f}%",
            transform=ax.transAxes, fontsize=7, va="top")
    ax.legend(loc="lower right", fontsize=7)

    # ---- Panel C: the k-tau ridge
    ax = axes[2]
    d = ridge_single
    LL = d["LL"] - d["LL"].max()
    K, T = np.meshgrid(d["k_grid"], d["tau_grid"], indexing="ij")
    im = ax.pcolormesh(K, T, LL, cmap="magma", vmin=-12, vmax=0,
                       shading="auto", rasterized=True)
    # Principled levels: joint confidence regions for 2 parameters,
    # Delta logL = -chi2_2(1-alpha)/2  =>  -2.996 (95%), -4.605 (99%).
    ax.contour(K, T, LL, levels=[-4.605, -2.996], colors="white", linewidths=0.9)
    ax.plot([d["k_true"]], [d["tau_true"]], "*", color=OI["skyblue"], ms=11,
            markeredgecolor="black", markeredgewidth=0.5, label="true $(k,\\tau)$")
    cb = fig.colorbar(im, ax=ax, pad=0.02)
    cb.set_label("relative log-likelihood", fontsize=8)
    cb.ax.tick_params(labelsize=7)
    ax.set_xlabel("Discount rate $k$")
    ax.set_ylabel("Decision determinism $\\tau$")
    ax.set_title("C  Single-cell design: $k$ and $\\tau$\nare not jointly identified",
                 loc="left")
    leg = ax.legend(loc="upper right", fontsize=7, labelcolor="white",
                    handletextpad=0.4, borderpad=0.3)
    ax.text(0.97, 0.72,
            "white contours: joint 95%\nand 99% regions\n"
            f"$\\tau$ spans {d['tau_95_lo']:.2f}–{d['tau_95_hi']:.2f}",
            transform=ax.transAxes, ha="right", va="top",
            fontsize=6.5, color="white")

    fig.text(0.005, -0.055,
             "Panels B-C: " + ILLUS + "  Panel A is closed-form.",
             fontsize=7, style="italic", color="0.35")
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)
    return path


def figure4(power_rows, path="Figure4_power.png"):
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.0), sharey=True)
    b_vals = sorted({r["b_true"] for r in power_rows if r["b_true"] > 0})
    cols = [OI["purple"], OI["skyblue"], OI["green"], OI["blue"], OI["black"]]

    for ax, key, title in [
        (axes[0], "power_ceiling_test_T1",
         "A  Ceiling test, ORACLE window\n(true $k$ and $b$; not runnable)"),
        (axes[1], "power_likelihood_ratio_T2",
         "B  Nested LR test, $k$ estimated\n(all trials; the runnable test)"),
    ]:
        for b, c in zip(b_vals, cols):
            rows = sorted([r for r in power_rows if r["b_true"] == b],
                          key=lambda r: r["n_trials_total"])
            ax.plot([r["n_trials_total"] for r in rows],
                    [r[key] for r in rows], "o-", color=c, lw=1.6, ms=4,
                    label=f"$b={b}$")
        ax.axhline(0.8, color=OI["verm"], ls="--", lw=1.2)
        ax.text(0.98, 0.805, "80% power", ha="right", va="bottom",
                fontsize=7, color=OI["verm"], transform=ax.get_yaxis_transform())
        ax.set_xlabel("Trials per participant")
        ax.set_title(title, loc="left")
        ax.set_ylim(0, 1.02)
    axes[0].set_ylabel("Power ($\\alpha=0.05$, one-sided)")
    axes[1].legend(loc="lower right", fontsize=7, ncol=2,
                   title="present-bias size", title_fontsize=7)

    fig.text(0.005, -0.06,
             "Monte-Carlo power to reject the noise-only account, "
             f"true $\\tau=3$, $k=0.1$, $R_A=1$. {ILLUS}",
             fontsize=7, style="italic", color="0.35")
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)
    return path


# ======================================================================
# 11. MAIN
# ======================================================================

def main():
    print("=" * 72)
    print("akrasia_bounds.py  |  seed =", SEED)
    print("=" * 72)

    RESULTS["result1_one_half_ceiling"] = verify_one_half_ceiling()
    RESULTS["result2a_derivative_check"] = verify_derivative()
    RESULTS["result2b_monotone_sensitivity_no_critical_tau"] = verify_monotone_sensitivity()
    RESULTS["result3a_fisher_zero_at_indifference"] = verify_fisher_zero_at_indifference()
    dopt = d_optimal_x()
    RESULTS["result3b_d_optimal_design"] = dopt
    RESULTS["result4_ddm_correspondence"] = verify_ddm_correspondence()
    RESULTS["result5a_scale_invariance"] = verify_scale_invariance()

    rec = parameter_recovery()
    RESULTS["recovery_synthetic"] = {kk: vv for kk, vv in rec.items()
                                     if not isinstance(vv, np.ndarray)}

    ridge_single = k_tau_ridge(single_cell=True)
    ridge_full = k_tau_ridge(single_cell=False)
    RESULTS["result5b_k_tau_ridge"] = {
        "single_cell_design": {kk: vv for kk, vv in ridge_single.items()
                               if not isinstance(vv, np.ndarray)},
        "factorial_design": {kk: vv for kk, vv in ridge_full.items()
                             if not isinstance(vv, np.ndarray)},
    }

    RESULTS["bias_recovery_synthetic"] = bias_recovery()
    RESULTS["bias_recovery_monte_carlo"] = bias_recovery_mc()
    RESULTS["window_dilution"] = window_dilution()
    RESULTS["lrt_size_check"] = lrt_size_check()
    RESULTS["beta_delta_absorption"] = beta_delta_absorption()
    RESULTS["design_dependence"] = design_dependence()

    # Numbers printed as annotations on the figures, recorded so that
    # verify_manuscript.py can hold the text and the figures to the same
    # values. A figure that disagrees with the text is exactly the kind of
    # drift a reader notices and an author does not.
    RESULTS["figure_annotations"] = {
        "fig3B_r_log_scale": f"{rec['pearson_r_log_scale']:.3f}",
        "fig3B_median_abs_proportional_error_pct":
            f"{100 * rec['median_abs_proportional_error']:.1f}",
        "fig3B_n_participants": int(rec["n_participants"]),
        "fig3B_n_trials": int(rec["n_trials_per_participant"]),
        "fig3A_x_star": f"{dopt['x_star_root_of_x_tanh_half_x_eq_2']:.3f}",
        "fig3C_tau_span": (f"{ridge_single['tau_95_lo']:.2f}"
                           f"-{ridge_single['tau_95_hi']:.2f}"),
    }

    print("\n[running power analysis, this takes a moment ...]")
    power_rows = power_analysis()
    RESULTS["power_analysis"] = power_rows
    RESULTS["power_summary_80pct"] = trials_for_80_power(power_rows)
    RESULTS["power_false_positive_rate_check"] = [
        {"test": r_key,
         "b_true": 0.0,
         "rate": [r[r_key] for r in power_rows if r["b_true"] == 0.0]}
        for r_key in ("power_ceiling_test_T1", "power_likelihood_ratio_T2")
    ]

    for key, val in RESULTS.items():
        print(f"\n--- {key} ---")
        print(json.dumps(val, indent=2, default=float))

    f1 = figure1(); f2 = figure2()
    f3 = figure3(rec, ridge_full, ridge_single, dopt)
    f4 = figure4(power_rows)
    print("\nFigures written:", f1, f2, f3, f4)

    with open("verified_numbers.json", "w") as fh:
        json.dump(RESULTS, fh, indent=2, default=float)
    print("Numbers written: verified_numbers.json")


if __name__ == "__main__":
    main()
