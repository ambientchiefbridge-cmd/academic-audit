# Audit Report: IntelliCare: An Eclectic, Skills-Based App Suite for the Treatment of Depression and Anxiety.

- Work ID: `clin-pmc5247623`
- Track: `clinical-trials`
- DOI: `10.2196/jmir.6645`
- PMCID: `PMC5247623`
- Journal: Journal of medical Internet research

## Target Work & Canonical Source Anchors

This audit covers the IntelliCare pilot paper (DOI 10.2196/jmir.6645, PMCID PMC5247623, published 2017-01-05 according to the cached JATS metadata). The paper describes itself as a single-arm field trial and links to ClinicalTrials.gov record NCT02176226. Two canonical sources were cached for this run: the PMC JATS XML (SHA-256 8397003029f691c26ba568072becf005e9c5ea34b265984da02f75342e0468b7) and the ClinicalTrials.gov v2 study record (SHA-256 a5bfd633bf6f066e47f438a7ea3c63c2b03712724debffa0bf1f0e8d86d6ce14).

The paper reports 105 enrolled participants, 99 with usability data, and 96 with at least two outcome assessments. Table 3 reports the PHQ-9 and GAD-7 outcome means with denominators of 96 at baseline and 94 at weeks 4 and 8. Table 2 reports baseline characteristics for the 105 enrolled participants. Every recomputation in this bundle uses only values printed in Tables 2 and 3, together with the stated sample sizes. No supplementary file was available in the cache, and the figure image was not used as a data source.

## Audited Claims & Verbatim Quotes

The Results section states that significant improvements were seen for both PHQ-9 and GAD-7 across the entire sample, with P values reported as less than .001. The outcome means and percentages that this bundle recomputes appear in Table 3 and are listed here as printed values:

- PHQ-9 mean (SD): 12.5 (4.3) at baseline, 8.4 (4.1) at week 4, and 6.4 (4.3) at week 8.
- GAD-7 mean (SD): 10.9 (4.5) at baseline, 7.1 (3.9) at week 4, and 5.8 (4.0) at week 8.
- PHQ-9 above 10, n (%): 76 (79.2%) at baseline and 21 (22.3%) at week 8.
- GAD-7 above 8, n (%): 74 (77.1%) at baseline.
- Cohen d printed for PHQ-9 is 1.4 and for GAD-7 is 1.2.

Table 2 reports 80 female participants (76.2%) of 105. The verbatim locators for each check are stored in proof.json, obtained through `desk.py quote`.

## Deterministic Forensic Verification

Nine checks were run and all nine reproduce. Six are GRIM checks on the Table 3 means. Three are contingency checks on printed counts and percentages. The GRIM checks have no discriminating power at these sample sizes: when n is 10 or more and the mean is printed to one decimal, every one-decimal value is attainable by some integer sum, so a GRIM test cannot fail. The six GRIM results are therefore reported for completeness, and the substantive checks in this bundle are the three contingency checks.

- c1 to c6 (`grim`): each printed mean was tested for arithmetic feasibility at its stated n, with one decimal and items_per_score set to 1 because the PHQ-9 and GAD-7 totals are integer sums. Feasible integer sums are printed as: 12.5 at n=96 has sums 1196 to 1204 (9 values, including 1200, which is exactly 12.5); 8.4 at n=94 has sums 785 to 794; 6.4 at n=94 has sums 597 to 606; 10.9 at n=96 has sums 1042 to 1051; 7.1 at n=94 has sums 663 to 672; 5.8 at n=94 has sums 541 to 549. All six means are feasible. The feasible sum ranges are derived by enumeration.
- c7 (`contingency`): 76 of 96 at baseline gives 79.17%, which rounds to the printed 79.2%. The complementary count of 20 is derived as 96 minus 76. The printed count 76 is the only count from 0 to 96 that rounds to 79.2%.
- c8 (`contingency`): 21 of 94 at week 8 gives 22.34%, which rounds to the printed 22.3%. The complementary count of 73 is derived. The printed count 21 is the only count that rounds to 22.3%.
- c9 (`contingency`): 80 of 105 gives 76.19%, which rounds to the printed 76.2%. The Table 2 counts for each categorical block sum to 105, which I checked directly.

