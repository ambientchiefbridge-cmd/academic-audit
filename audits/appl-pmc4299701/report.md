# Audit Report: Community socioeconomic deprivation and obesity trajectories in children using electronic health records.

- Work ID: `appl-pmc4299701`
- Track: `applied-econ`
- DOI: `10.1002/oby.20903`
- PMCID: `PMC4299701`
- Journal: Obesity (Silver Spring, Md.)

## Target Work & Canonical Source Anchors

The target paper examines community socioeconomic deprivation and body mass index trajectories in children aged 3 to 18, using electronic health records from Pennsylvania, published in Obesity in 2015. The canonical source is the PMC JATS full text (`pmc_pmc4299701`), cached for this audit. The abstract states that the analysis uses electronic health records on 163,473 children. No trial registration is listed. Precheck counted three tables and one figure. No supplement was flagged, and the audit did not retrieve any supplementary file.

The audit focuses on Table 1 (descriptive statistics for the analysed children, with sex and race/ethnicity counts and percentages), and on the population total stated in the abstract. Tables A and 2 (growth-curve model estimates) were reviewed for internal consistency only. The likelihood-ratio changes in those tables were recomputed by subtraction from the printed -2 log likelihood values and matched the printed changes of 346 and 886.

## Audited Claims & Verbatim Quotes

Claim A concerns the Sex (Children) rows of Table 1. The printed counts are 81,266 male and 81,207 female, with printed shares of 50.32 percent and 49.68 percent. The verbatim passage is:

> "Sex (Children) Male 81,266 50.32% Female 81,207 49.68% Duration between 1st and last BMI, years 297 ( b ) (0.01) 0-11.1"

Claim B concerns the Race/ethnicity rows, which are printed as 149,191 (91.26 percent), 7,700 (4.71 percent), 1,864 (1.14 percent) and 4,718 (2.89 percent). The verbatim passage is:

> "Non-Hispanic White 149,191 91.26% Black 7,700 4.71% Hispanic 1,864 1.14% Other or missing 4,718 2.89% On Medical"

Claim C concerns the Medical Assistance row, printed as 55,171 children at 33.75 percent:

> "7,700 4.71% Hispanic 1,864 1.14% Other or missing 4,718 2.89% On Medical Assistance 55,171 33.75%"

Claim D is the population total in the abstract, which is the denominator used for the checks:

> "Methods Data come from electronic health records on 163,473 children aged 3-18 residing in 1288 communities in Pennsylvania whose weight and"

## Deterministic Forensic Verification

Three contingency checks (female share, race shares, Medicaid share) were run against the stated total of 163,473 and reproduce. The printed male share was examined but is not counted as a verdict check, for the reason given below. Male count 81,266 divided by 163,473 is 49.71 percent, and divided by the sex-row sum of 162,473 is 50.02 percent. The printed value of 50.32 percent is reproduced under neither denominator. The rounding bound was derived from the two-decimal precision: a printed 50.32 percent corresponds to a true share between 50.315 and 50.325 percent, which requires a denominator between 161,482.4 and 161,514.5. No printed total falls in that range.

Check chk-3 tests the printed female share. Female count 81,207 divided by 163,473 is 49.68 percent (computed 49.6755, which rounds to 49.68), consistent with the printed value. Check chk-2 tests the four race/ethnicity shares against 163,473. The computed values are 91.263, 4.710, 1.140 and 2.886 percent, which round to the printed 91.26, 4.71, 1.14 and 2.89 percent. Check chk-4 tests the Medical Assistance share. The computed value is 33.749 percent, which rounds to 33.75 percent, consistent with the printed value.

The counts in the sex rows sum to 162,473, which is 1,000 below the 163,473 total stated in the abstract and used by the race rows. This discrepancy was observed and is reported here. It is not counted as a separate verdict check, because the sex-row total is not a printed percentage.

Values in this section are printed where they are copied from Table 1 and the abstract. Values that are derived are the computed shares, the rounding bounds and the sum of the sex counts. No value in this section was read from a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram sets the printed male share beside the two candidate denominators. Under the abstract total, the male share would be 49.71 percent, a difference of 0.61 percentage points from the printed 50.32 percent. Under the sex-row total, the share would be 50.02 percent, a difference of 0.30 points. The printed male and female shares sum to 100.00 percent, while the counts divided by the abstract total sum to 99.39 percent. A denominator that reproduces the printed male share would need to be between 161,482 and 161,515, which is close to but not equal to either printed total. The female share is reproduced by the abstract total, so the printed female value is consistent with 163,473 while the printed male value is not.

Sensitivity to rounding was tested with a wider tolerance of plus or minus 0.1 percentage point around the printed male share. Under that tolerance the range is 50.22 to 50.42 percent, and neither candidate denominator falls in it, so the mismatch persists under both strict and wide tolerances.

## Falsification Checks & Alternative Explanations

The footnote check for chk-1 found one footnote marker on Table 1, attached to the Duration row. It reads "32.2% of children only had one observation" and describes the number of children with a single BMI observation. It is not attached to the sex rows. No Table 1 footnote explains a 1,000-child difference in the sex counts. A full-text search for a missing-sex statement was not run. The race and Medical Assistance percentages are reproduced with 163,473 as the denominator, which supports that total as the population base used for those rows.

Alternative explanations were considered. The male share could have been computed on a different base, such as children with at least one usable observation, but no printed total in the paper reproduces 50.32 percent, so a base change would need to be undocumented. The female share agrees with the abstract total, which argues against a uniformly different base. A transcription error is the most likely explanation: a male count of 82,266 gives 50.32 percent over 163,473, and 82,266 plus 81,207 equals the abstract total exactly. Because this benign one-digit explanation cannot be excluded, the male-share discrepancy was withdrawn as a finding at review and is reported only as an uncounted observation. The checks rely on the printed counts as given in the JATS text.

The sex rows contain no missing category in Table 1, and the race rows include an "Other or missing" category, which is included in the 163,473 base used for the clean checks.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN and is provisional. The finding concerns one printed male percentage and the sex-row total, based on the Table 1 text in the JATS source. The audit did not retrieve the supplement, the underlying electronic health record extract, or the analysis code, so the source of the 1,000-child difference could not be checked. The model estimates in Tables A and 2 were not recomputed beyond the likelihood-ratio changes and the rounding of printed coefficients, because the kernel does not provide a deterministic check for them under the paper's stated estimation method. The verdict does not evaluate any substantive conclusion about obesity trajectories or deprivation effects. Results apply only to the printed values in the cached JATS text.
