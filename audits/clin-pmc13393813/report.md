# Audit Report: Preliminary trial findings from Harvest Share: a cost-offset community supported agriculture model to improve diet in New York City.

- Work ID: `clin-pmc13393813`
- Track: `clinical-trials`
- DOI: `10.1186/s12966-026-01906-z`
- PMCID: `PMC13393813`
- Journal: International Journal of Behavioral Nutrition and Physical Activity

## Target Work & Canonical Source Anchors

- `pmc_pmc13393813` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13393813&retmode=xml` (SHA-256: `f6f61e1f5f87594fa7afe531c78ddffe9a95984b2849df821a9e0b8eb5aafe9e`)
- `ctgov_nct05381766` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05381766` (SHA-256: `84d27647d55f31f4466913ce4b7b1123bdc55d64634ad0d056aaf721a7d4b7d3`)

The target is a 2026 report in the International Journal of Behavioral Nutrition and Physical Activity on the first growing season of Harvest Share, a cost-offset community supported agriculture (CSA) program in Sunset Park, New York City. The analysis sample at baseline is 542 adults: 153 CSA participants (109 at one site and 44 at a second, abbreviated BG and AFF) and 389 comparison-community members (91, 115 and 183 across three communities). The paper prints five tables and one figure. The registry record NCT05381766 is the only registry source, and it was read from the current JATS-linked ClinicalTrials.gov JSON.

## Audited Claims & Verbatim Quotes

The audit covered every printed percentage in Table 1 (78 cells, 26 rows across three columns), the 23 percentages in the Table 4 interview characteristics, the age mean and standard deviation, the retention and pick-up percentages in the Results text, the SNAP payment sentence, the comparison-community subgroup sizes, and every confidence-interval midpoint in Tables 2 and 3 (48 entries). The full Table 1 text, including its header and Missing rows, is quoted verbatim as the locator for the Table 1 checks. The retention sentences and the age row are quoted verbatim as the source locators of their subgroup checks. The methods sentence about SAS analysis is quoted as the methods locator for every reproduced check.

## Deterministic Forensic Verification

Seven checks were run and sealed. Two contingency checks return CONTINGENCY_MARGIN_IMPOSSIBILITY: the overall gender cell for "Other" (printed 18.5, count 10 of 541 answered) and the comparison-community household cell for "2 persons" (printed 17.5, count 67 of 384 answered). One contingency check reproduces clean for the other 76 Table 1 cells. Another reproduces clean for all 23 Table 4 cells on n = 23. Three subgroup checks reproduce clean: the age mean and standard deviation (subgroups of 153 and 389 against 43.9, SD 15.1), CSA retention (88% and 73% against 84%), and comparison retention (87%, 87% and 78% against 83%).

Table 1 percentages use answered responses as the denominator: the column N less the Missing count printed for that block. Each sealed denominator is bound to those two printed numbers, for example 389 less 5 for comparison-community household size. Blocks without a Missing row (language preference, and income, where "Unknown/missing" is a percentage row) use the full column N. In every block and column, the category counts plus the Missing count equal N.

For Tables 2 and 3, all 48 printed confidence-interval midpoints equal their printed point estimates within 0.006, with 0 misses. Wald approximations from the printed intervals give interaction p-values of about 0.019 for the Table 3 Veggie Meter row (printed 0.02), 0.0004 for the Table 3 knowledge row (printed 0.0004), 0.043 for the Table 2 Veggie Meter row (printed 0.04), and 0.0025 for the Table 2 knowledge row (printed 0.002). These are approximations from the intervals, not model-based values, and they are recorded as untested. The adjusted mixed-model p-values cannot be reproduced because the covariate counts are not printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The gender discrepancy is the largest one found. The printed 18.5 cannot be a rounding result for a count of 10 over 541 or 542, because both give 1.8 at one decimal. The printed value implies a count of about 100 (18.5% of 541 is 100.1), which would push the overall gender counts to 631 against a total of 542. A single digit shift in the third cell, to 1.8 or 1.9, closes the column to about 100% (17.7 + 80.4 + 1.8 = 99.9), so the most likely explanation is a decimal-place error in one cell. The comparison-community household cell is a different kind of miss: 67 of 384 answered responses is 17.45%, which rounds to 17.4, so the printed 17.5 lies 0.052 points above that value, just outside the half-unit tolerance. On the printed N of 389 the value is 17.2. The counterfactual value is 17.4 on the answered denominator, a difference of one in the last printed digit.

Gender and household size are covariates in the adjusted models of Table 3. Those models use participant records, not the printed percentages, and the counts beside both percentages close to N. The printed Veggie Meter and dietary estimates therefore do not depend on either cell.

## Falsification Checks & Alternative Explanations

For the gender cell, the denominators 541 and 542 both give 1.8. No denominator makes a count of 10 reproduce 18.5, and a count of 100 would be impossible because the column would exceed the total. For the household cell, denominators of 382 and 383 reproduce 17.5 for that cell, but they break the 75.8% cell, since 291 of 382 is 76.2% and 291 of 383 is 76.0%. They also contradict the printed Missing count of 5. Denominators of 384 and 389 both miss, so the cell is sealed as a small rounding discrepancy.

Three statements in the Results text were examined and left unsealed because the paper does not print the denominators they need. The first says 32% of CSA participants paid weekly via SNAP, with 26% at BG and 64% at AFF. Weighting by the 109 and 44 participants gives 36.9%, but the site figures are marked "data not shown" and no respondent count is given. A different set of respondents could give 32%, so the item is recorded as inconclusive. The second is the 88% pick-up rate (91% BG, 81% AFF). Participant weights give 88.1%, but the rate is per pick-up and the number of scheduled pick-ups per site is not printed. The third is the 12% share of pick-ups by alternate contacts (10% BG, 25% AFF), where participant weights give about 14% and the site pick-up counts are again not printed.

The age and retention checks use the baseline group sizes printed in the paper, and they reproduce within rounding.

## Limitations & Scope of Verdict

The verdict covers only arithmetic that can be recomputed from the printed tables and text. The adjusted mixed-model estimates and p-values in Tables 2 and 3 cannot be reproduced from the printed data, and the Wald approximations are not a substitute for the models. The Supplementary Tables 1 through 6 and Figure 1 were not examined.

Registry comparison is unsealed. The current NCT05381766 record, last updated 2026-03-27, lists allocation as RANDOMIZED with an estimated enrollment of 3,200. It lists five primary outcomes: fruit and vegetable intake by skin carotenoids, fruit and vegetable intake by self-report, neighborhood social cohesion, sense of belonging, and ethnic pride. It lists cross-cultural or cross-racial understanding as secondary. The paper describes a pre-post non-equivalent control group design, names the Veggie Meter as its only primary outcome, and reports sense of belonging and ethnic pride as secondary. Earlier registry versions were not retrieved, so it cannot be established when any of these differences arose, and they are not sealed. The qualitative themes and quotations have no numeric check.

Rows run: 7 sealed checks, covering 78 Table 1 cells, 23 Table 4 cells, the age row and two retention statements, plus 48 confidence-interval midpoints recomputed by script without sealing. Rows passed: 76 of 78 Table 1 cells, all 23 Table 4 cells, the age row, both retention statements and 48 of 48 midpoints. Rows sealed as discrepancies: 2 Table 1 cells. Rows left inconclusive or untested for lack of a printed denominator: the SNAP, pick-up rate and alternate-contact statements.
