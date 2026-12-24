# Audit Report: The Comprehensive Post-Acute Stroke Services (COMPASS) study: design and methods for a cluster-randomized pragmatic trial.

- Work ID: `clin-pmc5513078`
- Track: `clinical-trials`
- DOI: `10.1186/s12883-017-0907-1`
- PMCID: `PMC5513078`
- Journal: BMC neurology

## Target Work & Canonical Source Anchors

- `pmc_pmc5513078` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5513078&retmode=xml` (SHA-256: `d84a4ac42a928beb7b89af64a72243c8e21098978b47942f123c1a9504834de1`)
- `ctgov_nct02588664` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02588664` (SHA-256: `af9962992e51ab72e30ca2421be3f6ff368981dbefb7d500ecd90763ae9ed718`)

The target is a study protocol published in 2017 for a cluster-randomized pragmatic trial of a post-acute stroke care model. The paper states a planned sample of 6000 patients. The Methods text says that 41 hospitals form 40 randomized units, with two hospitals paired as one unit; Table 1 counts randomized units, with intervention and usual-care arms of 20 units each. It reports no trial outcomes. The registry record for NCT02588664 was retrieved in a later version and lists an actual enrollment of 6024; that record is not a claim of the paper and was not compared against it. The only numeric content that can be recomputed from the paper is Table 1, the characteristics of the randomized hospital units. Tables 2 to 4 are text-only, and Table 1's HCAHPS and 30-day rate rows are medians with IQRs, which cannot be recomputed from the printed summaries.

## Audited Claims & Verbatim Quotes

Claim 1 (Table 1, hospital region, quoted from the JATS table `Tab1`): "Geographic region, n (%) Piedmont 17 (43%) 9 (45%) 8 (40%) Western 11 (28%) 6 (30%) 5 (25%) Eastern 12 (30%) 5 (25%) 7 (35%)". Total column 17 + 11 + 12 = 40 units.

Claim 2 (Table 1, hospital bed size): "Hospital bed size, n (%) < 100 beds 15 (38%) 8 (40%) 7 (35%) 100-300 beds 15 (38%) 6 (30%) 9 (45%) ≥ 300 beds 10 (25%) 6 (30%) 4 (20%)". Total column 15 + 15 + 10 = 40 units.

Claim 3 (Table 1, urban-rural classification): "Urban-rural classification, n (%) Rural/Small town 4 (10%) 3 (15%) 1 (5%) Micropolitan 15 (38%) 8 (40%) 7 (35%) Metropolitan 21 (53%) 9 (45%) 12 (60%)". Total column 4 + 15 + 21 = 40 units.

Claim 4 (Methods, sample size): "With a sample size of 6000 recruited from 40 randomization units". This sentence supplies the denominator of 40 used in the three checks above.

Claim 5 (Table 1, annual stroke volume): "Annual stroke volume, n (%) < 100 discharges 11 (28%) 5 (25%) 5 (25%) 100-299 discharges 17 (43%) 9 (45%) 9 (45%) 300+ discharges 12 (30%) 6 (30%) 6 (30%)". The columns are total, intervention and usual care.

The remaining Table 1 variables (Joint Commission certification, Critical Access Hospital, medical school affiliation) were run as arithmetic screens and are described below; they are not sealed as checks.

## Deterministic Forensic Verification

Scope of the run. Table 1 has 7 categorical variables and 17 category rows, each printing a total column and two arm columns (intervention, usual care), giving 51 printed count-and-percentage cells. Five multi-category variables have a total column that should sum to 40 hospital units, and each arm column should sum to 20. I ran the conservation check on every one of the five multi-category variables (region, medical school, stroke volume, bed size, urban-rural) and on the two binary rows (Joint Commission, Critical Access Hospital). I also checked each row's arm columns against its total (17 row-level comparisons; 15 reconcile and two stroke-volume rows do not) and derived each printed percentage from its count and denominator (51 cells).

Sealed as reproduced. The total-column conservation check ran on the five multi-category variables (region, medical school, stroke volume, bed size, urban-rural). Three of them are sealed as substantive checks: region, bed size and urban-rural. Each total column sums to 40 and each arm column sums to 20, and every printed percentage in those blocks reproduces within the printed rounding bound (printed values: counts and percentages; derived values: the sums and the recomputed percentages). These are `chk-1` to `chk-3`.

Not sealed. Medical school affiliation passes its total-column sum (3 + 5 + 32 = 40) and its arm sums, but its graduate-or-limited cell (5 of 40 = 12.5%) is printed as 12%. The derived value sits exactly on the lower edge of the rounding interval for 12 under round-half-up, so I left the block out of the sealed set rather than treat a boundary case as a reproduction. Annual stroke volume passes its total-column sum (11 + 17 + 12 = 40), but that sum is not sealed as a clean check because two of its rows fail.

Binary rows. Joint Commission certified (12 + 11 = 23, printed total 23 of 40) and Critical Access Hospital (3 + 2 = 5, printed total 5 of 40) reconcile arm-to-total; they have no complementary row, so they are not total-column checks. Their printed percentages sit on the rounding boundary (23 of 40 = 57.5%, printed 58%; 5 of 40 = 12.5%, printed 13%), and they have no complementary category row, so I did not count them.

Printed percentage sums. Several percentage columns sum to 101 (region, stroke volume, bed size, urban-rural total columns). Each component is consistent with its count under rounding, so the 101 is rounding accumulation, not a discrepancy.

