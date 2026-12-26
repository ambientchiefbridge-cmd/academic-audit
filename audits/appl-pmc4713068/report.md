# Audit Report: Analyzing Clustered Data: Why and How to Account for Multiple Observations Nested within a Study Participant?

- Work ID: `appl-pmc4713068`
- Track: `applied-econ`
- DOI: `10.1371/journal.pone.0146721`
- PMCID: `PMC4713068`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc4713068` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4713068&retmode=xml` (SHA-256: `d07b680ef63064106fb0b933460aefd78786190b2e7a4de3fa539db71db8580b`)

The target is a 2016 methods paper that uses data from a neuroscience experiment (soma size of neurons, with neurons nested within mice and a between-mouse fatty acid factor) to compare complete-pooling, mouse-level, marginal, fixed-effect and mixed-effect regression models for clustered data. The canonical source is the PubMed Central JATS XML listed above. Its checkable numbers are the regression rows of Tables 3, 4, 5 and 6, seventeen rows in total. Tables 1 and 2 contain research questions and a qualitative comparison of model characteristics, with no counts or statistics to recompute. The paper does not print the number of mice or the number of neurons in any model, so the residual degrees of freedom of the models are not stated. The supplementary appendix (S1 Appendix) was not retrieved, and the analysis code linked in the paper was not retrieved.

## Audited Claims & Verbatim Quotes

The text states the following values, each of which is printed in a table: the neuron-level coefficient of 3.15 with "p = 0.099, Table 3"; the mouse-level coefficient of 0.61 with "p = 0.926"; the weighted mouse-level standard error of 4.73 with "p = 0.527"; the marginal coefficient of 2.31 with "p = 0.635"; the mixed-effect coefficient of 1.56 with "p = 0.756"; the Table 4 coefficients 11.04, 11.51, 11.54 and 11.50; the Table 5 coefficient of -0.24 and the marginal coefficient of -0.11 with "p = 0.581". Each of these matches its printed table cell, and the text statement that the other Table 3 p-values all exceed 0.5 holds (0.926, 0.527, 0.635 and 0.756). These matches were compared by hand and are not separately sealed.

The text also makes the following statement about the interaction effect, which bears on the finding below: "We observe a significant effect of the interaction term using each model (Table 6)." The three Table 6 p-values (0.043, 0.003 and 0.045) are each below 0.05, so the statement agrees with the printed p-values. The same paragraph states that "In this experiment, the interaction effect under the marginal model with an exchangeable working correlation structure has the highest estimated effect and standard error." The printed Table 6 marginal row has the largest coefficient (10.38) and the largest standard error (5.12) in that table, so this statement also agrees with the table.

## Deterministic Forensic Verification

Method. Each row was run through the regression_consistency check with the following settings: the normal reference distribution for the sealed rows, a tolerance of 0.03 on each printed confidence limit, the printed decimals of each value, and a half-unit tolerance on the printed p-value. The normal reference is an assumption: the paper does not state the reference distribution or any degrees of freedom. It was used for a row only where the printed interval and p-value are reproduced with it. For every row the degrees of freedom were also swept over 1 to 200, 500, 1000 and 10000, and the set of values that reproduces the printed interval and p-value is recorded below.

Counts. Seventeen rows were run. Fourteen were sealed: thirteen as REPRODUCED_CLEAN and one as FINDING_CONFIRMED (Table 6, marginal). Three rows were not sealed (Table 3 mouse-level rows without and with analytic weights, and the Table 5 mouse-level weighted row), for the reason given below. The five Table 4 rows print their p-values as below 0.001, so for those rows the test uses the printed coefficient, standard error and confidence interval only.

Results (computed values in the last column are derived from the printed coefficient and standard error under the normal reference; the printed values are in the other columns):

