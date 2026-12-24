# Audit Report: Association Between Glucagon-Like Peptide-1 Receptor Agonists and Major Adverse Cardiovascular Outcomes Based on Race and Sex Among Patients With and Without Diabetes Mellitus: A Meta-Analysis of Nine Randomized Controlled Trials.

- Work ID: `clin-pmc12873659`
- Track: `clinical-trials`
- DOI: `10.31083/rcm45797`
- PMCID: `PMC12873659`
- Journal: Reviews in cardiovascular medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc12873659` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12873659&retmode=xml` (SHA-256: `089d6d871cf847ce8876356234e3faa259e1e274c92e37ef3be75214d6a85206`)

This Brief Report is a meta-analysis of nine randomized, placebo-controlled trials of GLP-1 receptor agonists (SOUL, SELECT, EXSCEL, HARMONY, REWIND, PIONEER 6, LEADER, SUSTAIN-6 and AMPLITUDE-O), with 81,266 participants in total (41,288 on GLP-1 RAs and 39,978 on placebo, sums derived from Table 1). The outcome is major adverse cardiovascular events, pooled as risk ratios under DerSimonian and Laird random-effects models. The JATS record gives the received, accepted and published dates. Precheck found one table, three figures, no retraction notice and no linked repository. The reference-integrity lookup returned HTTP 429, so no reference was checked.

Figure 1 (the PRISMA flow chart) and Figures 2 and 3 (forest plots for sex and race) were not read for values. Every subgroup estimate used here is taken from the Results text. The supplementary material was not examined.

## Audited Claims & Verbatim Quotes

1. Results and Abstract, males: "males (RR, 0.82; 95% CI: 0.77–0.86; p < 0.001" and females: "females (RR, 0.81; 95% CI: 0.75–0.88; p < 0.001".
2. Results and Abstract, White patients: "White patients (RR, 0.87; 95% CI: 0.79–0.96; p < 0.001". This claim was examined and is not sealed (see below).
3. Results, Black patients: "RR, 1.05; 95% CI: 0.72–1.53; p = 0.80".
4. Results, first paragraph: "The mean age of patients was 65 years", citing Table 1. Table 1 prints per-arm age means for 18 rows (nine trials, two arms each), and the arm sizes sum to the stated total.

## Deterministic Forensic Verification

Rows run: four kernel checks, all four sealed in proof.json. One returns a defect verdict, RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY, for the overall mean age. Three return REPRODUCED_CLEAN for the male, female and Black subgroup ratios. The three clean checks use the log-ratio midpoint mode of table_ratio_and_subgroup, which tests symmetry of the printed interval on the log scale and whether the printed interval agrees with the printed decision. They use printed values only.

Defect check. The sample-size-weighted mean of the 18 printed arm means is 63.82 years (derived), against the printed 65. The gap is 1.18 years, beyond the 1.0-year tolerance implied by whole-year rounding. The GLP-1 arms alone give 63.82 years (derived), and the unweighted mean of the nine trial means is 64.4 years (derived). None reproduces 65.

Clean checks. For males, the geometric midpoint of 0.77 and 0.86 is 0.814 (derived), against the printed 0.82. For females, the midpoint of 0.75 and 0.88 is 0.812 (derived), against 0.81. For Black patients, the midpoint of 0.72 and 1.53 is 1.049 (derived), against 1.05. In each case the interval agrees with the printed decision. These checks do not test p magnitude. They therefore do not confirm the printed p-values for the subgroups.

Rows near a threshold. The male RR of 0.82 is the row closest to its rounding edge. The rounding range of 0.82 is 0.815 to 0.825 (derived), and the midpoint range from the rounding of the bounds is 0.809 to 0.819 (derived). The two ranges overlap only between 0.815 and 0.819, so the printed value is consistent with the interval only at the edge of its precision. The overall mean age misses its target by 1.18 years, against a whole-year rounding tolerance of 1.0 year.

