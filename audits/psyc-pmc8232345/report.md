# Audit Report: Circadian disturbances in Alzheimer's disease progression: a prospective observational cohort study of community-based older adults.

- Work ID: `psyc-pmc8232345`
- Track: `psych-behavior`
- DOI: `10.1016/s2666-7568(20)30015-5`
- PMCID: `PMC8232345`
- Journal: The lancet. Healthy longevity

## Target Work & Canonical Source Anchors

- `pmc_pmc8232345` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8232345&retmode=xml` (SHA-256: `1e7e300b40064451e453ff635cba470b281b2fa9b1165ab8b6abc401ff01e6e6`)

The target is a prospective cohort study of community-based older adults in the Rush Memory and Aging Project, with actigraphy-derived circadian measures at baseline and annual follow-up. The text reports 1401 participants with motor activity recordings. The primary Cox analysis uses 1203 participants without Alzheimer's dementia at baseline, of whom 276 (23%) developed Alzheimer's dementia during follow-up. The secondary conversion analysis uses 470 participants with mild cognitive impairment. The longitudinal mixed-model analysis uses 1065 participants. The JATS source used here is the full text with tables; the appendix referenced in the text (pages 1 to 12) was not part of the cached source and was not reviewed.

## Audited Claims & Verbatim Quotes

The count sums audited in this bundle are quoted below. Each quote was extracted with the repository quote tool.

Table 1 sex counts and the stated denominator:

> Table 1: Demographic and clinical characteristics of participants Participants (n=1203) Sex Female 929 (77%) Male 274 (23%) Age, years 81·8 (76·3-85·7) Education, years 15 (12-17) Circadian rhythmicity characteristics

The conversion analysis counts and the stated denominator:

> odds of converting from mild cognitive impairment to Alzheimer's dementia within 3 years. Among 470 participants with mild cognitive impairment, 108 (23%) converted to Alzheimer's dementia within 3 years, 137 (29%) converted to Alzheimer's dementia after 3 years or more, and 225 (48%) were never diagnosed with Alzheimer's dementia during follow-up of longer than 3 years.

The Results sentence that defines the Table 1 population:

> Demographic and clinical characteristics of 1203 participants who did not have Alzheimer's dementia at baseline are presented in table 1

## Deterministic Forensic Verification

Three checks were run and sealed. Check chk-1 tests Table 1 (929 female + 274 male against the stated 1203) and chk-2 tests the conversion analysis (108 + 137 + 225 against the stated 470), both with `supplement_conservation` in `denominator_conservation` mode. Both reconcile exactly, with no declared missing or excluded participants. Check chk-3 (`contingency`) tests the three baseline groups of the longitudinal analysis. Their counts sum to 1065, but the printed 19% for 209 participants does not reproduce, so it is sealed as a finding.

Printed percentages were reproduced from the printed counts. The rounding bounds below use a half-unit of the printed integer percentage.

- 929 / 1203 = 77.22%, printed 77%, bounds [76.5, 77.5). Reproduces.
- 274 / 1203 = 22.78%, printed 23%, bounds [22.5, 23.5). Reproduces.
- 247 / 1203 = 20.53%, printed APOE carrier share 21%, bounds [20.5, 21.5). Reproduces. The complement count is not printed, so this row is not a partition and was not used as a check.
- 108 / 470 = 22.98%, printed 23%. Reproduces.
- 137 / 470 = 29.15%, printed 29%. Reproduces.
- 225 / 470 = 47.87%, printed 48%. Reproduces.
- 276 / 1203 = 22.94%, printed 23% (text). Reproduces.
- 415 / 935 = 44.39%, printed 44% (text). Reproduces.
- 245 / 586 = 41.81%, printed 42% (text). Reproduces.
- 812 / 1065 = 76.24%, printed 76%. Reproduces.
- 44 / 1065 = 4.13%, printed 4%. Reproduces.
- 209 / 1065 = 19.62%, printed 19%, bounds [18.5, 19.5). Misses the upper bound by 0.12 point. Sealed as chk-3.

Sibling-variable runs. Table 1 has one binary count split with a printed complement (sex). The APOE carrier count has no printed complement, so it was not run as a conservation check. Age and education are summary statistics, not counts. In the conversion analysis, the three categories are the only count partition printed. No sibling split failed.

Table 2 p-values. I recomputed Wald two-sided p-value ranges from the printed hazard ratios and confidence limits, allowing each printed value to vary by its half-unit rounding. The twelve rows with numeric p-values were: female sex (amplitude, acrophase, interdaily stability, intradaily variability), education (amplitude, acrophase, interdaily stability, intradaily variability), amplitude per SD, acrophase, interdaily stability, and intradaily variability. All twelve printed p-values fall inside the computed ranges. The four age rows print p<0.0001 and were not computed separately. None of these rows were entered as checks, because the paper does not name the p-value test (Wald versus likelihood ratio), so the match is not a substantive check.

Other observations, with the reason each is not sealed:

- The longitudinal interdaily stability slope printed as 0.035 per year (SE 0.006; p=0.0034). The normal approximation from the printed estimate and SE gives a p-value between about 1.1e-10 and 1.1e-7 across the rounding bounds. The paper names neither the test nor the model degrees of freedom, so this is not a deterministic comparison. The result is below 0.05 either way.
- The acrophase slope printed as 0.038 h per year (SE 0.012; p=0.0024). The normal approximation gives a p-value between about 0.0008 and 0.0027 across the rounding bounds, so the printed value is inside the range. Recorded for completeness.
- The statement that a participant at the 10th percentile of amplitude has 2.4 times the risk of one at the 90th percentile. Using the printed per-SD hazard ratio of 1.39 and a normal 10th-to-90th percentile spread of 2.56 SD gives about 2.33. The empirical percentiles are in figure 2A, which was not used for this audit, so the 2.4 value is neither confirmed nor refuted here.
- The Summary (abstract) gives an intradaily variability upper confidence limit of 1.43 and an MCI amplitude hazard ratio of 1.46. Table 2 prints 1.42 for the same upper limit and Table 3 prints 1.45 for the MCI amplitude hazard ratio. The difference is 0.01 on each value, which equals the combined rounding tolerance of two values printed to two decimals.
- The longitudinal model includes 44 participants who had Alzheimer's dementia at baseline (4% of 1065). The Table 1 population excludes participants with dementia at baseline. The two analytic populations are described differently in the text. This is a design observation, not a statistic.
- The correlations of change in global cognition with change in circadian measures (r=0.57, 0.31, -0.52) are reported without confidence intervals or p-values, so their stated significance cannot be tested from the printed values.

Checks sealed: 3 (chk-1 and chk-2 reproduce, chk-3 is the finding). The 12 percentages listed above were all recomputed, and 11 reproduce.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The counterfactual here is about the denominators. Table 1 sex counts reproduce the stated total of 1203 exactly, with zero slack. A change of one participant in either cell would break conservation. For the conversion analysis the three counts reproduce 470 exactly, with the same zero slack.

For the one printed percentage that misses its rounding bound, 209 / x would need to round to 19%. That requires a denominator from 1072 to 1129. The stated longitudinal total of 1065 falls just outside that range. Because 812 + 209 + 44 = 1065 exactly, the 1065 total is internally consistent with the counts, and the 19% share is the single printed value that does not reproduce. Under the printed counts, the share is 19.6%.

For the APOE share of 21%, the denominator would need to lie between about 1149 and 1205 for 247 carriers to round to 21%. The stated 1203 falls inside that range.

Values in this section are printed (counts, totals, percentages), derived (divisions, rounding bounds, the denominator ranges), or read off a figure image (none used in the checks). The figure-2A percentile claim discussed above is a figure-based statement that was not verified.

## Falsification Checks & Alternative Explanations

Two benign alternatives were considered for each count sum.

For the Table 1 sex counts, a different denominator (for example participants with complete covariate data) would not be needed to explain the result, because the paper states n=1203 and the two counts sum to it. The methods quote for chk-1 is the Results sentence defining the population.

For the conversion counts, the sample of 470 is the stated base of the sentence, and the three categories are described as mutually exclusive by the wording ("converted within 3 years", "converted after 3 years or more", "never diagnosed during follow-up"). The methods quote for chk-2 is the sentence describing the logistic regression model for conversion within 3 years.

For the one percentage that misses by 0.12 point, possible explanations include a different denominator (examined above), a rounding convention, or a different count (for example one participant). Truncation would give 19%, but the paper rounds up elsewhere: 274/1203 = 22.78% is printed as 23%, and 225/470 = 47.87% as 48%. A count of 207 would give 19.4%, but the three counts would then no longer sum to 1065. No alternative stated in the paper clears the check.

For the interdaily stability slope p-value, alternatives include a different test (a Satterthwaite or other t-based test of the fixed effect) or a different parameter than the one the SE is attached to. A t-based test with the sample size reported here would not be expected to give p=0.0034 at the printed estimate and SE. The paper names neither the test nor the model degrees of freedom, so the row is described here without a verdict.

## Limitations & Scope of Verdict

The verdict FINDING_CONFIRMED rests on one percentage, the 19% printed for 209 of 1065 participants. It is a rounding-level discrepancy and does not affect the main results. The two count sums, 1203 (Table 1 sex counts) and 470 (conversion analysis), reproduce. It is not a verdict on the Cox or mixed-model estimates. Individual-level data were not available, so no hazard ratio, confidence interval or model-based p-value was re-estimated. The p-value comparisons in Table 2 are recorded above but were not entered as checks.

The supplementary appendix referenced throughout the text (pages 1 to 12) was not part of the cached source. Statements that depend on it, including the appendix sex-stratified analyses and model-adjustment results, were not audited. The figures were not used in any check, including figure 2A, which the text uses for the 2.4 percentile claim.

Verdict scope in words: both sums reconcile, and one printed percentage misses its rounding bound by 0.12 point. These notes describe printed values and deterministic arithmetic. They do not concern the authors' intent or the data's origin.
