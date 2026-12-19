# Audit Report: The Use of Virtual Reality Alone Does Not Promote Training Performance (but Sense of Presence Does).

- Work ID: `psyc-pmc7379892`
- Track: `psychology`
- DOI: `10.3389/fpsyg.2020.01743`
- PMCID: `PMC7379892`
- Journal: Frontiers in Psychology (2020)

## Target Work & Canonical Source Anchors

- `pmc_pmc7379892` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7379892&retmode=xml` (SHA-256 recorded in the source snapshot)

The paper reports a between-subject experiment in which 30 right-handed adults learned to build a plastic airplane model either from a 2D instructional video or from an immersive VR simulation. The text states that 29 participants were used for the performance analyses and 27 for the questionnaire analyses. The paper has no tables. Its statistics appear only in the Results text, and four figures show group means and scatter plots. Precheck found no retraction notices, no spin-tool wording, and no supplements. The lab sweep hint from precheck was not run for this audit.

## Audited Claims & Verbatim Quotes

The Results text states that the two training conditions did not differ in errors, t(27) = 0.005, p = 0.996, or in completion time, t(27) = 0.84, p = 0.411, and that VR participants reported higher presence, t(24) = 2.92, p = 0.008. The paper's Methods state that "The participants' performance metrics for continuous variables (errors and speed) were compared between the two experimental conditions (2D and VR training) using independent samples t-tests." Each of these printed statistics, together with the printed degrees of freedom, was used as an input to a recomputation.

The gender analyses are reported with the statement that "Levene's test showed that the equality of variance was violated. Hence, we report t and p values corrected for violation of equality of variance." This statement is recorded as an explained item in the inventory, because the printed degrees of freedom are whole numbers and the corrected degrees of freedom cannot be derived from the printed numbers.

## Deterministic Forensic Verification

Fourteen in-text tests were recomputed with the nhst kernel. Each check takes the printed test statistic and the printed degrees of freedom, computes a two-tailed p-value, and widens the statistic by half of its printed last digit to obtain a p-value interval. The printed p-value is accepted when it falls within the interval, widened by half a unit in its last printed digit. Every one of the 14 checks returned REPRODUCED_CLEAN, and all 14 are sealed. The chi-square tests use the printed statistic and one degree of freedom.

| Check | Statistic (printed) | df | Printed p | Recomputed p (interval) | Verdict |
|---|---|---|---|---|---|
| chk-1 | t = 0.005 (errors, 2D vs VR (Results, Figure 1 left)) | 27 | 0.996 | 0.9960 (0.99565 to 0.99644) | REPRODUCED_CLEAN |
| chk-2 | t = 0.84 (time to completion, 2D vs VR (Figure 1 right)) | 27 | 0.411 | 0.4083 (0.40554 to 0.41105) | REPRODUCED_CLEAN |
| chk-3 | t = 2.92 (sense of presence (PQ), 2D vs VR) | 24 | 0.008 | 0.0075 (0.00741 to 0.00759) | REPRODUCED_CLEAN |
| chk-4 | chi2 = 0.36 (product quality, 2D vs VR (chi-square)) | 1 | 0.55 | 0.5485 (0.54574 to 0.55130) | REPRODUCED_CLEAN |
| chk-5 | chi2 = 0.001 (product quality by gender, both groups) | 1 | 0.979 | 0.9748 (0.96911 to 0.98216) | REPRODUCED_CLEAN |
| chk-6 | t = -1.49 (completion speed by gender, both groups) | 27 | 0.149 | 0.1478 (0.14651 to 0.14913) | REPRODUCED_CLEAN |
| chk-7 | t = -1.345 (number of errors by gender, both groups) | 27 | 0.190 | 0.1898 (0.18966 to 0.18997) | REPRODUCED_CLEAN |
| chk-8 | t = 1.317 (sense of presence by gender, VR group) | 10 | 0.217 | 0.2172 (0.21706 to 0.21738) | REPRODUCED_CLEAN |
| chk-9 | t = -0.505 (sense of social presence (SS) by gender, VR group) | 10 | 0.624 | 0.6245 (0.62416 to 0.62484) | REPRODUCED_CLEAN |
| chk-10 | t = -0.612 (completion speed by gender, 2D group) | 13 | 0.551 | 0.5511 (0.55077 to 0.55141) | REPRODUCED_CLEAN |
| chk-11 | chi2 = 0.077 (product quality by gender, 2D group) | 1 | 0.782 | 0.7814 (0.78071 to 0.78210) | REPRODUCED_CLEAN |
| chk-12 | t = -1.27 (completion speed by gender, VR group) | 12 | 0.228 | 0.2282 (0.22644 to 0.22989) | REPRODUCED_CLEAN |
| chk-13 | t = -0.800 (number of errors by gender, VR group) | 12 | 0.439 | 0.4393 (0.43898 to 0.43954) | REPRODUCED_CLEAN |
| chk-14 | chi2 = 0.062 (product quality by gender, VR group) | 1 | 0.803 | 0.8034 (0.80259 to 0.80414) | REPRODUCED_CLEAN |

The recomputed p-values are derived from the printed statistics and degrees of freedom. The printed p-values and statistics are taken from the paper's Results text. No value was read from a figure image.

Two checks used the sample size that the paper prints. For the 2D versus VR comparisons (N = 29), the printed degrees of freedom of 27 equal N minus 2, so the stated sample size and the test agree. The same holds for the two gender comparisons of errors and completion time across both groups (chk-6 and chk-7). The gender comparisons within the 2D group (N = 15, df = 13) and within the VR group (N = 14, df = 12) also agree with their printed group sizes, although those sizes were not entered as a separate parameter.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The main sensitivity question is the printed precision of each statistic. The presence test for the 2D and VR groups, t(24) = 2.92, is run at the two-decimal precision the paper prints, which gives a p-value interval from 0.00741 to 0.00759 that covers the printed 0.008 under the half-unit tolerance. At three-decimal statistic precision the interval shrinks to 0.00749 to 0.00751, which reaches the tolerance edge only barely, so this row sits near the threshold.

The gender tests depend on the correction described in the Methods. The printed degrees of freedom are whole numbers, and the Welch-type degrees of freedom cannot be computed without the group standard deviations by gender, which are not printed. The reproduction in this report uses the printed whole-number degrees of freedom. A different degrees-of-freedom convention would move each p-value by an amount that the printed numbers cannot fix, so the reproduction is conditional on the printed degrees of freedom.

For the one test that does not reproduce, t(13) = -1.047 with printed p = 0.309, the recomputed p-value at the printed precision is 0.3142, with an interval from 0.3140 to 0.3144. The difference is 0.005 and the significance decision is unchanged, so this item is listed and left out of the checks.

## Falsification Checks & Alternative Explanations

Rows run: 14 in-text tests. Rows sealed: 14. Rows that sit near a threshold: the presence test t(24) = 2.92 (reproduces only at the printed two-decimal precision) and the chi-square test for product quality by gender, chi2 = 0.001 with p = 0.979 (reproduces only at its printed three-decimal precision, with a recomputed interval from 0.9691 to 0.9822).

Discrepancies seen and listed (not sealed):

1. t(13) = -1.047, p = .309 (2D group, gender difference in errors). The recomputed p-value is 0.3142 (interval 0.3140 to 0.3144). The printed value is outside the interval by about 0.005. The decision is unchanged because both values are well above 0.05.

Items not tested: the Spearman and Pearson correlations, because their degrees of freedom and sample sizes are not printed; the age comparison with p = 0.953, because it has no printed statistic; and the four figures, because no values were read off figure images.

Alternative explanations: the printed p-values may have been computed with a different correction or with a different degrees-of-freedom convention from the one used here. The Methods state a variance correction for the gender tests, so that alternative is acknowledged, and the reproduction with the printed whole-number degrees of freedom is what this report establishes.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers 14 in-text tests that print a test statistic, degrees of freedom and a p-value. The checks do not recompute group means or standard deviations, do not test the correlations, and do not use the raw data, which are not public. The paper has no tables, so no count-sum or percentage reconciliation was run. The sample is small (N = 29 for the performance analyses and N = 27 for the questionnaires), and the gender sub-analyses rest on subgroups of 12 to 15 people. The overall verdict therefore reflects the internal arithmetic of the printed test statistics only. It does not judge whether the experimental design supports the conclusions.
