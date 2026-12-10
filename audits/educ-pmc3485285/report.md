# Audit Report: When math hurts: math anxiety predicts pain network activation in anticipation of doing math

- Work ID: `educ-pmc3485285`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0048076`
- PMCID: `PMC3485285`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc3485285` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3485285&retmode=xml` (SHA-256: `1f03272cebc0137dfd0ec688a57f059a63e485bc46c8f3db3c889988513b0299`)

Lyons and Beilock (2012, *PLoS ONE*) examined functional MRI responses during cue anticipation and performance of hard arithmetic and word-reversal tasks among 28 adults prescreened on the 25-item Short Math Anxiety Rating-Scale (SMARS): 14 high math-anxious participants (HMAs, SMARS range 38 to 76, mean 49.56) and 14 low math-anxious participants (LMAs, SMARS range 5 to 24, mean 15.00). The manuscript was received on 2012-02-23, accepted on 2012-09-20, and published on 2012-10-31 (210-day editorial turnaround) under handling editor Georges Chapouthier. All statistical assertions, regression tables, and region-of-interest (ROI) summaries audited here are anchored directly to the canonical PMC JATS XML record `pmc_pmc3485285`.

## Audited Claims & Verbatim Quotes

In the Results section (`.//sec[@id='s3']`), the authors tested whether the relation between SMARS and anticipatory math-cue activity was specific to HMAs across four ROIs (left and right dorso-posterior insula [INSp], mid-cingulate cortex [MCC], and right dorsal central sulcus [CSd]) using three-way SMARS x Group x Cue ANOVAs and within-group LMA partial correlations controlling for word-cue activity:

> "three-way SMARS × Group × Cue interaction, which was significant in all four regions [Left INSp: F (1,24) = 10.91, p = .003, η 2 = .313; Right INSp: F = 6.00, p = .022, η 2 = .200; MCC: F = 18.44, p <.001, η 2 = .434; Right CSd: F = 5.45, p = .028, η 2 = .185]."

> "For LMAs, however, the relation between SMARS and math-cue-activity (even when controlling only for word-cue-activity, to preserve degrees of freedom and thus better protect against Type II errors) did not obtain significance in any region [expressed as partial r s: Left INSp: r p (11) = -.384, p = .195; Right INSp: r p = -.119, p = .698; MCC: r p = -.507, p = .077; Right CSd: r p = -.379, p = .422]."

In Table 3 (`.//table-wrap[@id='pone-0048076-t003']`), SMARS was regressed on four neural predictors (`math-cue`, `math-task`, `word-cue`, and `word-task` betas) within the 14-participant HMA group, alongside `SMARS × 2(Segment)` interaction tests:

> "Right INSp math-cue .845 .154 .001 F (1,10) = 5.49 math-task .389 .266 .216 p = .041 word-cue -.830 .161 .002 F (1,10) = 12.28 word-task -.082 .288 .811 p = .006"

## Deterministic Forensic Verification

All 32 numeric NHST assertions in the paper (4 three-way ANOVA F-tests, 4 LMA partial correlations, 16 Table 3 HMA partial correlations, 8 Table 3 segment-interaction F-tests, and 4 Discussion z-scores) were recomputed analytically, with 11 anchor-verified checks recorded in `proof.json`:

