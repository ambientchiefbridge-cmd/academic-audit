# Audit Report: A randomized placebo-controlled pilot study of N-acetylcysteine in youth with autism spectrum disorder.

- Work ID: `clin-pmc4839099`
- Track: `clinical-trials`
- DOI: `10.1186/s13229-016-0088-6`
- PMCID: `PMC4839099`
- Journal: Molecular autism

## Target Work & Canonical Source Anchors

- `pmc_pmc4839099` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4839099&retmode=xml` (SHA-256: `8af5e054cc5b3ff24909fedd22f4bca49bf8b498cdf725caab6ec1fa290ed991`)
- `ctgov_nct00453180` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT00453180` (SHA-256: `2eb35471eeef57c219da8b3b4eb2ab0d16882b1fba39fc0f5ee90331d894b996`)

The target article reports a 12-week, randomized, double-blind, placebo-controlled pilot trial of oral N-acetylcysteine (NAC) in youth aged 4 to 12 years with autism spectrum disorder. The trial was run at Indiana University School of Medicine between December 2006 and November 2009. Thirty-one participants were enrolled (NAC 16, placebo 15), and 25 completed the trial (Results). The primary outcome was the CGI-I scale at weeks 4, 8, and 12.

The precheck counted four tables and zero figures in the full text, so every numerical input in this audit is a printed table cell or a printed value in the text. No values were read from figure images. The registry record for NCT00453180 lists a study start of 2007-03 and a first submission of 2007-03-27. The precheck computed a 26-day interval between these dates, below its 90-day retrospective threshold, and did not flag the registration.

## Audited Claims & Verbatim Quotes

Table 3 (CGI-I, week 4), verbatim from the JATS table: "Week 4 0.28 Response 4/15 26.7 5/14 35.7 No response 11/15 73.3 9/14 64.3".

Results, CGI-I bounds, verbatim: "no statistically significant difference between the NAC and the placebo groups at week 4 ( p > 0.60), week 8 ( p > 0.79), or week 12 ( p > 0.69) on the CGI-I primary outcome measure".

Table 1 (sex), verbatim: "Gender—male 12/16 75.0 12/15 80.0 0.11".

Table 1 (diagnosis), verbatim: "PDD-NOS 7/15 43.8 3/15 20.0 1.98".

Results (CGI-S), verbatim: "(χ 2 = 0.43, p = 0.40; NAC 46.2 %, n = 6; placebo 33.3 %, n = 4)".

Statistical analysis, verbatim: "For all types of tests, a one-tailed p value of 0.05 was used as the alpha."

The audit tests whether these printed counts, percentages, statistics, and p-values agree with one another. It does not evaluate the clinical conclusions, the multilevel models, or the oxidative-marker analyses, which cannot be recomputed from the printed summaries.

## Deterministic Forensic Verification

Five contingency checks were counted, run through `tools/desk.py`. All five are clean on the printed values they cover, so the verdict is REPRODUCED_CLEAN.

- chk-1 (contingency, Table 3 week 4): counts 4/15 and 5/14 reproduce the row totals and the percentages 26.7 and 35.7; uncorrected chi-square 0.277 matches the printed 0.28. Verdict: REPRODUCED_CLEAN.
- chk-2 (contingency, Table 3 week 8): counts 5/13 and 4/12 reproduce the totals and the percentages 38.5 and 33.3; chi-square 0.071 matches the printed 0.07. Verdict: REPRODUCED_CLEAN.
- chk-3 (contingency, Table 3 week 12): counts 6/12 and 5/11 reproduce the totals and the percentages 50.0 and 45.5. Verdict: REPRODUCED_CLEAN. This verdict covers the percentages and the text bound only; see the discrepancy list below.
- chk-4 (contingency, Table 1 sex row): counts 12/16 and 12/15 reproduce 75.0 and 80.0; chi-square 0.111 matches the printed 0.11. Verdict: REPRODUCED_CLEAN.
- chk-7 (contingency, CGI-S percentages): counts 6/13 and 4/12 reproduce 46.2 and 33.3 percent, and their uncorrected chi-square 0.427 matches the printed 0.43. Verdict: REPRODUCED_CLEAN.

Two further values were examined and not counted. The Table 1 PDD-NOS cell is printed as 7/15 with 43.8 percent; 43.8 percent is 7/16, the NAC diagnosis cells sum to 16, and Table 2 labels the NAC group n = 16, so this reads as a typing slip in one denominator. The CGI-S chi-square of 0.43 is printed with p = 0.40; the uncorrected two-sided p is 0.513, but the one-sided p of the Yates-corrected statistic (0.060) is 0.403, which reproduces the printed p. Because the paper states one-tailed testing and a corrected test reproduces the printed value, this is a reporting-convention ambiguity rather than a deterministic error. Neither value changes a significance decision at alpha 0.05.

