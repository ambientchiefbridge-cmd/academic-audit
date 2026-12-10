# Audit Report: Improving graduate education to support a branching career pipeline: recommendations based on a survey of doctoral students in the basic biomedical sciences

- Work ID: `educ-pmc3164563`
- Track: `education-policy`
- DOI: `10.1187/cbe.11-02-0013`
- PMCID: `PMC3164563`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc3164563` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3164563&retmode=xml` (SHA-256: `9488ee685741fd4f753db2210027de256ebaa25e22977010690e7fe092a4bc78`)

This audit evaluates Fuhrmann, Halme, O'Sullivan, and Lindstaedt (2011), a cross-sectional survey study of doctoral students in the basic biomedical sciences at the University of California, San Francisco (UCSF), published in *CBE—Life Sciences Education* (DOI: `10.1187/cbe.11-02-0013`, PMCID: `PMC3164563`, received February 14, 2011, accepted May 24, 2011, handling editor Vivian Siegel). In spring 2008, the authors invited all 753 enrolled basic biomedical sciences PhD students at UCSF and received 469 responses (62.3% overall response rate), including 449 respondents who reported their year in graduate school (164 in Years 1–2 and 285 in Year 3 or higher) and 20 who did not report their year. The audit relies exclusively on the canonical PubMed Central JATS XML record (`pmc_pmc3164563`), anchored via `python tools/desk.py quote educ-pmc3164563`.

## Audited Claims & Verbatim Quotes

We audited four quantitative claim groups across Table 1, Table 2, Footnote 3, and the Results narrative:

1. **Survey response demographics (Table 1):**
   > "Four hundred sixty-nine students responded, corresponding to 62.3% of all basic biomedical science graduate students at UCSF (Table 1"
   > "Responded Year 1 138 84 60.9 2 121 80 66.1 3 142 88 62.0 4 105 69 65.7 5 114 58 50.9 6 78 49 62.8 7 or higher 55 21 38.2 Unreported 20"

2. **Career-choice shifts by graduate training stage (Table 2):**
   > "p Value a Research career 81.0 80.0 65.9 66.7 67.2 65.7 0.067 80.5 132 66.3 189 0.001"
   > "Non-research career 17.9 20.0 34.1 33.3 31.0 34.3 0.051 18.9 31 33.3 95 0.001"
   > "PI at a research-intensive institution 41.7 35.0 25.0 23.2 22.4 25.7 0.047 38.4 63 24.2 69 0.001"
   > "Other non-research careers b 14.3 15.0 29.5 23.2 22.4 25.7 0.12 14.6 24 25.6 73 0.006"

3. **Gender difference in academic PI preference (Results text and Table 1):**
   > "significant difference, however, in interest for becoming a PI at a research-intensive institution (21.3% of women would choose this path, compared with 39.5% of men, p < 0.001)."
   > "Gender Female 368 249 67.7 Male 385 205 53.2 Unreported 15"

4. **Multi-select career categories selected (Footnote 3):**
   > "On average, students chose 3.9 ± 1.9 careers from the 16 possible categories ( n = 468)."

## Deterministic Forensic Verification

Nine deterministic kernel checks in [proof.json](proof.json) verified internal arithmetic, contingency margins, chi-square p-values, and discrete moment feasibility, all returning `REPRODUCED_CLEAN`:

