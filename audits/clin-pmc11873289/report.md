# Audit Report: Lack of association between pretreatment glutamate/GABA and major depressive disorder treatment response.

- Work ID: `clin-pmc11873289`
- Track: `clinical-trials`
- DOI: `10.1038/s41398-025-03292-9`
- PMCID: `PMC11873289`
- Journal: Translational psychiatry

## Target Work & Canonical Source Anchors

- `pmc_pmc11873289` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11873289&retmode=xml` (SHA-256: `1c9e5c71d89d63a11fb153ef5f0f2c4004309ab6ec53cd832117dfefa7006231`)
- `ctgov_nct02623205` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02623205` (SHA-256: `9dc4cf9f716825cabbad782a5e891f451df789b6c8e727db3dd19b3fa8aa0e06`)

The target study is a 1H-MRS study of pretreatment GABA, Glx and Glx/GABA in the medial frontal cortex of adults with major depressive disorder, followed by an eight-week double-blind randomized comparison of escitalopram and placebo. The paper reports 85 participants enrolled (Methods), 73 in the primary analyses, and 74 in the exploratory days-to-response analysis. The registry record for NCT02623205 lists an actual enrollment of 85, a primary outcome of change in the 17-item Hamilton Depression Rating Scale at eight weeks, and a completion date of 2020-03. The full-text JATS XML was parsed for prose, Table 2 and table footnotes. No supplementary file is listed in the retrieved record. The CONSORT diagram (Figure 1) and the regression figures (Figures 3 to 5) were not retrieved as images, so values printed only in those figures were not examined.

## Audited Claims & Verbatim Quotes

The audited claims were the counts and percentages in Table 2 (sex, lifetime antidepressant trials, and the other categorical rows), the chi-square p values printed for those rows, and the three primary odds ratios in the remission analysis. Each quote was taken from the cached full-text XML with the verification tool. The Table 2 quote for the lifetime trials row reads, in part, "Number of antidepressant trials, lifetime, N (%, n = unknowns) 0.50 0.69 None 15 (62.5, unk = 1) 24 (52.2, unk = 2) 26 (54.2, unk = 3) 13 (56.5) 1 4 (16.7, unk1) 7 (15.2, unk = 2) 8 (16.7, unk = 3) 3 (13.00) ≥2 5 (20.8, unk = 1) 15 (32.6, unk = 2) 14 (29.2, unk = 3) 7 (30.4)". The footnote reads, in part, "In parentheses are standard deviation (SD) or percentage of each variable, calculated as number of occurrence/totals with known data. ukn = number of participants for which this variable is not recorded". The odds-ratio sentence reads "pretreatment GABA (odds ratio [OR] = 1.06, 95% confidence interval [CI]: 0.48–2.34, p-value = 0.88)", with the Glx and Glx/GABA values in the same sentence.

## Deterministic Forensic Verification

Eight checks were sealed. Three are findings and five reproduce.

- `chk_1_nonresp_trials_percentage` (contingency, FINDING): the non-responder counts 13, 3 and 7 sum to 23, the printed column N. The printed 56.5% and 30.4% reproduce (13/23 = 56.52%, 7/23 = 30.43%). The printed 13.00% does not: 3/23 = 13.04%, a difference of 0.04 percentage points at two decimals. No integer denominator gives 13.00% from a count of 3.
- `chk_2_trials_remitter_p` (contingency, FINDING): the printed p of 0.50 for the remitter versus non-remitter comparison of the lifetime-trials row does not reproduce. The asymptotic chi-square p from the counts 15/4/5 and 24/7/15 is 0.580. The exact permutation p over all tables with the same margins is 0.609.
- `chk_3_trials_responder_p` (contingency, FINDING): the printed p of 0.69 for responders versus non-responders does not reproduce. The asymptotic chi-square p is 0.925 and the exact permutation p is 0.943.
- `chk_4_sex_remitter_p` and `chk_5_sex_responder_p` (contingency, REPRODUCED_CLEAN): the printed sex p values of 0.43 and 0.28 match the two-sided Fisher exact p of the 2x2 tables (0.433 and 0.283).
- `chk_6_or_gaba`, `chk_7_or_glx`, `chk_8_or_glx_gaba` (log-ratio midpoint, REPRODUCED_CLEAN): each printed odds ratio equals the geometric midpoint of its CI at two decimals (1.06, 1.08, 0.97). The Wald p implied by each CI lies within the rounding-bound range of the printed p (0.875 to 0.895 for GABA against 0.88; 0.533 to 0.594 for Glx against 0.59; 0.427 to 0.614 for Glx/GABA against 0.47).

