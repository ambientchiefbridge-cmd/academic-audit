# Audit Report: The Impact of Covid-19 Experiences and Associated Stress on Anxiety, Depression, and Functional Impairment in American Adults.

- Work ID: `psyc-pmc7456202`
- Track: `psych-behavior`
- DOI: `10.1007/s10608-020-10143-y`
- PMCID: `PMC7456202`
- Journal: Cognitive therapy and research

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS full text for PMC7456202 (`pmc_pmc7456202`, SHA-256 `eff54963446ee58e75fcfff90516fbd92bbe118e6c236391229b1e920e796003`). The study is a cross-sectional online survey of 565 American adults recruited through Amazon Mechanical Turk, from 603 recruited, with four self-reported COVID-19 experiences (belief of infection, confirmed diagnosis, knowing someone infected, knowing someone who died) and five continuous outcomes (COVID-19 perceived stress, anxiety by OASIS, depression by ODSIS, health anxiety by HAI-SF, functional impairment by WSAS). The audited tables are Table 1 (outcome means, standard deviations and correlations), Table 2 (group means with Cohen's d and 95% CI), Table 3 (cutoff counts with chi-square and odds ratios), and Table 4 (SEM latent effects). Figure 1 is the structural model diagram; it was not read as an image, and no value in this report is read from it. Every number below is either printed in the JATS text or tables, or marked as derived from printed values.

## Audited Claims & Verbatim Quotes

Table 1 prints the mean row as "16.59 16.88 6.10 4.85 11.17" and the standard deviation row as "7.53 10.43 4.96 5.09 13.02" under the headings COVID-19 perceived stress, Anxiety (OASIS), Depression (ODSIS), Health anxiety (HAI-sf) and Functional impairment (WSAS). The Results text states that the correlations are "at least moderate to large in magnitude". The structural model is described as "The model fit for the CFA was good [chi 2 ( df = 179) = 494.99, p > .05, RMSEA = 0.06, TLI = .95, CFI = .96; SRMR = .04]". The Table 3 claim is that each experience was associated with higher odds of probable anxiety or depression, with odds ratios of 3.03 to 12.6 printed in the table.

## Deterministic Forensic Verification

Rows run: 23. Rows sealed: 19, all REPRODUCED_CLEAN. Four rows (three Table 1 column-conservation rows and one CFA p-value row) were run, initially sealed as discrepancies, and withdrawn on review for the reasons given below; they are recorded here and not counted. Each kernel result is recorded in `proof.json` with a source locator from `desk.py quote`.

Table 1 column conservation (raw unadjusted means, Belief split, n = 121 and n = 444): the stress column reproduces (16.59, weighted mean 16.5914); the functional impairment column reproduces (11.17, weighted mean 11.1679). The anxiety, depression and health anxiety columns do not: the printed 16.88 under the anxiety heading matches the health anxiety outcome, the printed 6.10 under the depression heading matches the anxiety outcome, and the printed 4.85 under the health anxiety heading matches the depression outcome. Run across all four experience splits, the same pattern holds. The anxiety weighted mean is 6.097 to 6.103 in every split, the depression weighted mean is 4.844 to 4.848, and the health anxiety weighted mean is 16.877 to 16.883. The printed standard deviations follow the same permutation: recomputed overall SDs are 4.954 to 4.958 for anxiety (printed 10.43 under the anxiety heading, which equals the health anxiety SD of 10.425 to 10.432), 5.092 to 5.095 for depression (printed 4.96 under the depression heading, which equals the anxiety SD), and 10.425 to 10.432 for health anxiety (printed 5.09, which equals the depression SD). The stress SD (7.532 to 7.538, printed 7.53) and functional SD (13.016 to 13.021, printed 13.02) reproduce.

CFA chi-square (run, not sealed; chi2 = 494.99, df = 179): the printed text reads p > .05. The upper-tail exact-fit p is about 2 x 10^-31, so the printed operator is reversed. The RMSEA close-fit p computed from the same values is about 0.047 (0.048 with N in place of N - 1), at the .05 boundary, so the printed p may refer to close fit, or the operator may be a one-character typo. The authors' fit judgment rests on the approximate indices, and no reported effect depends on the exact-fit p, so the row is not counted. The RMSEA printed as 0.06 reproduces as 0.0559 from the same statistic, df and N = 565 (derived).

Table 3 (eight 2x2 tables, contingency and log-scale odds ratio checks, sixteen rows): all row totals reproduce the printed experience group sizes (121/444, 89/476, 163/402, 92/473), all printed percentages reproduce to two decimals, the uncorrected Pearson chi-square reproduces the printed values to within 0.01 (for example 48.285 against printed 48.29), and all eight odds ratios and Woolf 95% intervals reproduce to two decimals. The above-cutoff totals across the four experiences are 217 for anxiety and 177 for depression in every split, which give the printed 38.41% and 31.33% prevalence on N = 565 (derived).

Table 1 correlation matrix: the five-outcome matrix is positive semi-definite (eigenvalues 0.197, 0.352, 0.491, 0.541, 3.420), so no sign-flip test was required.

Table 2 effect sizes (not sealed, derived): all twenty Cohen's d values reproduce from the printed means and SDs using a pooled SD, with the largest absolute difference 0.0048. Nineteen of the twenty printed 95% intervals lie within 0.006 of the normal-approximation bounds computed from the row's own n and d.

Table 4 (not sealed, derived): each standardized coefficient squared reproduces the printed R-squared (for example 0.683 squared is 0.4665 against printed 0.467). The four standardized-coefficient intervals are centered on the printed standardized coefficients. No t statistic or interval for the unstandardized coefficients is printed, so these checks are containment-only and are not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram maps each printed Table 1 heading to the Table 2 outcome whose weighted mean reproduces the printed value. Printed values are the Table 1 means and SDs. Derived values are the weighted means and SDs computed from the Table 2 group means, SDs and counts (n1 = 121, n2 = 444 for the Belief split, and the other three splits for robustness).

Rounding bounds: because the Table 2 means are printed to two decimals, each group mean carries a plus or minus 0.005 tolerance. For the Belief split this gives a weighted mean of 6.0965 to 6.1065 for anxiety, 4.8402 to 4.8502 for depression, and 16.8723 to 16.8823 for health anxiety. The printed 16.88 under the anxiety heading lies about 10.8 points outside the anxiety range, and the printed 4.85 under the health anxiety heading lies about 12 points outside the health anxiety range. No value within the rounding tolerance of the Table 2 inputs can move these gaps under the printed headings. Under the permuted headings every gap closes: the anxiety, depression and health anxiety ranges contain the printed 6.10, 4.85 and 16.88 exactly, and the SDs follow the same permutation. The mismatch is a heading-order error that reconciles when swapped.

The stress and functional columns reproduce within these bounds. The conservation test was run on all five outcome columns and all four experience splits before any column was counted; the failures are listed above and are not limited to the splits that pass.

The CFA p-value sensitivity was tested against each benign alternative the paper does not rule out. A p above .05 at chi2 = 494.99 needs about 450 or more degrees of freedom. The covariance structure of the 21 indicators described in the methods (three parcels each for stress and health anxiety, five items each for the other three outcomes) allows at most 231 degrees of freedom, and the p remains below 2 x 10^-21 at 231. The robust (MLR) scaling named in the methods is not printed, so a scaled statistic cannot be recomputed; no printed scaling factor would move the exact-fit p across .05. The close-fit reading and the operator-typo reading both remain open, so the row is not treated as a decision mismatch.

## Falsification Checks & Alternative Explanations

Whole-row duplication was checked for the Table 2 and Table 3 rows. The rows are distinct, so no cloned-tuple finding is made.

Benign alternatives for the Table 1 mismatch: the mean and SD values were listed in a different column order than the headings. Every printed value reproduces exactly once the three headings are permuted, and the OASIS score range (0 to 20) makes 16.88 implausible as an anxiety mean in any case. Transposed or mislabelled headings that reconcile when swapped are not findings under the audit rules, so the three rows are withdrawn and recorded here. Benign alternatives for the CFA p: a one-character operator typo, or a close-fit p near .05 reported beside the exact-fit statistic. Either explains the text without any change to the reported effects.

Discrepancies not counted and listed here for the reader: (1) The Table 2 Belief health anxiety interval is printed as 0.47 to 1.57. The row's own n and d (1.02) give approximately 0.81 to 1.23. This is the only one of twenty intervals that departs from the normal-approximation bounds, and the other values in that row reproduce, so it is recorded here as a single-row discrepancy and not sealed. (2) The Results text states correlations with "rs > 0.483", while the smallest printed correlation is 0.483; this is equality at the printed precision, not a finding. (3) The Table 2 label "Depresion (Odsis)" is a spelling variant with no numerical effect.

Near-threshold rows: the Table 2 functional impairment row for the confirmed diagnosis differs from its printed d by 0.0048; the anxiety row for knowing someone infected gives a chi-square of 48.285 against printed 48.29; the stress SD for the Belief split gives 7.536 against printed 7.53, within 0.01. None of these rows was treated as a finding.

## Limitations & Scope of Verdict

The audit recomputes the printed summary statistics only. No raw survey data were available, and the structural equation model was not refitted. The CFI, TLI and SRMR values cannot be recomputed without the baseline model, and the robust scaling of the chi-square is not printed. Figure 1 was not read as an image. The verdict is REPRODUCED_CLEAN on nineteen sealed checks: eight Table 3 contingency rows, eight Table 3 odds-ratio interval rows, two Table 1 column means, and the Table 1 correlation matrix. The Table 1 heading order and the CFA p operator are reported as uncounted presentation errors. The verdict covers the printed tables and text of PMC7456202 and does not address the validity of the MTurk sample, the measurement instruments, or the causal interpretation of the cross-sectional associations.
