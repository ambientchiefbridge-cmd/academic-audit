# Audit Report: Self-rated mobility, physical health, and chronic pain among women seeking abortion in a health facility in Nepal (2019-2024): a prospective cohort study.

- Work ID: `clin-pmc13711061`
- Track: `clinical-trials`
- DOI: `10.1016/j.lansea.2026.100835`
- PMCID: `PMC13711061`
- Journal: The Lancet regional health. Southeast Asia

## Target Work & Canonical Source Anchors

- `pmc_pmc13711061` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13711061&retmode=xml` (SHA-256: `287e2e9b8d53c29883c0087ea09fe4f23b066860ee30e75d59d8f769832b1613`)
- `ctgov_nct03930576` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03930576` (SHA-256: `6081c2d1560d4c01b32b9f22eed546fb365df8e70b47d0673fcebf9159926d80`)

The target study is a prospective cohort of women who sought abortion at a health facility in Nepal between 2019 and 2024. The authors compare women who received an abortion with women denied an abortion who then gave birth (Turnaway-Birth) or did not give birth (Turnaway-NoBirth). Outcomes are self-rated health, chronic pain over five years, and physical limitation after the end of pregnancy. The Results report 1841 participants completed baseline interviews, 90 were lost after baseline or had missing pregnancy outcomes, and nine were excluded as not pregnant. The analytic sample is 1742. The printed group sizes are 890 (Abortion), 275 (Turnaway-Birth) and 577 (Turnaway-NoBirth). Table 1 is the baseline table and Table 2 reports risk differences and coefficients from weighted and unweighted models.

The canonical source is the PMC JATS XML file identified above. The cached registry record NCT03930576 is listed in the anchors but was not used for any check in this report. Precheck lists two supplement files, which were not read. The paper has three figure images, and no value in this report was read from a figure image.

## Audited Claims & Verbatim Quotes

The Results paragraph describes the analytic sample of 1742 as "275 (15%) in the Turnaway-Birth group, 577 (31%) in the Turnaway-NoBirth group, and 890 (48%) in the Abortion group." The abstract reads "Of the sample (n = 1742), 51% obtained care (Abortions), 15% gave birth (Turnaway-Births)". The Results shares and the abstract shares do not agree with each other.

Table 1 prints "Currently working (versus Not) 935 (54) 935 (56) 131 (48)" for the employment row. The abortion-group column reads 935 (56) even though that group has 890 participants. The four chronic-pain rows print totals of 685, 365, 325 and 267 for any chronic pain, back pain, head pain and pelvic pain. The Table 1 footnote states that "Data are presented as N(column %)".

Table 2 prints "0.16 (0.09, 0.23)" for the unweighted full-sample risk difference of Turnaway-Birth versus Abortion for any physical limitation. That row was checked as a containment test only.

## Deterministic Forensic Verification

Six contingency checks returned CONTINGENCY_MARGIN_IMPOSSIBILITY, and two returned REPRODUCED_CLEAN. The verdict is FINDING_CONFIRMED and is provisional.

1. chk-results-sample-percentages-vs-analytic-n. Counts 890, 275 and 577 are tested against the stated total of 1742 with printed shares 48, 15 and 31 percent. The kernel found all three shares outside rounding against 1742. The exact shares are 51.09, 15.79 and 33.12 percent (computed).
2. chk-t1-employment-abortion-count-exceeds-group. The printed group counts 935, 131 and 308 sum to 1374 against a printed row total of 935 (computed). The printed abortion count of 935 gives 105.06 percent of the group of 890 (computed).
3. chk-t1-any-chronic-pain-row-total. The printed group counts 378, 102 and 204 sum to 684 (computed) against a printed total of 685.
4. chk-t1-chronic-back-pain-row-total. The printed group counts 204, 53 and 107 sum to 364 (computed) against a printed total of 365.
5. chk-t1-chronic-head-pain-row-total. The printed group counts 198, 47 and 79 sum to 324 (computed) against a printed total of 325.
6. chk-t1-chronic-pelvic-pain-row-total. The printed group counts 151, 43 and 72 sum to 266 (computed) against a printed total of 267.
7. chk-t1-poor-srh-row-clean. The counts 81, 32 and 48 sum to 161 and the printed shares match at integer precision. REPRODUCED_CLEAN.
8. chk-t1-children-zero-row-clean. The counts 137, 31 and 63 sum to 231 and the printed shares match at integer precision. REPRODUCED_CLEAN.

