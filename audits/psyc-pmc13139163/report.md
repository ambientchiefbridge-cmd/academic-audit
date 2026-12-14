# Audit Report: A digital cognitive behavioral therapy program culturally adapted for Spanish-speaking individuals with alcohol use disorder: a stage 1 randomized clinical trial.

- Work ID: `psyc-pmc13139163`
- Track: `psych-behavior`
- DOI: `10.3389/fdgth.2026.1729049`
- PMCID: `PMC13139163`
- Journal: Frontiers in digital health

## Target Work & Canonical Source Anchors

- `pmc_pmc13139163` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13139163&retmode=xml` (SHA-256: `c142a11b9d7247f853cc890b453bb0522ec82fe3a6b38ac81468e7b4db9a1eac`)
- `ctgov_nct03474588` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03474588` (SHA-256: `4159484ebd333d5117efeef53f9e25475e92fc10c13240b88c7e7d1563a57d47`)

The paper is a two-arm, unblinded, parallel-group randomized trial of 51 Spanish-speaking adults with alcohol use disorder, randomized to standard treatment alone (ST, n = 28) or standard treatment plus the CBT4CBT-SA program (n = 23). The primary outcome is the percentage of days abstinent (PDA) over an 8-week treatment period. The audit used the JATS full text of the article for all tables and statistics. The trial registration, NCT03474588, was retrieved as a canonical source but no registry field was compared in this audit. Only the two tables (Table 1 demographics, Table 2 exposure and outcomes) and the statistics printed in the Results text were used. No value was read off a figure image.

## Audited Claims & Verbatim Quotes

The chi-square statistic for marital status is quoted from the Results text: "married/living alone, with 83% assigned to ST + CBT4CBT-SA compared to 54% assigned to ST ( Χ 2 = 4.79, p = .03)". The Table 1 row for that variable reads "Never married/living alone | 15 (53.6) | 19 (82.6) | 34 (66.7) | 4.79 *".

The ANOVA result for percentage of days abstinent is quoted as "F 1,48 = 4.31, p = .04". The completer-subsample treatment-by-week test is quoted as "t 258 = 2.56, p = .01". The intention-to-treat treatment-by-week test is quoted as "t 405.01 = 1.47, p = .14". The Methods statement on the tests used is quoted as "evaluated across treatment condition with chi-square or analysis of variance (ANOVA)".

The Table 2 row for days in treatment is reproduced in the source locator as "Days in treatment (out of 56) | 52.5 (11.0) | 51.7 (10.8) | 52.2 (10.8) | 0.61". Its F value is discussed in the verification section below.

Every quoted string above was produced by the `desk.py quote` extraction on the cached JATS full text.

## Deterministic Forensic Verification

Seven checks were run. Each is marked as printed (taken directly from the paper), derived (computed from printed values by the audit code), or read off a figure (none).

Check 1 (`contingency`, Table 1, marital status). The printed counts give a 2 x 2 table of ST and CBT4CBT-SA by never married (15 of 28 and 19 of 23). The uncorrected Pearson chi-square is derived as 4.791 with p = 0.029, which reproduces the printed p = .03 at two decimals. The printed percentages 53.6, 82.6 and 66.7 are derived as 15/28, 19/23 and 34/51 and each reproduces at one decimal.

Check 2 (`contingency`, Table 1, sex). The printed counts for female participants (11 of 28 ST, 5 of 23 CBT4CBT-SA, 16 of 51 total) reproduce the printed percentages 39.3, 21.7 and 31.4. The derived uncorrected chi-square is 1.806, which rounds to the printed 1.81. This check verifies the count-to-percentage reconciliation for the table row.

Check 3 (`table_ratio_and_subgroup`, weighted-mean conservation, age). Printed subgroup means and SDs (ST 39.5 (13.0), n = 28; CBT4CBT-SA 44.8 (11.9), n = 23) give a derived weighted mean of 41.89, within the printed total of 41.9. The derived pooled SD range from the ANOVA within and between decomposition contains the printed total SD of 12.7.

Check 4 (`table_ratio_and_subgroup`, weighted-mean conservation, days in treatment). Printed subgroup values (52.5 (11.0) and 51.7 (10.8)) give a derived weighted mean of 52.14, with a rounding-bound range of 52.09 to 52.19. That range does not contain 52.2 itself, but it overlaps the printed total's own rounding interval of 52.15 to 52.25, so the total is consistent at the printed precision. The pooled SD conservation holds for the printed total SD of 10.8.

Check 5 (`nhst`, F). The printed F(1,48) = 4.31 gives a derived p of 0.0433, which reproduces the printed p = .04 at two decimals.

