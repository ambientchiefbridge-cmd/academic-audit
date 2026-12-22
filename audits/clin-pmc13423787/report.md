# Audit Report: Effect modification of late surfactant treatment by patent ductus arteriosus status in ventilated preterm infants: a secondary analysis of a randomized clinical trial.

- Work ID: `clin-pmc13423787`
- Track: `clinical-trials`
- DOI: `10.1038/s41372-026-02705-x`
- PMCID: `PMC13423787`
- Journal: Journal of perinatology : official journal of the California Perinatal Association

## Target Work & Canonical Source Anchors

- `pmc_pmc13423787` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13423787&retmode=xml` (SHA-256: `1a6bd41aab6af7932c847890bf72b930f07b5d38d7a2267066f4eb13c7405c48`)
- `ctgov_nct01022580` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01022580` (SHA-256: `4a34d1817ac93728e2084de3c8efca6800b5365b8739d8d700c72ab059586c83`)

The study is a post hoc secondary analysis of TOLSURF, a trial of late surfactant in 511 infants born before 28 weeks' gestation who were ventilated and receiving inhaled nitric oxide. All 511 infants were analyzed: 252 received late surfactant and 259 were in the control arm. PDA presence was defined two ways: definition A (medical treatment or ligation, 184 infants) and definition B (ligation only, 106 infants). The primary outcomes were survival without bronchopulmonary dysplasia (BPD) at 36 and 40 weeks' postmenstrual age. Every number below was taken from the JATS tables and text. The ClinicalTrials.gov record was not used for any recomputed value. Figures: none in this record. Values are labelled printed (copied from the paper), derived (computed from printed values), or unavailable (blank in the source).

## Audited Claims & Verbatim Quotes

The Results state: "All 511 infants from TOLSURF were included in the analysis; of these, 252 received late surfactant, and 259 were in the control arm." They also state: "There were no significant differences in the other baseline characteristics (Table 2)." The race/ethnicity block of Table 2 prints "0.58" for definition A and "0.25" for definition B. The Methods name the test: "the chi-square test or Fisher's exact test for categorical variables, as appropriate", and state that "All reported p values are two-sided."

The Results summary states that no interaction was detected at 36 weeks for definition B (p = 0.33) and at 40 weeks for definition A (p = 0.84). Table 3 prints 0.84 for the 36-week definition B row and 0.33 for the 40-week definition A row.

## Deterministic Forensic Verification

Seven checks were sealed, all REPRODUCED_CLEAN. They are the six Table 2 two-by-two comparisons (male sex, antenatal corticosteroids and randomized arm, under each PDA definition) and the five-by-two race/ethnicity comparison under definition B. Each printed p-value reproduces with the uncorrected Pearson chi-square (for example, male sex under definition B: derived 0.777, printed 0.78).

The race/ethnicity block under definition A was run and not sealed. As printed, its no-PDA column has a blank Black cell followed by 123, 31, 160 and 11 against Hispanic, White, Other and More than 1 race. Read that way, the four complete rows give a chi-square p of 9.5e-38 against 0.58 printed, and the category totals disagree with definition B. The next section shows that a one-row displacement accounts for all of this.

Percentages were recomputed for all 104 k/n cells in Tables 3 to 5; 102 reproduce. The 51 odds ratios with printed CIs have geometric midpoints within 0.007 of the printed OR. The interaction p-values were not reproduced (see the Falsification section).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Moving the definition A no-PDA column down one row gives Black 123, Hispanic 31, White 160, Other 11 and, by subtraction from 327, More than 1 race 2. Cohort totals across the two PDA groups then become 188, 56, 244, 19 and 4. These equal the definition B totals (38 + 150, 16 + 40, 45 + 199, 5 + 14 and 2 + 2) in every category. The five-row chi-square on the realigned counts gives p = 0.576, which rounds to the printed 0.58. The printed percentages travel with their counts, so they are unaffected.

The last value, 2, is derived and is not printed in the source. The realignment is an inference from the printed numbers, but it resolves the blank cell, five category totals and the p-value together, so the block is treated as a table layout error and not as a statistical discrepancy.

## Falsification Checks & Alternative Explanations

The race/ethnicity block under definition A has a benign explanation, the one-row displacement described above, and is therefore not a finding. The audit cannot tell whether the displacement is in the published article or only in the deposited XML.

Non-findings, reported only: (1) Randomized, definition A, no-PDA late surfactant prints 49.9%; 163/327 = 49.847%. (2) Race, definition B, Black prints 35.9%; 38/106 = 35.849%. (3) Race, definition A, Other prints 4.4%; 8/184 = 4.348%. Each lies outside its one-decimal rounding interval by 0.001 to 0.003 points, inside the 0.2-point tolerance. (4) Table 4, No Pulmonary Morbidity, PDA: 29/75 prints 29.3%, but 22/75 would give 29.3%; 16/85 prints 18.2%, but 18.8% is the computed value and 16/88 would give 18.2%. These are single-cell changes and are not counted. (5) The Results summary p-values for 36-week definition B and 40-week definition A are reversed relative to Table 3. Both are non-significant. (6) Subgroup counts in Table 3 sum to 251 for late surfactant and 256 to 258 for control, against printed group sizes of 252 and 259. Methods state that missing data were excluded, but the per-outcome counts are not printed.

Interaction p-values: a Wald test from the printed subgroup ORs and CIs (assuming independent subgroup estimates) gives values that differ from the printed p-values, for example 0.68 for the printed 0.41 at 36 weeks under definition A. The printed p-values come from a joint model whose covariance is not printed, so this approximation is not a reproduction and is not counted. Table 4 labels a binary outcome "(Median)", which is a labelling inconsistency. The cell 61/89 (68.5%) appears in two rows of Table 4; this is a single shared cell, not a duplicated row, and is not counted.

## Limitations & Scope of Verdict

The audit covers the JATS text and tables only. No supplement was found, and the individual-level dataset is available only on request, so the adjusted models, the interaction covariance, and the Wilcoxon tests for gestational age, birthweight and respiratory severity score could not be recomputed. The verdict is REPRODUCED_CLEAN for the seven sealed baseline comparisons. It does not verify the interaction results, which are the main conclusion of the paper. Readers of Table 2 should note that the race/ethnicity counts under definition A appear against the wrong row labels.
