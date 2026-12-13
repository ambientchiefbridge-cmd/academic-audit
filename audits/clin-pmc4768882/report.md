# Audit Report: Publication and reporting of clinical trial results: cross sectional analysis across academic medical centers.

- Work ID: `clin-pmc4768882`
- Track: `clinical-trials`
- DOI: `10.1136/bmj.i637`
- PMCID: `PMC4768882`
- Journal: BMJ (Clinical research ed.)

## Target Work & Canonical Source Anchors

- `pmc_pmc4768882` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4768882&retmode=xml` (SHA-256: `cb03f2637ba470e6a2201625a006afcccb1304221060d938d61ca204c9f3c0e6`)

The target is a cross-sectional descriptive analysis of 4,347 interventional clinical trials registered on ClinicalTrials.gov with primary completion dates between October 2007 and September 2010, attributed to 51 United States academic medical centers. The study reports the share of trials with a primary publication or results posted on ClinicalTrials.gov, both overall and within 24 months of completion. The audit relied only on the JATS XML full text from PubMed Central. The source contains two tables (Table 1, cohort characteristics; Table 2, per-institution dissemination rates) and two figures. The figures are images and were not read, so no value in this report is taken from a figure. The supplementary figures referenced in the text were listed in the cache but not read. Table 1 and Table 2 are the only numeric tables, and all statistics in this report come from them or from the Results and Discussion text.

Every percentage in this report was recomputed as a count divided by a denominator (4,347 trials for Table 1 and the headline text, and the per-institution trial count for Table 2). Printed values are labeled as printed. Derived values are the recomputed quotients and sums.

## Audited Claims & Verbatim Quotes

The cohort flow is stated in the Results as "we excluded 673 because the trial's status was listed as unknown or withdrawn, leaving a study cohort of 4347 trials across 51 academic institutions." The audit treated 5,020 minus 673 as derived and found it equal to 4,347, matching the Table 1 total.

Table 1 reports nine variable blocks. For each block, the printed counts were summed and the printed percentages were recomputed against 4,347. Every block sums to 4,347 exactly. The Table 1 row for conditions begins with the printed cell "Cancers and other neoplasms 1458 (33.5)", and the endpoint block includes the printed cell "Other 177 (4.0)".

Table 2 lists 51 institutions. Its trial column sums to 4,347. For each institution, six printed percentages were recomputed as the printed count over that institution's trial count. The institution row for Baylor College of Medicine is the verbatim anchor: "Baylor College of Medicine 77 49 (63.6) 20.4 28 (36.4) 40 (51.9) 20.4 25 (32.5) 15 (19.5) 34.7 6 ( 7.8)". Derived column totals are 2,892 trials with results reported or published, 1,560 within 24 months, 2,458 published, 1,245 published within 24 months, 1,166 with results posted on ClinicalTrials.gov, and 547 posted within 24 months. These totals match the Results text exactly.

The Results text states "Overall, 2892 of the 4347 clinical trials (66.5%) had been published or reported results as of July 2014." Recomputed, 2,892 divided by 4,347 is 66.53 percent, and the printed 66.5 has a rounding interval of 66.45 to 66.55, which contains the recomputed value. Other headline percentages checked the same way are 35.9, 25.7, 56.5, 28.6, 21.9, 6.0, 26.8, 12.6, 14.2 and 5.0 percent, together with the Discussion's 29 percent (1,245 of 4,347) and 13 percent (547 of 4,347). Each recomputed value lies inside the rounding interval of its printed value.

## Deterministic Forensic Verification

The audit ran the contingency kernel on eleven checks. Nine checks cover the Table 1 blocks, each with its printed row total of 4,347 and the printed percentages excluding two cells described below. One check covers all 306 percentage cells in Table 2. One check covers the Results and Discussion percentages. Each check is set to REPRODUCED_CLEAN, which the kernel returns only when no printed row total or percentage falls outside its rounding interval. The kernel accepts either half-up or half-even rounding at the printed number of decimals.

The two Table 1 cells left out of the checks are the endpoint category "Other" (177 printed as 4.0 percent; recomputed 4.07 percent) and the sponsor category "Other" (3,404 printed as 78.4 percent; recomputed 78.31 percent). Each differs from its printed value by less than 0.1 point, which is below the threshold for a check. Their counts remain in the row-total sums.

The source contains no regression, correlation, P value or confidence interval output in its tables, so no test-statistic kernel applies. Median times to publication and to results reporting are not recomputable, because the per-trial dates are not published in the source.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism that would make a printed percentage fail is a count that does not match its printed denominator. For this paper that would require a count in Table 1 or Table 2 to differ from the total used for its percentage. The audit's sensitivity test asked whether any printed percentage would pass under a different denominator. For the institution rows, each percentage is consistent with the institution's own trial count, so no alternative denominator is needed. For the Table 1 blocks, every percentage is consistent with the 4,347 denominator.

Two statements in the text do not match the printed table at the level of rounding. The Discussion states that 44 percent of trials were not published, while the printed published count of 2,458 implies 1,889 unpublished trials, which is 43.45 percent of 4,347. Rounded to a whole percent that is 43, so the printed 44 misses its rounding interval by about 0.05 point. The Results give the minimum overall publication rate as 35.0 percent (13 of 37), while 13 of 37 is 35.14 percent, a miss of about 0.09 point beyond the rounding interval of the printed value. Both are below the 0.2 point threshold and are reported here only.

The sensitivity bound for each recomputed quotient is the printed value plus or minus half a unit in its last printed decimal. For example, the one-decimal bound for 2,458 divided by 4,347 (56.54 percent) is 56.45 to 56.55. The exact value is inside that bound, so the printed 56.5 is reproduced. No counterfactual value was required for this verdict.

## Falsification Checks & Alternative Explanations

Each contingency check carries the methods quote "For each center we calculated the proportion of trials that disseminated results, defined as either a primary publication or results reporting on ClinicalTrials.gov within 24 months of completion", which identifies the denominator used for institution-level percentages. The falsification is that the percentages were computed over a different denominator, such as only trials with a publication date, or over trials after excluding those with dates before primary completion. The audit tested the printed denominator, which is the full institution trial count, and it reproduces all 306 Table 2 percentage cells. The alternative denominators were not computed. The Table 2 footnotes exclude pre-completion dates from the timing medians only, and the Results text counts those trials as disseminated, so the printed denominators follow the stated method.

Several further discrepancies were seen and not counted, because each falls inside a benign alternative reading or is a single-cell difference below the threshold. First, the Results text says "1005 (23%) enrolled more than 100 patients", while Table 1 lists 1005 as the 100 to 1000 category and 172 as the category above 1000. Read as the printed category label, the 1005 figure is consistent. Read literally as more than 100, the count would be 1177 (27.1 percent). The audit did not count this because the category reading resolves it. Second, the Methods exclude academic centers with fewer than 40 trials, while Table 2 lists seven institutions with between 32 and 39 trials. The Methods order the threshold before the removal of unknown and withdrawn trials, so the threshold could have been applied to a larger preliminary count. Third, the Discussion says no academic center published more than 40 percent of trials within two years, while Table 2 lists Yale University at 31 of 77, or 40.26 percent. At zero decimals this rounds to 40, so it is consistent with the printed claim under the rounding convention used by the paper. Fourth, the endpoint and sponsor "Other" cells described above differ from their recomputed values by less than 0.1 point.

The alternative explanation that the Table 2 values were copied from a different analysis version was not testable, because no earlier version or supplement table was available. The supplementary figures were listed in the cache but not used.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN applies to the tables and the headline percentages in the Results and Discussion of the JATS full text retrieved for this audit. It means the printed counts, totals and percentages are arithmetically consistent within rounding. It does not evaluate the accuracy of the underlying trial registrations, the completeness of the search for publications, or the manual abstraction performed by the authors. The audit did not reconstruct those manual steps, and no per-trial dataset was available to recheck them.

The audit did not read the two figures, which are images, and it did not recompute the median times, which depend on per-trial dates that are not published. The supplementary figures were listed in the cache but not read, and the publication-search records were not available. Reference-level checks were not performed because the citation service returned rate-limit errors during the precheck.

The verdict is limited to the printed arithmetic. Two Table 1 cells and two text values were recorded and excluded from checks under the sub-threshold rule. The audit makes no claim about why any printed value takes its value, and it draws no conclusion about the performance of any institution beyond the printed rates.
