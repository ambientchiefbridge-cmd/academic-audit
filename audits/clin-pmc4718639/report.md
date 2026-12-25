# Audit Report: Intimate Partner Violence and Depression Symptom Severity among South African Women during Pregnancy and Postpartum: Population-Based Prospective Cohort Study.

- Work ID: `clin-pmc4718639`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pmed.1001943`
- PMCID: `PMC4718639`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc4718639` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4718639&retmode=xml` (SHA-256: `7f43c63b7d0bb8f92f2a7536af7762b02e3fa4818a494199ff88d89fa40de35d`)
- `ctgov_nct00972699` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT00972699` (SHA-256: `10ddf9352ab5f298cd2f6df1a3bf2f985dd778a24732e1b1ca1df6ff252260cb`)

The target is a secondary analysis of longitudinal survey data from a cluster-randomized trial of a home-visiting intervention in Cape Town, South Africa. The Results state that 1,238 women were initially randomized, that 117 mother-child dyads were removed because the mother or child died, and that 958 (85%) remained at 36-month follow-up. Table 1 is headed as the baseline characteristics of the sample. It prints a standard clinic care arm, an intervention arm and a total column, each with counts and percentages. The precheck found four tables, one figure, three supplement files and no significance test that the nhst scanner could parse. The figure was not used for any value in this audit.

The precheck flagged registry record NCT00972699 as first submitted on 2009-09-04, about 430 days after its 2008-07 start date. That is a timing lead drawn from the registry record. It is not a count check, and no registry_diff check is sealed for it.

## Audited Claims & Verbatim Quotes

The audited claims are the printed counts and percentages of Table 1 and the sample-size statements in the Results and Abstract. The quotes below are the windows returned by `routine.py desk quote` against the cached JATS XML.

- Results: "Summary statistics for the sample are displayed in Table 1. Of 1,238 women initially randomized, there were 117 mother-child dyads in which either the mother or the child died, and these were removed from the study (and, therefore, this analysis) [68]."
- Abstract: "We conducted a secondary analysis of population-based, longitudinal data collected from 1,238 pregnant women during a 3-y cluster-randomized trial"
- Table 1, total column, partner attacked with a weapon: "Partner attacked you with weapon, past year Never 561 94.6 621 96.4 1,182 95.6 Once 17 2.9 15 2.3 32 2.6"
- Table 1, total column, monthly household income: "Monthly household income 0-499 ZAR 49 8.2 69 10.8 118 9.6 500-1,000 ZAR 88 14.8 88 13.8 176 14.3"
- Table 1, father of child: "Father of child stays with participant 311 52.4 362 56.4 673 54.5"

Table 1 prints no arm-level N. This matters for how the checks are built. Each sealed check uses the total column only, with the printed denominator of 1,238 taken from the Results sentence "Of 1,238 women initially randomized". Every count, percentage and denominator in those checks is bound to a printed token in the cached text. The arm-level cells need arm denominators that no printed token states, so they are reported below but not sealed.

## Deterministic Forensic Verification

Ten contingency checks were sealed, one per block of the Table 1 total column. Together they cover all 40 total-column count rows: 4 partner slapped, 4 partner shoved, 4 partner punched, 4 partner attacked with a weapon, 3 age bands, 5 wealth quintiles, 3 HIV serostatus, 7 monthly income, 5 single-count rows (probable depression, completed high school, employed, self-reported diabetes, self-reported hypertension) and 1 father-present row. Seven checks are REPRODUCED_CLEAN. Three carry FINDING_CONFIRMED defects.

- chk-t1-total-partner-weapon (defect): the four total counts sum to 1,237, one below the printed 1,238. The printed 95.6 for Never reproduces as 1,182/1,237 (95.554) but not as 1,182/1,238 (95.477).
- chk-t1-total-monthly-income (defect): the seven total counts sum to 1,233, five below the printed 1,238. Four printed percentages (9.6, 14.3, 27.7, 36.7) reproduce on 1,233 and not on 1,238.
- chk-t1-total-father-present (defect): 673 of 1,238 is 54.362, which rounds to 54.4 and not to the printed 54.5. The printed value reproduces on a denominator of 1,234 (54.538) or 1,235 (54.494).

