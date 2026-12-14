# Audit Report: Maternal tobacco smoking and offspring autism spectrum disorder or traits in ECHO cohorts

- Work ID: `appl-pmc9304219`
- Track: `applied-econ` (as set in the scaffold `proof.json`; the paper is an epidemiology study, see Limitations)
- DOI: `10.1002/aur.2665`
- PMCID: `PMC9304219`
- Journal: Autism research (official journal of the International Society for Autism Research), 2022

## Target Work & Canonical Source Anchors

The target is a pooled analysis of 11 ECHO consortium cohorts for autism spectrum disorder (ASD) diagnosis and of 7 cohorts for Social Responsiveness Scale (SRS) T-scores, comparing preconception or prenatal maternal smoking with non-smoking. The canonical source is the PMC JATS XML for PMC9304219, recorded with its SHA-256 hash in `source_snapshot.json`. No registry record was used. The cached full text contains two printed tables and five figure blobs. No value in this report was read from a figure image.

The paper states that the ASD analysis included 8648 participants of 12,155 children, and that the SRS analysis included 2399 participants of 2682. The printed per-cohort sample sizes in Table 1 sum to 12,155 and those in Table 2 sum to 2682, which agrees with the printed totals. Those sums are derived values and are not counted as checks.

The abstract reports three headline estimates: an overall adjusted odds ratio of 1.08 for ASD diagnosis, an adjusted odds ratio of 1.44 for ASD diagnosis after excluding preterm and small cohorts, and a mean SRS T-score difference of 2.37 points. The Results also report odds ratios for the dichotomized SRS outcome, stratified by general and non-general population cohorts.

## Audited Claims & Verbatim Quotes

The following statements were extracted with the quote tool and are reproduced as verified source text.

1. Abstract: "Overall, maternal smoking was unassociated with child ASD (adjusted OR, 1.08; 95% confidence interval [CI], 0.72-1.61)."
2. Abstract: "the adjusted OR for ASD from maternal smoking was 1.44 (95% CI, 1.02-2.03)."
3. Results, SRS dichotomized: "(OR, 1.62; 95% CI, 0.87-3.01".
4. Results, SRS dichotomized by source population: "general population: OR, 2.53 [95% CI, 0.92-6.95]" and "OR, 1.31 [95% CI, 0.61-2.78]".
5. Methods: "Logistic regression models and linear regression models with inverse probability weighting were used, respectively, to obtain the OR or standardized mean difference (SMD) with a 95% CI".

Printed table values used as inputs were read from the JATS table markup. Table 1 lists the 11 ASD cohort sample sizes (1177, 142, 2208, 1900, 1503, 510, 176, 397, 1366, 885, 1891). Table 2 lists the 7 SRS cohort sample sizes (38, 138, 219, 403, 866, 907, 111). Table 1 also gives the source-of-diagnosis counts used in the discrepancy list below.

## Deterministic Forensic Verification

Five `table_ratio_and_subgroup` checks were counted, one for each printed odds ratio that has a printed 95% confidence interval. Each check tests whether the point estimate equals the geometric midpoint of the printed bounds on the log scale, within the rounding of the printed bounds. The derived geometric midpoints are: overall 1.08 bounds 0.72 to 1.61 gives 1.0767; restricted 1.44 bounds 1.02 to 2.03 gives 1.4390; dichotomized SRS overall 1.62 bounds 0.87 to 3.01 gives 1.6182; general population 2.53 bounds 0.92 to 6.95 gives 2.5286; non-general population 1.31 bounds 0.61 to 2.78 gives 1.3022. Rounding bounds for each midpoint were computed from the printed bounds at their last printed digit. The intervals of attainable midpoints overlap the printed rounding intervals in all five cases. The non-general population estimate sits at the edge of its feasible range, with attainable midpoints from 1.2957 to 1.3087 against a printed rounding interval of 1.305 to 1.315.

The SMD results are on a linear scale. The check type applies only to ratio estimates, so the SMD midpoints were computed by hand and are not counted. For the overall SRS difference, (0.73 + 4.01) / 2 = 2.37, which matches the printed value. For the general population SRS difference, (-0.08 + 4.34) / 2 = 2.13, which matches the printed value. For the non-general population SRS difference, (0.21 + 5.12) / 2 = 2.665, which rounds to 2.67 under round-half-up, which matches the printed value.

Per-cohort estimates, heterogeneity statistics, and leave-one-out diagnostics are shown only in figures or supplements. They were not recomputed. The prevalence ranges in the Results text were checked against Table 1: maternal smoking ranges from 4.4 to 32.4 percent, and maternal psychiatric history ranges from 2.1 to 67.6 percent among cohorts reporting the variable. Both agree with the text.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The verdict depends only on whether the printed odds ratios and bounds are arithmetically consistent. It does not depend on the choice of cohorts or the adjustment sets. The sensitivity that matters for interpretation is the change from the overall estimate of 1.08 to the restricted estimate of 1.44. The restriction removed two preterm birth cohorts and three cohorts with four or fewer cases in one exposure group, as stated in the Methods and Results. The paper gives reasons for the restriction. The audit does not evaluate those reasons. The restricted estimate's lower bound of 1.02 is the only printed bound on the ASD analysis that excludes 1.0, and that fact depends on the restriction.

For the dichotomized SRS outcome, the overall estimate of 1.62 has a lower bound of 0.87, so it does not exclude 1.0. The general population estimate of 2.53 has a wider interval, from 0.92 to 6.95, because it rests on fewer cohorts. Each printed bound was used as given. No alternative bound was computed, because the paper does not print a method that would yield a different one.

## Falsification Checks & Alternative Explanations

The methods quote for all five checks is that the odds ratios came from logistic regression with inverse probability weighting, and that the SRS estimates came from linear regression with inverse probability weighting. That quote establishes the model type for each printed estimate.

Alternative explanation one: the intervals were asymmetric on the log scale, which would move the geometric midpoint away from the printed estimate. The paper does not disclose an asymmetric method, and all five printed estimates sit at their midpoints within rounding, so no asymmetry is needed to account for the printed values.

Alternative explanation two: the restricted 1.44 estimate uses a different set of cohorts from the overall estimate. This is what the Methods state. It is a design choice and not an arithmetic mismatch, so it is not a discrepancy in the printed numbers.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN and applies only to the five counted checks. The scaffold track is applied-econ, while the paper is an epidemiology study of cohort data; the track assignment was not changed here and is flagged for the orchestrator. Those checks confirm that the printed ratio estimates and their printed bounds are arithmetically consistent. They do not assess confounding, the causal interpretation of the adjustment sets, the self-reported smoking exposure, the parental-report outcome measures, or the choice of cohorts.

The supplementary tables and the supplementary figures were not retrieved. Pooled random-effects estimates in the figures were not read. Heterogeneity statistics and the leave-one-out diagnostics were not recomputed.

Discrepancies recorded but not counted. First, the Methods say parental report was the diagnosis source in five cohorts, while Table 1 shows a non-zero parent-report count in six cohorts (cohorts 1, 2, 6, 7, 9 and 11), although several of those cohorts also used other sources. Second, the Methods list the SRS form categories as two preschool, two school-aged, two both, and one unknown, while Table 2 shows school-form majorities in three cohorts (2, 4 and 9), preschool-form majorities in two cohorts (12 and 13), a mixed SRS form in one cohort (8), and no form recorded in one cohort (10). Those categories do not map one to one.

No intent is inferred from any of these discrepancies. The audit describes printed numbers and their arithmetic only.
