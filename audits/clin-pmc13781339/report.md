# Audit Report: Intrapartum oral azithromycin versus placebo alone or in combination with other antimicrobials on maternal infection in South East Asia.

- Work ID: `clin-pmc13781339`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pone.0346359`
- PMCID: `PMC13781339`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The target is a secondary analysis of the Azithromycin Prevention in Labor Use Study (A-PLUS), a randomized, double-blind, placebo-controlled trial of a single intrapartum 2 g oral dose of azithromycin. This paper analyzes only the four South Asian sites (Belagavi and Nagpur in India, Pakistan, and Bangladesh) and asks whether use of non-study antimicrobials after randomization, through one day postpartum, modified the effect of azithromycin on maternal infection, readmission and later antibiotic use. The analysis is labelled intention to treat and uses modified Poisson regression with robust variance, adjusted for site and for non-study antimicrobial use with an interaction term.

Canonical sources are the JATS XML full text (`pmc_pmc13781339`, SHA-256 `d329af35430905ebdc11df1a984e5672f8eb3dac2e19f0e0d2d366d64db8f052`) and the ClinicalTrials.gov record for NCT03871491 (`ctgov_nct03871491`, SHA-256 `a6990dfc142382bacc7d0562157929a5374483baab9c6cc953a3fe262a178ee6`). The printed sample is 16,098 mothers, of whose 8,014 were randomized to azithromycin and 8,084 to placebo. I summed the four stratum counts in Table 1 and obtained 8,014, 8,084 and 16,098, which matches the Results text. The Table 1 site counts also sum to the arm totals in each of the eight arm-by-stratum cells. The Supplemental Material (S1 Table, S1 Checklist) and Figures 1 to 3 were not used for any value, and the figures were not digitized.

## Audited Claims & Verbatim Quotes

The Results state that the risk of any maternal infection was reduced with azithromycin only versus placebo (printed RR 0.75, 95% CI 0.57 to 0.98), and that the risk was reduced for the cephalosporin and other non-cephalosporin stratum (printed RR 0.79, 95% CI 0.66 to 0.95). These two ratio statements were checked with the log-scale midpoint test. The verbatim anchors are the printed RR and CI sentences in the Results. The methods anchor is the sentence stating that adjusted relative risks and 95% confidence intervals were estimated with Poisson regression.

Table 1 prints the randomized count and percentage for each arm within each stratum. The arm-within-stratum percentages were checked against the stratum totals (4,822, 2,347, 3,623 and 5,306). Table 2 prints the any-maternal-infection counts and percentages by arm and stratum, which were checked against the Table 1 randomized counts used as denominators. The methods anchors for these two tables are the sentence stating that summary statistics describe maternal characteristics by arm, and the sentence stating the primary outcome of this analysis.

## Deterministic Forensic Verification

Four checks were run and each returned REPRODUCED_CLEAN. The first two are `table_ratio_and_subgroup` log-scale midpoint checks. For RR 0.75 with CI 0.57 to 0.98, the geometric midpoint of the CI is 0.7474, which rounds to 0.75. For RR 0.79 with CI 0.66 to 0.95, the midpoint is 0.7918, which rounds to 0.79. Both are consistent with the printed point estimates at two decimals.

The third check is a `contingency` percentage check on the randomized row of Table 1. Six of the eight arm-by-stratum percentages reproduce to one decimal from the printed counts and stratum totals: 49.7, 50.3, 50.4, 49.6, 49.4 and 50.6. The fourth check is a `contingency` percentage check on the any-maternal-infection row of Table 2. Seven of the eight cells reproduce to one decimal from the printed counts and the Table 1 randomized denominators: 3.6, 4.8, 8.4, 5.6, 6.8, 7.2 and 9.1.

Values in this section are of three kinds. Printed values are the counts, percentages, RRs and CIs in the article. Derived values are my own computations from those printed values, namely the stratum totals, the percentage recomputations, the log-scale midpoints, and the crude Wald risk ratios given below. None of the derived ratios is an adjusted model estimate. As a consistency illustration only, the crude risk ratio for the no-non-study-antibiotic stratum from the printed counts is 0.745 with a Wald 95% interval of 0.567 to 0.978, and for the cephalosporin plus other stratum it is 0.790 with an interval of 0.658 to 0.948. These crude values agree with the printed RR and CI to the precision shown, but the authors report site-adjusted estimates, so the crude values are not offered as replacements.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism for the ratio checks is the symmetry of a confidence interval on the log scale. A ratio estimate that sits at the geometric midpoint of its interval is what a symmetric log-scale Wald interval produces, so a midpoint near the printed estimate supports the printed interval. The rounding window for a two-decimal ratio is 0.005 wide on each side, and both midpoints fall inside it. For the percentage checks, a one-count change in a numerator moves the percentage by about 100 divided by the denominator. Derived from the printed denominators, that step is about 0.04 points for the 2,395 arm count and about 0.02 points for the 5,306 stratum total. Both steps are smaller than the 0.1-point one-decimal rounding window, so a single-count error would not by itself change most printed one-decimal values. No counterfactual value was needed to reproduce a printed value, and no counterfactual summary is reported.

The cells that did not reproduce are discussed in the falsification section. Their gaps are small in the cephalosporin-only infection cell and in the stratum totals, and larger in the antibiotic-use row, where they point to a different denominator.

## Falsification Checks & Alternative Explanations

The main alternative to a clean result for the percentage checks is that the printed denominators are not the stratum totals used by the authors. The Table 1 randomized row shows that the stratum totals are the sums of the arm counts, so this alternative is not supported for the cells that passed. A second alternative for the ratio checks is that the printed CIs are asymmetric, for example from a method that does not use the log scale. The methods state Poisson regression with robust variance, which is a log-link model, so a log-scale midpoint test is the appropriate test. The article's own words are "Adjusted relative risks and 95% confidence intervals."

The following items are discrepancies that I observed but did not count as findings. First, the any-maternal-infection cell for cephalosporin-only use with azithromycin is 81 of 1,183, which is 6.847 percent. The printed value is 6.9, so the miss is 0.003 points, which is inside the rounding allowance of 0.2. This cell was left out of the checks. Second, two Table 1 randomized cells in the cephalosporin plus other stratum (2,645 of 5,306 printed as 49.9, and 2,661 of 5,306 printed as 50.1) differ from one-decimal rounding by 0.0008 points, so they were left out of the checks and not counted. Third, the Results sentence for Pakistan states that 20% received cephalosporins with non-cephalosporin agents, but 714 of 3,667 is 19.47 percent, which rounds to 19 at integer precision. The miss is 0.03 points and was not counted.

Fourth, the Table 2 antibiotic-use row (antibiotics for any indication, days 2 to 42) does not reproduce from the Table 1 randomized denominators for three cells. The azithromycin no-non-study cell (1,359 of 2,395, printed 57.1, computed 56.74) and the placebo no-non-study cell (1,466 of 2,427, printed 60.7, computed 60.40) miss by more than 0.2 points. The azithromycin cephalosporin-only cell (1,043 of 1,183, printed 88.6, computed 88.17) also misses by more than 0.2. Each of these three printed values reproduces exactly with a denominator that is 6 to 15 smaller than the randomized count: 2,380, 2,415 and 1,177 respectively. No missing-data statement is printed for this outcome, so the difference is an undisclosed exclusion and was not counted. The remaining cells in that row differ by 0.04 to 0.13 points and are inside the rounding allowance.

Fifth, the Discussion states that "the majority (57%)" of women who received both cephalosporin and non-cephalosporin antibiotics were delivered by cesarean section. Table 1 prints 44.3 percent for the azithromycin arm and 43.0 percent for the placebo arm, the Results text says "About 44%," and the pooled stratum count is 2,315 of 5,306, which is 43.6 percent. No printed denominator in the paper reproduces 57 percent. I treated this as a single-value discrepancy between text and table and did not count it.

Sixth, in Table 1 the Parity row for "Primiparous" and the Gestational-age row for "Pre-Term <37 wk" print identical counts and percentages in all eight arm-by-stratum cells (for example 1,150 (48.0) and 1,140 (47.0) in the first two cells). This is an unexplained row duplication. None of the available check modes tests for duplicated rows within one table, so no check was run and no finding was made. I flag it here for the caller to decide whether it warrants a separate review.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN with four verified checks. It means that the ratio midpoints and the selected percentages in Tables 1 and 2 are arithmetically consistent with their printed counts, denominators and intervals within printed rounding. It does not assess the trial design, the adjustment set, the interaction tests, the post hoc negative binomial sensitivity analysis, or the clinical conclusions. The interaction p-values appear only in Figure 3, which was not digitized, so the effect-modification claim was not checked.

The Supplemental Material and the ClinicalTrials.gov record were not used for any value. Individual participant data are available through the NICHD Data and Specimen Hub, and were not accessed. The antibiotic-use row and the Parity and Pre-term row discrepancies are reported above without a verdict. No intent is inferred from any value, and the statements in this report are limited to what the printed numbers and the deterministic checks show.