Sibling variables and conservation. The conservation rule applies to columns of Table 1 that print an overall value. The age column has one (65). The female count, hypertension and diabetes-duration columns and the follow-up column print no overall value, so no conservation test can be run on them. This is a limit on what could be tested, not a failure.

Unsealed observation. The White subgroup line prints RR 0.87 with 95% CI 0.79 to 0.96 and p < 0.001. The CI-implied two-sided p is 0.0051 (derived), and across the rounding of the ratio and both bounds it lies between 0.0019 and 0.0112 (derived). The regression kernel can test this, but it needs beta and standard error on the log scale, and the paper prints neither. The kernel's binding rule accepts only printed tokens, and a log-scale value would be derived, so this check was not sealed. It is recorded as an observation with the stated reason, and it does not count toward the verdict.

Observations not sealed, with reasons. The female counts for LEADER (183 of 4668 on GLP-1; 209 of 4672 on placebo) are 3.9 and 4.5 percent of their arms, against 27.8 to 46.6 percent in the other trials that print a female count. No denominator or footnote explains the difference, and no kernel tests a sex split without a printed total, so this is recorded only.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Mean age. Weighting the 18 printed arm means by their printed sizes gives 63.82 years (derived). To reach a printed value of 65 within whole-year rounding, the weighted mean would need to be at least 64.5, which is 0.68 years above the derived value. Each SUSTAIN-6 arm was entered at the mean of its two printed sub-cohort means (64.65 for GLP-1 and 64.6 for placebo). Using a sub-cohort split implied by the printed percentages changes the weighted mean by less than 0.01 years (derived).

White subgroup. The printed RR of 0.87 with CI 0.79 to 0.96 gives a log-scale standard error of 0.04972 (derived from the CI) and a CI-implied two-sided p of 0.0051 (derived). Across the rounding of the ratio and each bound, the implied p lies between 0.0019 and 0.0112 (derived). No value in that envelope reaches 0.001, so the printed p-value lies outside it. A t reference with eight degrees of freedom gives 0.0109 (derived). The interval excludes 1 at every rounding, so the subgroup remains significant at 0.05 under either reading.

Male, female and Black subgroups. The midpoint and decision checks are consistent with the printed values. The printed p-values were not confirmed in magnitude, because the clean checks do not test it.

## Falsification Checks & Alternative Explanations

White p-value. Two readings could produce a printed p below the interval-implied value: a different reference distribution, or a p-value from a different model than the interval. The t reference with eight degrees of freedom still gives 0.0109 (derived), which is above 0.001. The Methods state the random-effects model was used for the pooled outcomes, and the study-level data needed to test a fixed-effect alternative are not printed. The fixed-effect reading is therefore not treated as an explanation the paper supports, and the item stays an unsealed observation.

Mean age. Alternatives tested were GLP-1 arms only (63.82 years), placebo arms only (about 63.8), unweighted trial means (64.4) and the SUSTAIN-6 sub-cohort split (changes the mean by under 0.01). None reproduces 65. A median or a population restricted to participants with a published age is not described in the paper and cannot be tested.

Subgroup direction. The conclusions that GLP-1 RAs reduce major cardiovascular events in males, females and White patients, and that the Black subgroup estimate is not significant, are unchanged by either mismatch. The Black interval (0.72 to 1.53) includes 1, and the male and female intervals exclude it.

## Limitations & Scope of Verdict

The verdict covers the printed text and Table 1 of PMC12873659 as present in the JATS record, and it rests on one defect check (the overall mean age) and three clean midpoint checks. Study-level data, per-trial subgroup results and the forest plots were not available as values, so the heterogeneity statistics and per-trial estimates cannot be checked. The pooled estimate cannot be recomputed from the paper. Figure 1 and the supplementary material were not examined. The clean checks do not test p magnitude, and the White p-value is an unsealed observation. The defect is a reported mean that does not match its own table. It does not change any subgroup's direction or its significance at 0.05, and the report makes no claim about how it arose. The meta-analysis is trial-level and cannot adjust for patient-level confounders, as the authors also note.