The seven clean checks are partner slapped, partner shoved, partner punched, age, wealth quintile, HIV serostatus and the single-count rows. Their counts sum to 1,238 where a sum is printed or implied, and all of their printed percentages reproduce at the printed precision on 1,238.

Rows run and sealed: 40 total-column count rows were run and 40 were sealed in 10 checks. The 80 arm-level cells were run as recomputations but not sealed, for the reason given below. Tables 2, 3 and 4 contributed zero sealed checks.

Arm-level cells, not sealed. Recomputed on the arm denominators implied by the complete blocks (594 standard, 644 intervention), the following cells miss their printed percentages: standard Never for partner attacked with a weapon (561/594 = 94.444, printed 94.6); intervention values for monthly income 0-499 (69/644 = 10.714, printed 10.8), 500-1,000 (88/644 = 13.665, printed 13.8), 1,001-2,000 (177/644 = 27.484, printed 27.7), 2,001-5,000 (226/644 = 35.093, printed 35.4) and 5,001-8,000 (44/644 = 6.832, printed 6.9); and the intervention father-present value (362/644 = 56.211, printed 56.4). These misses are consistent with the total-column findings. The standard-arm weapon counts sum to 593 and the intervention income counts sum to 639, and the father-present intervention percentage reproduces only on 642. Because Table 1 prints no arm N, none of these can be bound to a printed token, so they are reported here as observed and not sealed.

Tables 2, 3 and 4 were read and not sealed. They print 22, 16 and 22 estimate rows. Each row gives a coefficient or marginal effect with a 95% CI, and no standard error, t statistic or p-value is printed for any of them. The regression_consistency check cannot test a coefficient on that basis, and CI-midpoint containment is not substantive under the runbook. The abstract coefficient b = 1.04 (95% CI 0.61 to 1.47) matches the printed Table 2 Mean row. That match is recorded as untested.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Values in this audit are of three kinds. Printed values are the counts and percentages in Table 1 and the 1,238 in the Results. Derived values are the block sums, the exact quotients (100 times count over denominator, computed in Python with no rounding until the final comparison) and the alternative denominators tested below. No value was read off a figure image.

Rounding bounds were computed, not asserted. A printed percentage is consistent with a count and denominator when the exact quotient rounds, half-up, to the printed decimal. The kernel allows no slack beyond that rule. On the printed denominator of 1,238, the father-present percentage misses by 0.14 points (54.362 against 54.5), and the four monthly-income percentages miss by 0.07 to 0.19 points (9.532 against 9.6, 14.216 against 14.3, 27.544 against 27.7, 36.511 against 36.7). Each miss is beyond the half-unit tolerance of 0.05 at one decimal.

Sensitivity. The weapon-attack total closes with a one-unit change in one cell: Never 1,182 to 1,183 makes the sum 1,238 and gives 95.557, which prints as 95.6. Adding five to one monthly-income cell would close that sum but would not reproduce all four percentages on 1,238. The father-present percentage reproduces on 1,234 or 1,235, which is four or three fewer than the printed total. On 1,238 it needs a count of 675 (54.523) instead of the printed 673. The arm-level findings in the previous section depend on denominators the paper does not print, so they are reported as observed, not sealed.

Table 1 does not feed the regression coefficients in Tables 2 to 4, which print their own estimates. No mechanism in the table counts reaches those estimates.

## Falsification Checks & Alternative Explanations

Each defect was rerun under the benign alternatives the paper does not rule out.

