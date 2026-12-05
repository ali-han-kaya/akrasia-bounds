#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
circularity_analysis.py
=======================
Companion analysis added in revision, in response to reviewer objections that
the paper's central claim about circularity is false for factorial designs.

It settles the question empirically rather than by argument, by simulating the
three procedures separately instead of conflating them:

  T0  CIRCULAR direct test - fit the noise-only model to the data, compute
      dV from the FITTED k, then binomial-test the akrasia rate in the window
      dV(k_hat) > 0.  (This is the procedure Section 4 discusses.)
  T1  ORACLE direct test  - same binomial test, but using the TRUE k and the
      TRUE bias window.  (This is what the original Figure 4A simulated.)
  T2  Nested likelihood-ratio test of b = 0.

It also quantifies the mechanism, which the first version of the manuscript
described incorrectly: maximum likelihood does not merely "place the crossing
at dV = 0"; it absorbs the bias by INFLATING the estimated discount rate.

Dependencies: numpy, matplotlib. Deterministic under SEED.
"""
import json
from math import lgamma, log, exp
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt

SEED = 20260721
OI = {"orange": "#E69F00", "skyblue": "#56B4E9", "green": "#009E73",
      "blue": "#0072B2", "verm": "#D55E00", "purple": "#CC79A7",
      "black": "#000000"}
mpl.rcParams.update({
    "figure.dpi": 120, "savefig.dpi": 300, "font.size": 9,
    "axes.titlesize": 10, "axes.labelsize": 9,
    "axes.spines.top": False, "axes.spines.right": False,
    "legend.frameon": False, "legend.fontsize": 8,
    "xtick.labelsize": 8, "ytick.labelsize": 8,
    "figure.facecolor": "white", "savefig.bbox": "tight",
})

R_A, K_TRUE, TAU_TRUE = 1.0, 0.10, 3.0
RB = np.array([1.2, 1.5, 2.0, 3.0])
TT = np.array([1.0, 3.0, 7.0, 14.0, 30.0, 60.0])


def sigmoid(x):
    x = np.asarray(x, float)
    out = np.empty_like(x)
    p = x >= 0
    out[p] = 1.0 / (1.0 + np.exp(-x[p]))
    e = np.exp(x[~p])
    out[~p] = e / (1.0 + e)
    return out


def dV(R_B, t, k):
    return R_B / (1.0 + k * t) - R_A


def design(reps):
    return (np.repeat(np.tile(RB, len(TT)), reps),
            np.repeat(np.repeat(TT, len(RB)), reps))


def binom_tail(succ, n, p0=0.5):
    if succ <= 0:
        return 1.0
    lp, lq = log(p0), log(1 - p0)
    s = 0.0
    for x in range(int(succ), int(n) + 1):
        s += exp(lgamma(n + 1) - lgamma(x + 1) - lgamma(n - x + 1) + x * lp + (n - x) * lq)
    return min(s, 1.0)


def binom_crit(n, alpha=0.05):
    """smallest count whose exact upper tail is <= alpha (n+1 => never reject)"""
    for kk in range(n, -1, -1):
        if binom_tail(kk, n) > alpha:
            return kk + 1
    return 0


def loglik_grid(C, dv, taus, biases, eps=1e-12):
    """(M,n) choices x grid -> (M,G) log-likelihoods, at a FIXED dv (fixed k)"""
    T, B = np.meshgrid(taus, biases, indexing="ij")
    P = sigmoid(-T.ravel()[:, None] * (dv[None, :] - B.ravel()[:, None]))
    P = np.clip(P, eps, 1 - eps)
    return C @ np.log(P).T + (1 - C) @ np.log1p(-P).T


def lr_free_k(C, R_B, t, k_grid, taus, biases, eps=1e-12):
    """Nested LR statistic with k treated as a FREE nuisance parameter.

    Alternative : max over (k, tau, b)
    Null        : max over (k, tau) with b = 0

    This is the test a researcher can actually run. Earlier versions of this
    script evaluated the likelihood at the true k, which made the test an
    oracle procedure and overstated its power; see DENETIM_2026-08-05.
    """
    M = C.shape[0]
    alt = np.full(M, -np.inf)
    nul = np.full(M, -np.inf)
    T, B = np.meshgrid(taus, biases, indexing="ij")
    for k in k_grid:
        dv = dV(R_B, t, k)
        P = sigmoid(-T.ravel()[:, None] * (dv[None, :] - B.ravel()[:, None]))
        P = np.clip(P, eps, 1 - eps)
        L = (C @ np.log(P).T + (1 - C) @ np.log1p(-P).T).reshape(
            M, len(taus), len(biases))
        alt = np.maximum(alt, L.max(axis=(1, 2)))
        nul = np.maximum(nul, L[:, :, 0].max(axis=1))
    return 2.0 * (alt - nul)


def run(b_values=(0.0, 0.1, 0.2, 0.35, 0.5), reps=10, n_sets=600, alpha=0.05,
        seed=SEED):
    rng = np.random.default_rng(seed)
    R_B, t = design(reps)
    n = len(R_B)
    dv_true = dV(R_B, t, K_TRUE)

    k_grid = np.linspace(0.02, 0.60, 60)
    tau_grid = np.linspace(0.3, 12.0, 45)
    bias_grid = np.linspace(0.0, 0.9, 31)
    crit_lr = 2.705543                    # boundary-corrected chi2, alpha=.05

    # precompute, for each k on the grid, the window and its binomial critical value
    win_by_k = [dV(R_B, t, k) > 0 for k in k_grid]
    nwin_by_k = [int(w.sum()) for w in win_by_k]
    crit_by_k = [binom_crit(nw, alpha) if nw > 0 else None for nw in nwin_by_k]

    rows = []
    for b in b_values:
        p = sigmoid(-TAU_TRUE * (dv_true - b))
        C = (rng.random((n_sets, n)) < p[None, :]).astype(float)

        # ---- noise-only fit over (k, tau): needed for T0 and for the LR null
        best_ll = np.full(n_sets, -np.inf)
        best_ki = np.zeros(n_sets, dtype=int)
        for ki, k in enumerate(k_grid):
            d = dV(R_B, t, k)
            P = np.clip(sigmoid(-tau_grid[:, None] * d[None, :]), 1e-12, 1 - 1e-12)
            ll = C @ np.log(P).T + (1 - C) @ np.log1p(-P).T      # (M, n_tau)
            m = ll.max(axis=1)
            upd = m > best_ll
            best_ll = np.where(upd, m, best_ll)
            best_ki = np.where(upd, ki, best_ki)
        k_hat = k_grid[best_ki]

        # ---- T0: circular direct test, window from k_hat
        rej0 = 0
        for i in range(n_sets):
            ki = best_ki[i]
            nw, cr = nwin_by_k[ki], crit_by_k[ki]
            if nw == 0 or cr is None:
                continue
            if C[i][win_by_k[ki]].sum() >= cr:
                rej0 += 1

        # ---- T1: oracle direct test, window from TRUE k and TRUE b.
        # Note this window is narrower than T0's: it is restricted to the
        # band where the bias can actually lift P(A) above 1/2.
        if b > 0:
            w1 = (dv_true > 0) & (dv_true < b)
            w1_rule = "0 < dV < b"
        else:
            # At b = 0 the stated band 0 < dV < b is empty, so there is no
            # oracle window to test. A size check still needs SOME window;
            # 0 < dV < 0.3 is used as a stand-in and is recorded as such.
            w1 = (dv_true > 0) & (dv_true < 0.3)
            w1_rule = "0 < dV < 0.3 (stand-in; the stated band is empty at b=0)"
        nw1 = int(w1.sum())
        if nw1 > 0:
            cr1 = binom_crit(nw1, alpha)
            rej1 = int(np.sum(C[:, w1].sum(axis=1) >= cr1))
        else:
            rej1 = 0

        # ---- T1p: THE CONTROL THAT ISOLATES CIRCULARITY.
        # True k, but the SAME window rule as T0 (dV > 0). T0 and T1 differ in
        # two ways at once - source of k and window rule - so their contrast
        # cannot attribute the power loss to circularity. This one holds the
        # window rule fixed and varies only whether k was fitted.
        w1p = dv_true > 0
        nw1p = int(w1p.sum())
        cr1p = binom_crit(nw1p, alpha) if nw1p > 0 else None
        rej1p = (int(np.sum(C[:, w1p].sum(axis=1) >= cr1p))
                 if cr1p is not None else 0)

        # ---- T2: nested LR test of b = 0, k a FREE nuisance parameter
        rej2 = int(np.sum(lr_free_k(C, R_B, t, k_grid, tau_grid, bias_grid)
                          > crit_lr))

        # ---- T2k: the same test with k KNOWN. Reported only as an upper
        # bound on what the LR test could achieve; not attainable in practice.
        LL = loglik_grid(C, dv_true, tau_grid, bias_grid)
        LL = LL.reshape(n_sets, len(tau_grid), len(bias_grid))
        rej2k = int(np.sum(
            2 * (LL.max(axis=(1, 2)) - LL[:, :, 0].max(axis=1)) > crit_lr))

        rows.append({
            "b_true": float(b),
            "n_trials": int(n),
            "power_T0_circular": rej0 / n_sets,
            "power_T1_oracle": rej1 / n_sets,
            "power_T1p_true_k_same_window": rej1p / n_sets,
            "power_T2_lrt": rej2 / n_sets,
            "power_T2_lrt_k_known": rej2k / n_sets,
            "k_hat_mean": float(k_hat.mean()),
            "k_hat_sd": float(k_hat.std()),
            "k_hat_inflation_factor": float(k_hat.mean() / K_TRUE),
            "n_window_oracle": nw1,
            "oracle_window_rule": w1_rule,
            "n_window_dV_positive": nw1p,
            "binom_crit_dV_positive": cr1p,
        })
        print(f"  b={b:<5} T0(circ)={rej0/n_sets:.3f}"
              f"  T1'(true k, same window)={rej1p/n_sets:.3f}"
              f"  T1(oracle window)={rej1/n_sets:.3f}"
              f"  T2(LRT, k free)={rej2/n_sets:.3f}"
              f"  [T2 k known={rej2k/n_sets:.3f}]"
              f"   k_hat={k_hat.mean():.3f} ({k_hat.mean()/K_TRUE:.2f}x)")
    return rows


def figure5(rows, path="Figure5_circularity.png"):
    b = [r["b_true"] for r in rows]
    fig, ax = plt.subplots(1, 2, figsize=(7.2, 3.0))

    a = ax[0]
    a.plot(b, [r["power_T0_circular"] for r in rows], "o-", color=OI["verm"],
           lw=1.8, ms=6, label="direct test, $k$ fitted ($\\Delta V>0$)")
    a.plot(b, [r["power_T1p_true_k_same_window"] for r in rows], "x--",
           color=OI["purple"], lw=1.6, ms=7,
           label="direct test, $k$ known, same window")
    a.plot(b, [r["power_T1_oracle"] for r in rows], "s-", color=OI["orange"],
           lw=1.8, ms=5, label="direct test, oracle window $0<\\Delta V<b$")
    a.plot(b, [r["power_T2_lrt"] for r in rows], "^-", color=OI["blue"],
           lw=1.8, ms=5, label="nested LR test, $k$ free")
    a.plot(b, [r["power_T2_lrt_k_known"] for r in rows], ":", color=OI["blue"],
           lw=1.3, alpha=0.55, label="nested LR test, $k$ known (upper bound)")
    a.axhline(0.05, color="0.6", ls=":", lw=1)
    a.text(0.02, 0.075, "$\\alpha=0.05$", fontsize=7, color="0.4")
    a.set_xlabel("True present bias $b$ (reward units)")
    a.set_ylabel("Power")
    a.set_title("A  Four procedures, same data", loc="left")
    a.set_ylim(-0.03, 1.05)
    a.legend(loc="center right", fontsize=7.2)

    a = ax[1]
    kh = [r["k_hat_mean"] for r in rows]
    sd = [r["k_hat_sd"] for r in rows]
    a.errorbar(b, kh, yerr=sd, fmt="o-", color=OI["green"], lw=1.8, ms=5,
               capsize=3, label="$\\hat{k}$ from noise-only fit")
    a.axhline(K_TRUE, color=OI["black"], ls="--", lw=1.2, label="true $k=0.10$")
    a.set_xlabel("True present bias $b$ (reward units)")
    a.set_ylabel("Estimated discount rate $\\hat{k}$")
    a.set_title("B  The absorption mechanism", loc="left")
    a.legend(loc="upper left", fontsize=7.5)
    a.text(0.5, 0.12, f"inflation up to {max(r['k_hat_inflation_factor'] for r in rows):.1f}$\\times$",
           fontsize=8, color=OI["green"])

    fig.text(0.005, -0.06,
             "Monte-Carlo, 600 datasets per point, 240 trials each, true "
             "$\\tau=3$, $k=0.1$. Illustrative simulation of model behaviour "
             "- not empirical data.", fontsize=7, style="italic", color="0.35")
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)
    return path


if __name__ == "__main__":
    print("=" * 72)
    print("CIRCULARITY ANALYSIS  |  seed =", SEED)
    print("=" * 72)
    rows = run()
    p = figure5(rows)
    with open("circularity_numbers.json", "w") as fh:
        json.dump(rows, fh, indent=2)
    print("\nFigure:", p)
    print("Numbers: circularity_numbers.json")