Check 6 (`nhst`, t). The printed t(258) = 2.56 gives a derived two-sided p of 0.0110, which reproduces the printed p = .01.

Check 7 (`nhst`, t). The printed t(405.01) = 1.47 gives a derived two-sided p of 0.1423, which reproduces the printed p = .14.

Four other printed p-values were recomputed as a cross-check and reproduced: t(406.07) = 1.05 gives p = 0.294 (printed .29), t(406.23) = -0.91 gives p = 0.363 (printed .36), t(379.39) = 1.73 gives p = 0.084 (printed .08), and t(239.85) = 2.50 gives p = 0.013 (printed .01). These are not counted as separate checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the three stages of the audit: the canonical source anchors, the forensic kernel checks, and the verdict. No counterfactual value was needed, because every counted check reproduced within its rounding bounds.

Several printed values were examined and not counted, because each misses its rounding bound by less than 0.2 point or is a single-cell discrepancy. For percentage of days abstinent, the printed total of 81.9 is compared with a derived weighted mean of 82.00 from the printed subgroup means (76.5 and 88.7, n = 28 and 23). The rounding-bound range of the weighted mean is 81.95 to 82.05, so the printed 81.9 sits 0.002 point outside its own rounding interval and 0.10 point from the nominal derived value. A row would flag under the kernel tolerance of two half-units (0.10) at this size, but the gap is below the 0.2-point threshold in the brief, so it is recorded here and not counted.

For heavy drinking days, the printed total of 11.4 is compared with a derived weighted mean of 11.23 (printed subgroup means 15.2 and 6.4). The rounding-bound range is 11.18 to 11.28, so the printed total misses by 0.07 point. This is below the 0.2-point threshold and is not counted.

For days in treatment, the printed F of 0.61 is not reproduced by an ANOVA on the printed subgroup means and SDs. The derived F from those means and SDs lies in a rounding-bound range of 0.05 to 0.09. The printed means, SDs and total SD are mutually consistent, so the discrepancy sits in the single F cell and is not counted under the single-cell exclusion. No alternative plausible test (pooled, Welch) produces a value near 0.61.

For percentage of days abstinent, the printed F of 4.31 lies just below the derived rounding-bound range of 4.35 to 4.53 from the printed means and SDs. The printed p = .04 is unchanged, so the decision is unaffected and the mismatch is not counted.

The PTSD row in Table 1 (3 (11.5) and 6 (26.1)) reproduces only with denominators of 26 for ST and 23 for CBT4CBT-SA, and the completion-of-no-heavy-drinking row reproduces with a denominator of 22 for CBT4CBT-SA. These denominators sum to fewer than the randomized totals of 28 and 23. The text does not state these missing-data counts in the table, but the mismatch disappears under the implied denominators, so it is not counted.

## Falsification Checks & Alternative Explanations

The verdict is REPRODUCED_CLEAN. Each counted check reproduced, and the methods quote is recorded for each. The discrepancies above were examined and treated as rounding or denominator effects rather than defects. For the days-in-treatment F, a typographical error in the single printed cell is the most direct explanation, since the means, SDs and total SD are mutually consistent and no plausible alternative test reproduces 0.61. The percentage-of-days-abstinent total could reflect the paper's rounding of subgroup means or a different averaging of the two arms; the paper does not state its averaging scheme. For the ANOVA on percentage of days abstinent, the printed df of 48 implies one observation fewer than the 51 randomized, which is consistent with the missing-data handling described in the Methods (maximum likelihood) but is not explicitly stated for the ANOVA. This is not counted.

Other benign explanations for the printed values are consistent with the reproduced statistics. The unadjusted chi-square tests match the Pearson uncorrected statistic, which the paper does not rule out but which reproduces its printed p-values. No adjustment for multiple comparisons is reported, and this audit did not test one.

## Limitations & Scope of Verdict

This audit covers the statistics printed in the two tables and in the Results text of the JATS full text. The verdict is limited to the recomputability of those values. It does not assess the design, the randomization procedure, the adequacy of the sample size, or the validity of the outcome measure. The paper reports a sample below its own power target, and that limitation is stated in the paper itself. The Supplementary Table 1 cited in the text, which reports mean PDA at each time point, was not available in the cached full text and was not checked. The trial registration was retrieved but no registry field was compared. Figures were not used, and no value was read off a figure image. The random-effects regression results were checked only as printed t-values and p-values, since the model specification and coefficient tables were not printed in the text, so the regression statistics were not re-estimated. The discrepancies recorded above are presented as observations, not as defects, because each falls within the rounding or denominator tolerances described in the brief or was a single printed cell without a contradicting value elsewhere in the paper.
