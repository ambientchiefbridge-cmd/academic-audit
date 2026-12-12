# Audit Report: Dupilumab Treatment Up to 5 Years Shows No Clinically Meaningful Changes in Laboratory Parameters in Adults with Moderate-to-Severe Atopic Dermatitis.

- Work ID: `clin-pmc12999867`
- Track: `clinical-trials`
- DOI: `10.1007/s12325-025-03458-3`
- PMCID: `PMC12999867`
- Journal: Advances in therapy

## Target Work & Canonical Source Anchors

- `pmc_pmc12999867` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12999867&retmode=xml` (SHA-256: `522e94ecd36d1c3dd37faab01f238803ff3afed63f3b0241234a2166bb89a51a`)
- `ctgov_nct01949311` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01949311` (SHA-256: `9242f468c8b0549ab50071829fe7d2e5a149d7715b408e4cf7ca0a940e0a1feb`)
- `ctgov_nct02260986` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02260986` (SHA-256: `23443c97a60274be1d1999f2d3a8627dc8cf2ebe2d95b42727fdf2c86e797b23`)

The target is a descriptive report of laboratory findings from LIBERTY AD OLE, an open-label extension of dupilumab in adults with moderate-to-severe atopic dermatitis, with follow-up of up to five years. The safety analysis set contains 2677 patients. The paper uses the placebo group of the parent LIBERTY AD CHRONOS study (NCT02260986, one year, 740 randomized) as a comparator. The extension record is NCT01949311. The audit used the PMC JATS full text as the canonical source; the two ClinicalTrials.gov records were cached but no check depends on them. The paper prints no p-values and no confidence intervals in its body or tables, so no inferential test was available to recompute.

## Audited Claims & Verbatim Quotes

The following printed statements were checked against the tables and each other.

1. Population size. The results section states: "A total of 2677 patients were included in the safety analysis set of LIBERTY AD OLE". Table 2 headers print the subgroup sizes as "Dupilumab-naïve ( n = 923)", "Previously dupilumab treated ( n = 1754)", and "Dupilumab total ( N = 2677)".
2. Withdrawal. The paper states: "Of the 1380 (51.6%) patients who were withdrawn from the study, the majority (810 [30.3% of all patients included in the safety analysis set])".
3. Comparator arms. The methods state: "Of the 740 enrolled patients, 319 were randomly assigned to dupilumab qw plus TCS, 106 to dupilumab q2w plus TCS, and 315 to placebo plus TCS." The placebo column of Table 1 is headed n = 315.
4. Serious events. The results state: "Five laboratory-related TEAEs were classified as serious (febrile neutropenia, hemolytic anemia, thrombocytopenia, hypokalemia, and hematuria)". The Table 1 footnote lists each serious term with nP = 1.
5. Method. The methods state: "Values available at that particular timepoint were used in calculations, with no imputation for missing values."
6. Placebo comparison. The results state that in the placebo arm "all three of these TEAEs occurred at a higher rate (Table 1)", naming creatine phosphokinase, ALT and AST increases. Printed 5-year dupilumab rates per 100 PY are 1.59, 0.62 and 0.38. Printed placebo rates are 3.21, 1.06 and 1.06. The placebo window is one year and the extension window is up to five years, so the comparison is between unlike exposure periods.

## Deterministic Forensic Verification

Four `contingency` kernel checks were run. Each uses the printed integers or percentages above, and each carries the verbatim locator from the cached JATS text.

- chk-1 (`contingency`, percentage mode): 1380 of 2677 is 51.5502 percent, which rounds to the printed 51.6. 810 of 2677 is 30.2578 percent, which rounds to the printed 30.3. Verdict: REPRODUCED_CLEAN.
- chk-2 (`contingency`, column total): 319 + 106 + 315 = 740, matching the printed enrolled total and the stated subject count. Verdict: REPRODUCED_CLEAN.
- chk-3 (`contingency`, row total): five serious events of count one each sum to the printed five. Verdict: REPRODUCED_CLEAN.
- chk-4 (`contingency`, column total): 923 + 1754 = 2677, matching the printed safety-set total. Verdict: REPRODUCED_CLEAN.

Derived values, not kernel checks. Tables 2 to 5 together print 98 rows, each with naive, previously treated and total cells, and placebo cells where present. For all 98 rows the printed nP counts sum exactly, and the printed PY values sum to the total with a maximum deviation of 0.01, consistent with the rounding of two-decimal figures. I recomputed 244 subgroup and total rates, and 14 placebo rates, as nP divided by PY times 100 and compared each with its rounding interval. All 258 printed rates fall within their bounds. The 64 zero-count cells print no rate. These 258 derived rates are not counted toward the verdict because the kernel has no rate-recomputation mode.

Figures. No value in this report was read off a figure image. Printed values are those in the paper's text and tables. Derived values are my arithmetic on printed values as described here.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The four checks use exact integers, so the only sensitivity is in the rounding of printed percentages and rates. For the withdrawal percentage, the printed 51.6 percent is consistent with counts from 1380 to 1382 at denominator 2677, since the rounding interval is 1379.99 to 1382.67. The exact count 1380 sits only 0.0002 percentage points above the rounding boundary of 51.55, so the printed figure depends on the count being exactly 1380 and not on any value below it. The printed 30.3 percent for 810 is consistent with counts from 810 to 812.

For the derived rate check, the placebo cell at week 4 with grade 1 high eosinophils reads 142 patients over 14.32 PY, printed as 991.88 per 100 PY. The exact quotient is 991.62. The printed rate is reproduced only if the underlying PY lies between 14.315 and 14.325, and 991.88 implies an underlying PY of about 14.316, which is inside that interval. The printed rate therefore depends on rounding of the denominator, which is consistent with the printed two-decimal PY.

A second placebo-column observation is not counted. The placebo week-4 PY is 24.34 in Table 2, 24.12 in Table 4, 23.51 in Table 5, and 14.32 in Table 3. The methods define the observation period for graded abnormalities as ending at the earliest most severe event, so different denominators across tables are consistent with that definition. The Table 1 footnote prints one serious-event rate as "002" rather than 0.02, which is a transcription issue and was not counted.

## Falsification Checks & Alternative Explanations

The precheck returned four `baseline_carlisle` leads, one each on Tables 2 to 5. These leads were generated because the parser treated the grade-level columns (Grade 2, Grade 3, Week 48 and similar) as baseline covariates. Those columns are post-baseline timepoint rates, not randomized baseline variables, so the Carlisle-Stouffer test does not apply and no verdict was recorded. The precheck reported no nhst, spinbot or seeded-RNG leads and no retracted references. Its citation-integrity lookup returned an HTTP 400 error and checked zero references, so reference-level checks are not covered by this audit.

The alternative explanation for the Table 1 placebo comparison is exposure-window difference. The CHRONOS placebo arm contributed one year, while the dupilumab rates cover up to five years, so higher placebo rates over a shorter window are not evidence about the drug alone. No check here asserts a difference in drug effect.

The checks above also do not test whether the 1297 patients described as having completed treatment overlap with the 1380 withdrawn patients. The text states that the 1297 figure includes withdrawn patients, so the two numbers are not a partition and were not combined in any check.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers only the four arithmetic reconciliations listed above. It does not assess the clinical findings, the adequacy of the extension design, the handling of missing data beyond the stated no-imputation rule, or the supplementary files (Fig. S1, Table S2 and Table S3/S4), which were not analyzed. No figure was digitized. The registry records were cached but no registry_diff check was run, so the endpoint registration was not compared with the reported outcomes. The rate recomputation is reported as derived and does not enter the verdict count.

Printed values are those in the tables and text of the JATS full text. Derived values are the rate, sum and rounding calculations described in the verification section. No values were read off a figure image.
