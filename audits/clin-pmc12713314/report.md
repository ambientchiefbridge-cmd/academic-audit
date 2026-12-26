# Audit Report: Accuracy of Smartwatches in the Detection of Atrial Fibrillation: A Systematic Review and Diagnostic Meta-Analysis.

- Work ID: `clin-pmc12713314`
- Track: `clinical-trials`
- DOI: `10.1016/j.jacadv.2025.102133`
- PMCID: `PMC12713314`
- Journal: JACC. Advances

## Target Work & Canonical Source Anchors

This audit covers the main text and Table 1 of a 2025 systematic review and diagnostic meta-analysis of smartwatch detection of atrial fibrillation (AF). The paper reports 26 included studies. Its canonical source is the PMC JATS XML listed first below. The two ClinicalTrials.gov records are cached as anchors only because the Discussion names them as ongoing comparisons; no result in the paper is drawn from them, and no outcome claim from either record is audited. Supplemental figures and tables were not retrieved, and the figure images were not retrieved, so no value was read off a figure. Crossref notices dated before the audit list an erratum dated 2026-05-01, which is recorded in the proof's prior-scrutiny field. The text of that correction was not available in the retrieved record, so this audit does not state which values, if any, it changes.

- `pmc_pmc12713314` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12713314&retmode=xml` (SHA-256: `8b7ee607f2aa8db2ccf33167bb7872e825e38930bf8ce77127a70d0932bbc8c2`)
- `ctgov_nct04276441` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04276441` (SHA-256: `722c091aebe4b59dae6654cd8e1bd76e8117bd0f7a4ed0fb6bbf17189ce817d5`)
- `ctgov_nct05836987` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05836987` (SHA-256: `5abae1421cdb22277c16a86cf1def3ea1863f2cfb380eadcefabf3706dc9cb51`)

## Audited Claims & Verbatim Quotes

The Abstract, the Results paragraphs, the Figure 4 legend, the PRISMA flow text and Table 1 were compared. Six sealed Abstract-to-Results or Results-to-legend pairs disagree on a printed value. The Abstract gives 17,349 patients, where the Characteristics paragraph gives 17,379 and the Table 1 Sample Size column sums to 17,379 (derived). The Abstract gives overall specificity as 97%, where the Results give 96.12% (95% CI 94.12% to 97.82%). The Results give pooled specificity as 96.12% in one place and 96.40% in the Figure 4 legend, with identical CIs. The Abstract's lower 95% limits for Withings sensitivity and specificity (75% and 88%) disagree with the Results (67.19% and 84.26%). One further pair disagrees and is not sealed: the Abstract's upper limit for Withings sensitivity (96%) against the Results (96.71%, which rounds to 97%). The Abstract's Samsung sensitivity heterogeneity (I2 = 92%) disagrees with the Results (I2 = 74%). The search flow reads 1,343 articles identified, 773 duplicates and 569 abstracts screened; 773 plus 569 is 1,342, and the PRISMA caption text prints 1,342 records.

Table 1 prints, for 25 studies, a count and a percentage under AF Prevalence (%) beside a Sample Size column. Each printed percentage was recomputed as count divided by the same row's Sample Size and rounded to the printed decimals. Eleven rows reproduce. Fourteen do not, and each is sealed as its own check. One study (Pan et al, 2025) prints a percentage with no count.

## Deterministic Forensic Verification

Rows run: 25 Table 1 rows with a printed count (each recomputed), 1 percentage-only row, 7 Abstract and Results comparisons (6 of them sealed), 1 search-flow comparison, and 1 pooled odds ratio recomputed by hand. Sealed: 22 checks in total; the odds ratio, the Withings upper limit and the percentage-only row are not sealed (see below). Of these, 21 are confirmed discrepancies (14 Table 1 rows, 6 claim comparisons, 1 search-flow comparison) and 1 reproduces (the 11 Table 1 rows that reproduce, checked together).

Not sealed, with reasons: (1) the pooled diagnostic odds ratio 386.59 with CI 101.33 to 1474 is printed with comma decimal separators (386, 59 and 101,33), which the kernel cannot bind; by hand, the log-scale midpoint of the printed limits is about 386.47 (derived), outside their rounding range of 386.40 to 386.55 (derived), so this row would fail if it could be bound. (2) Pan et al, 2025 prints 7.9% with Sample Size 78 and no count; 6/78 = 7.7% and 7/78 = 9.0% (derived), so no whole count fits, but the paper says some studies excluded poor recordings and this row prints low-quality shares of 45.4% (PPG) and 12.8% (ECG), so the analysed denominator is not stated. (3) The pooled prevalence of 111 per 1,000 has no stated pooling method; a crude ratio of the printed counts to the printed sample sizes gives about 117 per 1,000 (derived), and that input includes the 14 rows that do not reproduce. (4) The Withings upper sensitivity limit is 96% in the Abstract and 96.71% in the Results. The gap of 0.71 points is outside rounding, so this row would fail, but the value is printed directly after a hyphen, which the binding step reads as a sign, so it could not be bound.

Consistent by hand, not sealed: the Deeks slope of 3.80 with CI 0.02 to 7.57 and P = 0.048 (24 residual df, derived from 26 studies); the CI implies a standard error of about 1.83 (derived), and the two-sided p over the rounding bounds runs from 0.0481 to 0.0492 (derived), which contains 0.048. The Abstract's overall sensitivity (95%, CI 92% to 97%), the Results' pooled sensitivity (94.81%, CI 91.94% to 96.70%) and the Figure 3 legend agree within rounding. Abstract I2 values for Apple Watch, Withings specificity and the other Samsung specificity values agree within rounding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The table below gives each sealed Table 1 row. Recomputed values and implied denominators are derived. The printed percentage is the value in the paper; a denominator range is the set of whole numbers that rounds to the printed percentage at its printed decimals.

| Study | Count | Sample Size | Printed % | Recomputed % (derived) | Denominator implied by printed % (derived) |
| --- | ---: | ---: | ---: | ---: | --- |
| Müller et al, 2024 | 18 | 93 | 19.3 | 19.35 | none integer (93.02 to 93.5) |
| Ding et al, 2023 | 6 | 57 | 6.67 | 10.53 | 90 (89.9 to 90.0) |
| Pepplinkhuizen et al, 2022 | 65 | 74 | 50.3 | 87.84 | none integer (129.1 to 129.4) |
| Alnasser et al, 2023 | 34 | 469 | 7.20 | 7.25 | 472 (471.9 to 472.6) |
| Scholsten et al, 2022 | 187 | 220 | 45 | 85.00 | 411 to 420 |
| Avram et al, 2021 | 107 | 204 | 53 | 52.45 | 201 to 203; about 202 after the printed 1% low-quality exclusion |
| Bumgarner et al, 2018 | 91 | 100 | 54 | 91.00 | 167 to 170 |
| Rajakariar et al, 2020 | 38 | 218 | 19 | 17.43 | 195 to 205 |
| Wasserlauf et al, 2019 | 18 | 26 | 75 | 69.23 | 24 (23.8 to 24.2) |
| Ding et al, 2019 | 63 | 40 | 20 | 157.50 | 308 to 323; the count exceeds the Sample Size |
| Tison et al, 2018 | 64 | 9,750 | 4 | 0.66 | 1,423 to 1,828 |
| Perez et al, 2019 | 153 | 2,161 | 34 | 7.08 | 444 to 456 |
| Bashar et al, 2019 | 55 | 46 | 17.5 | 119.57 | 314 to 315; the count exceeds the Sample Size |
| Chang et al, 2022 | 116 | 200 | 56 | 58.00 | 206 to 209 |

Mechanism. The printed percentages cannot be produced from the printed sample sizes for these 14 rows, and in two rows (Ding et al, 2019 and Bashar et al, 2019) the printed count exceeds the printed sample size. The paper prints no separate denominator for this column. A plausible mechanism is that the percentage was computed on a different set of participants or recordings, for example analysable recordings after exclusion, but the paper does not say so. The Avram et al row is the one case where a stated exclusion reproduces the printed value: excluding the printed 1% low-quality recordings gives about 202 analysed participants, and 107/202 = 52.97%, which rounds to 53 (derived). The check stays sealed because five other rows with a printed low-quality share (Wouters, Campo, Racine, Pasli and Badertscher) reproduce on the full Sample Size, so the column does not follow that exclusion.

Sensitivity. The tolerance used is half a unit of the printed precision. The Müller row recomputes to 19.355 (derived), 0.055 from the printed 19.3, which is 0.005 beyond the half-unit tolerance of 0.05; it is a minor rounding-size difference and is tiered as such. The Alnasser row recomputes to 7.2495 (derived), which rounds to 7.25 at two decimals against a printed 7.20; at one decimal it rounds to 7.2, so the difference is a precision difference in the printed value and is tiered as minor. The other twelve rows miss by more than 0.5 percentage points, and in several cases by tens of points.

Claim comparisons. The Withings lower limits differ from the Abstract by 7.81 points (sensitivity) and 3.74 points (specificity), derived. The Withings upper sensitivity limit differs by 0.71 points (derived). The overall specificity differs by 0.88 points (derived) from the Abstract's 97%; no printed Results value rounds to 97. The legend difference is 0.28 points (derived). The Samsung I2 gap is 18 points. Each of these is outside two half-units of the printed precision.

## Falsification Checks & Alternative Explanations

Alternative explanations for the Table 1 rows: (a) a denominator other than the printed Sample Size, such as analysable recordings or participants after exclusion; the paper states that some studies excluded poor recordings but does not give per-study denominators, so this was recorded as a counterfactual and not used to clear a check. (b) A transcription or typographical change in the count, the percentage or the sample size; for the Alnasser row, a one-digit change of the sample size from 469 to 472 reproduces the printed percentage (derived), and for the Wasserlauf et al 2019 row, a denominator of 24 reproduces it (derived). Neither reading can be confirmed from the text, so both rows remain sealed.

Alternative explanations for the claim comparisons: (a) the Abstract may use a different model or sub-analysis for the Withings and Samsung values; the paper names no such analysis and gives the same device names in both places. (b) The one-digit difference in the flow count is the only arithmetic explanation found: changing 1,343 to 1,342 closes the sum, and the PRISMA caption already prints 1,342. (c) Rounding of published CIs cannot account for gaps of more than two half-units.

Checks that were not sealed because a benign reading remains open: the comma-decimal odds ratio (the kernel cannot bind it), the Pan et al percentage (the analysed denominator is not stated), and the pooled prevalence (the pooling method is not stated). The Deeks slope is consistent with a 24-df test and was not sealed.

## Limitations & Scope of Verdict

The verdict covers the main text, the Abstract and Table 1 of the paper as retrieved from the PMC JATS XML. Supplemental figures and tables were not retrieved, so the funnel plot, leave-one-out analyses, NPV and PPV forest plots, and the meta-regression tables were not checked. The figure images were not retrieved, so no value was read off a figure, and the PRISMA counts were taken from the caption and Results text.

The per-study two-by-two tables are not printed, so the bivariate pooled sensitivity, specificity and AUC could not be refitted. The pooled values were checked only for agreement between the Abstract, the Results and the figure legends, and for CI containment where a point estimate is printed.

The sealed items are arithmetic and internal-consistency findings. They do not establish that any study's underlying data are wrong. The pooled sensitivity (94.81%) and specificity (96.12%) printed in the Results were not refitted, so the paper's qualitative accuracy claim is not tested here; the sealed items concern the Abstract's specificity point, the Withings lower limits, the Samsung heterogeneity value, the Table 1 percentages and the search-flow count. Where a value was derived by hand, the report says so. The clean status applies only to the 11 Table 1 rows checked together.