- `chk_table1_year_margins` (`contingency`): Verified that the seven enrolled year cohorts sum exactly to 753, the seven year-classified respondent rows sum to 449 (449 + 20 unreported = 469, or 469/753 = 62.28%, reported 62.3%), and every year-cohort response percentage matches `responded / enrolled` to 0.1 percentage points.
- `chk_table2_research_early_late` (`contingency`): For Table 2 Row 1 comparing Years 1–2 (`132/164 = 80.49%`, reported `80.5%`) against Year 3+ (`189/285 = 66.32%`, reported `66.3%`), uncorrected Pearson chi-square equals `10.2585` (`p = 0.00136`), matching the reported `p = 0.001`.
- `chk_table2_nonresearch_early_late` (`contingency`): For Table 2 Row 2 (`31/164 = 18.90%` vs `95/285 = 33.33%`), Pearson chi-square equals `10.7386` (`p = 0.00105`) and two-sided Fisher exact `p = 0.00105`, matching reported `p = 0.001`.
- `chk_table2_pi_ri_early_late` (`contingency`): For Table 2 Row 3 (`63/164 = 38.41%` vs `69/285 = 24.21%`), Pearson chi-square equals `10.1188` (`p = 0.00147`), matching reported `p = 0.001`.
- `chk_table2_pi_ri_by_year` (`contingency`): Across all six individual graduate-year cohorts (`n = 84, 80, 88, 69, 58, 70`), the integer counts recovered from reported percentages (`[35, 28, 22, 16, 13, 18]`) sum to `132 = 63 + 69`, reproduce every cohort percentage to 0.1 percentage points, and yield `chi2(5) = 11.2239`, `p = 0.0471`, matching reported `p = 0.047`.
- `chk_table2_other_nonresearch_early_late` (`contingency`): For Table 2 Row 7 (`24/164 = 14.63%` vs `73/285 = 25.61%`), Pearson chi-square equals `7.4100` (`p = 0.00648`), matching reported `p = 0.006`.
- `chk_gender_pi_research_intensive` (`contingency`): Combining Table 1 gender respondent counts (`249` women, `205` men) with the reported percentages (`21.3%` and `39.5%`) gives exact integer counts of `53/249` (`21.29%`) and `81/205` (`39.51%`), yielding `chi2(1) = 17.9551`, `p = 0.000023`, consistent with `p < 0.001`.
- `chk_footnote3_grim` (`grim`) and `chk_footnote3_grimmer` (`grimmer`): For `n = 468` respondents choosing among 16 categories, mean `3.9` (integer sum `1,825`, `1825/468 = 3.8996`) and standard deviation `1.9` satisfy both GRIM granularity and GRIMMER sum-of-squares parity invariants.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across Table 2, every reported p-value aligns specifically with an uncorrected Pearson chi-square test rather than Yates's continuity-corrected chi-square or two-sided Fisher's exact test. For example, in `chk_table2_pi_ri_early_late`, uncorrected Pearson chi-square yields `p = 0.00147` (rounding to `0.001` at three decimals), whereas Yates's correction gives `p = 0.00211` and Fisher's exact test gives `p = 0.00177` (both rounding to `0.002`). Similarly, for `chk_table2_other_nonresearch_early_late`, uncorrected chi-square gives `p = 0.00648` (`0.006`) and Fisher's exact test gives `p = 0.00634` (`0.006`), while Yates's correction yields `p = 0.00924`. In all cases, differences across test variants stay within `0.003` and preserve every significance decision at `alpha = 0.05`.

We also checked whether the Table 2 six-year totals reconcile with the grouped Year 1–2 and Year 3+ totals. In Table 1, Year 6 has 49 respondents and Year 7 or higher has 21 respondents; their sum (`49 + 21 = 70`) matches the Table 2 `>Year 6 and higher` column (`n = 70`). Across all seven Table 2 rows, the recovered integer counts for Years 1 and 2 sum exactly to the printed `Year 1 and 2` counts (`132, 31, 63, 26, 43, 6, 24`), and the recovered counts for Years 3 through 6+ sum exactly to the printed `Year 3+` counts (`189, 95, 69, 45, 75, 20, 73`).

## Falsification Checks & Alternative Explanations

We tested potential alternative explanations and minor notation ambiguities before finalizing the clean verdict:

1. **Column-sum gaps in Table 2:** Table 2 footnote `b` states that columns may not add to 100% because respondents selecting "other science-related careers" were excluded from the bottom half. Arithmetic confirms this explanation: in `Year 1 and 2` (`n = 164`), Research (`132`) plus Non-research (`31`) equals `163` (`1` excluded/missing), and in `Year 3+` (`n = 285`), `189 + 95 = 284` (`1` excluded/missing). Research subcategories sum identically to the broad Research counts (`63+26+43 = 132`; `69+45+75 = 189`), while Non-research subcategories leave 1 and 2 excluded responses (`6+24 = 30` vs `31`; `20+73 = 93` vs `95`).
2. **Prose summary vs. grouped p-value pairing:** One sentence in the Results section describes the drop from second to third year as `from 80.0 to 65.9% (p = 0.001; Figure 2A and Table 2)`. Here `80.0%` and `65.9%` are the Year 2 and Year 3 point estimates, whereas `p = 0.001` in Table 2 tests grouped Years 1–2 (`80.5%`) against Year 3+ (`66.3%`). Even if restricted to Year 2 (`64/80`) versus Year 3 (`58/88`) alone, Pearson chi-square gives `4.184` (`p = 0.041`), which remains below `0.05`. Because Table 2 itself labels `p = 0.001` accurately under the `Year 1 and 2` versus `Year 3+` column, this is an informal narrative shorthand rather than a statistical error.
3. **Denominator variation in text percentages:** Multi-select percentages in the text use `n = 468` (matching Footnote 3), whereas single-choice percentages use `n = 469` or `n = 461` for confidence items (`73 + 135 + 253 = 461`). All tested ratios match their respective item denominators.

## Limitations & Scope of Verdict

This audit covers only the canonical JATS XML article text, Table 1, Table 2, and Footnote 3. Four PDF supplemental files (`CombinedSupMats1.pdf` through `CombinedSupMats4.pdf`) referenced in the XML were not downloaded or parsed, and individual respondent-level survey microdata were not deposited, precluding raw-data re-execution. Figures 1 through 3 were checked against their captions and Table 2 numerical labels rather than pixel-digitized. Within the audited statistical and tabular layers, all tested margins, percentages, chi-square p-values, and discrete count moments reproduce cleanly with no arithmetic or statistical contradictions.
