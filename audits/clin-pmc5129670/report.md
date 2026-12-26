# Audit Report: Early Weight Loss with Liraglutide 3.0 mg Predicts 1-Year Weight Loss and is Associated with Improvements in Clinical Markers.

- Work ID: `clin-pmc5129670`
- Track: `clinical-trials`
- DOI: `10.1002/oby.21629`
- PMCID: `PMC5129670`
- Journal: Obesity (Silver Spring, Md.)

## Target Work & Canonical Source Anchors

- `pmc_pmc5129670` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5129670&retmode=xml` (SHA-256 recorded in the source snapshot)
- Registry records NCT01272219 and NCT01272232 (`clinicaltrials_json`), cached with the snapshot

The paper pools two Phase 3a liraglutide trials, SCALE Obesity and Prediabetes (N = 2,487 randomized to liraglutide 3.0 mg or placebo, Table 2) and SCALE Diabetes (N = 423 liraglutide 3.0 mg and 212 placebo, Table 3). It defines early responders (ERs) as patients who lost at least 4% of body weight at week 16 and early nonresponders (ENRs) as those who lost less. Table 1 reports positive and negative predictive values (PPV, NPV) and the proportion correctly predicted for each criterion at weeks 8, 12 and 16 in the pooled analysis, for 2,653, 2,578 and 2,519 liraglutide-treated patients respectively. The abstract and text report that a 4% loss at week 16 gave the highest correct prediction (80.1%).

## Audited Claims & Verbatim Quotes

The central claim is the week 16, 4% criterion row of Table 1. The quoted row reads "4 1,893 (75.1) -10.46 1,541 (81.4) 626 (24.9) -3.02 476 (76.0) 2,017 (80.1)", with the week 16 denominator of 2,519 printed in the preceding row. The text states that this criterion "yielded the highest correctly predicted value (80.1%), consistent with high values for both PPV (81.4%) and NPV (76.0%)". The Results also state that for the 8-week and 12-week NPV, "34.7% (350 of 1,009 subjects identified as ENRs) would have been incorrectly discontinued" and "29.2% (221 of 757 subjects identified as ENRs)". Table 1's footnotes define the response criterion ("Week 56 response is defined as at least a 5% reduction in body weight"), PPV, NPV and the correctly predicted proportion.

The baseline tables are checked for the female proportions: Table 2 prints "1957 (78.7) 1151 (80.3) 251 (70.7)" for all randomized, early responders and early nonresponders in SCALE Obesity and Prediabetes, and Table 3 prints "203 (48.0) 112 (52.3) 43 (39.1)" in SCALE Diabetes. Table 6 prints "2,285 (92.1) 1,559 (93.5) 453 (92.3)" for adverse events in all randomized, ERs and ENRs in SCALE Obesity and Prediabetes.

## Deterministic Forensic Verification

Nine contingency checks were sealed. Each recomputes a printed percentage as the printed count divided by the printed denominator and compares the result with the printed value at the printed decimals, using half-up rounding. All nine reproduce, so the bundle carries no finding. The checks are: chk-1, week 16, 4% row, ER and ENR counts with the week 16 denominator of 2,519 (75.1% and 24.9%); chk-2, PPV 1,541 of 1,893 (81.4%); chk-3, NPV 476 of 626 (76.0%); chk-4, correctly predicted 2,017 of 2,519 (80.1%); chk-5, the text's 350 of 1,009 (34.7%); chk-6, the text's 221 of 757 (29.2%); chk-7, Table 6 adverse events (92.1%, 93.5%, 92.3%); chk-8, Table 2 female proportions (78.7%, 80.3%, 70.7%); and chk-9, Table 3 female proportions (48.0%, 52.3%, 39.1%).

Printed values are the counts, percentages and denominators listed above. Derived values are each recomputed percentage (for example 1,893 / 2,519 = 75.15% and 626 / 2,519 = 24.85%, which round to 75.1% and 24.9%) and the complementary counts. No figure image was used, and no value was read off a figure.

Row counts. The Table 1 block was recomputed in full for all nine criterion rows (weeks 8, 12 and 16 at 3%, 4% and 5%). For each row the early responder and nonresponder counts sum to the printed N, the ER and ENR percentages reproduce, the PPV and NPV percentages reproduce on their own groups, and the correctly predicted count equals PPV plus NPV counts. One boundary case: the week 8, 5% correct proportion is 1,877 / 2,653 = 70.75009%, which rounds to 70.8% under half-up rounding. The margin is 0.00009 points, so the printed value is consistent with the printed counts but sits at the rounding boundary. Only the week 16, 4% row was sealed; the remaining rows were checked by hand and not sealed.

Sums that reproduce: in Table 2 the SCALE Obesity glycemic counts sum to the printed N (959 + 1,528 = 2,487; 528 + 905 = 1,433; 151 + 204 = 355), and all 24 percentage cells in the Table 6 serious, severe, fatal and withdrawal rows (four rows by six columns) reproduce by hand from the printed counts.

Not sealed, with reasons. The abstract and Results state that among liraglutide patients without T2D with a week 16 measurement, 77.3% were ERs and 22.7% were ENRs, and that placebo ERs without T2D were 30.5%. Both reproduce by hand from the Table 6 counts (1,668 and 491 for liraglutide; 322 and 735 for placebo), but the denominators are sums of two header counts that the paper does not print as totals; the sum binding was rejected by the gate, so these two checks were removed from the sealed set. The text's 62.7% and 37.3% for liraglutide with T2D and 20.5% for placebo with T2D cannot be reproduced: the Table 3 counts of 214 and 110 (liraglutide) and 31 and 101 (placebo) are week 56 completers and give 66.0%, 34.0%, 23.5% and 76.5%, not the printed values, and the week 16 counts for these groups are not printed.

Table 3 ethnicity rows (Hispanic/Latino plus non-Hispanic/Latino) sum to 421 of 423 for all randomized liraglutide patients, 212 of 214 for ERs and 211 of 212 for placebo. No missing-data row or footnote is printed, so the gaps cannot be assigned, and they are recorded as inconclusive.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The percentages in Table 1 use the printed N for each row as the denominator, and the group counts (ERs and ENRs, PPV and NPV) are the groups the paper defines. The printed denominator for each row is the one that reproduces it: for the week 16, 4% row, 1,893 / 2,519 gives 75.1%, and no other denominator printed in the paper reproduces that value. The sensitivity analysis described in the Methods imputes missing week 56 responses as nonresponse rather than using last observation carried forward; its results are in the Supporting Information, which was not retrieved, so no sensitivity value from it is used here.

Rounding bounds. The printed percentages are rounded to one decimal, so the rounding bound is plus or minus 0.05 points. The sealed checks sit within this bound: 75.15 against 75.1, 24.85 against 24.9, 81.41 against 81.4, 76.04 against 76.0, 80.07 against 80.1, 34.69 against 34.7, 29.19 against 29.2 and 92.10 against 92.1. The week 8, 5% boundary case is 0.00009 points above the rounding midpoint, so it is consistent under half-up rounding and is not sealed.

## Falsification Checks & Alternative Explanations

The reproducibility of each sealed check was tested against the alternatives the paper permits. The Table 1 denominators (2,653, 2,578 and 2,519) reproduce the printed percentages, and the ER and ENR counts sum to them exactly. The Table 6 population (all randomized N = 2,481) differs from the Table 2 population (N = 2,487), and each sealed check uses the denominator printed in its own table.

Two text claims involve populations that the printed tables do not define. The T2D proportions in the abstract and Results cannot be reproduced because the week 16 counts for patients with T2D are not printed; the completer counts give different values. This is recorded as an inconclusive comparison, not as a discrepancy, because the week 16 population is not stated in the tables.

Benign explanations for the Table 3 ethnicity gaps include patients with missing ethnicity data. The paper does not state this, so no benign explanation is confirmed and the gap is recorded as inconclusive.

The registry records for NCT01272219 and NCT01272232 were not compared with the published outcomes in this bundle, and no statement is made about registered outcomes or timeframes.

## Limitations & Scope of Verdict

The verdict covers the printed JATS full text for PMC5129670, Tables 1, 2, 3 and 6 as they are printed, and the Methods, Results and table footnotes as cited. Tables 4 and 5 report mean changes with standard errors; these cannot be tested for consistency without group sample sizes and standard deviations, so they are untested. Supporting Information (sensitivity and stratified analyses, including the placebo PPV of 66.1% and NPV of 85.8%) was not retrieved, so those figures are untested. No individual-level data were available. The verdict is REPRODUCED_CLEAN for the nine sealed checks only; it is not a judgment on the trial design, the statistical method or the clinical interpretation of the outcomes.
