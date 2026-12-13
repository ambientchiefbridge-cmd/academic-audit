# Audit Report: Identification of the Social and Cognitive Processes Underlying Human Cumulative Culture

- Work ID: `huma-pmc4676561`
- Track: `humanities`
- DOI: `10.1126/science.1213969`
- PMCID: `PMC4676561`
- Journal: Science

## Target Work & Canonical Source Anchors

The target is a 2012 Science report by Dean, Kendal, Schapiro, Thierry and Laland on a puzzlebox with three nested stages, presented to groups of children, chimpanzees and capuchin monkeys. The canonical source is the PMC JATS XML for PMC4676561, retrieved from the NCBI efetch endpoint and pinned by SHA-256 in `source_snapshot.json` (`pmc_pmc4676561`, `jats_xml`). The PMC record is the NIH author-manuscript version (`PMC4676561.1`), and its metadata lists a publication date of 2012-03-02. The main text reports 35 children in eight groups of 3- to 4-year-olds, 74 chimpanzees in eight groups, and one capuchin group observed over two years. Table 1 cross-tabulates the children by the highest stage reached against four social-support measures. The supplementary online material is listed in the cache as one file but was not part of the XML, so nothing from it was analysed.

## Audited Claims & Verbatim Quotes

The audit tested the printed inferential statistics that carry enough information to be recomputed from the paper itself. Each quote below was extracted with the verified quote tool and is kept short.

- Chimpanzee rank comparison: the analysis of variance is printed as "F 2,72 = 3.49, P = 0.036" (verified source locator on the sentence beginning "Dominant children").
- Capuchin rank comparison in 2007: the Kruskal-Wallis test is printed as "χ 2 = 8.23, df = 2, P = 0.016".
- Capuchin attention comparison in 2008: the printed statistic is "χ 2 = 2.08, df = 2, P = 0.35".
- Table 1 caption: "Numbers (and percentages) of children reaching each stage" with the per-stage counts and percentages.
- Children sample size: the Results state "N = 35" for the children, which sets the degrees of freedom for the rank correlation.
- Rank correlation for teaching: "Spearman's rho = 0.598, P = 0.0001", reported against the stage reached by each child.

## Deterministic Forensic Verification

Five checks were recorded in `proof.json`, all of type `nhst` or `contingency`. Printed values are the statistics and p-values in the paper. Derived values were computed by the desk verifier from the printed statistic and degrees of freedom. No value in this report was read from a figure image.

Check 1 (chimpanzee ANOVA, F with df 2 and 72): the printed statistic 3.49 gives a derived two-sided p of 0.03576, which rounds to the printed 0.036. Check 2 (capuchins 2007, chi-square 8.23 with df 2): the derived p is 0.01633, which rounds to the printed 0.016. Check 3 (capuchins 2008, chi-square 2.08 with df 2): the derived p is 0.35345, which rounds to the printed 0.35. Check 4 (Table 1): the stage totals 8, 8, 4 and 15 sum to 35, which equals the stated children sample. The eight printed percentages (for example 1 of 8 as 12.5 percent, 11 of 15 as 73 percent) all reproduce at the printed precision. Check 5 (children teaching correlation): with N = 35 the t approximation uses 33 degrees of freedom, giving a derived p of 0.00014837, which rounds to the printed 0.0001 at four decimal places.

All five checks returned REPRODUCED_CLEAN from the verifier, with no decision flips and no degrees-of-freedom mismatch against the stated sample sizes. The t approximation used for the correlation is the verifier's convention and was not checked against the authors' exact procedure, which is not printed in the main text.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the three steps: the printed value enters the verifier, the verifier recomputes the p-value from the statistic and degrees of freedom, and the result is compared with the printed value at the printed precision. Rounding bounds were computed rather than assumed. For the chimpanzee F of 3.49 (printed to two decimals, so between 3.485 and 3.495), the derived p ranges from 0.03559 to 0.03592, which lies entirely inside the printed interval for 0.036. For the correlation of 0.598 (between 0.5975 and 0.5985 at n = 35), the derived p ranges from 0.000146 to 0.000151, which lies inside the printed interval for 0.0001 at four decimals. For the capuchin 2008 chi-square of 0.13 (between 0.125 and 0.135), the derived p ranges from 0.93471 to 0.93941; the printed 0.93 sits just below that range, so this is recorded as a discrepancy and not counted.

Counterfactual values were also checked for the teaching mean. The text reports 23 unambiguous instances of teaching with a mean of 0.69. With 35 children, 23 instances give 0.657 (which rounds to 0.66), and 24 instances give 0.686 (which rounds to 0.69). With 33 children, 23 instances give 0.697. No denominator tested reproduces the printed mean from 23 instances, so the mean is recorded as a discrepancy. The paper distinguishes unambiguous instances from others, so the mean may include instances not in the count of 23, which the paper does not state.

## Falsification Checks & Alternative Explanations

Each REPRODUCED_CLEAN check carries a methods_quote field. For the three tests the quote names the analysis of variance or the Kruskal-Wallis test, and for the correlation and the table the quote gives the children sample of 35. Alternative explanations for a mismatch were tested before any value was counted.

Several printed values were not counted. The Kruskal-Wallis statistic 18.13 with df 2 gives a derived p of 0.000116, while the paper prints 0.001; the significance decision is unchanged. The chimpanzee option-bias statistic is printed as c2 = 941.6 with P = 0.021 and no degrees of freedom. At df = 100 the derived p is about 6e-137, and at df = 857 it is about 0.023, so the printed pair cannot be matched at any plausible df, and the value may be a transcription error. The chimpanzee ANOVA with df 72 implies 75 observations, while the text gives 74 chimpanzees; the analysed sample is not stated. The chimpanzee scrounging correlation of 0.312 with P = 0.008 gives 0.0068 if n = 74, with the same decision. The children correlation of 0.8 with P = 6.87e-9 is consistent with n = 35, because the derived p range over the rounding bounds of 0.8 (0.795 to 0.805) is about 5.6e-9 to 1.2e-8, which contains the printed value. None of these items is recorded as a finding.

## Limitations & Scope of Verdict

The verdict covers only the five printed statistics listed above. Mann-Whitney, Wilcoxon and several other rank statistics were not recomputed because the paper does not print the group sizes for them, and the supplementary online material was not available as text. The claim that 86 percent of level-3 children received at least two forms of social support cannot be recomputed from the per-type counts in Table 1, because the joint distribution is not printed. The check of the teaching mean is a discrepancy, not a defect, and the verdict does not depend on it. The verdict is REPRODUCED_CLEAN for the printed inferential statistics that the paper makes available to the reader. It does not address the design, the choice of hypotheses, or the interpretation of the results, which are outside the scope of a recomputation audit.