Sealed as discrepancies. Annual stroke volume, under 100 discharges (`chk-4`): the total is printed as 11 (28%), but the intervention and usual-care counts are 5 (25%) and 5 (25%), which sum to 10. Annual stroke volume, 100 to 299 discharges (`chk-5`): the total is printed as 17 (43%), but the arm counts 9 (45%) and 9 (45%) sum to 18. The two gaps are +1 and -1, so the total column still sums to 40 and each arm column still sums to 20. The 300+ row reconciles (6 + 6 = 12). The same comparison holds in the other 15 category rows of Table 1.

Power statement (not a sealed check). The paper states 83.2% power for a 4.17-unit difference in SIS-16 with SD 16.1, an ICC of 0.036 and 90% follow-up, and describes the detectable effect as 0.192 times the within-group SD. A normal-approximation calculation (two-sided alpha 0.05, 20 clusters per arm, 135 evaluated patients per cluster, design effect 1 + 134 x 0.036) with an effect of 0.192 SD gives 83.2%, which matches the paper. The other printed pair gives 4.17 / 16.1 = 0.259 SD, for which the same calculation gives 97.6%. The paper does not say whether 16.1 is the same within-group SD that 0.192 refers to, so the difference is recorded here and no check is sealed on it.

Rounding-direction note. Most half-unit boundary cases round upward in Table 1 (for example 17 of 40 = 42.5%, printed 43%), but the graduate-or-limited cell rounds down (12.5%, printed 12%). This is a convention difference at the boundary, not a reproduction failure, and it is not counted.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism diagram traces the three reproduced blocks and the two stroke-volume rows. The stroke-volume rows show what the printed table would need for consistency. With the printed totals of 11 and 17, one arm count in the under-100 row would have to be 6 (printing 30% of 20, not 25%), and one arm count in the 100-to-299 row would have to be 8 (printing 40% of 20, not 45%). Conversely, arm counts of 5 and 9 imply totals of 10 and 18, which would print as 25% and 45% of 40, not the printed 28% and 43%. Each set of printed values is internally consistent; the two sets cannot both hold.

Sensitivity to the rounding bound. For a printed integer percentage, the rounding bound is plus or minus 0.5 point, so a row would be flagged only when the derived and printed values differ by more than 1.0 point. Every percentage in the three sealed blocks lies within that bound, and the only cell at the bound edge is the medical school graduate cell, which sits at exactly 0.5 point and is therefore not flagged under that rule.

Counterfactual for the sealed checks. Each reproduced check would fail if any count in its block changed by one unit without a matching change elsewhere in the block, since the total is fixed at 40. For the stroke-volume rows, making the table consistent takes at least two changed counts together with their printed percentages: either both totals (to 10 and 18), or two counts within one arm (to 6 and 8).

## Falsification Checks & Alternative Explanations

The methods quote used for the three reproduced checks is "With a sample size of 6000 recruited from 40 randomization units." The denominator of 40 is therefore stated in the paper, and the arm sizes of 20 follow from the printed Total (N = 40), Intervention (N = 20), and Usual care (N = 20) headers.

For the reproduced checks, no benign alternative was needed, because they reproduce under the paper's own denominator. I did not test other denominators for the sealed blocks, since the stated denominator already reproduces every printed count and percentage in them.

For the stroke-volume rows, four alternatives were tested. (1) Exclusions or missing units: Table 1 prints no footnote on missing units, the arms sum to 20 and 20, and the total sums to 40, so no unit is absent from either side. (2) The paired hospitals: the Methods count 41 hospitals as 40 randomized units, but the table counts units and all columns sum to 40 and 20, so the pairing does not add a unit. (3) Rounding: counts are integers, and each printed percentage matches its own count. (4) A single mistyped cell: changing the total 11 to 10 contradicts its printed 28% and leaves the total column at 39; changing an arm count from 5 to 6 contradicts its printed 25% and leaves that arm at 21. The corresponding edits in the 100 to 299 row (17 to 18, or 9 to 8) fail the same way. No one-cell edit repairs either row. One unit being placed in different volume categories in the total and arm columns would produce exactly this pattern; the paper does not describe that, and it would itself be an inconsistency within the table. The printed text does not show which set of counts is the intended one.

The precheck's registration-timing record shows the registry first submission (2015-10-23) before the registry start date (2016-07-25), a difference of -276 days, so no retrospective-registration concern arises. The registry record also shows a last update about 1,052 days after the primary completion date, which is a registry-maintenance event and is not treated as a finding.

## Limitations & Scope of Verdict

The FINDING_CONFIRMED verdict rests only on the two annual stroke-volume rows of Table 1, each off by one hospital unit. Three other blocks of the same table reproduce. The finding does not affect a headline result: the paper is a protocol and reports no outcomes. The audit does not assess the trial design, the randomization procedure, or the conduct of the study.

Values were taken from the cached JATS full text. Four figure images were not read, and no figure value is used in this report. The two supplementary files were listed by the precheck but were not analysed. The HCAHPS and 30-day rate rows in Table 1 are medians with IQRs, which cannot be recomputed from the printed summaries.

Every count and percentage in this report is either printed in Table 1 or derived from the printed counts, as labelled above. The power and effect-size statements and the medical school rounding boundary are described for completeness and are not sealed as checks. The audit does not infer how the two stroke-volume rows came to differ.
