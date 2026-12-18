# Audit Report: Fallacies of Using the Win Ratio in Cardiovascular Trials: Challenges and Solutions.

- Work ID: `appl-pmc10322884`
- Track: `applied-econ`
- DOI: `10.1016/j.jacbts.2023.05.004`
- PMCID: `PMC10322884`
- Journal: JACC. Basic to translational science

## Target Work & Canonical Source Anchors

- `pmc_pmc10322884` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10322884&retmode=xml` (SHA-256: `41712247dbaed0cc93dc925729937da2ff8379ecac80ceab24437278b1a13800`)

The target is a 2023 perspective article by Ajufo, Nayak and Mehra on the win ratio in cardiovascular trials. It is not a trial report. The paper has no methods section and no sample-size statement. Its only table (Table 1, `tbl1`) gives, for three trials, the wins, losses and ties of hierarchical composite outcomes, the printed win ratio with a 95% confidence interval and P value, and the printed win odds. The trials are TRILUMINATE (tricuspid repair), PARADISE-MI (post hoc, including events that did not meet the clinical events committee definitions) and PARAGLIDE-HF. The JATS full text was retrieved from PubMed Central and is the canonical source. Four figure images were present in the precheck but were not used for any number in this report.

## Audited Claims & Verbatim Quotes

The paper states the definition it relies on: "The win ratio is calculated as the total number of wins in the treatment group divided by losses in this group." It also states that "Importantly, ties are ignored."

The TRILUMINATE result is quoted in the body text as "(win ratio, 1.48; 95% CI: 1.06-2.13; P = 0.02)", and the text adds that "ties accounted for 38% of the paired comparisons". The Table 1 cells quote the three trials as "Win ratio: 1.48 (95% CI: 1.06-2.13), P = 0.02", "Win ratio: 1.17 (95% CI: 1.03-1.33), P = 0.02" and "Win ratio: 1.19 (95% CI: 0.93-1.52), P = 0.16", with win odds of 1.28, 1.05 and 1.14. The text also states that "In the TRILUMINATE trial, there were 1,1348 wins (37% of the pairs) in the treatment group, 7,643 losses (25% of the pairs), and 11,634 ties (40% of the pairs)."

The audited claims are therefore: the three win ratios and their intervals, the three win odds, the TRILUMINATE win, loss and tie counts, and the TRILUMINATE percentages of 37%, 25% and 38% (or 40%, see the falsification section).

## Deterministic Forensic Verification

Rows run: three kernel rows (`table_ratio_and_subgroup`, mode `log_ratio_ci_midpoint`, one per trial win ratio). Rows sealed: three. Each was run with the printed ratio, the printed interval, the printed P value, two decimals, and `asymmetric_method_disclosed` set to false because the paper does not name the interval method. All three returned REPRODUCED_CLEAN with no anomalies.

Hand-computed reconciliations, not sealed as checks, all from the printed Table 1 counts:

1. Win and loss totals equal the sum of their component rows for all three trials. TRILUMINATE wins 2,884 + 1,948 + 6,516 = 11,348 and losses 2,644 + 2,871 + 2,128 = 7,643. PARADISE-MI wins over six rows sum to 1,265,767 and losses to 1,079,502. PARAGLIDE-HF wins 2,172 + 7,492 + 1,357 + 15,147 = 26,168 and losses 1,520 + 6,840 + 814 + 12,649 = 21,823. All six reconcile exactly.
2. Win ratio recomputed as total wins divided by total losses. TRILUMINATE 11,348 / 7,643 = 1.48476, which rounds to 1.48 (printed 1.48). PARADISE-MI 1,265,767 / 1,079,502 = 1.17255, rounds to 1.17 (printed 1.17). PARAGLIDE-HF 26,168 / 21,823 = 1.19910, rounds to 1.20 (printed 1.19).
3. Win odds recomputed as (wins + ties/2) / (losses + ties/2). TRILUMINATE 1.27526, rounds to 1.28 (printed 1.28). PARADISE-MI 1.04760, rounds to 1.05 (printed 1.05). PARAGLIDE-HF 1.14229, rounds to 1.14 (printed 1.14).
4. Pair denominator. The paper does not print the number of pairs. The sum of printed wins, losses and ties is derived: 30,625 for TRILUMINATE, 8,011,730 for PARADISE-MI and 65,418 for PARAGLIDE-HF. For TRILUMINATE the derived shares are wins 37.06%, losses 24.96% and ties 37.99%.
5. P-value implied by the printed interval (Wald on the log scale, derived). TRILUMINATE 0.0277, PARADISE-MI 0.0161, PARAGLIDE-HF 0.1651.

Values are classed as follows. Printed: all Table 1 counts, all win ratios, win odds, intervals and P values, and the text percentages. Derived: pair totals, all recomputed ratios and odds, the tie and win percentages, and the Wald P values. Read off a figure image: none.

Rows that miss or sit near a threshold, listed and not counted (see the falsification section): TRILUMINATE ties (text 40%, derived 37.99%); PARAGLIDE-HF win ratio (printed 1.19, derived 1.19910, which lies 0.00410 above the 1.195 rounding bound but within the kernel tolerance of 0.010); TRILUMINATE P value (printed 0.02, derived range across printed rounding bounds 0.0248 to 0.0307); PARAGLIDE-HF P value (printed 0.16, derived 0.1651 from the printed interval).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the TRILUMINATE pair counts. Ties are 11,634 of 30,625 pairs, so a large share of the comparisons contributes to neither the numerator nor the denominator of the win ratio. The win ratio uses wins over losses and ignores ties. The win odds splits the ties evenly between the arms. Moving from 1.48476 (win ratio) to 1.27526 (win odds) lowers the ratio by 0.20950. That shift is a mechanical consequence of the printed counts and does not depend on any assumption.

Sensitivity thresholds, derived from the kernel tolerance. A ratio at two decimals flags only when the derived and printed values differ by more than 2 x 0.005 = 0.010. A percentage at zero decimals flags only when they differ by more than 2 x 0.5 = 1.0 percentage point. Under these rules, the TRILUMINATE, PARADISE-MI and PARAGLIDE-HF win ratios and all three win odds pass. The PARAGLIDE-HF win ratio differs from its printed value by 0.00910, which is inside the 0.010 tolerance. The TRILUMINATE tie percentage differs by 2.01 points and would flag under this rule, as discussed below.

## Falsification Checks & Alternative Explanations

Each sealed row was tested with the paper's own statement of the win ratio as the methods quote. Benign alternatives checked: (a) a symmetric log-scale interval, which the kernel accepts because the rounding-bounded intervals overlap, with an asymmetry z of 0.085, 0.006 and 0.007 for the three rows; (b) a Wald P value from the printed interval, which matches the printed P for PARADISE-MI (0.0161 against 0.02) and is within rounding bounds for TRILUMINATE (see below).

Discrepancies seen and not counted:

1. TRILUMINATE ties. The text says "11,634 ties (40% of the pairs)", while the same paper elsewhere says ties "accounted for 38% of the paired comparisons". Derived, 11,634 / 30,625 = 37.99%. The printed 40% is contradicted by the paper's own 38% and by the counts, and the printed 37% and 25% for wins and losses do reproduce. The three printed percentages sum to 102%. Under the kernel tolerance this value would flag. It is recorded here and not sealed as a check, because the paper's own text contradicts it.
2. TRILUMINATE wins typo. The text reads "1,1348 wins". Table 1 reads 11,348, which is the value that reconciles to the component rows and to the win ratio.
3. PARAGLIDE-HF win ratio. Printed 1.19; derived 1.19910, which rounds to 1.20. The gap is 0.00910, inside the 0.010 tolerance. It would not flag, but it is recorded as a row near the threshold. The paper does not state the analysis basis for the printed ratio, so a stratified or adjusted computation could account for a gap of this size; this was not tested.
4. TRILUMINATE P value. Printed P = 0.02. A Wald P from the printed interval is 0.0277, and across the rounding bounds of the printed ratio and interval it spans 0.0248 to 0.0307. The printed value is reachable only at the low edge of those bounds. The significance decision (P below 0.05) is unchanged, so this is not a finding.
5. PARAGLIDE-HF P value. Printed P = 0.16; derived Wald P 0.1651. The decision (not significant) is unchanged, and the gap is a rounding-level difference of the kind the brief excludes.

No whole-row duplication was found in Table 1. The three trials' component rows are distinct, so no cloned-tuple finding is made.

## Limitations & Scope of Verdict

The verdict covers only the printed Table 1 counts and the printed statistics in the text and table. It does not audit the underlying trials, the individual-level trial data, or the figures, which were not read. The paper does not print the number of pairs, the number of patients per arm, or the variance method used for the win-ratio intervals, so the intervals cannot be recomputed from counts. The P-value comparisons rely on a Wald approximation on the log scale and are reported as consistent with the printed values only where the rounding bounds allow.

The PARADISE-MI column is labelled in the table caption as a post hoc analysis that includes events not meeting the clinical events committee definitions, so its counts describe that analysis and not a pre-specified endpoint. The verdict is a statement about internal arithmetic, not about the clinical interpretation the paper gives. Three kernel rows were sealed, and each is substantive because each carries a printed interval and P value in addition to the point ratio. The three reconciliations listed above were not sealed. The verdict is REPRODUCED_CLEAN on the sealed rows.