1. **`chk_1` (`nhst`, `MINOR_NHST_DRIFT`) — LMA Right CSd partial correlation**: With `r = -0.379` and `df = 11` (`N = 14` LMAs minus 1 covariate minus 2), the exact two-tailed Student-t statistic is `t(11) = -1.3583`, giving `p = 0.20156` compared to the reported `p = 0.422` (`abs_p_delta = 0.22044`). Because both `0.20156` and `0.422` exceed `alpha = 0.05`, the non-significant decision is unchanged.
2. **`chk_2` (`nhst`, `MINOR_NHST_DRIFT`) — Table 3 HMA Right INSp `math-task` partial correlation**: With `N = 14` HMAs and 4 simultaneous predictors (`df = 14 - 4 - 1 = 9`), `r_partial = 0.389` gives `t(9) = 1.2665` and exact two-tailed `p = 0.23704` compared to reported `p = 0.216` (`abs_p_delta = 0.02104`). Both values are non-significant at `alpha = 0.05`.
3. **Clean Controls (`chk_3` through `chk_11`, `REPRODUCED_CLEAN`)**: All three sibling LMA partial correlations at `df = 11` reproduce accurately (`Left INSp`: `0.19519` vs `.195`; `Right INSp`: `0.69860` vs `.698`; `MCC`: `0.07701` vs `.077`). All four three-way ANOVA `F(1, 24)` tests and their partial eta-squared values (`0.3125`, `0.2000`, `0.4345`, `0.1851`) reproduce cleanly, as do 15 of 16 Table 3 partial correlations at `df = 9` and all 8 `F(1, 10)` segment interactions. A Simonsohn p-curve (`chk_11`) across the four focal three-way `F(1, 24)` tests confirms right-skew (`p_right_skew = 0.0148`, `p_left_skew = 0.9370`, `p_inadequate_33 = 0.7223`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For `chk_1` (LMA Right CSd), holding `df = 11` fixed requires `r_p = +/-0.244` (`t(11) = +/-0.834`) to yield `p = 0.422`, whereas holding `r_p = -0.379` fixed would require `df = 4.7` (`N` approximately `7.7`). Even across statistic rounding bounds `[-0.3795, -0.3785]`, exact `p` spans `[0.2009, 0.2023]`, leaving an unexplained gap of over 21.9 percentage points from `0.422`.

For `chk_2` (Table 3 Right INSp `math-task`), holding `df = 9` fixed requires `r_partial = 0.4046` to produce `p = 0.216`. However, Table 3 reports `se = 0.266`, which equals `sqrt((1 - 0.389^2) / 12) = 0.2659` (`r = 0.4046` would yield `se = 0.2639`). Notice also that all 16 Table 3 standard errors use the bivariate denominator `N - 2 = 12` rather than `N - k - 1 = 9`, whereas the other 15 Table 3 `p`-values use `df = 9` and match to three decimal places.

## Falsification Checks & Alternative Explanations

Adversarial falsification rules out alternative benign explanations for both `MINOR_NHST_DRIFT` findings:

- **One-tailed testing**: For `chk_1`, a one-tailed test at `df = 11` gives `p = 0.1008` (farther from `0.422`); for `chk_2`, one-tailed `p = 0.1185` (farther from `0.216`).
- **Omitted covariates or unadjusted correlation**: Removing the word-cue covariate in `chk_1` (`df = 12`) yields `p = 0.1814`, and adding four covariates (`df = 8`) yields `p = 0.280`, still outside `0.422`. In `chk_2`, `df = 10` yields `p = 0.2114` and `df = 12` yields `p = 0.1692`, neither matching `0.216`.
- **Undisclosed participant exclusion**: In Right CSd, the three-way ANOVA (`chk_7`) reports `F = 5.45, p = .028, eta^2 = .185`, which algebraically requires `df2 = 24` (`5.45 / (5.45 + 24) = 0.1851`, `p = 0.02826`), proving all 28 participants (14 HMAs and 14 LMAs) were retained in that ROI. The Methods and Results text records no subgroup exclusions.

## Limitations & Scope of Verdict

This audit verified every published summary test statistic, regression parameter, and degree-of-freedom conservation identity recoverable from the canonical PMC JATS XML full text (`pmc_pmc3485285`). Individual-level fMRI beta series, behavioral trial logs, and neurosynth coordinate outputs were not deposited with the article and were outside the scope of re-execution. Because neither `MINOR_NHST_DRIFT` discrepancy crosses `alpha = 0.05` and the primary HMA cue-specificity results (`F(1, 24)` interactions, Table 3 cue correlations, and p-curve) reproduce cleanly, the observed numeric drifts appear consistent with localized reporting or transcription discrepancies that leave the substantive conclusions intact.
