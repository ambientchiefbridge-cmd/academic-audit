# Audit Report: Vasopressors in septic shock: a systematic review and network meta-analysis.

- Work ID: `appl-pmc4508075`
- Track: `applied-econ`
- DOI: `10.2147/tcrm.s80060`
- PMCID: `PMC4508075`
- Journal: Therapeutics and clinical risk management

## Target Work & Canonical Source Anchors

- `pmc_pmc4508075` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4508075&retmode=xml` (SHA-256: `d59894c580277b3cbd519c3345f13a64fb9650928d0b0ff65e67f7fbf376e479`)
- `ctgov_nct00134212` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT00134212` (SHA-256: `048c3cc37003f0b8604e769ccd66d68037d92299b589837aeb62e69c31358794`)

The target is a 2015 systematic review and network meta-analysis of vasopressor agents in septic shock, published in Therapeutics and clinical risk management. Its Table 1 lists the included randomized trials with a printed number of patients, mean age, male count with percentage, center type, severity scores, blood pressure targets and inclusion criteria. Table 2 reports direct pooled odds ratios with 95% intervals for adverse events, and Table 3 reports direct comparisons on hemodynamic and metabolic parameters, including the HR, MAP, cardiac index and SVRI rows. The article text states 21 included studies, a total of 3,819 patients, and a mortality figure of 50.1% (1,915/3,819). The full text was retrieved from PMC. The registry record for NCT00134212 was retrieved as a cached copy but was not needed for any sealed check. All arithmetic below uses only the printed tables and the article text.

## Audited Claims & Verbatim Quotes

Three groups of claims were tested. The first is the male percentage printed for each trial in Table 1. Eighteen of the 21 trials print a male count; the other three (De Backer et al35, Myburgh et al28 and Ruokonen et al19) print NR for male count and percentage and were not testable. The second, examined but not sealed, is the patient total. The article states the following: "selected RCTs are summarized in Table 1 . These articles were reported between 1993 and 2012, and a total of 3,819 patients were included in this study." The third group is two pooled odds ratios from Table 2, the NE vs DA row ("NE vs DA 1 34 252 0.15 (0.05, 0.43) - 0.0005") and the NE vs VP row ("NE vs VP 3 10 , 25 , 31 831 1.30 (0.73, 2.32) 0% (0.48) 0.38"). The table note defines NR as not reported. Representative Table 1 rows quoted: "Gordon et al 33 778 61.8 475 (61.0)", "Russell et al 10 778 60.6 475 (61.1)", "Morelli et al 9 32 70 21 (65.5)" and "Morelli et al 29 59 66.3 43 (72.3)".

## Deterministic Forensic Verification

Check chk-1 is a single contingency table with fifteen trial columns, each holding the printed male count, its printed patient number and its printed percentage at the printed decimals. All fifteen reproduce under half-up rounding (derived): 31/60 = 51.67 gives 51.7; 146/241 = 60.58 gives 60.6; 116/252 = 46.03 gives 46.0; 28/54 = 51.85 gives 51.9; 33/45 = 73.33 gives 73.3; 475/778 = 61.05 gives 61.1; 202/330 = 61.21 gives 61; 32/50 = 64.00 gives 64; 14/23 = 60.87 gives 60.9; 17/22 = 77.27 gives 77.3; 13/20 = 65.00 gives 65; 12/22 = 54.55 gives 54.5; 21/30 = 70.00 gives 70; 11/20 = 55.00 gives 55; 24/32 = 75.00 gives 75. Result: pass.

Check chk-2 (Gordon et al33) fails. Printed 475 of 778 gives 61.054 (derived), which rounds to 61.1; the printed value is 61.0. The gap of 0.054 percentage points is larger than the half unit of 0.05 at one decimal. The same count and denominator are printed as 61.1 for Russell et al10 in the same table. Result: discrepancy, sealed.

Check chk-3 (Morelli et al9) fails. Printed 21 of 32 gives 65.625 (derived), which rounds to 65.6; the printed value is 65.5. Result: discrepancy, sealed.

Check chk-4 (Morelli et al29) fails. Printed 43 of 59 gives 72.881 (derived), which rounds to 72.9; the printed value is 72.3. Result: discrepancy, sealed.

The patient total was examined and is not sealed. The 21 printed patient numbers sum to 4,060 (derived), while the article states 3,819 patients. The difference is 241 (derived), which equals the printed number of patients in Gordon et al30. The Results say that hemodynamic data were extracted "from studies by Russell et al 10 and Gordon et al. 30", and the Table 3 cardiac index row uses reference 30 where the other NE vs VP rows use reference 10 (241 + 23 + 30 = 294, derived). This suggests that the authors counted the two reports as one trial population. The paper does not say so, and it does not say that the 21 rows are separate populations, so the sum is not a deterministic test of the total.

