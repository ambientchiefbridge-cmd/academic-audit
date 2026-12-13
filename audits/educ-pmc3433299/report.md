# Audit Report: The benefits of multi-year research experiences: differences in novice and experienced students' reported gains from undergraduate research

- Work ID: `educ-pmc3433299`
- Track: `education-policy`
- DOI: `10.1187/cbe.11-11-0098`
- PMCID: `PMC3433299`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc3433299` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3433299&retmode=xml` (SHA-256: `8d541848d7b714b8e4db6183fd24c1dd3c0f10df2f2866872590e8bb81f8bd09`)

This mixed-methods study by Heather Thiry, Timothy J. Weston, Sandra L. Laursen, and Anne-Barrie Hunter examines cognitive, personal, and scientific-identity outcomes among undergraduate researchers across four programs at two research-extensive U.S. universities. Out of 110 invited students, 73 students (reported response rate 67%; exact 73/110 = 66.4%) completed both a semi-structured interview and the 4-point Likert Undergraduate Research Student Self-Assessment (URSSA) survey, split into 29 novice researchers (40%) and 44 experienced researchers (60%). The paper was received November 10, 2011, revised April 3, 2012, accepted April 9, 2012, and published in Fall 2012 (151-day editorial turnaround) under monitoring editor Mary Lee S. Ledbetter, with funding acknowledged from the Howard Hughes Medical Institute and the National Science Foundation.

## Audited Claims & Verbatim Quotes

All claims below were extracted verbatim from the cached PMC JATS XML via `python tools/desk.py quote educ-pmc3433299`:

1. Becoming a Scientist/Professional chi-square test (`.//body`):
   > "multi-year research experience on the Becoming a Scientist/Professional scale, χ 2 (2, N = 71) = 29.027, p = 0.034. Table 10 presents the means and SDs of the individual items on the Becoming a"
2. Thinking and Working Like a Scientist two-way ANOVA (`.//body`):
   > "for prior research experience ( F (1,65) = 0.396, p = 0.532) or year in school ( F (1,65) = 2.507, p = 0.089). Additionally, there was no significant interaction between the effects of prior"
3. Personal/Professional Gains two-way ANOVA (`.//body`):
   > "There was a marginally significant main effect for prior research experience ( F (1, 63) = 3.583, p = 0.063), a nonsignificant main effect for year in school ( F (1, 63) = 0.525, p = 0.594),"
4. Demographic percentages in prose vs. Table 3 counts (`.//body` and `.//table-wrap[@id='T3']`):
   > "Women comprised 48% of the sample, and students from underrepresented minority groups comprised 36% of the sample: 23% were African American, 12% were Hispanic, and 1% were multi-racial. The remaining students were Caucasian (47%) and Asian/Pacific Islander or Asian American (17%)."
   > "Table 3. Demographic distribution of students by UR program a ... Total ( n = 73) Year in school Sophomore 2 2 4 9 17 Junior 4 5 3 12 24 Senior 3 9 6 14 32 Gender Female 8 8 7 16 39 Male 1 8 6 19 34 Race/ethnicity Asian/Pacific Islander 2 3 1 3 9 African American 0 0 4 8 12 Caucasian 6 13 1 22 42 Hispanic 1 0 7 2 10"
5. Becoming a Scientist/Professional item and disaggregated scale statistics (`.//table-wrap[@id='T10']` and `.//table-wrap[@id='T11']`):
   > "Ability to work independently 2.86 0.97 3.46 0.69 3.31 0.80 ... a Novice students: n = 29; experienced students: n = 44. Overall scale mean = 3.42; overall SD = 0.71."
   > "although there was also a moderate representation of third- and fourth-year novice students (nine in each year). The sample was divided between novice researchers (40%) and experienced researchers (60%)."
6. Clean control benchmarks in text and Table 2 (`.//body` and `.//table-wrap[@id='T2']`):
   > "There was a significant main effect for prior research experience ( F (1, 64) = 8.587, p = 0.005)."
   > "research experience on the Thinking and Working Like a Scientist scale, χ 2 (2, N = 70) = 8.30, p = 0.016."
   > "Cronbach's alpha coefficient (α) Thinking and Working Like a Scientist: Applying Knowledge to Research Work 9 ... 0.92"

## Deterministic Forensic Verification