Rows run and passed, counted after the last change: the contingency checks tested 3 percentages in chk_1 (2 passed, 1 failed), 1 column of counts summing to 23 (passed), 2 printed p values against 2x3 tables (both failed), 2 printed p values against 2x2 tables (both passed), and 3 odds-ratio midpoint rows (all passed). Eight checks in total: 3 findings, 5 clean.

Additional arithmetic checked by hand and not sealed: every other printed percentage in Table 2 (sex, lifetime trial and comorbidity rows) reproduces at its printed precision using the header N or the known-data N in the footnote. The comorbidity percentages use different denominators in different cells (for example 5/25 = 20.0% for alcohol abuse in remitters, and 4/23 = 17.4% for "None" in remitters), and each printed value matches one of them.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For chk_1, the printed value implies a single changed digit: 13.04% read as 13.00%. No other integer count and denominator from the same column reproduces 13.00% at two decimals, and the denominator of 23 is the sum of the column's printed counts. A denominator of 22 or 24 gives 13.64% or 12.50%, so neither explains the printed value.

For chk_2 and chk_3, the printed p values do not match any form the paper could have used. Under the stated Monte Carlo chi-square test, the exact permutation p is the value the simulation estimates. The exact permutation p for the remitter comparison is 0.609, and for the responder comparison 0.943. Treating participants with unknown trial history as a fourth category gives exact p values of 0.823 and 0.739. Likelihood-ratio p values are 0.570 and 0.923 on the known-data counts, and 0.771 and 0.484 with unknowns as a category. The printed 0.50 and 0.69 fall outside every one of these values, so simulation error does not explain the difference.

The sex p values and the odds-ratio checks show no sensitivity to rounding: the printed values are reproduced exactly (Fisher) or within the rounding-bound range (log-ratio).

## Falsification Checks & Alternative Explanations

Alternative explanations for chk_1 include a different denominator (22, 24) and a transcription error in the count. The count 3 is consistent with the column total of 23, so a counting error would need to change two cells. Alternative explanations for chk_2 and chk_3 include a different test (asymptotic, Yates, Fisher-Freeman-Halton exact, likelihood ratio) and a different treatment of unknown trial history; each was run and none reproduces the printed value, as listed above.

Items reported and not sealed. First, the days-of-treatment p values. The table prints p = 0.46 for remitters against non-remitters (58.7 (SD 7.3) against 59.5 (SD 8.2), n = 25 and 48) and p = 0.28 for responders against non-responders (59.0 (SD 9.1) against 58.5 (SD 6.6), n = 51 and 23). Recomputed two-sample t-test p values, over the rounding bounds of the printed means and SDs, are 0.63 to 0.72 for the first pair and 0.75 to 0.85 for the second, under either the Welch or the pooled-variance form. No kernel mode recomputes a t test from printed summary statistics, so these are reported here and not sealed. A reviewer should compare the p values with the source analysis output.

Second, the race and subtype p values. The stated Monte Carlo test has an unstated number of replicates. The exact permutation p values are 0.123 for race in remitters (printed 0.13), 0.187 for subtype in responders (printed 0.18, which rounds to 0.19), 0.211 for subtype in remitters (printed 0.21, consistent), and 0.724 for race in responders (printed 0.72, consistent). The two values near rounding boundaries cannot be separated from simulation error without the replicate count, so they are not sealed.

Third, the regression p values. The degrees of freedom are not stated. For each printed p value for the percent-decrease and days-to-response models, the p implied by the CI over the rounding bounds lies within the range for some df from 1 to the normal limit. Age and HAM-17 p values for the remitter and responder comparisons are consistent with the pooled t test inside rounding bounds.

Fourth, the registry. The record lists enrollment of 85, which agrees with the Methods count of 85 enrolled. The registered primary outcome, change in HAM-17 at eight weeks, corresponds to the paper's primary continuous outcome. No registry discrepancy was sealed.

## Limitations & Scope of Verdict

The verdict covers the full-text XML of the paper, the cached registry record, and the printed Table 2 and Results text. The CONSORT diagram and regression figures were not retrieved as images. The supplement is not listed in the retrieved record. The three findings concern descriptive baseline values in Table 2. The outcome models adjust only for treatment type and age, and the sealed discrepancies do not enter them, so the headline impact is recorded as not affecting the headline finding. The days-of-treatment and Monte Carlo p values listed above are reported without a sealed verdict because the available kernel modes cannot test them.

Checks sealed: 8 in total, of which 3 are FINDING_CONFIRMED discrepancies and 5 are REPRODUCED_CLEAN. Items reported and not sealed: the days-of-treatment p values, the race and subtype Monte Carlo p values near rounding boundaries, and the regression p values whose degrees of freedom are not stated.