Cohen d was recomputed as a derived value, not a counted check. Using the baseline and week 8 means and SDs with a pooled SD of the two, PHQ-9 gives d = 1.419 and GAD-7 gives d = 1.198. Varying each printed mean and SD by plus or minus 0.05 gives ranges of 1.379 to 1.459 for PHQ-9 and 1.161 to 1.236 for GAD-7. The printed values 1.4 and 1.2 fall inside these ranges. The paper does not state its pooled-SD formula, so this is a reconstruction, not a reproduction.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism tested is arithmetic consistency between each printed mean, its printed completer count, and the integer structure of the total score. Because a PHQ-9 or GAD-7 total is a sum of integer item scores, a mean with one decimal at a given n must equal some integer sum divided by n, rounded. For every checked mean, between nine and ten integer sums satisfy that condition. For each mean, at least one of those sums gives a ratio strictly inside the rounding interval, away from its boundaries (for example, 1200/96 = 12.5 exactly for the baseline PHQ-9 mean, and 1046/96 = 10.896 for the baseline GAD-7 mean), so the feasibility result does not depend on the boundary convention.

For the percentages, each printed count is the unique count within its denominator that rounds to the printed percentage at one decimal. That uniqueness is what makes the counts identifiable from the printed percentages, and it is the basis for the contingency checks. Had the paper used a count of 77 instead of 76 at baseline, the percentage would have been 80.2%, not 79.2%. No count other than 76 gives 79.2% with denominator 96.

The sensitivity analysis is limited to rounding and to the stated denominators. A different completer set, with a different n, would change which means are feasible, and the paper does not supply per-participant data that would allow that comparison.

## Falsification Checks & Alternative Explanations

Each check was run against its required falsification field, methods_quote. The methods text states that outcome measures were reported as means and standard deviations and that participants completing at least two follow-up assessments were included in the analysis of primary outcomes. This matches the n values used in c1 to c6, which are 96 at baseline and 94 at weeks 4 and 8.

The main alternative explanation for a GRIM failure would be an unstated n or a mean computed from a different set of participants. Neither applies here, since every mean is feasible at the stated n. The GRIM result shows only that the printed means are arithmetically possible. It does not establish that the underlying data are correct.

Several discrepancies were observed in the text and tables. They were not counted as checks and do not change the verdict. They are listed here so that a reviewer can resolve them:

- Results text gives an average of 191.4 app sessions (SD 139.2, median 180). The Table 5 total row gives 195.4 (SD 141, median 182). The difference in the mean is 4.0.
- End-of-treatment categories are written with denominators of 105 (for example 35/105 cited as 37%). The printed counts sum to 94, the week 8 n. The PHQ-9 percentages reproduce with 94: 35/94 = 37.2%, 38/94 = 40.4%, and 21/94 = 22.3%. The GAD-7 category 39/94 = 41.5% is printed as 42%.
- Post-trial follow-up percentages with denominator 99 do not match: 29/99 = 29.3% is printed as 33.7%, 18/99 = 18.2% as 20.9%, 19/99 = 19.2% as 22%, and 20/99 = 20.2% as 23.2%. The first two printed values are reproduced by a denominator of 86, but the last two are not.
- Usage at week 8 is printed as 90.1% (90/99), but 90/99 = 90.9%.
- The Results text reports baseline PHQ-9 of 10 or more as 78.1% (82/105). Table 3 reports PHQ-9 above 10 as 79.2% (76/96). These use different cutoffs and denominators, so they are not directly comparable.

A coaching figure, 16.7 study days (29.9%), is consistent with the printed 16.7 days out of 56 days. 16.7/56 = 29.8%, and the rounding range of 16.65 to 16.75 gives 29.7% to 29.9%. This is within rounding bounds and was not counted as a discrepancy.

## Limitations & Scope of Verdict

The verdict covers arithmetic consistency only: the GRIM feasibility of six printed means at their stated n, which is non-diagnostic at n of 94 and 96 with one decimal, and the recomputed percentages for three printed counts in Tables 2 and 3, which are the substantive checks. The inferential statistics (mixed-effects models, P values, and their covariate results) were not recomputed because the paper does not report the underlying test statistics or per-participant data. Tables 4 and 5 are not deterministically recomputable from the printed summaries.

The verdict says nothing about study design. The paper describes a single-arm field trial without a control group, and the findings are reported as pilot feasibility results. The discrepancies listed above are unresolved and are not treated as findings. The registry record was checked for retrospective registration: the cached record lists a first post date of 2014-06-27 and a study start of 2015-03, so the registration precedes the start date. No value in this report was read off a figure image.
