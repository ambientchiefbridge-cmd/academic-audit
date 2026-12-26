# Audit Report: Association between inflammatory biomarkers and cognitive aging.

- Work ID: `nutr-pmc9462682`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0274350`
- PMCID: `PMC9462682`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc9462682` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9462682&retmode=xml` (SHA-256: `159de32755d3b9e6c1fc8afb7a4540c42849156bf52406af0b33fa12042e847f`)

The target is a 2022 cohort article that examines 11 plasma inflammatory proteins against cognitive test scores, brain MRI volumes and incident dementia in the Framingham Heart Study Offspring cohort. Three analytic samples are described in Table 1: a neuropsychological sample of 2358 participants, an MRI sample of 2100 participants and an incident dementia sample of 1616 participants, among whom 124 developed dementia over 10 years of follow-up and 90 were clinically consistent with Alzheimer disease. The analyses use linear mixed effect models for the cross-sectional outcomes and Cox proportional hazards models for incident dementia. The canonical source is the JATS XML full text listed above. The publication timeline fields are empty in the retrieved record. The supplementary files (S1 to S8) were not retrieved.

## Audited Claims & Verbatim Quotes

Three groups of printed numbers were audited. The first is the participant table, Table 1, which gives counts with percentages over the header sample sizes. The second is the hazard ratio table for incident all-cause dementia, Table 2, and the two hazard ratio columns of Table 3, for incident Alzheimer disease and for incident mild cognitive impairment or dementia. The third is the Results text describing the CD5L association with incident Alzheimer disease. The text reads "HR = 1.22, 95% CI = (0.88, 1.36), p = 0.03, FDR = 0.15", while the Table 3 row for CD5L reads "CD5L 1.22 (1.02, 1.45) 0.03 0.15". The two statements concern the same hazard ratio, the same outcome and the same Model 1 adjustment as stated in the Table 3 footnote, so they were compared directly. Every quote used in the bundle was taken from the cached JATS XML with the verified quote tool.

## Deterministic Forensic Verification

Table 1 was checked as three one-way blocks. Each printed count was divided by its header sample size and rounded half-up to the printed whole percent. The check ran 27 printed percentages in 3 checks: 9 in the neuropsychological block (N = 2358), 7 in the MRI block (N = 2100) and 11 in the dementia block (N = 1616). All 27 reproduce. The largest difference between an exact value and its printed whole percent is 0.48 percentage points (neuropsychological female share, 53.52 printed as 54), which is inside the half-unit rounding tolerance of 0.5.

Tables 2 and 3 were checked row by row. For each of the 33 rows (11 biomarkers in each of three columns), the hazard ratio and its 95% confidence interval were converted to a log-scale standard error, a Wald z statistic and a two-sided p value, and the result was compared with the printed p value over the rounding bounds of the printed hazard ratio and both interval limits. All 33 printed p values fall inside the range produced by those bounds, so all 33 rows were sealed as passing checks. The log-scale midpoint of each printed interval also agrees with its printed hazard ratio within rounding in every row, the largest gap being 0.007 on a ratio scale of about 1.

The one discrepancy is between the Results text and Table 3. The Results text gives the CD5L and incident AD interval as (0.88, 1.36). Table 3 gives (1.02, 1.45) for the same hazard ratio, 1.22. The text interval has a log-scale midpoint of 1.09, which differs from the printed hazard ratio of 1.22. Its Wald p value computed from the printed hazard ratio is 0.073, with rounding bounds from 0.062 to 0.086, which does not include the printed p of 0.03. The Table 3 interval has a midpoint of 1.22 and gives p = 0.027, with bounds from 0.021 to 0.034, which includes the printed 0.03. This is recorded in three checks: two claim consistency mismatches (lower limit 0.88 against 1.02, a gap of 0.14; upper limit 1.36 against 1.45, a gap of 0.09) and one log-scale check of the text interval against its own hazard ratio and p value.

Checks run and sealed: 39 in total. Table 1 contributed 3 checks, Tables 2 and 3 contributed 33 checks, and the Results text contributed 3 checks. Of these, 36 pass and 3 record the same underlying mismatch. The mechanism diagram is in `diagrams/mechanism.svg`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the CD5L incident AD row, the printed hazard ratio of 1.22 and the printed p of 0.03 together imply a log-scale standard error of about 0.092 (derived from the z value at p = 0.03). A symmetric interval on the log scale with that standard error is about (1.02, 1.46). The Table 3 interval (1.02, 1.45) matches this within rounding. The Results text interval (0.88, 1.36) would correspond to a p value of about 0.07, not 0.03. A symmetric interval consistent with the printed hazard ratio and p is therefore about (1.02, 1.46). The Table 3 interval matches it within rounding, while the text interval differs at both limits.

Sensitivity to rounding was tested on every row. The widest p-value range among the 33 hazard ratio rows is 0.69 to 0.82, for the Table 3 MCI CXCL16 row, and every range still contains its printed p. The rows nearest a significance threshold are Table 2 CD14 (printed p 0.05, computed 0.050, range 0.040 to 0.061), Table 3 AD CD14 (printed p 0.02, computed 0.026, range 0.021 to 0.032) and Table 3 AD CD5L (printed p 0.03, computed 0.027, range 0.021 to 0.034). None of these rows was a mismatch under the bounds.

The printed values are all derived from the same CI-based calculation. No value in this analysis was read off a figure image. Printed values are taken from Tables 1 to 3 and the Results text. Derived values are the log-scale standard errors, z statistics, p ranges and midpoints. Counterfactual values for the text interval are derived from the printed hazard ratio and p value only.

## Falsification Checks & Alternative Explanations

The CD5L text discrepancy was tested against the following alternatives. First, a different interval method. The paper does not state an interval method for the Cox hazard ratios beyond 95% confidence intervals, and a symmetric log-scale Wald interval is the only method the printed values support. A method that is asymmetric on the log scale would have to produce a text interval whose log midpoint is 1.09 while the printed hazard ratio is 1.22, which is not indicated by any method stated in the paper. This alternative is not ruled out by the text alone, but no method named in the paper produces the text values.

Second, a single-digit transcription error. The lower limit differs by 0.14 (0.88 against 1.02) and the upper limit by 0.09 (1.36 against 1.45). Neither is a single-digit change, so a single-digit error does not account for the difference. The interval (0.88, 1.36) is, however, printed in the same Table 3 column for the two rows adjacent to CD5L: CD163 (hazard ratio 1.09) and CD56 (hazard ratio 1.10). The text interval therefore equals a neighbouring row's interval. The paper does not state how the value arose.

Third, a different model. The Table 3 footnote states Model 1 (age, sex, education level) for these hazard ratios. The Results sentence does not name a model, but it follows a reference to Table 3 and repeats the Table 3 hazard ratio, p value and FDR value exactly. The Methods describe Model 2 results for all-cause dementia, not for incident AD. A different model is therefore not supported by the text, and it would not explain why the interval disagrees with the hazard ratio and p value printed beside it.

The FDR values were not sealed. The Methods state that FDR is computed over 11 tests multiplied by the number of outcomes in each set. Under a family of 11 tests, the Benjamini-Hochberg procedure applied to the printed Table 2 p values is consistent with the printed FDR values once the rounding of the p values is allowed for. For CD5L the printed p of 0.02 gives 0.22, and an unrounded p of up to 0.025 gives up to 0.275, a range that contains the printed 0.25. The family size is not fixed by the text, so no check was sealed.

Other statements were not sealed. The Abstract and Results describe the neuropsychological and MRI samples as about 54 percent female. The printed MRI share is 53.5 percent (1123 of 2100), and the Results wording uses an approximate sign. Neither wording is a deterministic printed quantity, so both are listed as inconclusive. The Discussion groups CXCL16 with smaller total brain volume and CD56 with larger volume. The Results list only CD14, CD5L and sRAGE as significant for total brain volume in the primary model, and the CXCL16 and CD56 volume results appear only in supplementary tables that were not retrieved, so these statements cannot be tested here.

Several regression values appear only in the text: the SIM test betas, the total brain volume betas, the MPO non-carrier beta with its standard error and FDR, and the sRAGE non-carrier beta with its standard error and FDR. None prints a confidence interval, a t statistic or the degrees of freedom, so a regression consistency test is not substantive for any of them. They are listed as untested.

## Limitations & Scope of Verdict

The verdict covers the printed Tables 1 to 3 and the Results text in the retrieved JATS XML. The supplementary tables and figures (S1 to S8, including the Table S3, S4 and S5 values and the Model 2 sensitivity results) were not retrieved, so no claim that depends on them was tested. Figure values were not read. The raw cohort data are not available to this audit, so all tests are reconstructions from printed values.

The verdict is FINDING_CONFIRMED on the basis of one text-against-table mismatch, recorded in three checks. Its headline impact is recorded as unclear. The paper's conclusion describes CD5L as marginally associated with incident AD dementia, which the Table 3 interval supports; the text interval would instead suggest a weaker association. The finding is provisional.

Passing checks do not establish that unexamined claims are correct. The 36 passing checks cover the printed percentages and hazard ratio rows only. The unsealed items listed above, including the FDR family, the approximate sex-share wording, the Discussion statements about brain volume and the supplement-only regression values, remain open and are not included in any verdict.