Printed values are the table cells, percentages, and statistics quoted above. Derived values are the recomputed chi-square statistics (uncorrected Pearson, Yates-corrected, and two-sided p from the chi-square distribution with one degree of freedom), the rounding intervals, and the sums of denominators. Every derived value in this report was computed by the audit scripts from the printed counts.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Rounding bounds for the printed statistics, derived:

- Week 4 chi-square printed as 0.28 covers [0.275, 0.285). The two-sided p range is (0.593, 0.600]. The recomputed value from the counts is 0.277, p = 0.599.
- Week 8 chi-square printed as 0.07 covers [0.065, 0.075). The p range is (0.784, 0.799]. The recomputed value is 0.071, p = 0.790.
- Week 12 chi-square printed as 0.15 covers [0.145, 0.155). The p range is (0.694, 0.703]. The recomputed value from the printed counts 6/12 and 5/11 is 0.048, p = 0.827. The printed statistic is therefore not reproduced by the printed counts.
- CGI-S chi-square printed as 0.43 covers [0.425, 0.435). The p range is (0.510, 0.515]. A printed p of 0.40 covers [0.395, 0.405) and would require a chi-square between 0.693 and 0.724.

Sensitivity of the uncounted CGI-S p-value: the recomputed uncorrected chi-square from the counts 6/13 and 4/12 is 0.427, consistent with the printed 0.43. The Yates-corrected value is 0.060, with two-sided p 0.806 and one-sided p 0.403. The one-sided p of the Yates-corrected statistic reproduces the printed 0.40, but the printed chi-square is the uncorrected value. The printed statistic and printed p therefore appear to come from different conventions (uncorrected statistic, Yates-corrected one-sided p), which the paper does not state. Two alternative week-12 denominator pairs tested for the printed 0.15 (6/13 against 5/12, p 0.821; 6/13 against 6/12, p 0.848) did not reproduce it either.

For the uncounted PDD-NOS cell, the counterfactual value is 7/16 = 43.75 percent, which rounds to the printed 43.8. The NAC diagnosis cells in the same table sum to 16 (7 + 2 + 7).

## Falsification Checks & Alternative Explanations

- PDD-NOS cell (not counted). Table footnotes were checked: the Table 1 footnote contains no missing-data statement. The Results text states that "At baseline, data for all 31 enrolled subjects was employed in the analysis," so Table 1 has no baseline missing data and the NAC denominator should be 16. The most plausible explanation is a typographical error in the denominator of one cell, not a change in the number of participants, so no finding is asserted.
- CGI-S p-value (not counted). The model was checked: the chi-square tests are unadjusted, and the Methods state "We did not correct for multiple comparisons given the pilot nature of the work." Tailedness was checked against the paper's own statements. The Methods state a one-tailed alpha for all tests, while the Table 1 footnote reads "Two-tailed significance" and the Table 3 footnote reads "One-tailed significance." Neither the one-sided nor the two-sided p of the printed 0.43 equals 0.40. The alternative explanation that the printed p came from a Yates-corrected one-sided test reproduces 0.40; with the paper's stated one-tailed alpha and no named correction, this ambiguity cannot be resolved from the text, so no finding is asserted.
- Discrepancies seen but not counted as checks:
  1. Table 3 week 12: the printed chi-square 0.15 is not reproduced by the printed counts (0.048), and the footnote range ".60 to .79" excludes the recomputed p of 0.827.
  2. Table 3 week 12 denominators (12 and 11, sum 23) differ from the 25 completers in Results and from the CGI-S denominators (13 and 12, sum 25).
  3. Table 1 race row: the printed chi-square 1.01 differs from the recomputed uncorrected value 1.10 (p 0.294). Several expected cell counts are below five, so the asymptotic statistic is not expected to be exact. Not counted.
  4. The printed tests use inconsistent tailedness labels (see the CGI-S item above).
  5. The age t-test (t = 0.59, df = 29, recomputed two-sided p 0.560) is consistent with the footnote range ".56 to .94", but no individual p is printed, so no check was run.
  6. The week-4 bound "p > 0.60" is met only within rounding (recomputed p 0.599).

## Limitations & Scope of Verdict

The audit used only the printed JATS full text, the printed tables, and the registry record. No supplementary files, raw data, or statistical code were available in the cache. The multilevel models in Table 4 (Mplus, cross-level interactions, z tests, Cohen's d values) and the oxidative-marker analyses cannot be recomputed from the printed summary statistics, and they were not checked. The age t-test and the race chi-square were not counted as checks.

The verdict is REPRODUCED_CLEAN on five contingency checks. Two printed-value discrepancies (the PDD-NOS denominator and the CGI-S p-value) and the side discrepancies listed above are reported but not counted, because each has a plausible benign explanation. None changes a reported significance decision at alpha 0.05. The clean checks cover printed percentages and totals, and they do not verify the printed Table 3 chi-square statistics: the week 4 and week 8 values reproduce from the printed counts, but the week 12 value does not, as described above. The scope is limited to internal arithmetic consistency of the printed values; this audit makes no finding about the clinical effect, the trial conduct, or the authors' intent.