- Missing data. The most plausible benign explanation for all three defects is undisclosed missing values that differ by variable. The paper prints no missing-data footnote under Table 1 and no missing-income count. Under that explanation the income block is computed on 639 intervention respondents and 1,233 in total, and the father-present row on 642 and 1,234 or 1,235. The weapon-attack block is computed on 593 standard-arm respondents and 1,237 in total, where 561/593 = 94.604 matches the printed 94.6. The paper states none of this, so the rerun does not clear the defects. They remain sealed as findings.
- Rounding. Integer-printed values were tested at zero decimals. Values printed without a decimal, such as 4, 12 and 20 in the total column, reproduce at zero decimals on their exact quotients (50/1,238 = 4.04, 149/1,238 = 12.04, 247/1,238 = 19.95).
- Transcription. The weapon-attack defect is a one-unit difference in the printed counts. A transcription difference is a possible explanation and is stated as such. The sealed check is not weakened by it.
- Population. The Results say 117 dyads were removed "from the study (and, therefore, this analysis)", which implies an analytic N of 1,121 if removal applies to baseline. Table 1 is headed as the sample. Its total column sums to 1,238 in six of the ten blocks, and the printed percentages in those blocks are computed on 1,238, the initially randomized count. Whether Table 1 includes the removed dyads is not stated in the table or its footnotes. This is recorded as inconclusive and is not sealed, because the two populations are not labeled in the table.
- Retrospective registration. The registry start is 2008-07 and the first submission is 2009-09-04. The article states no registration date, so this is recorded as a lead only.

Near-threshold rows (sealed total-column rows whose exact value lies within 0.01 percentage points of a rounding boundary): partner-shoved 986/1,238 = 79.645 (printed 79.6); partner-punched 1,105/1,238 = 89.257 (printed 89.3); partner-punched 65/1,238 = 5.250 (printed 5.3); partner-punched 18/1,238 = 1.454 (printed 1.5); partner-weapon 8/1,238 = 0.646 (printed 0.6); wealth-quintile 325/1,238 = 26.252 (printed 26.3); hiv-serostatus 107/1,238 = 8.643 (printed 8.6); monthly-income 39/1,238 = 3.150 (printed 3.2).

Rows that miss on the printed denominator 1,238 or on the total-column sum: partner-weapon 1,182/1,238 = 95.477 (printed 95.6), half-up gives 95.5; monthly-income 118/1,238 = 9.532 (printed 9.6), half-up gives 9.5; monthly-income 176/1,238 = 14.216 (printed 14.3), half-up gives 14.2; monthly-income 341/1,238 = 27.544 (printed 27.7), half-up gives 27.5; monthly-income 452/1,238 = 36.511 (printed 36.7), half-up gives 36.5; father-present 673/1,238 = 54.362 (printed 54.5), half-up gives 54.4.

## Limitations & Scope of Verdict

This audit covers Table 1 only. It checks counts and printed percentages in the total column, which is the part of the table that can be bound to printed tokens. It does not verify the arm-level cells, which need denominators the paper does not print. It does not verify the regression models, the quantile estimates or the confidence intervals in Tables 2 to 4, because those are not substantive under the runbook. The three supplement files were not examined, and the figure was not used. The cached JATS XML is the only source for the table values, and the registry record was used only for its dates.

The verdict is FINDING_CONFIRMED. It rests on three total-column arithmetic defects in the descriptive Table 1: a one-unit weapon-attack sum, a five-respondent monthly-income gap with no missing-data footnote, and a father-present percentage that does not reproduce from its count. None of these defects is shown to alter the regression estimates or the headline association. The severity tier is tier2_table_arithmetic and the headline impact is does_not_affect_headline.

Counts for this report: 10 checks sealed, covering 40 total-column rows. Seven checks are REPRODUCED_CLEAN and three carry FINDING_CONFIRMED defects. The arm-level cells and Tables 2 to 4 are reported without sealed checks, and the scope is limited to the printed tokens in the cached article.
