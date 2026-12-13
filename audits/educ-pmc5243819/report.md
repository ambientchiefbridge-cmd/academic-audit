# Audit Report: The Modified Abbreviated Math Anxiety Scale: A Valid and Reliable Instrument for Use with Children

- Work ID: `educ-pmc5243819`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2017.00011`
- PMCID: `PMC5243819`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc5243819` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5243819&retmode=xml` (SHA-256: `7b4c5b24783caa981d1e37ab55ab9399a437fcc0e31f89291a0475cf3241a5ac`)

Carey, Hill, Devine, and Szűcs (2017) tested 1,849 British schoolchildren across 25 schools in Cambridgeshire, Hertfordshire, Suffolk, Norfolk, and Bedfordshire to validate the 9-item Modified Abbreviated Math Anxiety Scale (mAMAS; 5-point Likert scale per item, yielding Total scores from 9 to 45, Evaluation scores from 4 to 20, and Learning scores from 5 to 25). After casewise deletion of incomplete mAMAS records, the primary reliability, group-comparison, and two-group confirmatory factor analysis (CFA) sample comprised `N = 1,746` students (`n = 824` in Year 4, aged 8 to 9 years; `n = 922` in Years 7 and 8, aged 11 to 13 years). A further subset of `N = 1,469` students with complete item-level data across the mAMAS, Children's Test Anxiety Scale (CTAS, 30 items), and Short Form of the Revised Children's Manifest Anxiety Scale (RCMAS-2, 10 items) was split by school into exploratory factor analysis (`n = 735`) and CFA (`n = 734`) subsamples. Editorial metadata in the JATS XML records submission on `2016-09-06`, acceptance on `2017-01-03`, and publication on `2017-01-19` (119-day turnaround; handling editor Natasha Kirkham).

## Audited Claims & Verbatim Quotes

All claims below were extracted verbatim from the canonical JATS XML (`pmc_pmc5243819`):

1. **Methods sample composition (`.//sec[@id='s2']`)**: "Assessments of the reliability and factor structure of the mAMAS have a sample size of 1746 after casewise deletion of those with missing relevant data. Of the 824 primary school (year 4) students, there were 419 boys and 405 girls, with a mean age of 109.4 months ( SD = 3.7 months). Of the 922 secondary school (year 7 and 8) students there were 463 boys and 459 girls, with a mean age of 148.1 months ( SD = 4.0 months)."
2. **Overall mAMAS descriptives (`.//sec[@id='s3']`)**: "The average mAMAS total score was 19.67 ( SD = 7.65). The average score for the Evaluation subscale was 10.48 ( SD = 4.32) and for the Learning subscale was 9.19 ( SD = 4.17)."
3. **Age-group and gender comparisons (`.//sec[@id='s3']`)**: "With a Bonferroni corrected significance level of 0.008 for six comparisons (0.05/6 = 0.008; all p -values are uncorrected), mAMAS Total scores were not significantly different in year 7 and 8 ( M = 20.02) than in year 4 [ M = 19.26; t (1744) = -2.07, p = 0.04]. mAMAS Evaluation scores were significantly higher in year 7 and 8 ( M = 10.76) than in year 4 [ M = 10.15; t (1744) = -2.95, p = 0.003]. mAMAS Learning scores were not significantly different between year 7 and 8 ( M = 9.11) and year 4 [ M = 9.26; t (1744) = -0.75, p = 0.45]. mAMAS Total scores were significantly higher in girls ( M = 21.0) than boys [ M = 18.36; t (1744) = 7.29, p < 0.001]. mAMAS Evaluation scores were significantly higher in girls ( M = 11.43) than boys [ M = 9.55; t (1744) = 9.33, p < 0.001]. mAMAS Learning scores were also significantly higher in girls ( M = 9.57) than boys [ M = 8.82; t (1744) = 3.78, p < 0.001]."
4. **Table 2 subgroup cells (`.//table-wrap[@id='T2']`)**:
   - Year 4 Female (`n = 404`): Total `M = 20.70, SD = 7.49`; Evaluation `M = 11.14, SD = 4.17`; Learning `M = 9.56, SD = 4.08`.
   - Year 4 Male (`n = 420`): Total `M = 17.88, SD = 7.87`; Evaluation `M = 9.21, SD = 4.29`; Learning `M = 8.67, SD = 4.26`.
   - Year 7 and 8 Female (`n = 459`): Total `M = 21.25, SD = 7.69`; Evaluation `M = 11.68, SD = 4.37`; Learning `M = 9.57, SD = 4.29`.
   - Year 7 and 8 Male (`n = 463`): Total `M = 18.80, SD = 7.11`; Evaluation `M = 9.85, SD = 3.98`; Learning `M = 8.95, SD = 3.98`.
