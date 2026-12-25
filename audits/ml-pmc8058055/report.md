# Audit Report: Transdiagnostic dimensions of psychopathology explain individuals' unique deviations from normative neurodevelopment in brain structure.

- Work ID: `ml-pmc8058055`
- Track: `ml-compbio`
- DOI: `10.1038/s41398-021-01342-6`
- PMCID: `PMC8058055`

## Target Work & Canonical Source Anchors

- `pmc_pmc8058055` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8058055&retmode=xml`

The paper builds Gaussian process normative models of regional cortical volume in youths from the Philadelphia Neurodevelopmental Cohort. It tests whether deviations from those models predict six psychopathology dimensions better than raw volume does, and it reports regional correlations and a case-control comparison of depression and ADHD. The printed sample is 1271 participants, split into a training subset of 281 healthy participants and a testing subset of 990 participants (890 with psychopathology and 100 healthy participants). The canonical source is the PMC JATS XML. The supplementary materials were not retrieved, and the figure images were not read.

## Audited Claims & Verbatim Quotes

The audited items are the Table 1 demographic counts and percentages, the age summary in Table 1, the participant flow stated in the Methods, the abstract's description of the dimensions, and the Results statements about the regional correlations (r = 0.15 and r = 0.08 with printed p values).

Table 1 prints the sample header as "Sample Training subset Testing subset ( n = 1271) ( n = 281) ( n = 990)". The age row reads "Age, year, mean (±SD) 15.10 (±3.64) 14.79 (±3.97) 15.13 (±3.54)". The sex rows read "Male 603 (47.44) 146 (51.96) 457 (46.16) Female 668 (52.56) 135 (48.04) 533 (53.84)". The first psychopathology row reads "Psychosis spectrum 364 (28.64) 0 (0) 364 (28.64)".

## Deterministic Forensic Verification

Five contingency and subgroup checks were sealed. Two are findings: the age mean in the sample column, and the psychopathology percentages in the testing column. Three pass: the sample sex counts, the training and testing sex counts, and the sample-column psychopathology percentages. Every checked row was recomputed by hand first.

The age check uses the subgroup sizes and means in Table 1. The weighted mean is (281 × 14.79 + 990 × 15.13) / 1271 = 15.0548, which prints as 15.05. Across the rounding of the printed means (half a unit of the second decimal), the weighted mean lies between 15.0498 and 15.0598. The printed sample mean is 15.10, which lies outside that range. The gap of about 0.045 years is more than four times the two-half-unit tolerance of 0.01 years, so the check is recorded as a discrepancy.

The sex rows pass. Male and female counts sum to 1271 in the sample column, to 281 in the training column and to 990 in the testing column. Each printed percentage equals its count divided by its subset n, rounded to two decimals: for example 603/1271 = 47.44%, 146/281 = 51.96% and 457/990 = 46.16%.

The sample-column psychopathology percentages pass for all 13 categories. Each count divided by 1271 gives the printed two-decimal value, for example 364/1271 = 28.64% and 407/1271 = 32.02%. The three subset sums are consistent: the training column has no psychopathology cases, and the testing column counts equal the sample counts.

The testing-column psychopathology percentages fail for all 13 categories. The column header prints n = 990, and 364/990 = 36.77%, against a printed 28.64%. The largest gap is for oppositional defiant disorder, 407/990 = 41.11% against a printed 32.02%. Each printed percentage equals the count divided by 1271, the full sample. The sex rows in the same column use 990. The check is recorded as a discrepancy (chk-psych-testing-percent, tier 2).

Rows run: 4 Table 1 sex rows across the three columns (2 percentages on the sample column, 4 on the training and testing columns), 13 sample-column psychopathology rows, 13 testing-column psychopathology rows, and the age mean and its subgroup values. Rows sealed: 5 checks, of which 2 are findings and 3 pass.

The Methods participant flow is internally consistent: 381 healthy participants = 281 in training + 100 added to testing; 890 with psychopathology + 100 healthy = 990 in testing; 381 + 890 = 1271. The abstract's 117 symptom measures equal the 112 item-level symptoms plus the five added items in the Methods, and the six dimensions equal one overall factor plus five specific factors.

The Figure 4 correlations (r = 0.15, p = 0.002; r = 0.08, p = 0.13) were run. For a correlation over 400 parcels (about 398 degrees of freedom, which the paper does not state), the printed p values agree with the rounding of the printed r. Not sealed: the df is not stated.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the age mean, the printed sample mean of 15.10 would be reproduced by a testing-subset mean of about 15.19 with the training mean fixed at 14.79, or by a training-subset mean of about 14.99 with the testing mean fixed at 15.13. The printed SD of 3.64 is not inconsistent with the subgroup values, so the discrepancy is in the mean alone. The paper does not state a missing-data count for age, so no alternative denominator was available to account for it.

For the testing-column psychopathology cells, one change of denominator accounts for every row. Each of the 13 percentages equals the count divided by the sample total of 1271 (for example 364/1271 = 28.64%, 13/1271 = 1.02%), and none equals the count divided by the printed testing n of 990. The counts themselves are consistent with the sample column. A reader who takes the column header at face value would understate the share of the testing group with each diagnosis by a factor of 990/1271, or about 0.78.

The sensitivity of the headline result to the age mean is not established by this paper's text. The primary claims are prediction statistics and regional correlations, which were not recomputed from printed counts. The age mean and the diagnosis percentages enter only as descriptors in the printed table.

## Falsification Checks & Alternative Explanations

Benign alternatives for the age mismatch were considered. A different denominator would have to come from a missing-data count, and the paper does not disclose one for age (the methods mention missing data only for the neuroimaging quality control). A rounding convention does not close a gap of 0.045 years when the printed means are given to two decimals. A rounding of the total mean to one decimal would give 15.1, not 15.10, and would not change the conclusion. The printed SD of 3.64 is consistent with the subgroup values, which is what the kernel's pooled-SD test compares; the mean is the only quantity that fails.

For the testing-column psychopathology cells, the likely explanation is that the authors computed those percentages over the full sample. That reading fits all 13 rows, but the paper does not state it. The table note says only that individuals may be present in more than one category and that all individuals who met criteria for lifetime prevalence were in the testing subset. It gives no different base for the percentages, the column header prints n = 990, and the sex rows above use 990. The mismatch with the printed denominator therefore stands.

The sex rows and the sample psychopathology rows pass under their printed denominators. The supplementary Table S1 and S2 were not retrieved, so any model statistics or loadings they contain were not checked.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on two sealed discrepancies in Table 1: a subgroup-mean mismatch in the age row, and 13 testing-column percentages that do not use the printed column n. The severity tier is tier2_table_arithmetic, and the headline impact is recorded as does_not_affect_headline. The main claims, which concern cross-validated prediction and regional correlations, were not recomputed, because the printed values do not include the fold-level or permutation statistics needed. The supplementary materials were not downloaded. The figure images were not read, so no value read from a figure is used.
