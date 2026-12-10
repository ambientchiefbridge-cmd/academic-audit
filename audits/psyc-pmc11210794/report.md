# Audit Report: The impact of an eco-score label on US consumers' perceptions of environmental sustainability and intentions to purchase food

- Work ID: `psyc-pmc11210794`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0306123`
- PMCID: `PMC11210794`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The target is an online randomized experiment on US adults who are parents or guardians of children aged 2 to 12, testing whether a front-of-package eco-score label changes perceived environmental sustainability and purchase intention for food products. The canonical source is the PMC JATS XML record `pmc_pmc11210794`, retrieved from the NCBI efetch endpoint for PMC11210794. Its SHA-256 is `75e8a079219b6b26c67c7ebec077b52c8d6653abfe4c79e4017506cd0e85e6c5`, as recorded in `source_snapshot.json`. The printed sample is 1,013 participants, split into 503 control and 510 eco-label participants (Table 1). The editorial record lists a 127-day turnaround from receipt on 2024-02-05 to publication on 2024-06-27. The article links an OSF data deposit at https://osf.io/vu9t3/ and two supplementary files. Neither the OSF deposit nor the supplements were retrieved for this audit, so every check below uses only the printed text and tables.

## Audited Claims & Verbatim Quotes

The methods state the analysis model. The quote below is taken verbatim from the JATS methods section through `desk.py quote`:

> We used a significance level of 0.05 and statistical tests were two-tailed. For each outcome, we used a multilevel mixed-effects linear regression model to assess the

Three printed table regions were checked. Table 1 gives the education-level counts by arm, including the header row and the first two education categories with their arm counts and totals. Table 2 gives the magnitude-difference cell for perceived sustainability, with the mean difference, 95% CI, and p-value that the table reports as `-0.2`, `(-0.3, 0.0)`, and `0.068`. Table 2 also gives the purchase-intention row for unsustainable products, reported as `-0.2`, `(-0.3, -0.1)`, and `0.001`. The printed Table 2 text reads, in part: "Perceived sustainability -0.4 <0.001 0.6 <0.001 -0.2 0.068 (-0.5, -0.3) (0.5, 0.7) (-0.3, 0.0) Purchase intentions -0.2 0.001 0.2 <0.001 0.0 0.721 (-0.3, -0.1) (0.1, 0.4) (-0.3, 0.2)".

## Deterministic Forensic Verification

Check `chk-1` is a `contingency` check on the education-level counts in Table 1. The table passed to the kernel has the control arm as the first row (142, 176, 185) and the eco-label arm as the second row (150, 184, 176). The printed row totals are 503 and 510, the printed column totals are 292, 360, and 361, and the stated total is 1,013. The row sums, column sums, and grand total all reproduce exactly from the cells, so these values are derived from the printed cells and not read from any figure. The printed whole-number percentages also reproduce: control-arm cells are 28.2%, 35.0%, and 36.8% (printed 28%, 35%, 37%), eco-label cells are 29.4%, 36.1%, and 34.5% (printed 29%, 36%, 35%), and the pooled cells are 28.8%, 35.5%, and 35.6% (printed 29%, 36%, 36%). These percentages were computed by hand from the printed counts.

Check `chk-2` is a `regression_consistency` check on the magnitude-difference row of Table 2, with printed estimate -0.2, 95% CI (-0.3, 0.0), and p = 0.068. Because every value is printed to one decimal place (p to three), each printed number is a rounded value. The rounding windows are: estimate in [-0.25, -0.15), lower bound in [-0.35, -0.25), and upper bound in [-0.05, 0.05). The standard error implied by a symmetric Wald interval is (upper minus lower) divided by 3.92, which spans 0.0510 to 0.1020 over the window. Under a normal approximation, the implied two-sided p-value over a grid of 20,100 feasible combinations spans 0.0033 to 0.1404 (derived). Ninety-four of those grid points give a p-value inside the printed window [0.0675, 0.0685), so the printed p = 0.068 is consistent with the printed interval. The mixed-effects model does not report its degrees of freedom, so the normal approximation is an assumption of this check.

Check `chk-3` is a `regression_consistency` check on the purchase-intention row for unsustainable products, with printed estimate -0.2, 95% CI (-0.3, -0.1), and p = 0.001. Over the same rounding windows and approximation, about 5,158 of 40,000 grid points (derived) give a p-value in the printed window [0.0005, 0.0015), so the printed p is consistent with the interval. Both Table 2 checks test internal consistency only. They do not establish that the model was specified or fit correctly.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the magnitude-difference row, a single set of unrounded values that reproduces the printed numbers is an estimate of -0.169, a CI of (-0.350, 0.013), and p = 0.068 (derived). Those values round to the printed -0.2, (-0.3, 0.0), and 0.068 under the windows above, so they serve as a worked example of a consistent configuration. The sensitivity of the p-value to the rounding windows is large: the p-value range is 0.0033 to 0.1404 across the window, so the printed p-value alone does not pin down the unrounded interval. The purchase-intention row is much tighter in relative terms, with a printed p-value interval whose lower end is close to 0, and the printed p = 0.001 falls within the range that the rounding windows allow.

The text reports relative effects of 13% and 16% for the unsustainable and sustainable products, but the control-arm means that would convert the absolute effects to these percentages are in the supplementary Table S1, which was not retrieved. Those percentages were therefore not recomputed and are excluded from the verdict.

## Falsification Checks & Alternative Explanations

The principal benign explanation for an apparent mismatch between a printed p-value and a printed interval is rounding, and the windows above address it: no mismatch remained after rounding. A second explanation is that the reported p-values come from a t-distribution with finite degrees of freedom or from a model-based Wald test with adjustment. With 1,013 participants, a t-based p-value with large degrees of freedom would differ little from the normal approximation, so the conclusion of consistency would not change. A third explanation is that the interval and p-value are computed from different model parameterizations, for example a multilevel random-intercept model whose standard error differs from the fixed-effects Wald error. The check cannot rule this out without the model output. The Table 3 category means were also compared to the Table 2 pooled values by simple averaging, which gave an unsustainable perceived-sustainability mean of -0.40 against a pooled -0.4, and a sustainable perceived-sustainability mean of 0.575 against a pooled 0.6. Those comparisons assume equal category weights, which the paper does not state, so they were not counted as checks.

## Limitations & Scope of Verdict

This verdict covers three printed statements: the Table 1 education-level counts and margins, and two Table 2 rows. It does not cover the raw data on OSF, the supplementary Table S1 with control-arm means, the Table 4 subgroup interactions, or any figure. No value was read off a figure image. Every number in this report is either printed in the paper (quoted above) or derived by the arithmetic described in the checks. The rounding-window analysis uses a normal approximation because the degrees of freedom of the mixed-effects model are not reported. The verdict is therefore limited to internal arithmetic consistency of the printed tables and does not assess the randomization, the outcome measurement, the model specification, or the validity of the experimental conclusions.