The Table 2 full-sample risk difference of 0.16 with interval 0.09 to 0.23 lies inside its interval and is symmetric about the point estimate (computed). The paper prints a p-value of less than 0.0001 for this row but no standard error, so the interval was not used to test the p-value.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram summarizes the sample flow and the three flagged areas. The sample-share finding depends on the denominator. Using 1841 baseline interviews, the three printed Results shares reproduce exactly: 48.34, 14.94 and 31.34 percent (computed), printed as 48, 15 and 31. Using 1742, they do not reproduce, and the shares sum to 94 percent. The abstract sentence, using 1742, gives 51.09 and 33.12 percent for the abortion and no-birth groups, which match its printed 51 and 33 percent. The mixture of denominators within the Results is the observed pattern, and the report does not determine which denominator was intended.

The employment finding is a count, not a share. A printed abortion count of 496 would give 55.73 percent of 890 (computed), which rounds to the printed 56 percent, and 496 + 131 + 308 would equal the printed total of 935 (computed). This value is an inference from the printed row and is not printed in the table. The chronic-pain findings are a one-count gap per row. Each group is part of the 1742 sample, so missing values could lower the printed total but could not raise it above the group sum.

Several categorical rows show group sums below the printed totals. The caste rows sum to 1735 (7 short of 1742), the education rows to 1734 (8 short), and the income rows to 1733 (9 short), computed. The printed percentages in these rows reproduce when the denominator is the non-missing column sum (computed), which implies undisclosed missing values. These rows were not counted as findings. One income cell, Turnaway-Birth "more than adequate" printed as 2 percent for 4 of 275, computes to 1.45 percent (computed) and does not match at integer precision even with the non-missing denominator of 272; it is reported here and not counted.

## Falsification Checks & Alternative Explanations

For the sample-share finding, the alternative explanation is that the Results shares were computed over the 1841 baseline interviews, which matches the printed shares. The missing-data statement in the Results supports the 1841 figure as the starting population. The sentence that describes the analytic sample of 1742 is therefore inconsistent with its own percentages. The abstract sentence also mixes denominators, so the pattern is not limited to the Results paragraph.

For the employment and chronic-pain findings, the Table 1 footnote does not describe missing values or a missing-data row. The mixed-effects methods statement covers missing observations only for the longitudinal models, not for the baseline table counts. A transcription error or a different data extract for the total column are the remaining explanations. Neither can be tested from the printed values.

Other printed text is not reconciled with the printed tables, and these observations are not counted. The mobility sentences print "31%, n = 266" for the abortion group, which is 29.9 percent of 890 (computed), "49% ... (n = 133)" for Turnaway-Birth, which is 48.4 percent of 275 (computed), and "36% (n = 164)" for Turnaway-NoBirth, which is 28.4 percent of 577 (computed). The p-value for the weighted any-limitation risk difference reads p = 0.0001 in the abstract and p = 0.0002 in the Results text and Table 2. The subsample is given as n = 264 in the text and as weighted n = 242 in Table 2; the weighting basis is not stated in a way that reconciles these. The weighted abortion value for chronic head pain is printed as 1 percent, between neighboring values of 20 and 16 percent. Weighted counts are not shown, so this value cannot be checked and is reported as an observation.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED and is provisional. The findings are arithmetic inconsistencies in the printed Table 1 and Results text, identified by the contingency kernel. They are not evidence about the intent or conduct of the authors, and each has the alternative explanations described above.

The audit does not evaluate the propensity-score weighting, the mixed-effects models, the risk-difference estimates, or the longitudinal results in the figures. Figure values were not used. Supplement files and the registry record were not read or checked. The citation-integrity lookup was not performed (external checks zero), and no reference-level check was run. No underlying individual-level data were available, so no re-execution was possible.

The findings should be read against the printed tables only. Independent review of the printed Table 1 employment row, the four chronic-pain total rows, and the Results sample shares would be needed to determine whether the printed values or their labels are in error.
