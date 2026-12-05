# Cover Letter

**To:** The Editors, *Computational Brain & Behavior*
**From:** Ali Han Kaya, Berlin School of Mind and Brain, Humboldt-Universität zu Berlin
**Re:** Submission of a methodological note

---

Dear Editors,

I am submitting for your consideration a methodological note entitled **"Fitting a Noise-Only Model to Biased Choice Data Inflates the Discount Rate: Identifiability Limits and Design Recommendations for Intertemporal Choice."**

The note reports one simulation result and works out its consequences. When a noise-only model — hyperbolic discounting with a logistic choice rule, the default specification in this literature since Kable and Glimcher (2007) — is fitted to choices generated with a present bias, maximum likelihood does not leave the bias unexplained. It absorbs it, by inflating the estimated discount rate: up to threefold at the bias magnitudes I simulate.

Two consequences follow, and I think the first is the more important of the two.

**Discount rates estimated from noise-only fits are upward-biased if present bias is real.** Because such fits are standard practice, this bears directly on how a large body of published parameter estimates should be read. I should add that the note does not establish what a plausible present bias is in real data — the simulated range is illustrative, and the largest inflation occurs at a bias equal to half the immediate reward. Whether that range is empirically relevant is exactly the question the design recommendations are meant to make answerable.

**The natural test of the Fechnerian one-half bound has exactly zero power, and the reason turns on the design in a way I did not expect.** Asking whether participants choose the immediate option more than half the time where the delayed option is valued higher is an analysis a careful researcher might reasonably run. It cannot work. The obvious diagnosis is circularity — the window is computed from a parameter fitted to the same data — and that is the diagnosis an earlier version of this manuscript gave. At the factorial design I simulate, a control supplying the true discount rate refutes it: the power is still zero, because the window pools a weak local excess against a much larger deficit. But that is not the whole story, and a version of this manuscript circulated a week ago said it was. At a narrow-reward design the pooling problem disappears, the same control recovers 79% of power, and the runnable test — window from a fitted estimate — still gets none, because absorption inflates the estimate until the window it defines is empty in 99.8% of datasets. So the test fails in both regimes but for different reasons, and only in the second is circularity what costs the power. I would rather report the control that overturned my own account, twice, than the account.

I should be explicit about three things.

First, **the note contains no new mathematics.** The one-half bound is the defining property of Fechnerian models, traceable to Fechner (1860) and Thurstone (1927) and standard after Debreu (1958) and Luce (1959). The Fisher information of the logistic rule is textbook. The optimal design point is a standard calculation. The diffusion-model equivalence is in Bogacz et al. (2006). Each is attributed, and I claim novelty only for the simulation result, its mechanism, and the design recommendations that follow.

Second, **this manuscript has been through four adversarial revisions**, the second of which changed a central claim, the third of which removed one, and the fourth of which corrected a claim introduced by the third. Before submitting I commissioned a review whose brief was to construct the control conditions the manuscript had not run. It found two errors, both in my favour and both now corrected: the likelihood-ratio test had been evaluated at the true discount rate rather than estimating it, which overstated its power (0.972 against 0.397 at a bias of 0.2), and the attribution of the direct test's failure to circularity had never been tested against a true-parameter control, which turns out to refute it. Neither error was caught by the manuscript's own automated verifier, because a verifier can only check the claims an author thought to make.

A third review, run immediately before submission, found one more and I would rather report it than have a referee find it. Section 4.2 had read a single simulated dataset, in which $\hat b$ came in below its true value, as evidence that the estimator is biased downward. A 4000-replicate Monte Carlo at the same design shows that it is not: the estimator is unbiased to within Monte-Carlo error, and the draw the manuscript had quoted sits at the third percentile of the sampling distribution. That claim is gone, and the section now reports the sampling variability instead, which is the quantity a study would actually need. The same review found that the verifier was weaker than the manuscript said it was — with deliberately wrong numbers injected into the text, eight of ten passed. It now compares each reported quantity to its recorded value at the precision printed, and pins the numbers annotated on the figures to those same values, after one figure was found printing a quantity to a coarser precision than the text; all twenty injections I have since tried, including the original ten, are caught, and the sentence describing the verifier in the manuscript has been corrected. A fourth round put the package in front of nine independent language models with a brief to attack it, and three things came back that I have acted on. The third review had reported the empirical size of the likelihood-ratio test at this design as 0.070 and called that a real excess over the nominal 0.05; it is not, and I had made there the same mistake I had just corrected elsewhere — reading one small simulation as a fact. A dedicated check at 20000 datasets returns 0.050, and the text now says so. Several reviewers pressed on whether the absorption result depends on modelling present bias additively rather than as the multiplicative weight of quasi-hyperbolic discounting; Section 4 now reports the quasi-hyperbolic case directly, where the same fit inflates the discount rate by 1.14 to 1.78 times as $\beta$ falls from 0.95 to 0.80. And two reviewers pointed me to Lopez-Guzman et al. (2018), which shows that omitting risk attitudes from a hyperbolic model distorts estimated discount rates and can be misread as an individual difference in impulsivity. That is the same argument in a different variable, it is now cited, and I have narrowed the framing accordingly: what I claim is the present-bias analogue, plus the failure of the diagnostic.

