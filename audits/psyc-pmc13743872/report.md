# Audit Report: Early life threat and caregiver-related fear learning in early childhood.

- Work ID: `psyc-pmc13743872`
- Track: `psych-behavior`
- DOI: `10.1016/j.ynstr.2026.100859`
- PMCID: `PMC13743872`
- Journal: Neurobiology of stress

## Target Work & Canonical Source Anchors

- `pmc_pmc13743872` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13743872&retmode=xml` (SHA-256: `816e3a87a0fc31f3a638db976f83454c51180e7c819aab9a9d00b95ce1495b94`)

The target is a 2026 article in Neurobiology of Stress that reports a caregiver-stranger fear conditioning task. The analytical sample is 219 children aged 4 to 8 years from the WHALE cohort; 234 children attended the laboratory visit and 219 had analyzable skin conductance data. The printed content audited here is one demographic table (Table 1, total N = 219) and the Results text, which reports mixed-effect and linear regression coefficients with 95% confidence intervals and p values, plus two McNemar odds ratios. The five figures were not read, so no value in this report comes from a figure image. The Supplementary Methods and Supplementary Results are cited but were not present in the cached source, so nothing in them is audited.

## Audited Claims & Verbatim Quotes

Table 1 blocks, quoted from the JATS table:

- Sex: "Male 110 50.23 Female 109 49.77"
- Race: "White 94 42.92 Black 79 36.07", with the remaining four rows of the block
- Ethnicity: "Not Hispanic or Latino 197 89.95"
- Age in years: "4 years 35 15.98 5 years 76 34.70", with the remaining three rows of the block
- Denominator statement: "Note. Total N = 219."
- Methods sample statement: "219 had analyzable physiological data during the fear learning paradigm"

Text statements checked by hand and not sealed: the 17 regression statements in Results sections 2.1 through 2.5, the two McNemar odds ratios in section 2.1, and the rounded percentages in section 1.1 (50% male) and section 3.2 (84% aged 5 to 8).

## Deterministic Forensic Verification

Checks sealed: 4 of 4 Table 1 denominator blocks, run as supplement_conservation with mode denominator_conservation. Every sibling block of Table 1 was run. No block failed, so there are no sibling failures to list.

Printed values are counts and percentages from Table 1. Sums and percentages below are derived by Python from those counts.

- Sex: 110 + 109 = 219. Derived percentages 50.23 and 49.77 match the printed values.
- Race: 94 + 79 + 1 + 18 + 22 + 5 = 219. All six derived percentages (42.92, 36.07, 0.46, 8.22, 10.05, 2.28) match. The printed percentages sum to 100.00.
- Ethnicity: 197 + 22 = 219. Derived 89.95 and 10.05 match.
- Age in years: 35 + 76 + 79 + 27 + 2 = 219. Derived 15.98, 34.70, 36.07, 12.33 and 0.91 match. The printed percentages sum to 99.99, within the rounding bound for five rounded values.
- Text check: 184 children aged 5 to 8 divided by 219 is 84.02 percent, consistent with the printed 84%.

Regression statements (17 rows, compared by hand, not sealed). For each row two things were tested under rounding bounds: whether the printed point estimate lies inside its printed 95% CI, and whether the printed p lies in the window implied by a Wald z approximation built from the CI. No standard error, t statistic or degrees of freedom is printed, so these are containment and p-window comparisons only. They are not substantive under the audit rules and were not counted.

Rows whose printed values fall outside the window:

- Early life threat to caregiver cues, late conditioning, sensitivity sample (learners to caregiver cues): b = -0.20, CI [-0.36, -0.05], printed p = 0.002. The CI-implied p range is 0.007 to 0.017. The significance decision at 0.05 is unchanged.
- Habituation, stranger 1 versus primary caregiver: b = 0.13, CI [0.04, 0.22], printed p < 0.001. The CI-implied p range is 0.002 to 0.010. The significance decision is unchanged.
- Age to caregiver awareness: b = -0.01, printed CI [-0.07, -0.02], printed p < 0.01. The printed estimate lies outside its own interval under every rounding of the printed values. The estimate that would fall inside the printed interval lies between -0.07 and -0.02.

The other 14 rows overlap their windows. Examples: early life threat to primary caregiver habituation, printed p = 0.012, window 0.0115 to 0.0125, CI-implied range 0.005 to 0.015; age to primary caregiver habituation, printed p = 0.004, window 0.0035 to 0.0045, CI-implied range 0.002 to 0.007.

McNemar odds ratios (section 2.1). The stranger pair is OR = 0.20 with CI [0.11, 0.25]. The caregiver pair is OR = 0.11 with CI [0.05, 0.16]. The geometric midpoints of the printed bounds are 0.166 (rounding range 0.160 to 0.171) and 0.089 (0.084 to 0.095). A Wald interval on the log scale would center on the printed OR, so the printed pairs do not match that construction. The paper does not name its interval method, and score, exact or bootstrap intervals are asymmetric, so a benign alternative is not ruled out. Not counted. The chi-square statistics X2(1) = 52.91 and 79.04 give p values far below 0.001 (derived), consistent with the printed p. The 2 by 2 counts are not printed, so the McNemar statistics and odds ratios were not recomputed.

GRIM and GRIMMER were not run on the Table 1 means and standard deviations. At n = 219 and two decimals, the attainable means are spaced about 0.0046 apart, which is finer than the 0.01 rounding window, so the test cannot exclude a printed value.

Rows run and sealed: 4 Table 1 blocks run, 4 sealed. Regression statements compared by hand: 17, none sealed. McNemar pairs compared by hand: 2, none sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the four Table 1 denominators reconciling to 219. No counterfactual value is asserted for any finding, because no finding was sealed.

For the two p-window rows, the printed p would be consistent with the printed CI only if p were inside the derived window: about 0.007 to 0.017 for the sensitivity row and about 0.002 to 0.010 for the habituation row. For the age-to-caregiver-awareness row, any estimate between -0.07 and -0.02 would be contained by the printed interval. The audit does not determine which printed cell, the estimate or an interval bound, was transcribed incorrectly.

The rounding bounds used for the Table 1 percentages are plus or minus 0.005 (two-decimal values). Each derived percentage above lies within that bound.

## Falsification Checks & Alternative Explanations

1. Table 1 sums pass by construction only for the single demographic sample. They test internal consistency of Table 1, not whether the regression models use the same 219 children. The paper does not print per-model N, so model-level denominators cannot be checked.
2. The p-window mismatches could be explained if the printed CI came from a different method than the printed p, for example a percentile bootstrap interval paired with a Wald p. The paper does not state the method, so this alternative is not ruled out. A t distribution with small degrees of freedom would make the CI-implied p larger, which would widen the gap rather than close it, so it does not explain the two rows. Both rows keep the same significance decision, so they are not counted.
3. The age-to-caregiver-awareness row is a containment failure in one printed estimate and its interval. No other statement in the text reports this coefficient. Under the rule for single-cell typos that the other printed cells contradict, it is listed here and not counted.
4. The McNemar odds ratios could arise from an interval method the paper does not name. Not counted, as explained above.
5. The text states 50% male where Table 1 prints 50.23 percent. Table 1 also notes that ages were truncated to whole years. Both are printed truncation or rounding patterns and are not counted. In section 1.1 the phrase "12.33 were 7 years old" lacks a percent sign. This is a typographic gap and is not counted.
6. Table 1 age in months reports mean 71.56, SD 10.67, minimum 50 and maximum 101. A minimum of 50 months corresponds to 4 years 2 months and a maximum of 101 months to 8 years 5 months, consistent with the truncated year counts. The mean and SD were not tested because the individual ages are not printed.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict rests on the four Table 1 denominator checks. These check that printed counts sum to the printed N and that the printed percentages reproduce. They do not test the regression models, the sample definition, the skin conductance pipeline, or the direction of any reported effect. The regression coefficients, which are the paper's central results, were not verified against their standard errors or degrees of freedom, because neither is printed.

The supplement was not available in the cached source. The five figures were not read. The three discrepancies and two odds-ratio pairs listed above were not counted and should be read against the full text and supplement before any headline decision. No finding was sealed, so no headline_finding_impact is asserted. Nothing in this report characterizes the authors' intent or the study's conclusions beyond the printed numbers.
