# Audit Report: Barriers to healthcare access among U.S. adults with mental health challenges: A population-based study.

- Work ID: `psyc-pmc8214217`
- Track: `psych-behavior`
- DOI: `10.1016/j.ssmph.2021.100847`
- PMCID: `PMC8214217`
- Journal: SSM - population health

## Target Work & Canonical Source Anchors

- `pmc_pmc8214217` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8214217&retmode=xml` (SHA-256: `b44e7d65ae34516f73801395041d01dd04e3e57daa5b2f689307aaf79870cd57`)

The paper is a cross-sectional analysis of adults in the 2017-2018 National Health Interview Survey. It reports 52,159 participants, excludes 2,056, and analyzes 50,103 (52,159 minus 2,056 equals 50,103, which reconciles). Psychological distress is classified with the K6 scale into no (NPD, n = 37,895), moderate (MPD, n = 10,324) and severe (SPD, n = 1,884) levels. The outcome is not having a usual source of care (NUSC, n = 6,060 by printed count). The article has four tables and no figures. Precheck found no supplement files, no registered trial identifiers, no linked code repositories and no prior-scrutiny notices. Citation checks did not run: the reference lookup returned HTTP 429, so none of the 46 extracted reference DOIs were checked. The editorial dates are received 2021-03-08, accepted 2021-06-11 and published 2021-06-15.

## Audited Claims & Verbatim Quotes

Three printed statements were checked against Table 4 and the Methods.

First, the abstract states that "worry to afford emergent (1.38; 1.26-150) or normal (1.60; 1.46-1.76) healthcare were associated with NUSC." Table 4 Model 6 prints the same emergent-care row as "1.38 (1.26, 1.50)**", and the Results text prints "(OR, 1.38; 95% CI, 1.26-1.50, vs. no worry)". The abstract's upper limit of 150 therefore differs from the two other printings of the same odds ratio.

Second, the Results text states that "The primary independent variable (psychological distress) was not significant in neither the unadjusted (Model #1) nor final model (Model #6)." Table 4 prints the Model 1 MPD row as "1.10 (1.01, 1.19)*", and the table note defines * as P of 0.05 or less. Model 6 prints MPD as "0.92 (0.83, 1.01)" and SPD as "0.88 (0.73, 1.07)", and the abstract repeats those two Model 6 values. The abstract names "SPD and MPD" but lists the MPD value (0.92) first; it does not say "respectively", so the order is noted here and no check was run on it.

Third, the Methods state that "binary logistic regression analyses were used" and that "All reported results incorporated NHIS provided survey weights and accounted for the complex survey design." Because the printed percentages and means are weighted, they cannot be recomputed from the printed counts.

## Deterministic Forensic Verification

Odds ratios: 86 odds-ratio cells in Table 4 were run through the log-scale confidence interval midpoint kernel (decimals 2, ci_level 0.95, ratio_kind OR). None produced an anomaly. The sealed set is 24 of those 86 cells: MPD and SPD in all six models, and the Model 6 cells for male sex, Hispanic ethnicity, current partner, dependents, current income, paid sick leave, both worry items, and the age bands 35-49, 50-64, 65-84 and 85+. The sealed set covers every psychological distress row and every odds ratio the abstract or Results text quotes numerically, apart from the Model 1 prose statement discussed below. The other 62 cells were run and passed, but were not sealed. In every cell, the significance star agrees with whether the interval excludes 1.

Finding: one kernel check fails. The abstract's worry-about-emergent-care interval (1.38; 1.26 to 150) is sealed as a provisional FINDING_CONFIRMED with tier 3 severity and no effect on the headline. Sealed checks: 25 in total, 24 REPRODUCED_CLEAN and 1 FINDING_CONFIRMED.

Count-only sums (reconcile, not substantive, not sealed): Table 2 race counts sum to 49,992, which equals 50,103 minus the 111 participants named in the footnote. Table 2 employment counts sum to 50,086, which equals 50,103 minus the 17 named in the footnote. Usual-source and no-usual-source columns sum to the total for sex, ethnicity, partner, dependents, and paid sick leave. Table 3 group counts sum to 6,060 for NUSC (252 + 1,336 + 4,472) and to 50,103 for the group totals (1,884 + 10,324 + 37,895). The printed percentages do not reproduce from these counts because they are weighted, so these sums are not substantive checks.

Unweighted proportions computed for comparison: 37,895 / 50,103 = 75.6% (text prints 76.0%); 10,324 / 50,103 = 20.6% (text prints 20.4%); 1,884 / 50,103 = 3.8% (text prints 3.6%); 6,060 / 50,103 = 12.1% (text prints 13.3%). These were not sealed. The text does not say whether these proportions are weighted, and the Table 2 and Table 3 notes say weighted percentages are reported. If the text figures are weighted, the differences are expected.

Not testable from the printed content: the Cramer's V values of 0.19 and 0.22 (no chi-square statistic or cross-tabulation is printed); the mean barrier counts of 1.8, 2.8, 2.2 and 1.6 (weighted means); and the mean age of 47.4 with S.E. 0.10 (weighted mean, and GRIM at one decimal with n of 10 or more is not substantive).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a discrepancy in one abstract value, not a table-arithmetic failure. Printed values: 1.38 (point), 1.26 (lower limit), 150 (upper limit). Derived values, computed by the kernel and by hand: the log-scale midpoint of 1.26 and 150 is 13.75, spanning 13.70 to 13.80 across rounding bounds. The kernel asymmetry z is 1.89 against a threshold of 0.35. Replacing 150 with 1.50, the value printed in Table 4 and the Results text, gives a midpoint of 1.375, spanning 1.370 to 1.380 across rounding bounds, so 1.50 is the value consistent with the printed point estimate of 1.38 within rounding. No value was read from a figure, since the paper has none.

Sensitivity reruns, all still flagged: ratio_kind RR and HR (same values); decimals 1 and 3 (midpoint 13.96 and 13.75); ci_level 0.90 (asymmetry z 1.58) and 0.99 (asymmetry z 2.48). The kernel exempts intervals that the caller flags as produced by an asymmetric method. That exemption was not applied: the Methods describe only binary logistic regression with survey weights and state no non-standard interval method, and an exemption of this kind is not among the non-findings listed in the procedure.

Effect on the headline: the Model 6 MPD and SPD intervals (0.83 to 1.01 and 0.73 to 1.07) include 1 and do not use the 150 value. The paper's conclusion about distress and NUSC is therefore not changed by the abstract discrepancy, which is why the headline impact is recorded as none.

Rows that miss or sit near a threshold: the abstract emergent-care interval (1.26 to 150) misses, and is sealed. Asymmetry z at or above 0.35 but within rounding overlap, so not flagged: Table 4 65-84 Model 6 (0.52) and 85+ Models 4 and 5 (0.54 each). Asymmetry z just below 0.35: 50-64 Model 3 (0.34). Model 1 MPD is a prose-versus-table conflict, described below.

## Falsification Checks & Alternative Explanations

Benign alternative 1, a transcription of 1.50 for 150: the rerun with 1.50 passes the kernel, and the Results text and Table 4 print 1.50. This explains the abstract value, but the printed abstract still differs from the other two printings, so the discrepancy is recorded rather than cleared.

Benign alternative 2, a non-standard interval method: not applied, for the reason given in the sensitivity section.

Benign alternative 3, a different ratio scale or interval level: rerun under RR, HR, decimals 1 and 3, and interval levels 0.90 and 0.99. The abstract value is flagged in every rerun.

Non-finding, Table 4 consistency: all 86 cells pass the midpoint check, and the significance stars agree with interval exclusion of 1 in every cell.

Not sealed, Model 1 prose conflict: the Results text says psychological distress was not significant in Model 1, while Table 4 prints MPD Model 1 as 1.10 (1.01, 1.19) with the single-star marker. The lower limit 1.01 lies 0.01 above 1, which is the full rounding width at two decimals. The kernel's CI and p-value branch needs an exact printed p-value, and it does not read star markers, so no kernel check can test this statement. It is recorded here as a conflict between prose and table on the primary exposure row. The Discussion sentence that distress was not significant in multivariable models is consistent with Models 2 to 6.

Not sealed, Methods age bands: the Methods list the age categories as 18-25, 26-34, 34-49, 50-64 and 85+. Table 4 prints 35-49 and 65-84 and does not print 34-49. This is a text-level difference with no kernel check.

Not sealed, weighted proportions and Cramer's V: see the verification section. These cannot be tested from the printed content.

## Limitations & Scope of Verdict

The audit used printed tables, the abstract and the body text only. Survey microdata and the NHIS weights were not available, so no regression was reproduced from data. The odds ratios were tested only for log-scale interval symmetry and for agreement between significance stars and intervals. No standard errors, t statistics or exact p-values are printed, so regression consistency was not tested.

Reference checks did not run because the citation lookup returned HTTP 429, so the references were not checked for retraction or correction.

The overall verdict, FINDING_CONFIRMED, is provisional under the audit procedure. Its single finding is a printed-interval discrepancy in the abstract that does not change the table values or the paper's headline conclusion. The Model 1 prose conflict and the other items listed above are outside what a kernel check can test and are reported without being sealed.
