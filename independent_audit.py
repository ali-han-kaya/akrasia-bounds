#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
independent_audit.py
====================
ADVERSARIAL RE-DERIVATION of every analytic claim in the manuscript,
written from scratch and deliberately using DIFFERENT methods from
akrasia_bounds.py. Nothing is imported from that file. If both agree,
the claims are not an artefact of one implementation.

Method choices are intentionally independent:
  * Logistic evaluated via high-precision Fraction/Decimal arithmetic.
  * Fisher information verified by the VARIANCE OF THE SCORE from
    simulation, not by the analytic formula.
  * The DDM exit probability verified by numerically solving the
    backward Kolmogorov ODE (finite differences), not by Monte Carlo.
  * x* located by ternary search on g, not by root-finding on g'.
  * Boundary-constrained chi-square critical value verified by
    simulating the constrained likelihood-ratio statistic.
"""
from decimal import Decimal, getcontext
from math import exp, log, tanh, sqrt, erfc, cosh
import numpy as np

getcontext().prec = 60
FAILS, NOTES = [], []


def report(name, ok, detail=""):
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}  {detail}")
    if not ok:
        FAILS.append(name)


print("=" * 72)
print("INDEPENDENT AUDIT — re-derivation with different methods")
print("=" * 72)

# ======================================================================
print("\n[1] One-half ceiling, via exact high-precision arithmetic")
# P(A) = 1/(1+exp(tau*dV)). For tau,dV>0 the exponent is >0 so
# exp(.)>1 so the denominator >2 so P<1/2. Check at extreme values
# where floating point would be most likely to round up to 0.5.
worst = Decimal(0)
for tau_e in range(-12, 4):
    for dv_e in range(-12, 3):
        tau = Decimal(10) ** tau_e
        dv = Decimal(10) ** dv_e
        x = tau * dv
        # exp via Decimal
        p = Decimal(1) / (Decimal(1) + x.exp())
        worst = max(worst, p)
        if p >= Decimal("0.5"):
            report("ceiling violated", False, f"tau=1e{tau_e} dV=1e{dv_e} p={p}")
report("P < 1/2 at 240 extreme (tau,dV) combos in 60-digit arithmetic",
       worst < Decimal("0.5"), f"sup found = {float(worst):.15f}")
# supremum is approached: as x->0, p->1/2
tiny = Decimal(10) ** -40
report("sup equals 1/2 (approached as tau->0+)",
       abs(Decimal(1) / (Decimal(1) + tiny.exp()) - Decimal("0.5")) < Decimal(10) ** -35)

# ======================================================================
print("\n[2] Derivative and absence of an interior critical tau")
# Independent route: use the closed form dP/dtau = -(dV/4)*sech^2(tau*dV/2)
# (derived from P = (1 - tanh(x/2))/2) and compare with a high-order
# finite difference of the ORIGINAL expression.
def P_orig(tau, dv):
    return 1.0 / (1.0 + exp(tau * dv))


def dP_sech(tau, dv):
    return -(dv / 4.0) / cosh(tau * dv / 2.0) ** 2


max_err = 0.0
for dv in (0.05, 0.2, 0.7, 1.5, 3.0):
    for tau in (0.05, 0.3, 1.0, 2.5, 6.0):
        h = 1e-5
        # 5-point stencil, O(h^4)
        num = (-P_orig(tau + 2 * h, dv) + 8 * P_orig(tau + h, dv)
               - 8 * P_orig(tau - h, dv) + P_orig(tau - 2 * h, dv)) / (12 * h)
        max_err = max(max_err, abs(num - dP_sech(tau, dv)))
report("dP/dtau = -(dV/4)sech^2(tau dV/2) matches 5-point stencil",
       max_err < 1e-10, f"max err = {max_err:.2e}")

# sech^2 is strictly decreasing in |argument| => |dP/dtau| strictly
# decreasing in tau for dV>0 => no interior maximum => no critical tau.
ok = True
for dv in (0.1, 0.5, 1.0, 2.0, 5.0):
    taus = np.linspace(1e-4, 30, 200000)
    mags = np.abs((dv / 4.0) / np.cosh(taus * dv / 2.0) ** 2)
    ok &= bool(np.all(np.diff(mags) < 0))
report("|dP/dtau| strictly decreasing in tau (no critical tau)", ok)

# ======================================================================
print("\n[3] Fisher information, via the VARIANCE OF THE SCORE")
# Analytic claim: I(tau) = dV^2 * P * (1-P).
# Independent check: simulate choices, compute the score
# d/dtau logL = -(c - P)*dV for a single trial, and take its variance.
rng = np.random.default_rng(7)
rows = []
for dv, tau in [(0.5, 1.0), (1.0, 2.0), (2.0, 0.5), (0.3, 4.0)]:
    p = 1.0 / (1.0 + exp(tau * dv))
    c = (rng.random(4_000_000) < p).astype(float)
    score = -(c - p) * dv          # d logL / d tau for one trial
    emp_var = float(score.var())
    analytic = dv ** 2 * p * (1 - p)
    rows.append((dv, tau, emp_var, analytic))
    report(f"Var(score) = dV^2 P(1-P) at dV={dv}, tau={tau}",
           abs(emp_var - analytic) / analytic < 0.005,
           f"emp={emp_var:.6f} vs analytic={analytic:.6f}")
report("score has zero mean (estimator unbiased)",
       abs(float((-(c - p) * dv).mean())) < 1e-3)

# I = 0 exactly at the indifference point, for every tau
report("I(tau) = 0 identically at dV = 0",
       all(0.0 ** 2 * (1 / (1 + exp(t * 0.0))) * (1 - 1 / (1 + exp(t * 0.0))) == 0.0
           for t in (0.01, 1.0, 100.0)))

# ======================================================================
print("\n[4] D-optimal design point, via ternary search on g (not on g')")
def g(x):
    return x * x / (4.0 * cosh(x / 2.0) ** 2)


lo, hi = 1e-9, 50.0
for _ in range(500):
    m1 = lo + (hi - lo) / 3.0
    m2 = hi - (hi - lo) / 3.0
    if g(m1) < g(m2):
        lo = m1
    else:
        hi = m2
x_star_ternary = (lo + hi) / 2.0
report("x* by ternary search agrees with 2.39936",
       abs(x_star_ternary - 2.39936) < 1e-4, f"= {x_star_ternary:.8f}")
# Tolerance note: ternary search on a smooth maximum converges in x only
# to about sqrt(machine epsilon), so a residual of order 1e-8 in the
# stationarity condition is the method's floor, not a discrepancy. The
# independent bisection root-finder in akrasia_bounds.py reaches 1e-14.
_resid = x_star_ternary * tanh(x_star_ternary / 2.0) - 2.0
report("x* satisfies x*tanh(x/2) = 2 (to ternary-search precision)",
       abs(_resid) < 1e-6, f"residual = {_resid:.2e}")
p_at_star = 1.0 / (1.0 + exp(x_star_ternary))
report("P(dominated) at x* is 8.3%", abs(p_at_star - 0.0832) < 5e-4,
       f"= {p_at_star:.5f}")

# ======================================================================
print("\n[5] DDM exit probability, via the backward Kolmogorov ODE")
# u(x) = P(exit at lower boundary -a | start x) solves
#     (s^2/2) u'' + v u' = 0,  u(-a) = 1, u(+a) = 0.
# Solve by finite differences and read off u(0). Compare with the
# claimed closed form 1/(1+exp(2 v a / s^2)).
def ddm_exit_lower_ode(v, a, s, n=200001):
    x = np.linspace(-a, a, n)
    h = x[1] - x[0]
    # tridiagonal system for interior points
    A_lo = (s ** 2 / 2) / h ** 2 - v / (2 * h)
    A_di = -2 * (s ** 2 / 2) / h ** 2
    A_up = (s ** 2 / 2) / h ** 2 + v / (2 * h)
    m = n - 2
    rhs = np.zeros(m)
    rhs[0] -= A_lo * 1.0     # u(-a) = 1
    rhs[-1] -= A_up * 0.0    # u(+a) = 0
    # Thomas algorithm
    cp = np.empty(m); dp = np.empty(m)
    cp[0] = A_up / A_di
    dp[0] = rhs[0] / A_di
    for i in range(1, m):
        den = A_di - A_lo * cp[i - 1]
        cp[i] = A_up / den
        dp[i] = (rhs[i] - A_lo * dp[i - 1]) / den
    u = np.empty(m)
    u[-1] = dp[-1]
    for i in range(m - 2, -1, -1):
        u[i] = dp[i] - cp[i] * u[i + 1]
    full = np.concatenate(([1.0], u, [0.0]))
    return float(np.interp(0.0, x, full))


for dv, kappa, a, s in [(0.5, 1.0, 1.0, 1.0), (1.0, 1.0, 0.8, 1.0),
                        (0.3, 2.0, 1.2, 1.4)]:
    v = kappa * dv
    tau = 2 * kappa * a / s ** 2
    closed = 1.0 / (1.0 + exp(tau * dv))
    ode = ddm_exit_lower_ode(v, a, s)
    report(f"DDM ODE == softmax with tau=2ka/s^2  (dV={dv}, a={a}, s={s})",
           abs(ode - closed) < 1e-6, f"ode={ode:.9f} closed={closed:.9f}")

# ======================================================================
print("\n[6] Scale non-invariance of tau")
ok = True
for c in (0.37, 2.0, 11.5):
    for dv, tau in [(0.4, 3.0), (1.7, 0.8), (-0.9, 2.2)]:
        a_ = 1.0 / (1.0 + exp(tau * dv))
        b_ = 1.0 / (1.0 + exp((tau / c) * (c * dv)))
        ok &= abs(a_ - b_) < 1e-14
report("(R,tau) -> (cR, tau/c) leaves choice probabilities invariant", ok)

# ======================================================================
print("\n[7] Boundary-constrained LR critical value 2.706")
# Claim: with b >= 0 on the boundary, null dist is 0.5*chi2(0)+0.5*chi2(1),
# so the alpha=0.05 critical value solves 0.5*P(chi2_1 > c) = 0.05.
c_claim = 2.705543
tail = erfc(sqrt(c_claim / 2.0))          # = P(chi2_1 > c)
report("P(chi2_1 > 2.706) = 0.10", abs(tail - 0.10) < 1e-4, f"= {tail:.6f}")
report("mixture tail = 0.05", abs(0.5 * tail - 0.05) < 5e-5, f"= {0.5*tail:.6f}")
report("naive chi2(1) 0.05 value would be 3.841 (more conservative)",
       abs(erfc(sqrt(3.841459 / 2.0)) - 0.05) < 1e-5)

# Empirical: simulate the constrained LRT under the null and check size.
def sim_null_lrt(n_trials=300, n_sets=20000, tau_true=3.0, seed=11):
    r = np.random.default_rng(seed)
    dv = np.tile(np.linspace(-1.0, 1.5, 25), n_trials // 25)
    p = 1.0 / (1.0 + np.exp(tau_true * dv))
    C = (r.random((n_sets, len(dv))) < p).astype(float)
    taus = np.linspace(0.3, 12, 60)
    biases = np.linspace(0.0, 0.8, 41)
    T, B = np.meshgrid(taus, biases, indexing="ij")
    P = 1.0 / (1.0 + np.exp(T.ravel()[:, None] * (dv[None, :] - B.ravel()[:, None])))
    P = np.clip(P, 1e-12, 1 - 1e-12)
    LL = C @ np.log(P).T + (1 - C) @ np.log1p(-P).T
    LL = LL.reshape(n_sets, len(taus), len(biases))
    lr = 2 * (LL.max(axis=(1, 2)) - LL[:, :, 0].max(axis=1))
    return float(np.mean(lr > c_claim))


size = sim_null_lrt()
report("empirical size of constrained LRT near nominal 0.05",
       0.035 < size < 0.070, f"= {size:.4f}")

# ======================================================================
print("\n[8] k-tau ridge is exact, not an artefact of the grid")
# At a single (R_B, t) cell the likelihood depends on (k,tau) only through
# tau*dV(k). So any (k',tau') with tau'*dV(k') = tau*dV(k) is EXACTLY
# equally likely. Demonstrate with exact arithmetic.
R_A, R_B, t = 1.0, 2.0, 5.0        # cell inside the akrasia region (dV > 0)
k0, tau0 = 0.10, 2.0
dv0 = R_B / (1 + k0 * t) - R_A
prod = tau0 * dv0
assert dv0 > 0, "audit cell must lie in the akrasia region"
ok, n_checked = True, 0
for k1 in (0.02, 0.05, 0.08, 0.13, 0.17):
    dv1 = R_B / (1 + k1 * t) - R_A
    if dv1 <= 0:
        continue
    tau1 = prod / dv1
    if tau1 <= 0:                   # stay inside the valid parameter space
        continue
    n_checked += 1
    ok &= abs((1 / (1 + exp(tau0 * dv0))) - (1 / (1 + exp(tau1 * dv1)))) < 1e-15
report("single-cell likelihood exactly constant along tau*dV = const", ok and n_checked >= 4,
       f"(dV={dv0:.4f}>0, tau*dV = {prod:.6f}, {n_checked} valid (k,tau) pairs checked)")

# ======================================================================
print("\n" + "=" * 72)
print(f"INDEPENDENT AUDIT COMPLETE — failures: {len(FAILS)}")
if FAILS:
    for f in FAILS:
        print("   FAILED:", f)
print("=" * 72)
raise SystemExit(1 if FAILS else 0)