| Table | Row | Coef. | SE | Printed 95% CI | Printed p | Normal-reference CI (derived) | Status |
|---|---|---|---|---|---|---|---|
| Table 3 | Neuron-level linear regression | 3.15 | 1.9 | (-0.6, 6.9) | 0.099 | (-0.57, 6.87) | sealed, clean |
| Table 3 | Mouse-level, no weighting | 0.61 | 6.37 | (-14.47, 15.69) | 0.926 | (-11.88, 13.10) | unsealed (df) |
| Table 3 | Mouse-level, analytic weights | 3.15 | 4.73 | (-8.04, 14.33) | 0.527 | (-6.12, 12.42) | unsealed (df) |
| Table 3 | Marginal | 2.31 | 4.86 | (-7.22, 11.83) | 0.635 | (-7.22, 11.84) | sealed, clean |
| Table 3 | Mixed-effect | 1.56 | 5.04 | (-8.32, 11.44) | 0.756 | (-8.32, 11.44) | sealed, clean |
| Table 4 | Neuron-level linear | 11.04 | 1.98 | (7.15, 14.92) | <0.001 | (7.16, 14.92) | sealed, clean |
| Table 4 | Marginal | 11.51 | 2.46 | (6.7, 16.32) | <0.001 | (6.69, 16.33) | sealed, clean |
| Table 4 | Fixed-effect | 11.54 | 1.86 | (7.88, 15.2) | <0.001 | (7.89, 15.19) | sealed, clean |
| Table 4 | Mixed-effect | 11.5 | 2.45 | (6.7, 16.3) | <0.001 | (6.70, 16.30) | sealed, clean |
| Table 4 | Mixed-effect with Pten predictor | 11.54 | 2.49 | (6.66, 16.41) | <0.001 | (6.66, 16.42) | sealed, clean |
| Table 5 | Mouse-level, weighting | -0.24 | 0.67 | (-2.36, 1.88) | 0.744 | (-1.55, 1.07) | unsealed (df) |
| Table 5 | Marginal | -0.11 | 0.2 | (-0.5, 0.28) | 0.581 | (-0.50, 0.28) | sealed, clean |
| Table 5 | Mixed-effect | -0.004 | 0.19 | (-0.37, 0.37) | 0.981 | (-0.38, 0.37) | sealed, clean |
| Table 5 | Mixed-effect with Pten predictor | -0.11 | 0.2 | (-0.51, 0.28) | 0.562 | (-0.50, 0.28) | sealed, clean |
| Table 6 | Marginal (interaction) | 10.38 | 5.12 | (3.38, 20.42) | 0.043 | (0.34, 20.41) | sealed, FINDING_CONFIRMED |
| Table 6 | Fixed-effect (interaction) | 8.18 | 2.75 | (2.77, 13.58) | 0.003 | (2.79, 13.57) | sealed, clean |
| Table 6 | Mixed-effect (interaction) | 10.18 | 5.08 | (0.23, 20.13) | 0.045 | (0.22, 20.14) | sealed, clean |

Unsealed rows. The three mouse-level rows are consistent with the printed interval and p-value only at a single degree of freedom, and the normal reference does not reproduce them. For the Table 3 mouse-level row without weighting, the normal reference gives an interval of (-11.88, 13.10) against a printed (-14.47, 15.69), and the two-sided p over the rounding bounds is 0.9230 to 0.9244 against a printed 0.926. The kernel reproduces the printed interval and p-value only at degrees of freedom of [7]. The Table 3 mouse-level weighted row gives the normal interval (-6.12, 12.42) and p of 0.5043 to 0.5066 against a printed 0.527, and reproduces the printed values only at degrees of freedom of [7]. The Table 5 mouse-level weighted row gives the normal interval (-1.55, 1.07) and p of 0.7126 to 0.7277 against a printed 0.744, and reproduces the printed values only at degrees of freedom of [3]. Because the mouse count is not printed, these degrees of freedom cannot be fixed from the paper. These rows are therefore not sealed. They are an unstated-degrees-of-freedom case and are not reported as findings.

Text and table comparison. The coefficients, standard errors and p-values quoted in the Results text match the printed cells listed under Audited Claims. No text value differs from its table cell.

Near-threshold observations that are not findings. The Table 5 marginal row (coefficient -0.11, standard error 0.20, p 0.581) and the Table 5 mixed-effect row with the Pten predictor (coefficient -0.11, standard error 0.20, p 0.562) share the coefficient and standard error and print different p-values and lower limits (-0.50 and -0.51). Both rows are reproduced by the normal reference within rounding, so the difference is inside the rounding bounds and is not reported as a discrepancy. The p-values of the Table 4 rows printed as below 0.001 are consistent with the printed coefficients and standard errors, since the implied statistics (between 4.6 and 6.2 in absolute value) give two-sided p-values far below 0.001.

