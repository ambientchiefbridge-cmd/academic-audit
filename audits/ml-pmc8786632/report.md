# Audit Report: Multiple early factors anticipate post-acute COVID-19 sequelae

- Work ID: `ml-pmc8786632`
- Track: `ml-compbio`
- PMCID: `PMC8786632`
- Journal: Cell (DOI 10.1016/j.cell.2022.01.014, 2022)

## Target Work & Canonical Source Anchors

- `pmc_pmc8786632` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8786632&retmode=xml` (cached as `PMC8786632_fullText.xml` in the local cache)

The target is a longitudinal multi-omic study of COVID-19 patients and post-acute sequelae (PASC). The primary cohort (INCOV) has 209 patients, paired with 457 healthy controls. A second cohort (HAARVI) has 100 patients. Table 1 gives demographics and clinical characteristics for the three groups as counts with percentages in the form "percent (count/denominator)". The precheck found two tables, fourteen figures, seven supplement references, and no retractions or prior scrutiny notices.

## Audited Claims & Verbatim Quotes

The table's methods note reads: "Categorical variables were shown in percentages (number of the observation/total number of patients)." Each printed percentage cell in Table 1 was quoted with `desk.py quote` using its row label and the printed cells of that row. The Results state that the primary cohort "(INCOV) of 209 patients" was paired with "457 healthy controls". Those denominators match the Table 1 headers.

Table 1 contains 43 percentage cells with a printed count and denominator. Each cell was checked for whether the printed percentage equals the count divided by the denominator, rounded to whole percent. Printed values, derived values (the exact percentages), and the summed counts are distinguished below. No value was read from a figure image.

## Deterministic Forensic Verification

Rows run: 43 percentage cells. Rows sealed: 42. Each sealed row is a `contingency` check with `reported_percentages` set to one count, its denominator, and its printed whole-percent value, with the table row total equal to the denominator. All 42 returned REPRODUCED_CLEAN with zero anomalies. The check uses the methods quote above as its falsification field.

One cell was not sealed. Diabetes in INCOV is printed as 23% (47/209). The exact value is 47/209 = 22.49%, which rounds to 22. The gap to the rounding bound is 0.01 point, below the 0.2-point threshold in the audit rules, so the cell is recorded here and left out of the checks.

Discrepancies seen but not counted. (1) Diabetes INCOV, printed 23%, exact 22.49%, miss of 0.01 point below the 22.5 bound. The printed 23% is consistent with 48 or 49 of 209 (48/209 = 22.97%; 49/209 = 23.44%). The subcategory counts in the same table (Type 1 diabetes 2/209 and Type 2 diabetes 45/209) sum to 47, and their printed percentages (1% and 22%) sum to 23%. The percentage and the subcategory counts therefore do not point to one different count, and this report does not assert one. (2) Category rows are not partitions. The INCOV ethnicity rows sum to 201 of 209 (32 + 169), and the HAARVI rows sum to 99 of 100 (3 + 96). The INCOV race rows sum to 166 of 209, and the HAARVI race rows sum to 112 of 100. The paper does not state these rows as mutually exclusive or exhaustive, so these sums are not counted. (3) The header "Blood draw (n = 525)" is not reconciled to any row in the table.

Near-threshold rows, recomputed from count over denominator: Congestive heart failure in INCOV (14/209, exact 6.70%, printed 7%, 0.20 point above the 6.5 bound); ICU admission in INCOV (62/209, exact 29.67%, printed 30%, 0.17 point above the 29.5 bound); Coronary artery disease in INCOV (16/209, exact 7.66%, printed 8%, 0.16 point above the 7.5 bound); Type 2 diabetes in INCOV (45/209, exact 21.53%, printed 22%, 0.03 point above the 21.5 bound). Each of these rows reproduces and is sealed. The diabetes row above is the only row that does not reproduce.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the logic of each sealed check. A printed count and denominator give an exact percentage, which is compared with the printed whole-percent value under the rounding interval of half a percentage point. For the diabetes row, the printed 23 is reproduced only by counts of 48 or 49 out of 209 (48/209 = 22.97%, 49/209 = 23.44%), not by the printed count of 47 (22.49%). No count was changed to make a sealed row reproduce; the sealed rows reproduce as printed.

Sensitivity to rounding is small for all 42 sealed rows. The largest gap between an exact percentage and its printed value is 0.48 point, for the healthy-control female cell (272/457, exact 59.52%, printed 60%). The next largest are 0.47 point for Type 2 diabetes in INCOV (45/209, exact 21.53%, printed 22%) and 0.46 point for respiratory support in INCOV (118/209, exact 56.46%, printed 56%). Every sealed row stays inside its half-point rounding interval.

## Falsification Checks & Alternative Explanations

The methods note states that categorical variables were shown as percentages with the number and total stated in the cell, which is the form the checks assume. The checks would not be expected to match if the printed percentages used a different denominator, such as only non-missing responses. The paper's table gives the denominators explicitly in each cell (for example 209, 100, and 457), which rules out a different denominator for the sealed rows.

Alternative explanations considered. A printed percentage could reflect a truncated rather than rounded value; for the sealed rows the printed value agrees with rounding in all 42 cases, and the single disagreement (diabetes) is one that truncation would not explain (truncation of 22.49 gives 22, not 23). A printed count could be a typographical error; the diabetes subcategory counts (2 and 45) agree with the printed diabetes count of 47, so the count is supported by the table itself. A denominator could differ within a cohort for some variables because of missing data; the table does not state missing-data counts per row, so this is not tested here and is recorded as a limitation.

## Limitations & Scope of Verdict

This verdict covers Table 1 only. It does not test the age or BMI summaries (means, SDs, and ranges), the multi-omic measurements, the models, the figures, or the supplementary tables (Tables S1.1 to S1.4 were referenced in the Results but were not in the cache). The verdict is REPRODUCED_CLEAN because the 42 sealed checks each reproduce. These checks test the internal arithmetic of printed counts and percentages. They do not test whether the underlying data are correct, and they do not verify any inferential statistic in the paper.

Rows ran: 43. Rows sealed: 42. Rows not counted: 1 (diabetes INCOV, a rounding-level discrepancy recorded above).
