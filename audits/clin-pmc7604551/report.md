# Audit Report: Diroximel fumarate (DRF) in patients with relapsing-remitting multiple sclerosis: Interim safety and efficacy results from the phase 3 EVOLVE-MS-1 study.

- Work ID: `clin-pmc7604551`
- Track: `clinical-trials`
- DOI: `10.1177/1352458519881761`
- PMCID: `PMC7604551`
- Journal: Multiple sclerosis (Houndmills, Basingstoke, England), 2020

## Target Work & Canonical Source Anchors

The target is an open-label, 96-week phase 3 study of diroximel fumarate (DRF) in relapsing-remitting multiple sclerosis. This report gives interim results from a 30 March 2018 data cut of 696 enrolled patients, of whom 556 were fumarate-naive and 82 were newly diagnosed. The canonical source is the PMC JATS full text. The two trial registry records named in the metadata were cached, but the report's safety tables are not registry outcomes, so no registry comparison was run.

The source anchor is `pmc_pmc7604551` (`jats_xml`), as recorded in the sealed source snapshot for this bundle.

## Audited Claims & Verbatim Quotes

Claim 1, Results (Safety): "Adverse events (AEs) occurred in 84.6% (589/696) of patients; the majority were mild (31.2%; 217/696) or moderate (46.8%; 326/696) in severity." Table 2 prints the same counts and percentages.

Claim 2, Table 2 (safety summary, overall population, n = 696): GI treatment-emergent adverse events (TEAEs) 215 (30.9%); flushing 308 (44.3%); serious AEs 52 (7.5%); treatment discontinuation 104 (14.9%), with reason rows; and the five most common TEAEs.

Claim 3, Table 1 (baseline, columns fumarate-naive n = 556, newly diagnosed n = 82, overall n = 696): sex, race, US region and Gd+ lesion rows with percentages, and continuous rows as mean (SD).

Claim 4, Results text: discontinuation and percentage values for the naive subgroup (for example 6.8%; 38/556) and several serious or specific events with counts over 696.

## Deterministic Forensic Verification

Five contingency checks were sealed, each covering one block of printed rows:

- chk-1 (REPRODUCED_CLEAN): female, US region and Gd+ lesion rows, nine printed percentages over the column n values 556, 82 and 696. All nine reproduce at whole-number precision (derived: 401/556 = 72.1%, 54/82 = 65.9%, 505/696 = 72.6%, 177/556 = 31.8%, 30/82 = 36.6%, 283/696 = 40.7%, 185/556 = 33.3%, 37/82 = 45.1%, 208/696 = 29.9%).
- chk-2 (REPRODUCED_CLEAN): race rows. The four race counts sum to each column n (518 + 29 + 4 + 5 = 556; 77 + 5 + 0 + 0 = 82; 638 + 48 + 5 + 5 = 696). White and Black percentages reproduce.
- chk-3 (REPRODUCED_CLEAN): severity rows of any TEAE sum to 589 (217 + 326 + 46), and the four printed percentages over 696 reproduce.
- chk-4 (REPRODUCED_CLEAN): GI TEAE severity rows sum to 215 (147 + 60 + 8), consistent with footnote a, which counts each patient at greatest severity. The percentages reproduce.
- chk-5 (REPRODUCED_CLEAN): 18 single-count rows of Table 2 (adverse-event categories, discontinuation reasons and most common TEAEs), each with its printed percentage over 696. No total is asserted for this block. All reproduce.

Rows run: 9 Table 1 percentages (chk-1); 12 race counts with 3 column totals and 6 race percentages (chk-2); 3 severity counts with a total and 4 percentages (chk-3); 3 GI severity counts with a total and 4 percentages (chk-4); and 18 Table 2 single-count rows with percentages (chk-5). All rows that carry a numeric printed percentage were sealed. Not sealed: Table 1 cells printed as "<1" (Asian and Other) have no numeric percentage and were checked by hand (Asian naive 4/556 = 0.7%, Asian overall 5/696 = 0.7%, Other naive 5/556 = 0.9%, Other overall 5/696 = 0.7%). Zero counts without a printed percentage were not tested.