Finding. The Table 6 marginal row prints the coefficient 10.38, standard error 5.12, p 0.043 and 95% CI (3.38, 20.42). The p-value is reproduced by the normal reference. The printed interval is not. Its upper limit matches the normal reference, but its lower limit does not, and the check fails for every degree of freedom tested. The full derivation is in the next two sections.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All values in this section are derived from the printed coefficient (10.38), standard error (5.12) and upper limit (20.42), except where marked as printed. Under the normal reference (z = 1.9600), the interval implied by the printed coefficient and standard error is (0.345, 20.415). Over the rounding bounds of the printed coefficient (10.375 to 10.385) and standard error (5.115 to 5.125), the implied lower limit lies between 0.330 and 0.360 and the implied upper limit between 20.400 and 20.430. The printed upper limit of 20.42 lies inside its range. The printed lower limit of 3.38 lies outside its range, 3.035 above the implied value of 0.345. The kernel tolerance on each limit is 0.03, so the printed lower limit is about 100 times that tolerance away from the implied value.

The printed half-widths make the same point. The distance from the coefficient to the printed lower limit is 7.00, and the distance to the printed upper limit is 10.04. A symmetric interval has equal half-widths, and rounding of the printed values can change each half-width by at most 0.01. The two half-widths imply critical values of 1.367 on the lower side and 1.961 on the upper side. A single critical value cannot produce both sides.

The sensitivity of the significance statement is as follows. With the lower limit at the implied value of about 0.345, the interval still excludes zero, and the printed p-value of 0.043 is reproduced (normal two-sided p for 10.38 divided by 5.12 is 0.0426, over the rounding bounds 0.0423 to 0.0429). The statement in the text that the interaction effect is significant under each model therefore holds under the corrected lower limit. A single-digit change to the printed lower limit does not reach the implied range: changing the leading digit of 3.38 from 3 to 0 gives 0.38, which lies outside 0.330 to 0.360. A symmetric interval about the printed coefficient cannot have both the printed upper limit and the printed lower limit, whatever values inside the rounding bounds are used.

## Falsification Checks & Alternative Explanations

Degrees of freedom. The check was rerun with degrees of freedom of 1, 2, 3, 5, 10, 30, 100, 1000 and 10000, and over 1 to 200, 500, 1000 and 10000 in full. No degree of freedom reproduces the printed interval, because the upper limit requires a critical value of about 1.961 and the lower limit requires about 1.367.

Reference distribution. The normal reference and the degrees-of-freedom sweep both fail. A t reference with any finite degree of freedom is wider than the normal reference, so it moves the implied lower limit further from 3.38, not closer to it.

Interval method. The paper does not state how its intervals were computed. Every other printed interval in Tables 3 to 6 (16 rows) is symmetric about its printed coefficient to within 0.01, which is the rounding tolerance. The Table 6 marginal row is the only printed interval that is not symmetric (asymmetry 3.04). A profile-likelihood or other asymmetric interval would be a benign alternative that the paper does not rule out. It would not explain this row by itself, because its upper limit (20.42) matches the symmetric Wald form to rounding, and the same paper prints symmetric intervals for its other rows. The finding is sealed on that basis and is provisional for that reason.

Coefficient or standard error misprint. The printed standard error of 5.12 reproduces the printed p-value (0.043) and the printed upper limit (20.42), so the standard error is not the source of the asymmetry. If the coefficient were the printed interval midpoint (11.90), the upper limit with a standard error of 5.12 would be about 21.9, which is not printed. No single printed value in the row explains the lower limit.

Rounding. The rounding bounds of every printed value were included in the computed ranges above. The lower limit remains outside its range by about 3.0 under every combination of the bounds.

Unsealed rows. The three mouse-level rows are explained in the Deterministic Forensic Verification section. They are consistent with the printed values at one degree of freedom each, and they are not findings because the degrees of freedom are not stated.

Scope of the significance claim. The text claim that the interaction effect is significant under each model is not affected by the finding, as shown in the Counterfactual section.

## Limitations & Scope of Verdict

The verdict is limited to the printed tables and the printed text of the JATS XML. No raw data, supplementary appendix or analysis code was retrieved, so no model was re-estimated. The degrees of freedom and the sample sizes of the mouse-level, neuron-level and fixed-effect models are not printed, which is why three rows are not sealed and why the sealed rows rest on the normal reference, an assumption the paper does not state.

The finding is one printed value in one row of Table 6. It reports that the printed lower confidence limit does not match the printed coefficient, standard error and upper limit. It does not establish why the value differs, and it does not establish that the paper's conclusions are affected: the significance statement in the text remains supported by the corrected interval. The finding is provisional and should be read together with the falsification notes above, in particular the assumption that the paper's intervals use the symmetric form that the other rows print.

The checks are deterministic recomputations from printed values. Figure images were not used, and no value was read off a figure.