5. **Two-group mAMAS CFA fit (`.//sec[@id='s3']`)**: "χ 2 = 466.95(84, N = 1746), p < 0.001. However, root mean squared error of approximation (RMSEA) was 0.072 (90% confidence interval 0.066-0.079) and comparative fit index (CFI) was 0.97."

## Deterministic Forensic Verification

Thirteen deterministic kernel checks were executed in `proof.json`. Two subgroup weighted-mean conservation checks (`chk-1` and `chk-2`) fail arithmetic conservation with verdict `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`, while eleven checks (`chk-3` through `chk-13`) reproduce cleanly (`REPRODUCED_CLEAN`):

- **Year 7 and 8 Learning subscale mean (`chk-1`, confirmed mismatch)**: Pooling the Table 2 Year 7 and 8 Female (`n = 459, M = 9.57`) and Male (`n = 463, M = 8.95`) Learning means gives `(459 * 9.57 + 463 * 8.95) / 922 = 9.25866` (`9.26` rounded to 2 decimals). The Results prose instead prints `M = 9.11` for Year 7 and 8, producing a discrepancy of `0.14866` against a maximum 2-decimal rounding bound of `0.01`.
- **Year 4 Learning subscale mean (`chk-2`, confirmed mismatch)**: Pooling the Table 2 Year 4 Female (`n = 404, M = 9.56`) and Male (`n = 420, M = 8.67`) Learning means gives `(404 * 9.56 + 420 * 8.67) / 824 = 9.10636` (`9.11` rounded to 2 decimals). The Results prose instead prints `M = 9.26` for Year 4, producing a discrepancy of `0.15364` against the `0.01` rounding bound.
- **Overall pooled descriptives (`chk-3` to `chk-5`, clean)**: Pooling all four Table 2 rows (`N = 1,746`) yields `19.662` (SD bounds `[7.6498, 7.6613]`) vs reported Total `19.67` (`SD = 7.65`); `10.476` (SD bounds `[4.3085, 4.3204]`) vs reported Evaluation `10.48` (`SD = 4.32`); and `9.187` (SD bounds `[4.1631, 4.1739]`) vs reported Learning `9.19` (`SD = 4.17`).
- **NHST group comparisons (`chk-6` to `chk-11`, clean)**: All six independent-samples `t`-tests (`df = 1,744`) match their reported two-tailed `p`-values at printed precision: `t = -2.07` (`p = 0.03860` vs `0.04`), `t = -2.95` (`p = 0.00322` vs `0.003`), `t = -0.75` (`p = 0.45336` vs `0.45`), `t = 7.29` (`p = 4.7e-13 < 0.001`), `t = 9.33` (`p = 3.1e-20 < 0.001`), and `t = 3.78` (`p = 0.000162 < 0.001`).
- **Two-group CFA fit and GRIMMER (`chk-12` and `chk-13`, clean)**: Under Mplus multi-group scaling (`G = 2`), `sqrt(2 * (466.95 - 84) / (84 * (1746 - 2))) = 0.07231`, matching reported `RMSEA = 0.072`. GRIMMER confirms the overall Total mean (`19.67`) and SD (`7.65`) are arithmetically feasible on the `[9, 45]` composite integer scale for `N = 1,746`.

Manual table inspection identified two additional descriptive discrepancies in the published text and tables:

1. **Year 4 sex count mismatch**: Methods states `419 boys and 405 girls` for the `n = 824` Year 4 group, whereas Table 2 lists `404` Female and `420` Male (`404 + 420 = 824`).
2. **Table 3 EFA column transposition**: In Table 3, the column headers read `Test anxiety | Math anxiety | Physical anxiety | Off-task behaviors | Social anxiety`, but all somatic/physiological items (e.g., `"My heart beats fast"` at `0.52`, `"My belly feels funny"` at `0.64`) appear under column 6 (`Off-task behaviors`) and all classroom behavioral items (e.g., `"I find it hard to sit still"` at `0.63`, `"I play with my pencil"` at `0.72`) appear under column 5 (`Physical anxiety`). Table 4 uses the same header order with the items aligned under their correct respective factors.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Additive subscale conservation (`Total = Evaluation + Learning`) and the sign of the reported test statistic jointly identify the exact mechanism behind `chk-1` and `chk-2`. Within every row of Table 2, `Evaluation + Learning` equals `Total` to exact two-decimal precision (`11.14 + 9.56 = 20.70`; `9.21 + 8.67 = 17.88`; `11.68 + 9.57 = 21.25`; `9.85 + 8.95 = 18.80`). In the Results prose, however, `10.15 + 9.26 = 19.41` fails to equal the reported Year 4 Total (`19.26`), and `10.76 + 9.11 = 19.87` fails to equal the reported Year 7 and 8 Total (`20.02`). Exchanging `9.11` and `9.26` restores exact additive conservation for both age groups (`10.15 + 9.11 = 19.26` and `10.76 + 9.26 = 20.02`) and matches the negative sign of `t(1744) = -0.75` (`Year 4 - Year 7/8 = 9.106 - 9.259 = -0.153`, pooled `t = -0.762`), consistent with the negative `t`-values for Total (`-2.07`) and Evaluation (`-2.95`). The published prose therefore transposes the Year 4 and Year 7/8 Learning subscale means without altering the underlying inferential test (`p = 0.45`, non-significant) or Table 2.

## Falsification Checks & Alternative Explanations

Before classifying `chk-1` and `chk-2` as confirmed arithmetic conservation errors, four alternative explanations were tested against the JATS XML record:

1. **Two-decimal rounding propagation**: Even under worst-case rounding (`+/- 0.005` per Table 2 subgroup mean), the pooled Year 7 and 8 Learning mean lies in `[9.2537, 9.2637]` and the pooled Year 4 Learning mean lies in `[9.1014, 9.1114]`. Both printed discrepancies (`0.1487` and `0.1536`) exceed the `0.01` worst-case rounding width by roughly `15x`.
2. **Differential subgroup missingness**: Methods explicitly specifies casewise deletion leaving `N = 1,746` (`824 + 922 = 1,746`), and all six `t`-tests use `df = 1,744` (`N - 2`). Moreover, the pooled overall Learning mean (`9.19`) equals `(824 * 9.1064 + 922 * 9.2587) / 1746 = 9.1868`, ruling out hidden exclusions.
3. **Impact of the 1-student Year 4 sex count discrepancy**: Replacing Table 2's Year 4 counts (`404` female, `420` male) with Methods' counts (`405` girls, `419` boys) shifts the Year 4 Learning weighted mean from `9.1064` to `9.1074` (difference `0.0010`), leaving the `9.11` vs `9.26` discrepancy unaltered. Summary-level pooled `t`-statistics under `(404, 420)` (`t = -2.065, -2.930, -0.762`) are marginally closer to the printed `t`-values (`-2.07, -2.95, -0.75`) than under `(405, 419)` (`t = -2.056, -2.919, -0.757`).
4. **Statistical significance or substantive conclusion shift**: Because `t(1744) = -0.75, p = 0.45` was already computed using the unswapped group ordering, the prose swap does not change the null hypothesis decision or the paper's psychometric validation conclusions.

## Limitations & Scope of Verdict

This audit relies solely on the canonical PMC JATS XML (`PMC5243819`) and the published summary tables and text; raw participant-level questionnaire responses, Mplus/R analysis scripts, and Supplementary Image 1 were not deposited in the cached record and were not re-executed. Summary-level GRIM and GRIMMER checks on composite 9-item (`9` to `45`), 4-item (`4` to `20`), and 5-item (`5` to `25`) mAMAS scores are granularity-saturated at `n >= 404` and cannot detect item-level distributional anomalies without raw data. For the 49-item five-factor CFA (`n = 734`, `SRMR = 0.06`, `RMSEA = 0.04`, `CFI = 0.94`), `chi2` and `df` were not printed, precluding closed-form RMSEA recomputation. The confirmed verdict reflects deterministic subgroup weighted-mean conservation errors in the Results prose (`chk-1` and `chk-2`) alongside the manual documentation of the Year 4 sex count discrepancy and the Table 3 column transposition, while all tested inferential `t`-statistics, overall pooled descriptives, and the two-group mAMAS CFA RMSEA reproduce within rounding tolerance.
