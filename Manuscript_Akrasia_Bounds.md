# Fitting a Noise-Only Model to Biased Choice Data Inflates the Discount Rate: Identifiability Limits and Design Recommendations for Intertemporal Choice

**Ali Han Kaya**\
Berlin School of Mind and Brain, Humboldt-Universität zu Berlin, Berlin, Germany\
ORCID: https://orcid.org/0009-0007-4742-9962\
Correspondence: ali.han.kaya@student.hu-berlin.de

**Article type:** Methodological note

---

## Abstract

Self-control failure in intertemporal choice admits two explanations that are routinely confounded: *noise*, imprecise but unbiased valuation, and *bias*, a systematic boost to the immediate option. This note reports what happens when a noise-only model is fitted to choices generated with a present bias. Maximum likelihood absorbs the bias by inflating the estimated discount rate — up to threefold at the magnitudes simulated — so discount rates from such fits, which are standard practice, are upward-biased to the extent that present bias is real. The natural test of the Fechnerian one-half bound — whether the immediate option is chosen more than half the time where the delayed option is valued higher — has **zero** power at every bias magnitude simulated. The obvious explanation — that the test is circular, its window computed from parameters fitted to the same data — is incomplete. There a control supplying the true rate also has zero power, because the window pools a weak local excess against a much larger deficit. At a narrow-reward design that pooling disappears and the same control recovers 79% power, while the runnable fitted-window version still reaches none, because absorption empties its window. The test fails either way. A nested likelihood-ratio test with the rate estimated jointly reaches 80% power at a bias of 0.35 reward units where the direct test reaches none; treating it as known overstates that power eightfold in trials. The remaining sections set out the identifiability structure and design requirements. No empirical data are reported.

**Keywords:** intertemporal choice; delay discounting; present bias; decision noise; identifiability; circular analysis; experimental design

---

## 1. Introduction

An agent judges the delayed reward better and takes the immediate one anyway. In the computational literature this is usually modelled by pairing a discount function (Ainslie, 1975; Mazur, 1987; Green & Myerson, 2004) with a stochastic choice rule (Luce, 1959; McFadden, 1974), most commonly the logistic rule applied to hyperbolically discounted values (Kable & Glimcher, 2007). The failure is then attributed to one of two things.