Table 2 discontinuation: the reason rows print 44 + 27 + 14 + 7 + 5 + 1 + 1 + 0 + 2 = 101, and the total row prints 104. Footnote f states that three additional patients had post-treatment AEs that were coded as the reason for discontinuation, so 101 + 3 = 104 (derived). The "Due to GI AEs 5" row appears to be a subset of the AE discontinuations, since adding it gives 106 rather than 104, so it is not added. This is explained by the footnote and is not a defect. The reason rows are sealed only as percentages in chk-5.

The automated count and percentage screen returned no leads for this paper.

Text values checked by hand, not sealed (derived from printed counts): 31.3% (174/556) GI events in the naive subgroup; 6.8% (38/556) AE discontinuations in the naive subgroup; 1.6% (11/696) renal TEAEs; 0.6% (4/696) liver test discontinuations; 2.3% (16/696), 1.0% (7/696) and 0.3% (2/696) for ALT elevations at three thresholds; 1.3% (9/696), 0.7% (5/696) and 0.3% (2/696) for AST elevations; 74% (229/308) flushing resolution; 68% (147/215), 28% (60/215) and 39% (84/215) for GI events by severity and concomitant therapy; 47.3% (263/556) flushing in the naive subgroup; and 15% (103/696) EVOLVE-MS-2 rollover patients. All reproduce at printed precision.

Not checkable from the printed values: the Table 1 continuous rows (means and SDs). The overall column has 696 patients, while the two named columns hold 556 and 82. The text states the 556 are fumarate-naive, so the remaining 140 patients in the overall column have no printed mean, and a subgroup-weighted mean check cannot be tested. The Table 1 adjusted annualized relapse rate with its 95% interval is a rate, not a ratio, so the log-scale midpoint check does not apply.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The sealed checks show that each printed count is the numerator of its printed percentage over the stated column n, and that each block of counts reproduces its printed subtotal. No printed percentage fails at its printed decimals, so there is no counterfactual value to report. For the rows that would be sensitive to rounding, the margin is wide: the nearest printed value to a rounding boundary is 8/696 = 1.149%, printed 1.1, which is 0.001 below the boundary at 1.15 and therefore still rounds to 1.1 (derived). The Table 2 discontinuation difference of 3 patients is accounted for by footnote f and produces no sensitivity.

## Falsification Checks & Alternative Explanations

Alternative denominators were tested for the percentage rows. The column n (556, 82, 696) reproduces every printed percentage at its printed precision. The overall column was also tested against 638 (556 + 82), the sum of the two named columns: 505/638 = 79.1%, which does not match the printed 73%, so 696 is the denominator the paper uses for that column. For the GI severity block, the paper's footnote a supports counting each patient once at greatest severity, and the three GI severity rows sum to the printed GI total. For the discontinuation rows, the footnote f explanation was tested against the total of 104 and matches.

Rounding variants (half-up and half-even) were tested on the printed percentages. The printed one-decimal percentages 31.2, 46.8, 44.3 and 84.6 reproduce under both conventions, and no printed value depends on the rounding convention.

No overall-column subgroup mean check was attempted because the overall column includes patients outside the two named columns. The Results state "696 patients (including 556 fumarate-naïve patients)", which leaves 140 patients (derived: 696 - 556) with no printed column of their own.

## Limitations & Scope of Verdict

The audit used the cached JATS full text and the two tables it prints. The supplementary material was not retrieved, and Figure 3(b), which shows timing of GI discontinuations, is an image; its values were not read or checked. The study is interim and open-label, with exploratory efficacy endpoints; the efficacy values in the Results (for example the 77% reduction in Gd+ lesions and the adjusted annualized relapse rate of 0.16 at week 48) rely on model estimates that are not printed in the tables, so they are not checked here.

The sealed verdict is REPRODUCED_CLEAN on five substantive contingency checks covering the printed counts and percentages in Table 1 and Table 2. No defect was confirmed. The one printed mismatch-looking item, the discontinuation total, is explained by footnote f.
