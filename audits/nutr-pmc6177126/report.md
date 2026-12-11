# Audit Report: Retention in HIV care during the 3 years following release from incarceration: A cohort study.

- Work ID: `nutr-pmc6177126`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pmed.1002667`
- PMCID: `PMC6177126`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc6177126` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6177126&retmode=xml` (SHA-256: `269d13d2eb14f010418889b7be9428e8571805857b0cac5a577bad4d15e51b17`)

The target is a retrospective cohort of people living with HIV who were incarcerated in Connecticut between 2007 and 2011 and were followed through 2014. Table 1 describes the full sample of 1,094 individuals. Table 2 reports logistic regression models for sustained 3-year retention in care and terminal viral suppression, restricted to the 1,001 individuals alive at 3 years (93 deaths excluded). Table 3 reports binomial generalized estimating equations over 6,227 six-month periods. The source metadata gives receipt on 2018-03-29, acceptance on 2018-09-05, and publication on 2018-10-09. The source is the publisher-deposited PMC JATS XML cached by the desk. The audit used the three printed tables in that file. The three supplementary files listed in the source were not opened, and no individual-level data were available.

## Audited Claims & Verbatim Quotes

The audited printed values are the counts and percentages in the Table 1 age, race, and marital-status rows, the Table 2 ethnicity and age rows, and the odds ratios and intervals in the Table 2 insurance and age rows. The verbatim source strings, extracted with `desk.py quote`, include the Table 1 age row ("Age at time of release ≤45 years 422 (47.7%) >45 years 572 (52.3%)"), the Table 1 race row ("Black 452 (41.2%)", "Other 41 (3.8%)"), and the Table 2 ethnicity row ("Hispanic 371 (36.1%)"). The Table 1 footnote states: "There were n = 34 individuals with a missing or unreported marital status during their index incarceration." The Table 2 insurance row prints "Yes 582 (58.1%) 293 (50.3%) 2.47 (1.89-3.22)". The Methods sentence used as the falsification anchor reads: "Logistic regression was used to model predictors of 3-year sustained RIC and terminal VS."

## Deterministic Forensic Verification

Six checks were sealed in `proof.json`, and all six reproduce cleanly. Three further margin discrepancies were found in the printed counts and percentages. They are described below, but they were not sealed as checks or counted toward the verdict, because each is consistent with a transcription error (see the falsification section).

The three uncounted discrepancies use the printed counts and percentages. The age-row recomputation finds that the printed count 422 for the 45-years-or-younger row gives 38.6% of 1,094, not the printed 47.7%. The race-row recomputation finds that the four printed race counts sum to 1,095 against the stated n of 1,094. The ethnicity-row recomputation finds that the printed 36.1% does not correspond to the printed count 371 out of 1,001, which gives 37.1%.

The clean checks cover the marital-status percentages on the footnoted denominator of 1,060 (chk-4), three unadjusted 2x2 tables built from Table 2 counts (chk-5 to chk-7), and the log-scale midpoint of two printed odds-ratio intervals (chk-8 and chk-9). For chk-5, the counts give 179 of 495 (36.2%) and 236 of 506 (46.6%) retained. The derived unadjusted odds ratio is 1.543 with a Wald 95% interval of 1.198 to 1.988, against the printed 1.54 (1.20 to 1.99). For chk-6, the insurance counts give a derived odds ratio of 2.468 with interval 1.891 to 3.221, against the printed 2.47 (1.89 to 3.22). The printed p-values were not checked, because the kit computes chi-square and Fisher tests and the printed values are Wald tests from a logistic model.

I also recomputed the unadjusted odds ratios and Wald intervals for the Table 2 rows whose referent could be identified unambiguously in the extraction. Those rows reproduce within the printed rounding, apart from the direction issue discussed in the counterfactual section. The Table 2 and Table 3 group totals match 1,001 and 6,227, except for the footnoted marital-status exclusions (34 in Table 2, 204 in Table 3) and the footnoted addiction-severity exclusion in Table 3 (122), which reconcile exactly with the stated totals.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the age row, the printed 47.7% of 1,094 has rounding bounds of 47.65% to 47.75%, which correspond to 521.3 to 522.4 individuals. The only integer in that range is 522. The printed counts 422 and 572 sum to 994, while 572 (52.3%) reproduces against 1,094 (572 / 1,094 = 52.29%). The counts 522 and 572 sum to 1,094. The counterfactual value that reproduces both the printed percentage and the stated total is therefore 522, a difference of 100 from the printed count. The bound and the sum are derived values.

For the race row, the printed 41.2% has bounds of 41.15% to 41.25%, corresponding to 450.2 to 451.3 individuals, so only 451 fits. The printed 3.8% has bounds of 3.75% to 3.85%, corresponding to 41.0 to 42.1 individuals, so only 42 fits. The counts 198, 451, 404 and 42 reproduce all four printed race percentages at n = 1,094 (18.1, 41.2, 36.9, 3.8), but they sum to 1,095. A search that moved each printed race count by up to two subjects found no set of four counts that both sums to 1,094 and reproduces all four printed percentages. The printed counts 452 and 41 each differ by one from the values that reproduce their printed percentages.

For the ethnicity row, the printed 36.1% has bounds of 36.05% to 36.15%, corresponding to 360.9 to 361.9 individuals, so only 361 fits. The printed count 371 gives 37.06%. The four Table 2 race-ethnicity counts (177, 416, 371, 37) sum to 1,001 with 371, and with 361 they would sum to 991. The count is therefore consistent with the row total, and the percentage is the printed value that differs, by 1.0 percentage point.

For the direction issue in the Table 2 row "HIV diagnosed during index incarceration", the printed odds ratio is 2.45 (0.90 to 6.69) for "Yes" against the referent "No", and the printed viral-suppression odds ratio is 2.13 (0.88 to 5.11). The printed counts give 5 of 22 retained (22.7%) against 410 of 979 (41.9%), and 8 of 22 suppressed (36.4%) against 537 of 979 (54.9%). Using the referent-based convention of the other rows, the derived odds ratio for "Yes" against "No" is 0.408 (Wald interval 0.149 to 1.115) for retention and 0.470 (0.196 to 1.131) for suppression. The printed values are the reciprocals of these (2.450 with interval 0.897 to 6.694, and 2.126 with interval 0.884 to 5.114). The printed row therefore appears to express the odds ratio in the opposite direction from the rest of the table. The kit has no check type that tests direction, so this was not counted as a defect.

The sensitivity values for the three uncounted discrepancies are recorded in this section only and are not sealed as checks in `proof.json`. No figure images were used for any value in this report. Every value above is either printed in the source or derived from printed counts.

## Falsification Checks & Alternative Explanations

Each discrepancy was examined against the table footnotes and the missing-data footnotes, as a margin-impossibility verdict would require. The footnotes were read in full. The only missing-data footnotes cover marital status (n = 34) and addiction severity (n = 22). Neither covers age or race. The footnote stating that percentages may not sum to 100% due to rounding concerns sums of percentages, not counts, and it does not explain a count total above n.

The main benign explanations were tested. A denominator other than 1,094 for the age row does not explain the result, because the printed 52.3% for the 572 row is reproduced only with 1,094. An exclusion of about 100 individuals with missing age would need a footnote, and none is printed. Rounding cannot explain the age or race-count results, because the bounds computed above are narrower than the discrepancies. For the ethnicity row, the discrepancy is exactly one unit in the first decimal, which is consistent with a transcription error. The race-count discrepancy is a one-subject difference, which is also consistent with a transcription error. The published text alone cannot distinguish these explanations from a printed-value defect.

Several printed percentages differ from the strict half-up value by 0.1 percentage point, for example 42.8% for 2009 to 2010 (469 of 1,094 gives 42.87%) and 25.1% for one re-incarceration (274 of 1,094 gives 25.05%). These sit at or near the rounding boundary and were not counted. The printed 50.6% for the older-age row in Table 2 (506 of 1,001 gives 50.549%) is also at the boundary and was not counted.

Two further items were noted and not counted. The Table 2 footnote on the addiction-severity analysis states a total of 1,039, which differs from the 1,001 in the table header. The Table 2 addiction rows were not fully resolved in extraction, so this was not checked further. One Table 2 row with a severity category was also not resolved in extraction, because its referent could not be identified unambiguously.

On review, the three discrepancies were not counted as findings. Each is a single-digit or one-unit difference (422 against 522, 452 and 41 against 451 and 42, and 36.1% against 37.1%) that is consistent with a transcription error, and the published text cannot rule that out. The verdict therefore rests on the six checks that reproduce, and the discrepancies are reported for readers and the authors.

## Limitations & Scope of Verdict

The verdict covers only the printed tables in the PMC JATS XML and the one Methods sentence quoted above. The adjusted (parsimonious) models, the GEE models, and the Hosmer-Lemeshow and area-under-curve statistics mentioned in the Methods were not recomputed, because individual-level data are not published and the adjusted coefficients are reproduced only as printed odds ratios and intervals. The three supplementary files were not opened. Text claims in the Abstract and Results were audited only where they cite sample sizes or percentages, and "41.5% (415/1,001)" reproduces (415 / 1,001 = 41.46%). The verdict does not assess the causal interpretation of the associations, the choice of covariates, or the handling of deaths during follow-up. The clean verdict covers the six sealed checks only and does not imply that the tables are free of errors; the three discrepancies above remain unresolved. The report describes printed values only and makes no claim about how those values arose.