Check chk-5 passes. For NE vs DA, the geometric midpoint of 0.05 and 0.43 is 0.1466 (derived), which rounds to the printed 0.15 at two decimals. Check chk-6 passes. For NE vs VP, the geometric midpoint of 0.73 and 2.32 is 1.3014 (derived), which rounds to the printed 1.30.

Two further derived comparisons were not sealed either. The printed mortality of 50.1% matches 1,915/3,819 = 50.14 (derived), so it agrees with the stated total of 3,819 and not with the 4,060 sum. Table 2 reports the NE vs VP comparison as 831 patients from references 10, 25 and 31, whose printed sizes sum to 846 (derived); the analysed population is not stated.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For chk-2, the printed denominator 778 would have to be 779 to reproduce the printed 61.0 (475/779 = 60.98, derived). That one-digit change closes the check, and the check is still sealed because the paper does not state a denominator for that trial other than 778.

For chk-3, no whole-number denominator near 32 reproduces 65.5 from 21, and no whole-number count reproduces it from 32. Changing the printed 65.5 to 65.6 closes it. The sealed finding stands because the printed value and the printed counts disagree.

For chk-4, no denominator from 58 to 60 gives 72.3 from 43, and counts of 42 or 44 give 71.2 or 74.6 at n = 59 (derived). Changing the printed 72.3 to 72.9 closes it.

For the patient total, the 241-patient gap equals the printed size of Gordon et al30 exactly. Omitting that trial gives 3,819 (derived). The paper does not state that any trial was omitted from the total, so the gap is recorded as unexplained and unsealed. A one-line statement of which trials enter the total would settle it. Removing one of the two 778-patient trials instead gives 3,282 (derived), which matches no printed total.

For the passing odds ratio checks, the rounding bounds of the printed limits (each limit taken at plus or minus 0.005) give a midpoint range of 0.138 to 0.155 for NE vs DA and 1.296 to 1.307 for NE vs VP (derived). The printed estimates lie inside both ranges.

## Falsification Checks & Alternative Explanations

The NR footnote explains only the three trials with no male count. It does not explain chk-2, chk-3 or chk-4, where the counts are printed. Benign alternatives tested for the percentage findings were a different denominator (checked for each row, with the single closing value stated above) and a duplicated trial row. Gordon et al33 and Russell et al10 both print 778 patients and 475 men, but they differ in mean age (61.8 and 60.6), in printed percentage (61.0 and 61.1) and in inclusion text. A duplicate is possible but not established by the printed data. Removing one of them does not reproduce 3,819 (derived).

For the odds ratio checks, the article states that direct pooling was done with Review Manager. That supports symmetric log-scale intervals for the direct comparisons in Table 2. The article also describes Bayesian network estimates, whose intervals may not be symmetric on the odds ratio scale. Those network estimates were not sealed, and the two checked rows are described as direct pooled estimates. The article does not state a model or adjustment for the total count, so the 3,819 figure was not tested against any model-based denominator.

Two sample sizes were not sealed. The text gives 1,408 patients for NE vs DA. The printed sizes of the trials assigned to that comparison in Table 3, references 18 to 20 and 26, sum to 112 (derived), against 105 printed in the Table 3 row. The analysed population for that row is not stated. The text gives 1,799 patients for NE vs VP, and the mapping of trials to that figure is not stated.

The cardiac index difference in Table 3 (NE vs DA, -0.73 with interval -1.14 to -0.03) has an interval midpoint of -0.585 (derived). The estimate lies inside its interval, so containment holds. No kernel mode tests symmetry of a difference interval, so the row is listed as untested and not sealed. Two MAP rows in Table 3 print a p value that their interval does not suggest: NE vs VP, -0.07 (-0.21 to 0.07) with p = 0.76, where the interval implies about 0.33 (derived), and -0.24 (-0.78 to 0.31) with p = 0.90, where the interval implies about 0.39 (derived). In each case the same p value is printed for the cardiac index row next to it. Testing these needs a standard error that the paper does not print, so they are not sealed.

## Limitations & Scope of Verdict

The verdict covers the male counts and percentages in Table 1 and two pooled odds ratios in Table 2. It rests on three percentages. The stated total of 3,819 patients is not part of the verdict. The printed p values of all six Table 2 odds ratios were compared with their intervals; none is contradicted, and they are not sealed as separate checks. Table 3 standardized and mean differences, the Bayesian network estimates, and the heterogeneity statistics were not sealed. Trial-level outcome data behind the mortality figure were not retrieved, so the mortality percentage was checked only against the printed counts. The supplementary material was not retrieved. The registry record was not compared with the enrollment figures in Table 1. The findings describe internal arithmetic in the printed article only. They do not assess whether any trial should have been included or excluded, or whether the pooled estimates are correct.
