# Audit Report: Predictors of early growth in academic achievement: the head-toes-knees-shoulders task

- Work ID: `educ-pmc4060410`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2014.00599`
- PMCID: `PMC4060410`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc4060410` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4060410&retmode=xml` (SHA-256: `e2569cd7144b77a180fe02ddf321d93c6ecc8198b54754b3d3de503323ea0234`)

McClelland et al. (2014) examined the construct and predictive validity of the Head-Toes-Knees-Shoulders (HTKS) behavioral self-regulation task relative to four direct executive function (EF) assessments across four waves from fall of prekindergarten through spring of kindergarten. The longitudinal sample comprised 208 children across 28 preschool classrooms (16 preschools) and 63 kindergarten classrooms (33 schools) in the Pacific Northwest United States, with wave participation of 204 (Wave 1), 197 (Wave 2), 157 (Wave 3), and 154 (Wave 4). The article was received on January 16, 2014, accepted on May 28, 2014, and published in Frontiers in Psychology on June 17, 2014 (132-day review turnaround; handling editor Yusuke Moriguchi). All forensic checks in this audit were anchored directly to the SHA-256 verified Europe PMC JATS XML record `pmc_pmc4060410`.

## Audited Claims & Verbatim Quotes

In the Methods section (`//sec[@id='s2']`), the authors report seven independent-samples t-tests comparing low-income Spanish-speaking and English-speaking families at baseline:

> "low-income Spanish-speaking families reported significantly lower parent education levels, [ t (85) = 4.958, p < 0.001]"

> "Spanish-speaking children from low-income families scored significantly lower on the HTKS, [ t (95) = 2.83, p = 0.006], some measures of EF [Dimensional Change Card Sort (DCCS), t (99) = 2.14, p = 0.035, and Woodcock-Johnson Auditory Working Memory (WJ-WM) t (98) = 3.77, p < 0.001], math, [ t (97) = 4.41, p < 0.001], and literacy, [ t (97) = 3.90, p < 0.001], but scored significantly higher on vocabulary scores, [ t (98) = -2.51, p = 0.014]."

Table 1 (`//table-wrap[@id='T1']`) reports wave-by-wave sample sizes, means, and standard deviations for four integer-scored cognitive and behavioral scales whose item bounds are specified in Methods: HTKS (30 items scored 0, 1, or 2; range 0 to 60; Wave 1 N = 198, M = 17.38, SD = 16.92), DCCS (24 cards scored 0 or 1; range 0 to 24; Wave 4 N = 151, M = 19.99, SD = 3.47), Day-Night Stroop (16 items scored 0, 1, or 2; range 0 to 32; Wave 4 N = 152, M = 29.55, SD = 3.95), and Simon Says (5 inhibition trials scored 0 or 1; sample range 0 to 5; Wave 1 N = 200, M = 0.70, SD = 1.38). Table 2 (`//table-wrap[@id='T2']`) reports two 10-by-10 Pearson correlation matrices covering Fall and Spring assessments of HTKS, DCCS, Day-Night Stroop, Working Memory, and Simon Says during prekindergarten (N = 185 to 198, lower diagonal) and kindergarten (N = 146 to 156, upper diagonal). Tables 3, 4, and 5 report multilevel random-effects and four-wave fixed-effects regression coefficients (B, SE, and standardized beta) computed in Stata 13.1.

## Deterministic Forensic Verification

All 16 kernel-verified checks in `proof.json` returned `REPRODUCED_CLEAN`:

1. **Exact NHST t-tests (7 checks):** Recomputing two-tailed Student t p-values from the reported statistics and degrees of freedom reproduces every reported threshold and exact value: `t(85) = 4.958` gives `p = 3.60e-6` (`< 0.001`); `t(95) = 2.83` gives `p = 0.00568` (reported `0.006`, absolute delta `0.00032`); `t(99) = 2.14` gives `p = 0.03481` (reported `0.035`, delta `0.00019`); `t(98) = 3.77` gives `p = 0.000279` (`< 0.001`); `t(97) = 4.41` gives `p = 0.0000268` (`< 0.001`); `t(97) = 3.90` gives `p = 0.000177` (`< 0.001`); and `t(98) = -2.51` gives `p = 0.01371` (reported `0.014`, delta `0.00029`).
2. **GRIM, GRIMMER, and SPRITE MILP (6 checks plus full-table sweep):** Across all 16 discrete `(N, M, SD)` entries in Table 1 for HTKS, DCCS, Day-Night Stroop, and Simon Says, every reported mean maps to at least one valid integer sum, every `(M, SD)` pair satisfies GRIMMER variance-parity constraints, and exact MILP witnesses exist inside each task's declared `[scale_min, scale_max]` bounds.
3. **Correlation matrix positive semi-definiteness (2 checks):** Both 10-by-10 matrices in Table 2 are strictly positive definite without perturbation, yielding minimum eigenvalues of `+0.222554` (kindergarten, upper triangle) and `+0.264873` (prekindergarten, lower triangle) and zero infeasible 3-by-3 triples.
4. **Evidential fragility p-curve (1 check):** Simonsohn p-curve evaluation across all 7 reported t-tests (median `p = 0.000279`, 5 of 7 below `0.001`) yields `p_right_skew = 3.0e-8`, `p_left_skew = 0.9985`, and `p_inadequate_33 = 0.9649`, consistent with right-skewed evidential value.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the three inline exact p-values (`0.006`, `0.035`, and `0.014`), two-decimal rounding perturbations of `+/- 0.005` on the t-statistics map to exact p-value intervals `[0.00560, 0.00576]`, `[0.03440, 0.03523]`, and `[0.01353, 0.01389]`, confirming that the reported three-decimal p-values arise from unrounded Stata test statistics with zero decision reversals at `alpha = 0.05` or `0.01`. For Table 1 discrete scales, Bhatia-Davis upper bounds on standard deviation (`27.29` for HTKS Wave 1, `8.98` for DCCS Wave 4, `8.54` for Day-Night Stroop Wave 4, and `1.74` for Simon Says Wave 1) exceed every observed SD (`16.92`, `3.47`, `3.95`, and `1.38`), leaving broad feasible integer-distribution space.

Supplementary arithmetic checks also examined retention percentages, demographic percentages, and Table 3 to 5 Wald ratios (`z = B / SE`). Every retention and missingness figure (`3.43%` = `7/204`, `97%` = `197/204`, `3.55%` = `7/197`, `20.30%` = `40/197`, `2.55%` = `4/157`, `98.09%` = `154/157`, `3.25%` = `5/154`) and all Table 1 demographic percentages match exact integer counts within `+/- 0.31` percentage points. Across all 61 parameter estimates in Tables 3 through 5, every significance star (`*`, `**`, `***`) and every prose-reported p-value lies inside the two-decimal rounding interval `[p_min, p_max]` of `B / SE`.

## Falsification Checks & Alternative Explanations

Two minor non-decision-flipping discrepancies appeared during full-text cross-checking and were evaluated against benign explanations:

1. **Table 2 correlation star threshold (`r = 0.23***`):** For kindergarten Fall DCCS with Fall Day-Night Stroop (`N = 146` to `156`), two-tailed `p` ranges from `0.00387` (`N = 156`) to `0.00523` (`N = 146`), which falls below `0.01` (`**`) rather than `0.001` (`***`). Even at the upper rounding edge (`r = 0.2349`, `N = 156`), `p = 0.00315`. A kernel `nhst` evaluation (`abs_p_delta = 0.00287`, `decision_flip = false`) confirms this is a typographical asterisk overstatement (`***` vs `**`) with no effect on statistical significance at `alpha = 0.05` or `0.01`.
2. **Table 5 Day-Night Stroop standardized beta (`0.08` vs `0.07`):** In the fixed-effects mathematics column of Table 5, Day-Night Stroop is listed as `B = 0.26`, `SE = 0.09`, `beta = 0.08**`, whereas the prose reports `beta = 0.07, p = 0.007`. The unstandardized `B / SE` Wald ratio (`2.89`, `p = 0.0039`, rounding interval `[0.0018, 0.0073]`) matches both the `**` threshold and `p = 0.007`, indicating a `0.01` rounding or transcription variance in the standardized coefficient rather than an estimation error.

In addition, automated screening in `precheck_leads.json` recorded zero retracted references among 67 extracted reference DOIs, zero synthetic-data dispersion flags across 80 summary decimal tokens in 5 tables, and zero figure-panel duplication leads (`figure_count = 0`).

## Limitations & Scope of Verdict

This audit is restricted to the canonical Europe PMC JATS XML full text (`pmc_pmc4060410`), its 5 embedded tables, and its inline statistical claims. No public raw participant microdata, Stata `.do` analysis scripts, supplementary files, or trial registry records were attached to the article or deposited in public repositories. Consequently, covariate-adjusted multilevel estimates in Tables 3 and 4 and four-wave fixed-effects estimates in Table 5 could be audited only for internal `B / SE` vs p-value consistency and prose-to-table transcription agreement, not re-estimated from raw longitudinal records. Within the scope of published summary statistics, test statistics, correlation matrices, and sample conservation counts, all audited metrics match canonical source arithmetic with zero material discrepancies.
