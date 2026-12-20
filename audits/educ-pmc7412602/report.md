# Audit Report: Home Literacy Environment and Early Literacy Development Across Languages Varying in Orthographic Consistency

- Work ID: `educ-pmc7412602`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2020.01923`
- PMCID: `PMC7412602`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

The target is Inoue, Manolitsis, de Jong, Landerl, Parrila and Georgiou (2020), a longitudinal study of home literacy environment and early literacy development in children learning English, Dutch, German and Greek. The canonical source is the PMC JATS XML, retrieved at `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7412602&retmode=xml` (SHA-256 `643a83bde44185fdb0cc97703d7e3546b65faeb9787c3c5a4da8d6ec5698b701`, recorded in `source_snapshot.json`). The printed sample is 714 children: 172 English, 120 Dutch, 184 German and 238 Greek. The printed final-wave counts are 157, 107, 167 and 219. No trial registration identifier appears in the source, and precheck found no NCT identifier, no retraction, no expression of concern, no Crossref update, no newer published version and no linked code repository. The supplement count recorded by precheck is zero.

Values in this report are labelled as printed (copied from the paper), derived (computed by the auditor from printed values), or read from a figure image. No figure value was read; Figure 1 path coefficients were not used in any check.

## Audited Claims & Verbatim Quotes

The Results section prints five chi-square statistics that were recomputed. The model-fit statistic is printed as "χ 2 = 38.85, df = 33, p = 0.22" for the measurement model, and as "χ 2 = 269.38, df = 178, p < 0.001" for the longitudinal structural model. Three difference tests are printed: "Δχ 2 = 10.55, df = 9, p = 0.31" for metric invariance, and two multigroup difference tests, "Δχ 2 = 4.30, df = 1, p < 0.05" and "Δχ 2 = 4.54, df = 1, p < 0.05", both comparing German and Greek. Each quote was located with `desk.py quote` and is stored verbatim in `proof.json`.

Other printed numbers were used for consistency checks that were run but not sealed. The printed sample sizes sum to 714. The printed attrition percentages (9%, 11%, 9% and 8%) and the printed girl percentages (47.7%, 52.5%, 46.2% and 50.4%) each reproduce from the printed counts. The printed final-wave counts in Table 3 match the attrition counts in the text.

## Deterministic Forensic Verification

Five `nhst` checks were run with the chi-square kernel and sealed as `chk-1` through `chk-5`. Each check recomputes the upper-tail chi-square probability from the printed statistic and the printed degrees of freedom. The derived p-values are listed below, with the rounding bounds obtained by moving the printed statistic by half a unit in its last printed decimal.

| Check | Printed | Derived p (printed statistic) | Derived p bounds | Result |
|---|---|---|---|---|
| chk-1 | chi2 = 38.85, df 33, p = 0.22 | 0.2229 | 0.2227 to 0.2231 | reproduces |
| chk-2 | chi2 = 269.38, df 178, p < 0.001 | 0.0000116 | not needed (far below bound) | reproduces |
| chk-3 | delta chi2 = 10.55, df 9, p = 0.31 | 0.3078 | 0.3075 to 0.3082 | reproduces |
| chk-4 | delta chi2 = 4.30, df 1, p < 0.05 | 0.0381 | 0.0380 to 0.0382 | reproduces |
| chk-5 | delta chi2 = 4.54, df 1, p < 0.05 | 0.0331 | 0.0330 to 0.0332 | reproduces |

All five run checks were sealed. The local arithmetic scans were run but not sealed. GRIM feasibility was tested on 60 printed means at two decimals (24 cells in Table 1 and 36 cells in Table 3), treating each measure as integer-coded, and every mean was arithmetically possible. Those scans are reported here for transparency and do not support a verdict on their own.

Table 4 correlations were scanned against the footnote convention for significance markers. This scan covered 261 cells and is approximate, because the flattened table text does not reliably attach each marker to its cell. The paper does not name the test for these correlations, so none of these rows was counted as a check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a recomputation pipeline. A printed chi-square statistic and its printed degrees of freedom determine a single upper-tail probability, which is compared with the printed p at its stated precision. Under the half-unit bounds above, the printed p values for chk-1, chk-3, chk-4 and chk-5 would not change their printed value, and the inequality p < 0.05 or p < 0.001 holds across the whole bound range. For chk-1, the printed p of 0.22 would be reproduced for any statistic from 38.845 to 38.855, which gives derived p from 0.2227 to 0.2231.

Sensitivity to the degrees of freedom was also examined. The metric invariance difference test is printed with 9 degrees of freedom. Under 18 degrees of freedom, the same statistic 10.55 gives a derived p of 0.9125, which does not match the printed 0.31. The printed df therefore is the one that reproduces, and no alternative df was adopted.

## Falsification Checks & Alternative Explanations

The paper does not print a sample-size basis for the root-mean-square error of approximation. Printed RMSEA is 0.04 for the measurement model and 0.06 for the structural model. Derived values depend on the denominator: with total N of 714 they are 0.016 and 0.027, and with per-group N of 172 they are 0.032 and 0.055. No single printed-N convention reproduces both printed values. RMSEA has no kernel check in this repository, so these discrepancies are reported and not counted, because the denominator is not stated in the paper.

Correlation significance markers in Table 4 were compared against the footnote thresholds (dagger for p below 0.10, one star for p below 0.05, two stars for p below 0.01). Three examples were confirmed by hand. In the Dutch block, the correlation of 0.19 between parent teaching and letter knowledge (N = 120) carries a dagger, but its two-tailed p is 0.038. The correlation of 0.20 between parent teaching and phoneme elision (N = 120) also carries a dagger, with derived p of 0.029. In the German block, the correlation of -0.20 between parent teaching and access to literacy resources (N = 184) carries one star, with derived p of 0.0065. The paper does not name the test used for these correlations, so the markers are reported and not counted.

The paper's Table 5 reports bootstrap confidence intervals, and the Results text states which indirect effects are significant. Containment of zero was not recomputed because confidence-interval containment alone is not a substantive check here. Several printed lower bounds are 0.00 (English parent teaching to letter knowledge to reading, lower bound 0.00 with upper bound 0.08; Dutch parent teaching to phonological awareness to reading, lower bound 0.00; German parent teaching to vocabulary to spelling, lower bound 0.00). Whether these intervals exclude zero cannot be decided from the printed value, and the bold significance markers in Table 5 are not visible in the source text.

The Dutch indirect effect of parent teaching on reading via letter knowledge has a printed interval of -0.01 to 0.16, which includes zero, and the Results text describes indirect effects on reading in English and Dutch. This is noted as a discrepancy and not counted.

## Limitations & Scope of Verdict

The verdict covers five chi-square statistics printed in the Results text. It does not cover the regression coefficients, because those are printed without standard errors and a regression check needs a standard error or t value to be substantive. It does not cover the multigroup structural estimates, the mediation estimates, or the correlation significance markers. Raw data are described in the paper as available on request and were not part of the source, so no model was re-estimated; every check is a recomputation of a printed p from a printed statistic.

Four labelling errors were noted and not counted. Table 3 and the Figure 1 caption give Time 2 as "Time 3". The Table 4 Greek block labels the shared book reading variable as "SBP_T1" in one row. The Figure 1 caption gives "T1, Time 3" where Time 1 is intended. The paper states 714 children, and the four language subsamples sum to that total.

Each recomputed p-value matches its printed p at the stated precision. The verdict is REPRODUCED_CLEAN for the five checks sealed here. It is not a verdict on the paper's substantive conclusions, on the choice of models, or on the measurement quality of the instruments. The rounding bounds, the degrees-of-freedom sensitivity, and the RMSEA and marker discrepancies above bound what this audit establishes.
