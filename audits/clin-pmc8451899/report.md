# Audit Report: Allogeneic Bone Marrow-Derived Mesenchymal Stem Cell Safety in Idiopathic Parkinson's Disease.

- Work ID: `clin-pmc8451899`
- Track: `clinical-trials`
- DOI: `10.1002/mds.28582`
- PMCID: `PMC8451899`
- Journal: Movement disorders : official journal of the Movement Disorder Society

## Target Work & Canonical Source Anchors

- `pmc_pmc8451899` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8451899&retmode=xml` (SHA-256: `4a3f4ff1611c3b519426af828392b102fa4fafdeb95100b4c76e3c68fb821572`)

The source is a 12-month, single-center, open-label dose-escalation phase 1 study. Twenty patients with mild to moderate idiopathic Parkinson's disease were enrolled sequentially into four groups (A, B, C, D) of five, each receiving one intravenous infusion of allogeneic bone marrow-derived mesenchymal stem cells at 1, 3, 6, or 10 x 10^6 cells/kg. The paper states that 152 candidates were prescreened, 21 were screened, and one screen failure occurred. Follow-up was at 3, 12, 24 and 52 weeks. The primary outcomes are safety measures, and the secondary outcomes are peripheral markers, rating scales, and basal ganglia perfusion by pseudo-continuous arterial spin labeling. The source is the publisher's open-access full text as cached from PubMed Central. The supporting information file (Table S1) was not retrieved and is not assessed.

## Audited Claims & Verbatim Quotes

The audit covers the two printed tables, the abstract's safety counts, the basal ganglia perfusion statistics in the Results, the baseline overall means in the Results, and the 52-week rating-scale statistics. Primary and checked quotes are stored in the proof bundle. The adverse-event table reads, in part: "Cardiovascular Hypertension 2 (40%) 2 (40%) 0 0 Unlikely related". The race row of Table 1 reads: "White, 4 (80%)Asian, 1 (20%) White, 4 (80%)African American, 1 (20%) White, 3 (60%)Hispanic, 2 (40%) White, 4 (80%)Hispanic, 1(20%)". The basal ganglia statistic reads: "mean difference ± standard error, 2.980 ± 0.590 mL·min/100 g; Tukey's t = 5.049, P < 0.001". The subthalamic nucleus statistic reads: "mean difference ± standard error, 5.844 ± 1.669 mL·min/100 g; Tukey's t = 3.501, P = 0.042". The 52-week rating-scale sentence reads: "group D sustained a mean ± SD reduction of 14.4 ± 8.6 in UPDRS motor (P < 0.01)".

## Deterministic Forensic Verification

Five substantive checks were sealed. Four reproduce and one fails. The failing check is the baseline mean total UPDRS score: the text prints 50.4 for the 20 subjects, and the four printed group means (52.8, 48.8, 47 and 53.8, five subjects each) average 50.6. The gap of 0.20 exceeds the 0.10 allowed for means printed to one decimal.

Of the four that reproduce, two are contingency checks on count-and-percentage tables: the Table 1 race row (four groups, 8 printed percentages, column totals of 5 each) and the Table 2 adverse-event table (nine rows, 18 printed percentages, denominator 5 per group). Two are regression consistency checks on the Tukey mean differences: for the whole basal ganglia, beta 2.980 divided by SE 0.590 gives 5.051 against the printed t of 5.049; for the subthalamic nucleus, beta 5.844 divided by SE 1.669 gives 3.502 against the printed t of 3.501. Both t values lie inside the rounding bounds of the printed inputs.

Rows run: 8 race percentages, 18 adverse-event percentages, 2 Tukey mean-difference and t pairs, 2 printed event totals in the abstract (dyskinesia and hypertension, each 4 of 20), 1 baseline mean against its four group means, and 5 rating-scale rows at 52 weeks, computed by hand under the stated assumption. Checks sealed: 5 (2 contingency, 2 regression consistency, 1 weighted mean). Check count in the verifier: 5.

Rows that miss or sit at a threshold, none sealed:

1. UPDRS motor, 52 weeks, group D: printed mean change -14.4 with SD 8.6 and P < 0.01. Assuming n = 5 and a dependent t test, t = 3.744 with 4 degrees of freedom. The two-tailed p is 0.0200 (fails P < 0.01). The one-tailed p is 0.0100 (at the edge). The paper does not state tails, and it does not state the sample at 52 weeks, so the row is inconclusive.
2. MDS-UPDRS motor, 52 weeks: printed change 20 with SD 9.7 and P < 0.01. Assuming n = 5 and two tails, t = 4.610 and p = 0.00995, which only just satisfies the printed threshold.
3. Dopaminergic reduction: the Results report one patient who reduced dopaminergic therapy within 24 weeks. The Discussion and the Table 2 footnote report three dyskinetic patients needing levodopa reduction over 52 weeks. The follow-up windows differ, so this is not treated as a kernel discrepancy.
4. Hypertension timing: the Discussion gives four episodes between 3 and 24 weeks and one stage 2 case at 6 months. Six months is about 26 weeks, outside the stated window. The count of four is unaffected.

Checks that pass on printed values but are not counted: the mean age of 66 years (unweighted mean of the group means is 66.45); the 52-week UPDRS total, H&Y and MDS-UPDRS total rows, which satisfy their printed thresholds under n = 5 and two tails; and the anti-HLA percentages (14, 3 and 3 of 20, summing to 20).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Printed values are the cell counts, percentages, means, SDs, standard errors, t values, P values and n values stated in the paper. Derived values are the sums, unweighted means, t statistics computed from mean/SD/n under the stated assumption, and two-tailed and one-tailed p values computed with a t distribution. Values read from a figure image: none. The ratio of printed beta to SE and the derived t bound each use the printed decimals.

For the race and adverse-event tables, the percentages are exact multiples of 20 at n = 5, so a one-unit change in any count would move its printed percentage by 20 points and would be detected. The tables therefore have no rounding sensitivity. For the two perfusion pairs, taking the printed beta and SE at their full rounding bounds (plus or minus 0.0005 each) gives a t range of 5.0457 to 5.0560 for the whole basal ganglia, which contains the printed 5.049, and 3.5001 to 3.5028 for the subthalamic nucleus, which contains the printed 3.501.

For the UPDRS motor row, the printed P < 0.01 is reproduced only in the one-tailed reading at the edge (0.0100). Under two tails the printed P would need a t of at least 4.6 with 4 degrees of freedom, against the derived 3.744. Reproducing the printed value two-tailed would require a sample of six or more at 52 weeks with the same mean and SD (two-tailed p = 0.0093 at n = 6); the paper does not report the 52-week sample.

For the baseline UPDRS mean, the printed value 50.4 over 20 patients corresponds to a total score of 1008. If each group total is a whole number consistent with its printed mean (group totals of 264, 244, 233 to 237, and 269), the four totals sum to 1010 to 1014, so 1008 is not reachable. The check itself does not need whole-number scores: it compares the printed means directly.

## Falsification Checks & Alternative Explanations

The two contingency checks were tested against the printed denominators only (5 per group); no other denominator is printed. The race counts sum to the printed group n in every column, so no missing-data explanation is needed. The adverse-event table is not a partition, so column totals were not required and were not tested.

For the Tukey mean-difference checks, the alternative explanation is that the printed t is computed from a different standard error (for example, a pooled or model-based error). That alternative is not ruled out by the paper, but the printed mean, SE and t agree to the stated rounding, so the simplest reading is that the t is the ratio of the printed mean difference to its printed SE. The P values attached to these t values are Tukey-adjusted over an unstated family and are not tested.

The UPDRS motor 52-week row was tested under the alternatives the paper leaves open: two tails versus one tail, and a sample of five versus a smaller sample after dropout. Under two tails the printed P < 0.01 fails. Under one tail it passes only at the edge. Under a smaller sample the t is smaller still and the printed P fails in both tails. The row is therefore not sealed, since the result depends on a choice the paper does not state.

For the baseline UPDRS mean, the alternatives were a different denominator (a subset of the 20 patients, which the paper does not describe), and the rounding of group C's printed 47. The subset alternative is not supported by any printed count: Table 1 gives five subjects per group and the text describes all 20. The rounding alternative needs a group C mean between 46.50 and 46.55. With five subjects scored in whole or half points, the only possible value there is 46.5, and it gives 50.475, which prints as 50.5. The row is therefore sealed as a finding.

The two text inconsistencies (dopaminergic reduction and hypertension timing) are explained by the paper's own stated windows or by arithmetic on printed dates and are not treated as kernel failures.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on one sealed check, the baseline mean total UPDRS score. It is a small mismatch in a baseline description (tier 3) and does not affect the headline. The other four sealed checks reproduce. It is not a verdict on the efficacy claims, which rest on unstated tests, small samples (n = 5 per group), an open-label design without a placebo arm, and an unstated 52-week sample. The Tukey-adjusted P values, the 52-week P values, and the test choices for the rating-scale comparisons could not be reproduced from the paper alone and are listed as inconclusive. The supporting information (Table S1) was not retrieved. The Methods do not state whether the rating-scale comparisons were one- or two-tailed, nor the number of patients with 52-week data. The integer scoring of the UPDRS and MoCA scales is not stated, so GRIM and GRIMMER checks were not run as deterministic tests. Figures were not used as a source of numbers.