Running the deterministic verification kernels against `proof.json` confirms seven reporting and arithmetic discrepancies alongside four verified clean control checks:

| Check ID | Kernel | Reported Values | Recomputed Output | Verdict Code |
| --- | --- | --- | --- | --- |
| `chk-1` | `nhst` | chi2(2, N=71) = 29.027, p = 0.034 | exact p = 0.00000050 (delta = 0.03400) | `MINOR_NHST_DRIFT` |
| `chk-2` | `nhst` | F(1, 65) = 2.507, p = 0.089 | exact p = 0.11820 (delta = 0.02920) | `MINOR_NHST_DRIFT` |
| `chk-3` | `nhst` | F(1, 63) = 0.525, p = 0.594 | exact p = 0.47140 (delta = 0.12260) | `MINOR_NHST_DRIFT` |
| `chk-4` | `contingency` | Table 3 Female = 39/73 vs. 48% | exact = 53.42% (delta = 5.42 pp) | `CONTINGENCY_MARGIN_IMPOSSIBILITY` |
| `chk-5` | `contingency` | Table 3 Race [9,12,42,10]/73 vs. [17,23,47,12]% | exact = [12.33, 16.44, 57.53, 13.70]% | `CONTINGENCY_MARGIN_IMPOSSIBILITY` |
| `chk-6` | `table_ratio_and_subgroup` | Table 11 6 cells vs. mean 3.42, SD 0.71 | pooled = 3.281, SD [0.768, 0.781] | `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY` |
| `chk-7` | `table_ratio_and_subgroup` | Table 10 item 1 (2.86, 3.46) vs. 3.31, SD 0.80 | pooled = 3.222, SD [0.853, 0.865] | `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY` |
| `chk-8` | `nhst` | F(1, 64) = 8.587, p = 0.005 | exact p = 0.004689 | `REPRODUCED_CLEAN` |
| `chk-9` | `nhst` | chi2(2, N=70) = 8.30, p = 0.016 | exact p = 0.015764 | `REPRODUCED_CLEAN` |
| `chk-10` | `nhst` | F(1, 63) = 3.583, p = 0.063 | exact p = 0.062969 | `REPRODUCED_CLEAN` |
| `chk-11` | `clinical_psych_algebra` | Table 2 k = 9, alpha = 0.92 | valid bounds (implied r = 0.561) | `REPRODUCED_CLEAN` |

Other reported ANOVA terms (`F(1,65) = 0.396, p = 0.532`; `F(2,65) = 0.284, p = 0.754`; `F(2,63) = 0.229, p = 0.796`; `F(2,64) = 0.540, p = 0.585`) and qualitative interview counts in Tables 6, 9, and 12 also match their denominators, except that main text states 66% of experienced students reported gains in data analysis and interpretation whereas Table 6 lists 28 of 44 (64%).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each discrepancy exhibits a specific numerical counterfactual that clarifies its probable origin without altering the qualitative direction of the primary research-experience effect:

1. **NHST degrees-of-freedom mismatches (`chk-1`, `chk-2`, `chk-3`)**: In both two-way ANOVAs, `year in school` has three levels (sophomore, junior, senior), which requires numerator `df1 = 2`. Substituting `df1 = 2` reproduces the printed p-values almost identically: `F(2, 65) = 2.507` gives `p = 0.08937` (printed `0.089`), and `F(2, 63) = 0.525` gives `p = 0.59412` (printed `0.594`). Thus `df1 = 1` in those two parentheses is consistent with a typographical copy of the 1-df `prior research experience` factor. Similarly, for `chi2 = 29.027` (`chk-1`), exact `p = 0.03428` occurs at `df = 17` (a 2 x 18 contingency table of unbinned 4-item scale averages across novice and experienced groups), whereas `df = 2` matches a 3-bin table and would require `chi2 = 6.763` to yield `p = 0.034`.
2. **Demographic narrative vs. Table 3 (`chk-4`, `chk-5`)**: In Table 3, row counts across Programs 1-4 sum to `73` (`39` female, `34` male; `9` Asian/Pacific Islander, `12` African American, `42` Caucasian, `10` Hispanic, `0` multi-racial). The narrative percentages (`48%` women; `23%` African American, `12%` Hispanic, `1%` multi-racial, `47%` Caucasian, `17%` Asian) cannot arise from any subset of `n = 73` matching Table 3. Those prose percentages instead resemble proportions of the `110` invited students (`53/110 = 48.2%`, `25/110 = 22.7%`, `13/110 = 11.8%`, `1/110 = 0.9%`, `52/110 = 47.3%`, `19/110 = 17.3%`), although the text explicitly states they describe the `n = 73` matched sample.
3. **Systematic overweighting of experienced students in overall means (`chk-6`, `chk-7`)**: In Table 11, combining Table 3 class-rank totals (`17` sophomores, `24` juniors, `32` seniors), table footnote totals (`29` novices, `44` experienced), and the text statement of nine novices each in junior and senior years uniquely specifies the six cell sizes `(11, 6, 9, 15, 9, 23)`. Their weighted mean is `3.281` (SD `[0.768, 0.781]`), compared with `3.42` (SD `0.71`) reported in the footnote. Even if cell counts are freed over all integer allocations satisfying Table 3 bounds, `n_nov <= 29`, `n_exp <= 44`, and `N >= 69` (matching ANOVA `df2 = 64 -> N = 70`), the maximum mathematically achievable pooled mean is `3.3397` (`3.3326` at `N = 70`), strictly below `3.42`. The same pattern affects Table 8 (`3.146` vs. `3.23`; unrestricted max `3.203`) and all 19 item rows across Tables 4, 7, and 10, where `All students` item means imply a 68%-85% (typically ~77%) weight on experienced students rather than `44/73 = 60.3%`.

## Falsification Checks & Alternative Explanations

Before finalizing each defect classification, we tested benign explanations across the full text and tables:

- **One-tailed vs. two-tailed tests and multiple-testing adjustments**: ANOVA F-tests and Pearson chi-square tests are inherently upper-tail tests of the test statistic, and the paper reports unadjusted p-values from SPSS (`p = 0.532`, `0.089`, `0.754`, `0.063`, `0.594`, `0.796`, `0.005`, `0.585`). Dividing or multiplying by 2 does not reconcile `chi2(2) = 29.027` (`p = 4.98e-7`) with `0.034`, nor `F(1, 65) = 2.507` (`0.1182`) with `0.089`.
- **Item-level N/A missingness**: Methods notes that URSSA items included an "N/A" option, and ANOVA error degrees of freedom (`65`, `63`, `64` for 2 x 3 designs) imply `N = 71`, `69`, and `70` rather than `73`. However, exhaustive integer optimization proved that missing up to 4 respondents cannot raise Table 11's pooled mean above `3.340` or Table 8's above `3.203`, and reproducing Table 10 item means with `n_exp = 44` would require `n_nov` around `11-15` (`N = 55-59`), contradicting `chi2(2, N = 71)` and `F(1, 64)`.
- **Undisclosed larger survey cohort in `All students` column**: If the `All students` column and overall scale means included non-interviewed survey respondents beyond the 73 matched participants, that would explain higher totals only if virtually all extra respondents were experienced students, and it remains undisclosed against the Methods statement that all reported data come from the 73 matched respondents and the table footnotes stating `n = 29` and `n = 44`.
- **Rounding tolerance and SPSS precision**: Every check enforced +/- 0.5 ULP bounds for both means and SDs (`max_rounding_gap = 0.01` for means, pooled ANOVA within-plus-between bounds for SDs) and half-ULP bounds for p-values. Observed gaps (`0.088` to `0.139` on means; `0.029` to `0.123` on p-values) exceed rounding precision by an order of magnitude.

## Limitations & Scope of Verdict

This audit relies solely on the canonical PMC JATS XML full text; raw SPSS microdata, interview transcripts, and non-interviewed survey responses from the 110 invited students are not publicly deposited. Consequently, we cannot determine whether the `All students` means in Tables 4, 5, 7, 8, 10, and 11 arose from including unstated non-interviewed survey participants, an aggregation formula error, or subgroup misclassification, nor can we independently verify the unprinted cell sizes in the 2 x 3 ANOVAs or re-run Tukey post hoc contrasts (`p = 0.038` and `p = 0.026` following a nonsignificant `p = 0.089` omnibus factor). All conclusions are strictly confined to internal mathematical, degrees-of-freedom, and demographic consistency of the published document.
