# Audit Report: Price transparency & out-of-pocket payments for medications: Implications of associated delivery fees in the United States

- Work ID: `appl-pmc12870800`
- PMCID: `PMC12870800`
- Design: retrospective claims cohort (commercial and Medicare supplemental plans), six focus drugs, 6-month out-of-pocket payments

## Target Work & Canonical Source Anchors

The target is a retrospective cohort of men who started first-line treatment for metastatic castration-resistant prostate cancer between July 2013 and June 2019, drawn from the IBM Marketscan commercial and Medicare supplemental claims databases. The paper compares six-month out-of-pocket (OOP) payments for the day of drug receipt ("full day", which includes administration fees) and for the drug alone, across docetaxel, abiraterone, enzalutamide, sipuleucel-T, cabazitaxel and radium-223.

The canonical source is the JATS XML record `pmc_pmc12870800`. Every quotation in this bundle was taken from that cached copy with the repository's quote tool. The record contains two tables and two figures. Supplemental Table 1 is not in the source record and was not retrieved. The Results state that 4,298 patients met the inclusion criteria. Table 1 gives column sizes of 898, 12, 1787, 1174, 398 and 29, and Table 2 gives a total N of 4,257, which is the sum of the four main drugs.

## Audited Claims & Verbatim Quotes

Claim 1 is the Table 2 zero-payment row for full-day payments, "Had zero out-of-pocket first-line full day drug payment within 6 months ... Yes 123 (13.7%) ... 517 (12.1%) No 775 (86.3%) 1669 (93.4%)". Claim 2 is the corresponding drug-only row, "Had zero out-of-pocket first-line drug payments within 6 months ... Yes 453 (50.4%) 300 (16.8%) ... 1231 (28.9%) No 445 (49.6%) 1487 (83.2%) ... 3026 (71.1%)". Claim 3 is the Table 2 column heading, which prints each drug's N, including "Total (N = 4257)". Claim 4 is the Methods sentence on the proportion of people making any payment. Claim 5 is the Methods sentence that all reported payments were after excluding outliers below the 1st and above the 99th percentile. Claim 6 is the Table 2 radium-233 mean and SD, "762 (131)", with the range "(0-4323)" in the same table.

## Deterministic Forensic Verification

Four kernel checks were run as `contingency` checks, one per zero-payment row of interest. Each gives a count pair with printed percentages. The docetaxel full-day row gives 123 and 775 against N = 898, which reproduce 13.7% and 86.3%. The abiraterone drug-only row gives 300 and 1487 against N = 1787, which reproduce 16.8% and 83.2%. The total full-day row gives 517 and 3740 against N = 4257, which reproduce 12.1% and 87.9%. The total drug-only row gives 1231 and 3026 against N = 4257, which reproduce 28.9% and 71.1%. All four pass and are sealed as REPRODUCED_CLEAN, with the count sums equal to the printed column N.

Hand checks covered the rest of Table 2. All 28 count and percentage pairs in the zero-payment rows reproduce exactly with the printed column N (seven columns for each of the two rows). The four-drug sums match the total column: full-day 123 + 118 + 129 + 147 = 517 and 775 + 1669 + 1045 + 251 = 3740; drug-only 453 + 300 + 257 + 221 = 1231 and 445 + 1487 + 917 + 177 = 3026. Table 1 has 24 category rows across six columns (144 cells). Five blocks of these rows (age, year, urban or rural, region and insurance) were tested as partitions of each column N. Every block except insurance can be partitioned exactly by whole counts. Two cells fail when tested individually: the sipuleucel-T insurance values of 28.7% (comprehensive) and 53.7% (POS or PPO) cannot be reproduced by any whole count out of 398.

The Table 2 means were tested as weighted means of the four main drugs. For full-day payments, the four-drug weighted mean is 771.3 against a printed total of 773. The six-drug weighted mean, using N = 4,298, is 772.9. For drug-only payments, the four-drug weighted mean is 614.2 against a printed total of 613, and the six-drug weighted mean is 615.7. The kernel's weighted-mean check was not sealed for either row. The Methods state that outliers were excluded from all reported payments, and no post-exclusion counts are printed, so the weighted-mean test is inconclusive under the paper's own disclosure.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram separates the sealed count checks from the values that remain open. For the weighted means, the counterfactual is that the printed totals are computed on the six-drug cohort. That reproduces the full-day total (772.9 against 773) but not the drug-only total (615.7 against 613). The outlier exclusion disclosed in the Methods could also move each drug mean by an amount that depends on the unprinted tails, so no bound is computed here. For the sipuleucel-T insurance row, the nearest whole-count partition of 398 is not possible, but a partition of 397 reproduces all four printed values. The paper does not state a denominator of 397. The only kernel check for a percentage without a count is `grim`, which needs a printed 100 to convert the percentage, and the paper prints none, so the two values are unsealed.

For the radium-233 standard deviation, a sample of 29 with a maximum of 4,323 and a mean of 762 must have a standard deviation of at least about 673 (from the lower bound of the sum of squares, about 452,883 in variance). The printed SD of 131 is therefore not compatible with the printed range. This is a hand calculation, since no kernel mode accepts a printed range.

## Falsification Checks & Alternative Explanations

For the four sealed count checks, the falsification alternative was a different column denominator. Each printed percentage reproduces with the printed column N and fails with any other printed N in the table, so the alternative is not supported. The methods quote records that the proportion of people with any payment was calculated for each variable.

For the total weighted means, the benign alternatives were a six-drug denominator of 4,298 and the outlier exclusion described in the Methods. The six-drug denominator matches the full-day total but not the drug-only total, and the outlier exclusion changes the underlying means in a way the printed counts do not show. Neither alternative is confirmed or ruled out, so the means are inconclusive.

For the insurance rows, the alternative is that the insurance categories do not cover every patient, for example with missing plan type. The paper prints no missing-insurance row and the four printed percentages sum to 100.0, which argues against an omitted category. The two sipuleucel-T values do not fit 398 under any whole count. They are listed here unsealed because `grim` needs a printed 100 and the paper prints none.

The label inconsistency in the text is noted without numerical effect. The Methods name radium-223, the tables print radium-233, and the Results print radium-33.

## Limitations & Scope of Verdict

This audit used only the printed values in the cached JATS XML record. The individual claims data, the supplemental tables and the post-exclusion counts were not available, so the means, medians, adjusted means and the two-part model estimates could not be recomputed. The Results' 4,298 patients is explained by the four-drug footnote and by the six-drug total, and no other patient count was tested.

Counts for this audit: four kernel contingency rows were run and all four passed and are sealed. Hand checks covered 28 Table 2 count and percentage pairs (28 reproduce), 144 Table 1 cells (142 reproduce individually; two do not and are listed), five Table 1 partitions (four exact, insurance listed), and the weighted means of two Table 2 rows (listed as inconclusive). The verdict is REPRODUCED_CLEAN on the sealed checks alone. The unsealed discrepancies are listed above with their reasons, because none of them can be bound to a kernel mode with the printed source. Readers should weigh those unsealed items before treating the table as clean.
