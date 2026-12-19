# Audit Report: Hesitancy in COVID-19 vaccine uptake and its associated factors among the general adult population: a cross-sectional study in six Southeast Asian countries.

- Work ID: `psyc-pmc8727234`
- Track: `psych-behavior`
- DOI: `10.1186/s41182-021-00393-1`
- PMCID: `PMC8727234`
- Journal: Tropical medicine and health

## Target Work & Canonical Source Anchors

The single source is the PMC JATS XML for PMC8727234 (`pmc_pmc8727234`; SHA-256 in `source_snapshot.json`). The paper is a descriptive cross-sectional survey of 5,260 adults in Indonesia, Malaysia, Myanmar, the Philippines, Thailand and Vietnam, fielded February to May 2021. The Methods name SPSS 26.0, Pearson chi-square tests with Bonferroni-adjusted post hoc comparisons, and a backward conditional binary logistic regression for hesitancy (yes/no). The JATS holds five tables and no figures, so no figure image was read. Precheck found no retraction, expression of concern, supplement or registry link. It flagged two ratio intervals in the Results text (Thailand and Vietnam), both examined below.

## Audited Claims & Verbatim Quotes

The Results text gives the Vietnam adjusted odds ratio as 11.28 with an interval printed as 8.22 to 1.50. Table 5 prints the same interval. The upper limit is below the lower limit, so this row is reported under discrepancies and not counted.

The Results text gives the Thailand adjusted odds ratio as 1.06, with interval 1.06 to 1.74. Table 5 prints 1.36 with the same interval, and the log-scale midpoint of the printed interval is 1.358 (derived). The text value is treated as a transcription discrepancy.

The Results text describes the Indonesia, Myanmar, Thailand and Vietnam odds ratios as increased "no hesitancy" in one paragraph and as increased hesitancy in the Results summary. Table 5 is titled hesitancy. This wording conflict is reported below and not counted.

The Table 4 price row prints the Vietnam "No" cell as 588 with a percentage of 28.5.

## Deterministic Forensic Verification

Rows run and sealed, by table:

- Table 1 (N = 5,260): all 22 printed percentages reproduce to one decimal. Five partitions (employment, education, economic status, marital status, country) each sum to 5,260. Education is sealed as chk-2. All four sibling partitions pass, so none is omitted.
- Table 2: six printed percentages reproduce against N = 5,260. The cost count (3,303) is not used in a sealed check; see the Table 3 cost discrepancy below.
- Table 3 (seven partitions, six columns): the effectiveness, acceptance, convenience, provider and hesitancy columns sum to the Table 2 totals in every partition, except that the education partition's provider column sums to 4,366, one below Table 2's 4,367. The cost column sums to 3,305 in all seven partitions, against 3,303 in Table 2. Table 3 conservation is not counted.
- Table 4 (six countries, six items): country row totals (339, 1,273, 300, 311, 2,367, 670) reconcile for five items. The price item does not reconcile (see below). Sealed: the effectiveness item (chk-1, chi-square p below 0.001). Other items were not sealed.
- Table 5 (13 rows print a p-value; Rural prints none): sealed were Secondary, Employed, Post-secondary, Low, High and Thailand (chk-3 to chk-8). Recomputed but not sealed: Age, at-most-primary, Indonesia, Myanmar and Malaysia, each consistent with the printed p. Not sealed: Unemployed and Vietnam (see discrepancies).

Total sealed checks: 8 (one contingency, one denominator conservation, six log-ratio). Each sealed check passed the kernel.

Printed percentages across Tables 1 to 4: 238 checked, 229 reproduce to the printed decimal. The nine that do not are four Table 3 cells and five price-row cells in Table 4, all listed below.

Near thresholds: the Secondary p-value, recomputed from the rounded odds ratio and bounds, ranges from 0.032 to 0.052 (derived), so the 0.05 decision is not fixed by rounding alone. Thailand's p-value ranges from 0.012 to 0.018 (derived), around the printed 0.02. Malaysia's p-value ranges from 0.159 to 0.193 (derived), printed 0.17, not near the threshold.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All values below are derived from printed numbers, not printed in the paper.

- Unemployed (Table 5): an odds ratio of 1.85 with interval 1.14 to 2.60 has a log-scale midpoint of 1.72 and a Wald p-value of about 0.003. The printed p-value of 1.85 cannot be a p-value. If the odds ratio were 1.72, the interval would be symmetric on the log scale.
- Vietnam (Table 5): an odds ratio of 11.28 with lower limit 8.22 gives an upper limit near 15.5 under a symmetric log scale (midpoint 11.29 at 15.5, 11.10 at 15.0). The printed upper limit of 1.50 fits a truncated value of that kind. This is a candidate, not an asserted correction.
- Price row (Table 4): Vietnam "No" at 558 instead of 588 makes the "No" column total 1,955, the row totals sum to 5,260, and all six printed "No" percentages reproduce (28.5 for Vietnam). At 588 the column total is 1,985 and the row sums to 5,290.
- Education and economic rows (Table 3): the printed percentages reproduce only when each row uses another row's Table 1 denominator. Secondary's effectiveness count of 1,151 over Table 1's 814 gives 141.4 percent, which cannot be a share. Over 1,484 (the Table 1 post-secondary count) it gives 77.6 percent. The other rows follow the same pattern.
- Hesitancy direction: Indonesia's hesitant share is 264 of 339 (77.9 percent) and the Philippines' is 106 of 311 (34.1 percent). The Indonesia odds ratio of 6.81 is above 1, which fits a hesitancy outcome, not the "no hesitancy" wording.
- Table 2 label: the "No hesitancy" row prints 2,592 (49.3 percent). Tables 3 and 4 use 2,592 as the hesitant total. The no-hesitancy total in Table 4 is 2,668 (50.7 percent, derived).

## Falsification Checks & Alternative Explanations

- Unemployed interval asymmetry: a profile-likelihood or other non-Wald interval would be asymmetric on the log scale. The Methods do not name the interval method. The printed p-value of 1.85 is impossible under any method, so the row is not counted.
- Vietnam upper limit: a transcription truncation explains the pattern. Not counted.
- Price cell 588: a single-cell transcription discrepancy. The derived 558 reproduces all six printed "No" percentages and the 5,260 total. Not counted.
- Table 3 label mapping: the transposed labels could be a Table 1 labelling problem rather than a Table 3 problem. The paper does not settle which. Not counted.
- Table 2 cost count of 3,303 against 3,305 in each Table 3 split: a small undisclosed exclusion would explain it, but none is stated. Not counted.
- Hesitancy direction: the authors may have coded "no hesitancy" as the outcome. The Methods coding (yes/no hesitancy) and the Table 5 title point the other way. Not counted; the wording conflict stays open.
- Small percentage misses (under 0.2 point): female hesitant 50.45 against printed 50.4; widowed or divorced hesitant 55.35 against printed 55.4; high economic status hesitant 53.00 against printed 53.1; secondary hesitant 53.84 against printed 53.9 (under the 1,484 denominator). Not counted.
- Thailand odds ratio (text 1.06, table 1.36): the table value is consistent with its interval; the text value is not explained. Not counted.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict is limited to the eight sealed checks: one contingency test, one denominator conservation check and six log-ratio interval checks. The discrepancies above are reported rather than counted, under the desk's rules for typos, truncation and label mappings, so the verdict does not mean the paper has no printed discrepancies.

The audit used only the JATS XML. No PDF, supplement, questionnaire or raw data was available. The regression covariates, the backward selection path, survey weighting and the interval method could not be recomputed. Chi-square p-values for the Table 4 items other than effectiveness, and for Table 3, were not sealed.