I mention all of this because it seems to me the relevant information about how far the remaining claims should be trusted.

Third, **on the earlier round:** An earlier version reached the same conclusion about the direct test by a faulty argument — I had claimed that maximum likelihood places the indifference point wherever choice proportions cross one half, so that the bound could not be violated "by construction." That reasoning is wrong, as several readers pointed out, and I have retracted it explicitly in Section 4. The conclusion survives, but only because I then tested it by simulation rather than assuming it. The same round of criticism corrected an unconditional strictness claim in the bound (Section 3), an overstated claim about what response times can identify in the diffusion model (Section 7), and led me to add the starting-point-bias case that the noise/bias dichotomy misses (Section 3.1) and the magnitude effect that threatens the identification argument (Section 4.3). I mention this because the surviving claims are the ones that were attacked and held, which seems worth the editors' knowing.

**No empirical data are reported.** Every simulation is synthetic and labelled as such in each figure, and I make no claim about the actual magnitude of present bias in any population. The power figures are explicitly conditional on the simulated data-generating process; I flag them as establishing an ordering of procedures rather than transferable sample sizes.

On reproducibility: all analyses, figures, and quoted numbers come from two deterministic scripts depending only on `numpy` and `matplotlib`. A third runs 167 regression checks of the manuscript text against that output, comparing each reported quantity to its recorded value at the precision printed; a fourth re-derives each analytic claim by deliberately different methods — high-precision decimal arithmetic, the empirical variance of the score, and numerical solution of the backward Kolmogorov equation — while importing nothing from the others, so that agreement cannot be an artefact of a shared implementation. All four scripts, the generated numbers, and the figures are already publicly archived under CC-BY 4.0 at https://doi.org/10.17605/OSF.IO/MSWYD, and the verifier passes all 167 checks on the submitted text. Reviewers can rerun everything from a clean environment with only `numpy` and `matplotlib`; the scripts are deterministic and reproduce all figures and numbers byte for byte.

I hope the note fits the journal's concern with what quantitative modelling can and cannot deliver, in the spirit of Navarro (2019) and Wilson and Collins (2019). If the editors judge it better suited to a shorter or a tutorial format, I would be glad to revise accordingly.

I confirm the manuscript is original, is not under consideration elsewhere, and has not been published previously. I am the sole author. I have disclosed my use of a large language model in a declaration within the manuscript, in line with COPE guidance. That declaration is deliberately specific rather than formulaic: my background is in philosophy, the formal derivations and code were produced in collaboration with the model under my direction, and I do not claim to have personally re-derived every analytic step. I set out there exactly what verification was carried out instead, and I am responsible for the design of that process, for the decision to publish, and for the claims made.

I have no competing interests, and this work received no specific funding.

Thank you for your time and consideration.

Yours sincerely,

**Ali Han Kaya**
Berlin School of Mind and Brain, Humboldt-Universität zu Berlin
ali.han.kaya@student.hu-berlin.de
ORCID: https://orcid.org/0009-0007-4742-9962

---

## Highlights

- Fitting a noise-only model to choices generated with present bias inflates the estimated discount rate by up to threefold.
- Published discount rates from noise-only fits are therefore upward-biased to the extent that present bias is real.
- The direct test of the Fechnerian one-half bound has zero power against every bias magnitude simulated, but for two different reasons: at a broad design a control supplying the true discount rate also has none, so pooling and not circularity is what costs it; at a narrow one that control recovers most of the power while the runnable test still has none, so there circularity is decisive.
- A nested likelihood-ratio test with the discount rate estimated jointly reaches 80% power at a bias of 0.35 reward units where the direct test reaches none; treating the discount rate as known overstates that power by roughly a factor of eight in trials.
- Nine design recommendations follow, including dominated trials as the only test of the bound requiring no parameter estimate.