The first is **noise**: valuation and comparison are imprecise, so a sufficiently noisy agent sometimes selects the option it values less. This is independently motivated by evidence that imprecision in valuation and inference is a major source of choice suboptimality (Drugowitsch et al., 2016; Findling et al., 2019). The second is **bias**: the immediate option receives a systematic boost, as in quasi-hyperbolic $\beta$–$\delta$ discounting (Laibson, 1997; O'Donoghue & Rabin, 1999) or the dual-valuation proposal of McClure et al. (2004).

These are different claims. Noise says self-control failure is *variance* — symmetric, with no preferred direction. Bias says it is *displacement*. They imply different interventions and different individual-difference structures. Yet both are fitted with the same likelihood, often from designs that cannot separate them.

This note reports what happens when they are confounded. The central result is a simulation finding with a clean mechanism, and it is not a claim about mathematics: **fitting a noise-only model to data generated with a present bias inflates the estimated discount rate, by up to a factor of three at the magnitudes simulated here.** The bias does not vanish; it is absorbed into $k$.

Two things follow. Discount rates in the published literature, where noise-only fits are the default, are upward-biased to the extent that present bias is real. And the most natural test of the noise account turns out to be useless — though not always for the reason one would guess. Section 4 reports a control that removes the circularity and, at the design studied there, leaves the power at zero; at a narrower design the same control restores most of the power while the runnable version of the test still has none. Which of the two defects is doing the work depends on the design; that the test should not be used does not.

**Every analytic ingredient used below is standard and is attributed to its source.** The one-half bound is the defining property of Fechnerian models; the Fisher information of the logistic rule is textbook; the optimal design point is a standard calculation; the diffusion-model equivalence is in Bogacz et al. (2006). I claim novelty only for the simulation result, its mechanism, and the design consequences. **No empirical data are reported**; all simulations are synthetic and labelled as such in every figure.

## 2. Setup

Option $A$ delivers reward $R_{A}$ at delay $t_{A}$; option $B$ delivers $R_{B}$ at delay $t_{B} > t_{A}$. Subjective values follow Mazur's (1987) hyperbolic form,

$$V_{A} = \frac{R_{A}}{1 + k\,t_{A}}, \qquad V_{B} = \frac{R_{B}}{1 + k\,t_{B}},$$

with discount rate $k > 0$, and value conflict $\Delta V = V_{B} - V_{A}$. Choice follows the logistic rule

$$P(A) = \sigma(-\tau\,\Delta V), \qquad \sigma(x) = (1+e^{-x})^{-1}, \tag{1}$$

with $\tau \in (0,\infty)$ the inverse temperature. The bias account adds $b \ge 0$, in reward units, boosting the immediate option:

$$P(A) = \sigma\!\big(\tau (b - \Delta V)\big). \tag{2}$$

Setting $b=0$ recovers (1), so the accounts are nested.

Two modelling choices need defending rather than assuming. First, (2) treats present bias as **additive in reward units**, whereas quasi-hyperbolic discounting treats it as a **multiplicative** weight $\beta$ on all delayed rewards. These are different models and are not nested in one another. I use the additive form because it makes the bias a single location parameter, which is what the identifiability analysis needs; the results below concern the *detectability* of a systematic displacement, and any of the standard bias formulations produces one. But a study fitting real data should fit the $\beta$–$\delta$ form and treat (2) as a diagnostic, not a substantive model. That the central result does not depend on the additive choice is checked directly in Section 4. Second, the linearity of $V$ in $R$ matters for Section 5.3 and is flagged there.

Throughout, **akrasia is defined internally**: choosing $A$ when $\Delta V > 0$ under the agent's own discount function. This avoids importing a contestable normative baseline — discounting the future is not in itself irrational (Frederick et al., 2002) — but it has a cost, developed in Section 4: $\Delta V$ must be estimated from the same behaviour it is used to evaluate.

## 3. What the noise account forbids

Under (1) with $\tau > 0$ and $\Delta V > 0$, $P(A) = \sigma(-\tau\Delta V) < 1/2$. The bound is not a property of the logistic form. For any random-utility model comparing $V_{A} + \varepsilon_{A}$ against $V_{B} + \varepsilon_{B}$,

$$P(A) = P(\eta > \Delta V), \qquad \eta = \varepsilon_{A} - \varepsilon_{B}.$$

**Proposition.** *If $\eta$ has median zero, then $P(A) \le 1/2$ for every $\Delta V > 0$. The inequality is strict if $\eta$ places positive probability on $(0, \Delta V]$ — in particular whenever $\eta$ has a positive density on that interval.*

The weak inequality is what holds in general; **the strict inequality requires the extra condition and does not hold without it.** A counterexample: let $\eta$ take the values $\pm 1$ with equal probability. Zero is a median, but $P(\eta > \Delta V) = 1/2$ exactly for every $\Delta V \in (0,1)$. Earlier drafts of this note asserted strictness unconditionally in the abstract and main text while stating the correct condition only in the appendix; I am grateful to have caught the inconsistency before submission.

Subject to that condition, the bound is distribution-free in a useful sense: it survives Gaussian, heavy-tailed, and heteroscedastic noise, and magnitude-dependent noise, *provided the difference distribution retains median zero*. That proviso is not automatic. If $\varepsilon_{A}$ and $\varepsilon_{B}$ are independent with median zero but individually asymmetric, $\eta$ need not have median zero. The clean sufficient condition is that $\varepsilon_{A}, \varepsilon_{B}$ be i.i.d., or that $\eta$ be symmetric about zero.

Conversely, $P(A) > 1/2$ requires $\mathrm{median}(\eta) > 0$; if $\eta$ has median $m>0$ then $P(A) > 1/2$ exactly when $\Delta V < m$. **Variance alone cannot produce systematic error; a displacement is required.** Equation (2) is the special case in which the displacement is a value bias, with $b$ playing the role of $m$.

This is the defining property of Fechnerian, or strong-utility, models, traceable to Fechner (1860) and Thurstone (1927) and standard after Debreu (1958) and Luce (1959); see Luce and Suppes (1965) and Blavatskyy (2008). **I claim no novelty for it.** It is stated because the rest of the note depends on knowing exactly what the noise account commits its user to. Figure 1 shows the bound.

### 3.1 A third account the dichotomy misses

Noise and value bias do not exhaust the possibilities. In a sequential-sampling model, a **starting-point bias** toward the immediate option produces $P(A) > 1/2$ at $\Delta V > 0$ without any distortion of value and without any asymmetry in the moment-to-moment noise. It is neither noise nor value bias, yet it produces exactly the signature attributed to value bias in Section 2. Choice proportions cannot distinguish it from a value bias; response-time distributions can, because a starting-point bias and a drift bias have different signatures in the fast tail. This is a genuine limitation of the framework and a reason to record response times (Section 7).

## 4. The absorption result

This section reports the note's main finding. It supersedes an argument in earlier drafts which reached the same conclusion by faulty reasoning: I had claimed that maximum likelihood "places the indifference point wherever the choice proportions cross one half," so that the bound could not be violated "by construction." That is wrong. A single $k$ constrained across many reward-by-delay cells cannot place the crossing wherever it likes, and reviewers were right to object. The conclusion nonetheless survives, for a different and checkable reason.

**Simulation.** Data were generated from (2) with $k = 0.1$, $\tau = 3$, and $b \in \{0, 0.1, 0.2, 0.35, 0.5\}$, on a $4 \times 6$ factorial design (magnitudes $\{1.2, 1.5, 2, 3\}$ against delays $\{1,3,7,14,30,60\}$, $R_{A}=1$), 240 trials, 600 datasets at each bias level. Four procedures were then applied to *the same* datasets:

- **T0, the direct test as a researcher would run it.** Fit the noise-only model (1) by maximum likelihood, compute $\Delta V$ from the fitted $\hat{k}$, and binomially test whether the akrasia rate exceeds one half in the window $\Delta V(\hat{k}) > 0$.
- **T0$'$, the same test with $k$ known.** Identical window *rule* ($\Delta V > 0$), but computed from the true $k$. This is the control that isolates the effect of having fitted $k$ on the same data, holding the window rule fixed.
- **T1, the oracle direct test.** The same binomial test, but with the window narrowed to $0 < \Delta V < b$ using the *true* $k$ and the *true* $b$ — that is, restricted to the band where a bias of size $b$ can actually lift $P(A)$ above one half. At $b = 0$ that band is empty, so the entry in the size row below uses the band $0 < \Delta V < 0.3$ as a stand-in; it is a size check under a substitute window rather than an instance of the stated rule.
- **T2, the nested likelihood-ratio test** of $b = 0$, using all trials, with $k$ estimated jointly as a nuisance parameter under both hypotheses.

One qualification about T0 before the results. It is the test that the internal definition of akrasia most directly invites, and it is what a reader who took Section 3 at face value would run. I know of no published study that runs it in exactly this form, and I do not want to imply otherwise: the target here is a reasoning pattern that the framework makes natural, not a documented practice. The result matters because the reasoning is inviting, not because it is common.

| true $b$ | T0 | T0$'$ | T1 | T2 | $\hat{k}$ | inflation |
|---|---|---|---|---|---|---|
| 0.00 | 0.000 | 0.000 | 0.000 | 0.070 | 0.100 | 1.00× |
| 0.10 | 0.000 | 0.000 | 0.010 | 0.155 | 0.126 | 1.26× |
| 0.20 | 0.000 | 0.000 | 0.120 | 0.397 | 0.158 | 1.58× |
| 0.35 | 0.000 | 0.000 | 0.480 | 0.803 | 0.217 | 2.17× |
| 0.50 | 0.000 | 0.000 | 0.867 | 0.927 | 0.299 | 2.99× |

Columns T0 to T2 give power at a nominal $\alpha = 0.05$; $\hat{k}$ is the mean estimate from the noise-only fit against a true $k = 0.10$, and *inflation* is their ratio. The row at $b = 0$ is the empirical size, 0.070 here. An earlier version of this note read that as a real excess over the nominal 0.05. It is not: 600 datasets give a standard error of about 0.009, and a dedicated check at 20000 datasets puts the size at 0.050 (95% CI 0.047 to 0.053), under both of the grid resolutions used in the accompanying code. The boundary correction is doing its job and the power entries below are those of a correctly sized test. Section 6 reports sizes from 0.037 to 0.058 across the five larger designs, all consistent with nominal at those replicate counts.

Two things stand out.

**The discount rate absorbs the bias.** $\hat{k}$ rises monotonically with $b$, reaching three times its true value at $b = 0.5$ (Figure 5B). The noise-only model is misspecified, and the misspecification is not distributed evenly across parameters: it is concentrated in $k$, because inflating $k$ shrinks $\Delta V$ for delayed options and thereby mimics a boost to the immediate one. **This has a direct consequence for the empirical literature: where noise-only fits are standard and present bias is real, published discount rates are systematically too high.** The general shape of this argument is not new, and I should place it. Lopez-Guzman, Konova, Louie and Glimcher (2018) show that a hyperbolic model which omits risk attitudes returns systematically distorted discount rates, and that the distortion can be misread as an individual difference in impulsivity. What follows here is the present-bias analogue of that result, together with the finding that the diagnostic a reader would naturally reach for does not detect the omission. The parameter on the other side of the confound is under pressure from a different direction still: Enke, Graeber and Oprea (2025) argue that structural estimates of present bias are themselves inflated by misspecification, since the hyperbolic pattern they are identified from is in part a product of the complexity of evaluating delayed payoffs. Read together, the two results caution against treating either parameter as a clean measure of a preference.

**The absorption is not an artefact of the additive parameterisation.** A referee is entitled to ask whether the result depends on modelling the bias as an additive offset rather than as the multiplicative weight $\beta$ of quasi-hyperbolic discounting, since the two are not nested. It does not. Generating data from the quasi-hyperbolic form — every delayed reward weighted by $\beta$, the immediate reward untouched — and fitting the same noise-only model gives $\hat{k}$ of 0.114, 0.130, 0.151 and 0.178 at $\beta$ of 0.95, 0.90, 0.85 and 0.80, against a true $k = 0.10$: an inflation of 1.14 to 1.78 times, in the same direction and of the same order as the additive case. The numerical factors are of course specific to each parameterisation and to the range simulated; what transfers is the mechanism, which is that the discount rate is the parameter with the flexibility to absorb a systematic advantage given to the immediate option.

**The direct test has no power, and not for the reason one would expect.** T0 fails to reject in a single one of the 600 datasets at *every* bias magnitude, including $b=0.5$ where the oracle-window test rejects 87% of the time; the one-sided 95% upper bound on its true rejection rate is 0.005. The natural explanation is circularity: the absorption that inflates $\hat{k}$ also moves the window $\Delta V(\hat{k}) > 0$, so the cells where the bias would show up are the cells the fitted model has already accommodated. **That explanation is not supported by the simulation.** T0$'$ uses the true $k$ — the window is not moved at all — and it rejects once in the 2400 datasets across the four bias levels, at $b = 0.5$: a power of 0.002 there and zero at every smaller bias. Whatever is killing the test is already present before any parameter is estimated.

An earlier version of this note gave the circularity account here, having compared T0 only against T1. Those two differ in *two* respects at once, the source of $k$ and the width of the window, so their contrast cannot attribute the loss to either. T0$'$ holds the window rule fixed and varies only whether $k$ was fitted; the answer is that this makes no difference.

**The mechanism is aggregation, not circularity.** The window $\Delta V > 0$ contains 100 of the 240 trials, and the exact one-sided binomial test at $\alpha = 0.05$ requires 59 akrasia choices out of those 100. A bias of size $b$ lifts $P(A)$ above one half only where $\Delta V < b$. That band is not rare — it is 10% of the window at $b=0.1$ and half of it at $b=0.5$ — but the excess inside it is slight, $P(A)$ reaching only $0.51$ at $b=0.1$ and $0.70$ at $b=0.5$, while across the rest of the window $\Delta V \gg b$ and $P(A)$ stays near $0.22$. Pooling therefore averages a weak local excess against a large deficit: the expected pooled rate rises only from $0.21$ at $b=0$ to $0.47$ at $b=0.5$, and never approaches 0.59. The test is not merely inefficient at this design; it is inert, and it would remain inert for an investigator who somehow knew $k$ exactly.

**But that failure is not design-invariant, and an earlier version of this note wrongly said it was.** Pooling can only dilute an excess if the window contains trials outside the band $0 < \Delta V < b$. Where the rewards are narrow enough that every trial with $\Delta V > 0$ already lies inside the band, there is nothing to dilute. Repeating the same procedures on such a design — rewards of 1.05 to 1.20 against the same six delays, 240 trials, 600 datasets — the test supplied with the true $k$ reaches 0.415 power at $b = 0.35$ and 0.785 at $b = 0.5$, against zero at the factorial design.

The test with a fitted $\hat{k}$ still reaches nothing there, and now the reason *is* circularity, in an unusually literal form. Absorption pushes the median $\hat{k}$ to 0.449 and 0.729 at those two bias magnitudes against a true 0.10 — factors of 4.5 and 7.3 — and the window $\Delta V(\hat{k}) > 0$ computed from that estimate is **empty** in 96.5% and 99.8% of datasets. The fitted model reports that no trial favours the delayed option, so the test has nothing left to examine. The whole of the loss is attributable to having estimated $k$ from the data being tested.

The median is quoted rather than the mean because the mean is not a stable summary here. In one of the 600 datasets at $b = 0.5$ the profile likelihood is monotone in $k$ and no finite maximum exists; in the other 599 the maximum is interior and unremarkable. That single dataset dominates the average, so the sample mean keeps rising as the search is extended — 0.55 with the grid capped at 0.60, 0.80 at 1.5, 0.87 at 5.0, 1.12 at 100 — while the median moves only from 0.725 to 0.730 across the same range. The grid used here runs from 0.02 to 5.00 in steps of about 0.01; an earlier version of this note searched only to 0.60 and quoted the mean, which at $b = 0.5$ placed 63.5% of the estimates exactly on the bound and made the reported value an artefact of where the search stopped. Neither the empty-window fractions nor any of the powers reported in this section depend on the grid.

Everything in this section is a Monte-Carlo estimate from 600 datasets at the seed recorded in the archive, and the third digit should not be read as informative. Across fifteen further seeds the median $\hat{k}$ at $b = 0.5$ ranges from 0.674 to 0.749 (sd 0.021) and the power of the true-$k$ test from 0.732 to 0.782 (sd 0.014).

The honest summary is that the direct test fails for two different reasons in two regimes. Where the design spreads $\Delta V$ widely, pooling defeats it and circularity is beside the point; the control run in the table above is what shows this. Where the design concentrates $\Delta V$ inside the band, pooling is harmless and circularity is the whole story. Neither regime leaves the test usable, and the recommendation of Section 4.1 is unchanged. But the general claim — that circularity is never what costs the power — was an over-reading of one design, and I withdraw it.

The procedure is *also* circular in the sense of Kriegeskorte et al. (2009) and Vul et al. (2009) — the data on which the hypothesis is tested are selected using a parameter estimated under that hypothesis — and this is an objection on its own terms, whatever the power accounting shows at a given design. Where the rewards are narrow it is the entire explanation of the failure; where they are spread, pooling has already rendered the test inert before circularity is reached. Neither regime recommends the procedure, and the two together leave no design at which it is worth running.

### 4.1 Three ways out

*Estimate $k$ from independent data.* A separate session or task makes the test genuinely out-of-sample. The cost is that discount rates are not perfectly stable across tasks and sessions, so a violation could reflect instability rather than bias.

*Use dominated trials, which need no estimate of $k$ at all.* If a trial offers a reward that is both **smaller and later** ($R_{A} < R_{B}$ and $t_{A} > t_{B}$), then $V_{A} < V_{B}$ for every $k > 0$. Choosing it more than half the time violates the bound with no parameter estimated and hence no circularity. Such trials are rare in standard designs and are usually treated as attention checks; the observation here is that they are the only test of the bound that requires no parameter estimate at all. They are not assumption-free — they still assume that more reward is preferred to less and sooner to later — but those assumptions are far weaker than a fitted discount function. They are, however, transparent to participants, which limits how many can be included.

*Fit the nested models and test $b$.* Here $b$ is identified by the *shape* of the psychometric function across cells rather than by the crossing point of any one cell, and all trials contribute rather than a selected window. This is the test I recommend. It is the only one of the four that works at all when $k$ is unknown, but it is not cheap: estimating $k$ jointly costs it a great deal of power relative to an oracle who is handed the true $k$ (0.397 against 0.972 at $b=0.2$; Section 6 gives the same comparison across trial counts). Reported power for this test that does not treat $k$ as estimated will be optimistic by a wide margin.

### 4.2 Is $b$ identified separately from $k$?

Absorbing $b$ into a different rate $k'$ would require
$$R_{B}\left[\frac{1}{1+kt} - \frac{1}{1+k't}\right] = b \quad \text{for all } (R_{B}, t)$$
in the design. The left side depends on $R_{B}$ and $t$; the right side does not. **Two reward magnitudes at a single delay already break exact absorption**, since the left side then scales with $R_{B}$ while $b$ does not; earlier drafts asserted a $4 \times 6$ design as though it were a derived minimum, which it is not. Larger designs are recommended below for reasons of power and of estimating $\tau$, not because two magnitudes are formally insufficient.

Note carefully what the simulation shows: exact absorption is impossible, and yet *approximate* absorption is good enough to destroy the direct test. Identifiability in principle is not the same as detectability by an arbitrary test statistic.

In a synthetic check at this design (600 trials, true $b = 0.35$, with $k$ held at its true value), the likelihood-ratio test rejected $b = 0$ decisively, and the point estimate from a single dataset was $\hat{b} = 0.27$. An earlier version of this note read that shortfall as a downward bias in the estimator. It is not one, and a single realisation could not have established that it was: across 4000 replicates at the same design the estimator is unbiased to within Monte-Carlo error ($\overline{\hat{b}} = 0.351$ against a true $0.35$, Monte-Carlo standard error $0.0007$), and so is $\hat\tau$ ($3.02$ against $3.00$). Note also that nothing can leak into $\hat{k}$ in this check, because $k$ is not estimated in it.

What the check does show is imprecision. The standard deviation of $\hat{b}$ is $0.044$ and the central 95% of estimates span $[0.27, 0.44]$, so the single draw quoted above sits at the third percentile. The lesson for practice is about variance, not bias: at 600 trials a magnitude of $b$ read off one participant's fit carries an interval of roughly $\pm 0.085$, and a study interpreting the magnitude rather than only the sign should report that interval instead of the point estimate.

### 4.3 A threat this argument does not survive intact

The identification argument above assumes a single $k$ across reward magnitudes. This is false in human data. The **magnitude effect** — discount rates decrease systematically as reward size increases — is among the most robust findings in the delay-discounting literature (Green, Myerson & Ostaszewski, 1999). If $k$ varies with $R_{B}$, then a magnitude-varying $k(R_{B})$ can mimic a constant $b$ over the range sampled, and the separation argument of Section 4.2 weakens correspondingly.

This is a real limitation and I do not have a clean solution. Three partial responses: the magnitude effect is a smooth function of $R_{B}$ whereas $b$ is constant, so a design with enough magnitudes can in principle distinguish them; a model with $k(R_{B})$ specified explicitly can be fitted and compared; and designs that identify time preferences without assuming a parametric discount function, such as convex time budgets (Andreoni & Sprenger, 2012), sidestep the issue. Any study using the recommendations below should fit a magnitude-dependent $k$ as a robustness check, and should treat an estimate of $b$ obtained under constant $k$ as an upper bound.

## 5. Identifiability: four things that are easy to get wrong

These are standard consequences of the logistic likelihood. They are set out because each corresponds to a design decision that is easy to make badly, and demonstrating recovery on synthetic data before interpreting a fit is an expected practice (Wilson & Collins, 2019).

### 5.1 Trials at the indifference point carry no information about $\tau$

With linear predictor $\eta = -\tau\Delta V$ and $p = \sigma(\eta)$, the Fisher information about $\tau$ is the textbook logistic result

$$I(\tau) = \left(\frac{\partial \eta}{\partial \tau}\right)^{2} p(1-p) = \Delta V^{2}\, p\,(1-p). \tag{3}$$

At $\Delta V = 0$ this is exactly zero, for every $\tau$: at indifference the agent chooses 50/50 whatever its determinism. Such trials are maximally *variable*, which is not the same as maximally informative.

The practical consequence is real but should not be overstated. Adaptive titration converges *toward* the indifference point while sampling a spread of values around it, and that spread does carry information about $\tau$. The correct statement is that a design whose trials are concentrated near indifference is efficient for $k$ and inefficient for $\tau$ — not that titration is uninformative. A titration block paired with an anchor block away from indifference serves both.

### 5.2 The optimal placement is far from indifference

Writing $x = \tau\Delta V$, (3) becomes $I = g(x)/\tau^{2}$ with $g(x) = x^{2}\sigma(x)\sigma(-x)$. Maximising $g$ gives $x\tanh(x/2) = 2$, with unique positive root $x^{*} = 2.39936$. The most informative trial has $|\Delta V| = x^{*}/\tau$, at which the dominated option is chosen about 8.3% of the time. This is the one-parameter case of a standard optimal-design calculation (Myung & Pitt, 2009); the number is stated because it is far from where intuition places it. Since $I = g(x)/\tau^{2}$, information about $\tau$ falls as $1/\tau^{2}$ even under optimal placement: deterministic participants are intrinsically hard to characterise, because errors are the only signal about $\tau$.

### 5.3 $\tau$ is not comparable across reward scales

Only the product $\tau\,\Delta V$ enters the likelihood. Under the linear value function assumed in (1), $\Delta V$ is homogeneous of degree one in the rewards, so rescaling all rewards by $c>0$ and $\tau$ by $1/c$ leaves every choice probability unchanged (verified to $2.2\times10^{-16}$). **A value of $\tau$ reported without the reward scale is uninterpretable.**

This result *does* depend on the linearity of value in reward, contrary to what earlier drafts implied. With a curved utility $u(R) = R^{\alpha}$, the invariance becomes $\tau \mapsto \tau/c^{\alpha}$ — the qualitative conclusion survives but the exponent changes, and $\tau$ then confounds with the curvature parameter as well as the scale.

### 5.4 $k$ and $\tau$ are not jointly identified from a single design cell

At one reward-by-delay cell the data provide one choice proportion while $(k,\tau)$ are two parameters, and the likelihood depends on them only through $\tau\,\Delta V(k)$: the degeneracy is exact. On such a ridge the maximum-likelihood point estimate is whichever point sampling noise favoured, so the honest summary is the joint confidence region. At a single cell inside the akrasia region ($R_{B}=2$, $t=5$), 800 trials leave the joint 95% region for $\tau$ spanning $0.65$ to $9.0$ — a factor of 13.8, and still open at the upper edge of the grid searched — with $k$ from $0.010$ to $0.176$, the lower end also at a grid edge. Both widths are therefore lower bounds on the true ones. A full factorial design with *fewer* trials (624) confines $\tau$ to $[1.76, 2.71]$ and $k$ to $[0.071, 0.118]$. More data on a degenerate design does not help; a better design with less data does. Figure 3C shows the ridge.

### 5.5 Recovery, when the design is adequate

With $k$ known and the $4 \times 6$ design (216 trials), maximum-likelihood recovery of $\tau$ (Myung, 2003) across 60 synthetic agents spanning $\tau \in [0.3, 8]$ gives $r = 0.955$ on the log scale and a median absolute proportional error of 15.5% (Figure 3B). The log-likelihood is strictly concave in $\tau$, so the estimator has a unique maximum. Note the assumption: $k$ is treated as known. Joint recovery of $(k, \tau, b)$ is the harder problem, and Section 5.4 shows how design-dependent it is.

## 6. Power

Because $b$ is bounded below at zero, the null distribution of the likelihood-ratio statistic is not $\chi^{2}(1)$ but the mixture $\tfrac{1}{2}\chi^{2}(0) + \tfrac{1}{2}\chi^{2}(1)$ (Self & Liang, 1987), so the one-sided $\alpha = 0.05$ critical value is $2.706$ rather than $3.841$. Using the wrong value roughly halves the nominal rate and costs real power. With $k$ estimated jointly, the empirical size across the five designs below ranged from 0.037 to 0.058, so the correction remains approximately right when a nuisance parameter is profiled out. At the Section 4 design a single 600-dataset run returned 0.070; a dedicated 20000-dataset check at the same design returns 0.050, so the higher figure was sampling noise rather than a real excess. A study should still check its own size by simulation rather than assume the asymptotic result transfers — and should use enough replicates that the check can tell those two apart, which 600 cannot.

A separate simulation (800 datasets per design cell) traced the oracle direct test and the likelihood-ratio test against trial count, in both cases with the same design family as Section 4. **The likelihood-ratio test, with $k$ estimated,** reached 80% power at 240 trials for $b \ge 0.4$, 360 for $b = 0.3$, and 960 for $b = 0.2$; at $b = 0.1$ it did not reach 80% within the largest design tested (960 trials, power 0.47). **The oracle direct test** reached 80% only for large biases: 240 trials at $b=0.5$, 600 at $b=0.4$, and at $b=0.2$ it managed 23% with 960 trials. **The direct test as actually runnable** — window from a fitted $\hat{k}$, or from a known $k$, either way — reaches 80% power never, at any trial count (Section 4). Figure 4 shows the first two.

The gap between an estimated and a known $k$ is large enough to be worth stating separately. Handed the true $k$, the likelihood-ratio test reaches 80% power at 120 trials for every $b \ge 0.2$ and at 600 trials for $b=0.1$. Estimating $k$ costs, at $b = 0.2$, a factor of eight in trials. Any power calculation for this design that fixes $k$ at a pilot estimate and treats it as known will be optimistic by about that much.

All of these numbers are conditional on the specific data-generating process — logistic choice, hyperbolic discounting, constant additive bias, fixed $\tau = 3$ and $k = 0.1$, no lapse process, no participant heterogeneity. They should be read as establishing the *ordering* of the four procedures compared in Section 4, which is robust and mechanistically explained, rather than as transferable sample-size recommendations. A study should re-run the power analysis at its own design and parameter range; the code accompanying this note is set up for that.

## 7. Design recommendations

1. **Vary reward magnitude as well as delay.** Two magnitudes formally break absorption (Section 4.2); four or more are advisable for power and for detecting the magnitude effect (Section 4.3).
2. **Sample away from indifference as well as near it.** Titration alone is efficient for $k$ and inefficient for $\tau$ (Sections 5.1–5.2). Pair a titration block with an anchor block near $|\Delta V| \approx 2.4/\tau$ from a pilot estimate.
3. **Include dominated trials** — smaller-and-later options — as a check on the bound that needs no parameter estimate (Section 4.1), accepting that they are transparent and must be sparse.
4. **Report the reward scale alongside $\tau$**, and standardise it if cross-study comparison is intended (Section 5.3).
5. **Pre-specify the nested likelihood-ratio test with the boundary-corrected critical value** as the primary analysis, estimating $k$ jointly under both hypotheses. Do not use the direct ceiling test at all. At a broad design it has no power whether $k$ is fitted or known; at a narrow one it has none when $k$ is fitted, which is the only version a researcher can actually run (Section 4). And do not compute power for the likelihood-ratio test with $k$ fixed at a pilot value: at $b=0.2$ that overstates the achievable power by roughly a factor of eight in trials (Section 6).
6. **Fit a magnitude-dependent $k$ as a robustness check** (Section 4.3), and report $\hat{k}$ from both the noise-only and the noise-plus-bias models, since the difference between them is itself diagnostic.
7. **Record response times.** For a Wiener diffusion with drift $v = \kappa\Delta V$, symmetric boundaries $\pm a$, unbiased start and diffusion coefficient $s$, the exit probability is $[1+\exp(2\kappa a \Delta V/s^{2})]^{-1}$ — exactly (1) with $\tau = 2\kappa a/s^{2}$ (Ratcliff, 1978; Bogacz et al., 2006). Choice proportions therefore identify only this composite. Response times do **not** separate $a$ from $s$ — in the diffusion model these are identified only up to a common scale, which is why $s$ is conventionally fixed — but they do separate the boundary-to-noise ratio from the drift-to-noise ratio, and, critically, they distinguish a **starting-point** bias from a **drift** bias (Section 3.1), which choice proportions cannot. Earlier drafts overstated this; the corrected claim is narrower and still sufficient to motivate recording response times.
8. **Report parameter recovery** on synthetic data from the fitted design before interpreting any parameter (Wilson & Collins, 2019).
9. **Pre-register.** With the analysis specified in advance the study is informative either way: a substantial $b$ favours the bias account, and a $b$ indistinguishable from zero *at a power the design has established* is evidence for the noise account — with the caveat of Section 8.3.

An illustrative implementation: $N \approx 60$–$80$ participants, 200–250 trials each on the design above, immediate versus delayed monetary reward on a fixed and reported scale, response times recorded. A manipulation of decision noise (time pressure or concurrent load) and of incentive salience would be informative if it produced a double dissociation in $(\hat\tau, \hat b)$ — but I note that no such selectively acting manipulation has been demonstrated, and that load and time pressure are known to affect intertemporal choice through several routes. That proposal should be read as a candidate to be validated, not as a settled design.

## 8. Discussion

### 8.1 What this note contributes

Not new mathematics. The bound in Section 3 is over a century old; the Fisher information is textbook; the optimal design point is standard; the diffusion equivalence is in Bogacz et al. (2006). Circular analysis has been named and analysed before (Kriegeskorte et al., 2009; Vul et al., 2009).

Nor is the general form of the argument new: that omitting a factor from a discounting model distorts the estimated rate, and that the distortion can be mistaken for a real individual difference, is established by Lopez-Guzman et al. (2018) for risk attitudes. What is new is the set of results in Section 4 and their mechanisms. Fitting noise-only to biased data inflates $\hat{k}$ up to threefold, which has consequences for how published discount rates should be read. The direct test of the bound has no power at any bias magnitude simulated, and the reason depends on the design in a way that neither of two earlier versions of this note got right. At a broad factorial design the control that removes the circularity leaves the power at zero, so circularity is not what costs it there. At a narrow-reward design that control recovers most of the power while the fitted-window test still gets none, so there circularity is the whole of it. The test is unusable either way, for different reasons, and the design decides which. Third, estimating the discount rate rather than assuming it costs the recommended test about a factor of eight in trials at $b = 0.2$, which is large enough that power calculations conditioning on a pilot estimate will mislead. The design list in Section 7 follows from all three.

### 8.2 What would settle the question

Data. Whether self-control failure in intertemporal choice is predominantly noise or predominantly bias is an empirical question this note does not answer.

### 8.3 Limitations

The analysis is restricted to binary choice with scalar values. The internal definition of akrasia excludes the case where a participant's reflective preference differs from their revealed discount rate — arguably closer to the philosophical phenomenon (Davidson, 1970; Holton, 2009), and a case the bound does not cover. The bias parameterisation is additive rather than multiplicative (Section 2). The magnitude effect threatens the identification argument (Section 4.3). Starting-point bias is not captured by the noise/bias dichotomy (Section 3.1). And treating noise as a single scalar is a simplification: computational noise scales with the magnitude of represented quantities (Drugowitsch et al., 2016; Findling et al., 2019), which leaves the bound intact but changes the psychometric shape, and a well-powered design could exploit that difference — an avenue this note does not develop.

Most importantly, a null result for $b$ is weak evidence for the noise account, not strong evidence. Failure to reject is not confirmation, and the power qualification in recommendation 9 is doing heavy lifting.

### 8.4 A note on parsimony

A one-parameter model winning a model comparison is not evidence that it is true (Roberts & Pashler, 2000; Pitt & Myung, 2002; Navarro, 2019). The results above indicate the direction of the risk precisely: with a single reward magnitude, titration concentrated at indifference, and no response times, a noise-only model will fit well, its parameters will be unidentified, its discount rate will be inflated, and the fit will mean very little.

---

## Appendix A. Derivations

**A.1 The bound.** Let $P(A) = P(\eta > \Delta V)$, $\eta = \varepsilon_{A}-\varepsilon_{B}$. If $\mathrm{median}(\eta) = 0$ then $P(\eta > 0) \le 1/2$, and for $\Delta V > 0$, $P(\eta > \Delta V) \le P(\eta > 0) \le 1/2$. The inequality $P(\eta > \Delta V) < P(\eta > 0)$ is strict iff $P(0 < \eta \le \Delta V) > 0$. If $\eta$ is symmetric about $m$ then $P(A) > 1/2 \iff \Delta V < m$. The logistic case is $\eta \sim \mathrm{Logistic}(m, 1/\tau)$ with $m = b$. $\square$

**A.2 Monotonicity in $\tau$.** $\partial P(A)/\partial\tau = -\Delta V\,P(A)(1-P(A)) = -(\Delta V/4)\,\mathrm{sech}^{2}(\tau\Delta V/2)$, negative for $\Delta V > 0$ and strictly decreasing in magnitude; there is no interior $\tau$ of maximal sensitivity. $P(A)$ is real-analytic in $\tau$ on $(0,\infty)$. $\square$

**A.3 Fisher information and optimal design.** $I(\tau) = (\partial\eta/\partial\tau)^{2}p(1-p) = \Delta V^{2}\sigma(x)\sigma(-x)$ with $x=\tau\Delta V$, so $I = g(x)/\tau^{2}$, $g(x) = x^{2}\sigma(x)\sigma(-x)$. Then $g'(x) = \sigma(x)\sigma(-x)\,x\,[2 - x\tanh(x/2)]$, giving $x\tanh(x/2)=2$, root $x^{*}=2.39936$. $I=0$ at $x=0$. $\square$

**A.4 Scale invariance.** Under $u(R)=R$, the likelihood depends on $(\tau,\Delta V)$ only through $\tau\Delta V$, and $\Delta V$ is homogeneous of degree one in rewards; hence $R \mapsto cR$, $\tau \mapsto \tau/c$ is an exact invariance. Under $u(R)=R^{\alpha}$ the invariance is $\tau \mapsto \tau/c^{\alpha}$. $\square$

**A.5 Diffusion equivalence.** For a Wiener process with drift $v$, coefficient $s$, unbiased start and symmetric absorbing boundaries $\pm a$, $P(\text{lower}) = [1+\exp(2va/s^{2})]^{-1}$. With $v=\kappa\Delta V$ this is (1) with $\tau = 2\kappa a/s^{2}$. Only the composite $\kappa a/s^{2}$ is identified from choices. $\square$

---

## Appendix B. Figure captions

**Figure 1. The setup and the bound.** (A) Values and value conflict against delay, $R_{A}=1$, $R_{B}=2$, $k=0.1$; the shaded region marks $\Delta V>0$; indifference at $t=10$. (B) $P(\text{akrasia})$ against $\tau$ for four levels of value conflict; all curves lie below one half. *Illustrative simulation of model behaviour — not empirical data.*

**Figure 2. Geometry and the diagnostic signature.** (A) $P(\text{akrasia})$ over $(\Delta V,\tau)$ with iso-probability contours; level sets are hyperbolae $\tau\Delta V=$ const and the surface is smooth throughout. (B) Psychometric functions for the noise-only model at three $\tau$, all crossing $1/2$ at $\Delta V=0$, and for noise-plus-bias with $b=0.4$, crossing at $\Delta V=b$. Noise flattens about a fixed crossing; bias displaces the crossing. *Illustrative simulation — not empirical data.*

**Figure 3. Identifiability of $\tau$.** (A) Scaled Fisher information $x^{2}\sigma(x)\sigma(-x)$: zero at indifference, maximal at $x^{*}=2.399$. Closed-form. (B) Recovery of $\tau$, 60 synthetic agents, 216 trials, $k$ known; $r=0.955$ (log scale), median error 15.5%. (C) Joint log-likelihood over $(k,\tau)$ for a degenerate single-cell design, 800 trials; white contours are the joint 95% and 99% regions. *Panels B–C: illustrative simulation — not empirical data.*

**Figure 4. Power against trial count.** Monte-Carlo power (800 datasets per point) for (A) the oracle direct test and (B) the nested likelihood-ratio test with $k$ estimated jointly, against trials per participant, for $b\in\{0.1,\dots,0.5\}$. *Illustrative simulation — not empirical data.*

**Figure 5. The absorption result and the failure of the direct test.** (A) Power of four procedures applied to the same 600 datasets per bias level, 240 trials each: the direct test with the window from a fitted $\hat{k}$; the same test with the true $k$ and the same window rule, which isolates the effect of fitting; the oracle direct test with the window narrowed to $0<\Delta V<b$; and the nested likelihood-ratio test with $k$ estimated. The dotted line shows the likelihood-ratio test supplied with the true $k$, as an unattainable upper bound. The direct test has zero power at every bias magnitude whether or not $k$ was fitted, which is why the failure is attributed to the pooling of the window rather than to circularity. (B) The absorption mechanism: $\hat{k}$ from the noise-only fit rises with the true bias, reaching three times its true value. Error bars are standard deviations across datasets. *Illustrative simulation — not empirical data.*

---

## Data and code availability

No empirical data are reported. All analyses, figures, and quoted numbers are produced by two deterministic scripts, `akrasia_bounds.py` and `circularity_analysis.py`, depending only on `numpy` and `matplotlib`. A third script, `verify_manuscript.py`, runs a suite of regression checks of this text against that output: that the quantities it has been given checks for — the tables and headline figures of Sections 4 to 6 — match the recorded values at the precision printed, that each claim retracted during revision survives nowhere in the text, and that the required declarations are present. Its coverage is not exhaustive: a deliberate-mutation test of the text found that most individual numerals can be altered without tripping a check, and the script compares this text to the recorded output rather than re-deriving that output. It is a guard against the specific errors found in review rather than a proof that every sentence has been independently re-derived; a fourth, `independent_audit.py`, re-derives each analytic claim by deliberately different methods — high-precision decimal arithmetic, the empirical variance of the score, and numerical solution of the backward Kolmogorov equation — importing nothing from the others. All are archived at the Open Science Framework, https://doi.org/10.17605/OSF.IO/MSWYD, under a CC-BY 4.0 licence.

## Statements and Declarations

### Funding

This research received no specific grant from any funding agency in the public, commercial, or not-for-profit sectors.

### Competing interests

The author declares no competing interests.

### Author contributions

Sole author. A.H.K. conceived the study, wrote the code, performed the analyses, and wrote the manuscript.

### Ethics approval

Not applicable. This study reports no research with human participants or animals; all results are simulation.

### Consent to participate

Not applicable. No human participants were involved.

### Consent to publish

Not applicable. The manuscript contains no data from individual persons.

### Declaration of generative AI use

The author used a large language model (Claude, Anthropic) throughout this work, and states its role precisely rather than in general terms.

The research question, the framing of the noise/bias distinction, the decision to define akrasia internally, and the philosophical positioning of the problem are the author's. The formal derivations in Appendix A and the accompanying code were produced in collaboration with the model, under the author's direction.

The author's background is in philosophy; he does not claim the technical competence to re-derive the analytic results in Appendix A unaided, and does not assert that he has personally checked every step of the mathematics. Verification was instead obtained by procedures the author specified and can vouch for: `independent_audit.py` re-derives each analytic claim by deliberately different methods while importing nothing from the analysis code; `verify_manuscript.py` checks every quantitative and structural claim in this text against the generated output; and the scripts were re-run from a clean environment and reproduce all figures and numbers byte for byte. The author also commissioned an adversarial review specifically tasked with constructing the missing control conditions, which is how the errors corrected in the present version were found.

The author is responsible for the decision to publish, for the design of this verification process, and for the claims made here. Readers who wish to check the results independently are encouraged to do so; the material is openly archived, and the author would like to be told of any discrepancy.

---

## References

Ainslie, G. (1975). Specious reward: A behavioral theory of impulsiveness and impulse control. *Psychological Bulletin, 82*(4), 463–496.

Andreoni, J., & Sprenger, C. (2012). Estimating time preferences from convex budgets. *American Economic Review, 102*(7), 3333–3356.

Blavatskyy, P. R. (2008). Stochastic utility theorem. *Journal of Mathematical Economics, 44*(11), 1049–1056.

Bogacz, R., Brown, E., Moehlis, J., Holmes, P., & Cohen, J. D. (2006). The physics of optimal decision making: A formal analysis of models of performance in two-alternative forced-choice tasks. *Psychological Review, 113*(4), 700–765.

Davidson, D. (1970). How is weakness of the will possible? In J. Feinberg (Ed.), *Moral Concepts* (pp. 93–113). Oxford University Press.

Debreu, G. (1958). Stochastic choice and cardinal utility. *Econometrica, 26*(3), 440–444.

Drugowitsch, J., Wyart, V., Devauchelle, A.-D., & Koechlin, E. (2016). Computational precision of mental inference as critical source of human choice suboptimality. *Neuron, 92*(6), 1398–1411.

Enke, B., Graeber, T., & Oprea, R. (2025). Complexity and time. *Journal of the European Economic Association, 23*(5), 1838–1867.

Fechner, G. T. (1860). *Elemente der Psychophysik*. Breitkopf und Härtel.

Findling, C., Skvortsova, V., Dromnelle, R., Palminteri, S., & Wyart, V. (2019). Computational noise in reward-guided learning drives behavioral variability in volatile environments. *Nature Neuroscience, 22*(12), 2066–2077.

Frederick, S., Loewenstein, G., & O'Donoghue, T. (2002). Time discounting and time preference: A critical review. *Journal of Economic Literature, 40*(2), 351–401.

Green, L., & Myerson, J. (2004). A discounting framework for choice with delayed and probabilistic rewards. *Psychological Bulletin, 130*(5), 769–792.

Green, L., Myerson, J., & Ostaszewski, P. (1999). Amount of reward has opposite effects on the discounting of delayed and probabilistic outcomes. *Journal of Experimental Psychology: Learning, Memory, and Cognition, 25*(2), 418–427.

Holton, R. (2009). *Willing, Wanting, Waiting*. Oxford University Press.

Kable, J. W., & Glimcher, P. W. (2007). The neural correlates of subjective value during intertemporal choice. *Nature Neuroscience, 10*(12), 1625–1633.

Kriegeskorte, N., Simmons, W. K., Bellgowan, P. S. F., & Baker, C. I. (2009). Circular analysis in systems neuroscience: The dangers of double dipping. *Nature Neuroscience, 12*(5), 535–540.

Laibson, D. (1997). Golden eggs and hyperbolic discounting. *The Quarterly Journal of Economics, 112*(2), 443–477.

Lopez-Guzman, S., Konova, A. B., Louie, K., & Glimcher, P. W. (2018). Risk preferences impose a hidden distortion on measures of choice impulsivity. *PLOS ONE, 13*(1), e0191357.

Luce, R. D. (1959). *Individual Choice Behavior: A Theoretical Analysis*. Wiley.

Luce, R. D., & Suppes, P. (1965). Preference, utility, and subjective probability. In R. D. Luce, R. R. Bush, & E. Galanter (Eds.), *Handbook of Mathematical Psychology* (Vol. 3, pp. 249–410). Wiley.

Mazur, J. E. (1987). An adjusting procedure for studying delayed reinforcement. In M. L. Commons, J. E. Mazur, J. A. Nevin, & H. Rachlin (Eds.), *Quantitative Analyses of Behavior: Vol. 5* (pp. 55–73). Erlbaum.

McClure, S. M., Laibson, D. I., Loewenstein, G., & Cohen, J. D. (2004). Separate neural systems value immediate and delayed monetary rewards. *Science, 306*(5695), 503–507.

McFadden, D. (1974). Conditional logit analysis of qualitative choice behavior. In P. Zarembka (Ed.), *Frontiers in Econometrics* (pp. 105–142). Academic Press.

Myung, I. J. (2003). Tutorial on maximum likelihood estimation. *Journal of Mathematical Psychology, 47*(1), 90–100.

Myung, J. I., & Pitt, M. A. (2009). Optimal experimental design for model discrimination. *Psychological Review, 116*(3), 499–518.

Navarro, D. J. (2019). Between the devil and the deep blue sea: Tensions between scientific judgement and statistical model selection. *Computational Brain & Behavior, 2*(1), 28–34.

O'Donoghue, T., & Rabin, M. (1999). Doing it now or later. *American Economic Review, 89*(1), 103–124.

Pitt, M. A., & Myung, I. J. (2002). When a good fit can be bad. *Trends in Cognitive Sciences, 6*(10), 421–425.

Ratcliff, R. (1978). A theory of memory retrieval. *Psychological Review, 85*(2), 59–108.

Roberts, S., & Pashler, H. (2000). How persuasive is a good fit? A comment on theory testing. *Psychological Review, 107*(2), 358–367.

Self, S. G., & Liang, K.-Y. (1987). Asymptotic properties of maximum likelihood estimators and likelihood ratio tests under nonstandard conditions. *Journal of the American Statistical Association, 82*(398), 605–610.

Thurstone, L. L. (1927). A law of comparative judgment. *Psychological Review, 34*(4), 273–286.

Vul, E., Harris, C., Winkielman, P., & Pashler, H. (2009). Puzzlingly high correlations in fMRI studies of emotion, personality, and social cognition. *Perspectives on Psychological Science, 4*(3), 274–290.

Wilson, R. C., & Collins, A. G. E. (2019). Ten simple rules for the computational modeling of behavioral data. *eLife, 8*, e49547.
