# Audit Report: Changing national guidelines is not enough: the impact of 1990 IOM recommendations on gestational weight gain among US women.

- Work ID: `appl-pmc5050079`
- Track: `applied-econ`
- DOI: `10.1038/ijo.2016.97`
- PMCID: `PMC5050079`
- Journal: International journal of obesity (2005)

## Target Work & Canonical Source Anchors

- `pmc_pmc5050079` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5050079&retmode=xml` (SHA-256: `cc0e437501232be20d6974e3ff019abb74b948ee10ee48c90bf0b8c99d448c76`)

The target paper is a quasi-experimental study of whether the 1990 Institute of Medicine gestational weight gain (GWG) guidelines changed weight gain among US women. The data are the 1979 National Longitudinal Survey of Youth. The paper states a final analytic sample of 7,442 pregnancies to 4,173 women, with an average of 1.78 pregnancies per woman. The main designs are difference-in-differences (DID), sharp regression discontinuity (SRD), and fuzzy regression discontinuity (FRD), all centred on a July 1, 1991 cut-off. The JATS full text contains two tables and two figures. Table 2 is the sample-characteristics table and is the only table with printed counts. The figure images were not read, and no value in this report was read from a figure. The precheck found one supplementary file, which was not opened.

All values below are labelled as printed (taken from the JATS text), derived (computed in this audit from printed values), or figure-read (none).

## Audited Claims & Verbatim Quotes

The sample-size claim, from the Methods section: "The final sample size was 7,442 pregnancies (N = 4,173 women), with an average of 1.78 pregnancies per woman."

The Table 2 footnote: "N = 4,173 women and 7,442 pregnancies. N(%) above refers to number of pregnancies."

The DID result, from the Results section: "DID models demonstrated no difference in GWG among overweight and obese women relative to normal and underweight women in the post-policy relative to the pre-policy period."

The SRD results, from the Results section: "no significant discontinuity identified at this cut-off for overweight/obese women (β = −2.85; 95% CI: −8.17, 2.48) or underweight/normal women (β = 0.77; 95% CI: −2.45, 4.00)."

The FRD results, from the Results section: "the second stage therefore demonstrated no significant change in GWG for overweight/obese women (β = 28.73, 95% CI: −69.69, 127.2) or underweight/normal women (β = 7.15, 95% CI: −109.7, 124.0)."

The audited claims that can be recomputed from printed numbers are the Table 2 category counts against the stated sample size of 7,442, and the printed percentages against those counts. The DID coefficients, the interaction tests, the bin-width F-statistic, and the compliance proportions are described in the text but no numbers are printed for them, and the text says some are "available upon request."

## Deterministic Forensic Verification

Rows run: six Table 2 partitions (race, education, parity, region, pre-pregnancy BMI category, and date of pregnancy), covering 20 category cells. Rows sealed: six, as `supplement_conservation` in `denominator_conservation` mode (chk-1 to chk-6). Each check compares the category counts with the stated N = 7,442 and sets `declared_missing_or_excluded` to 0, because the paper prints no missing or excluded category for any of these splits. That value was not inferred from the sum. Every split sums exactly to 7,442 (derived, difference 0 in all six).

Each printed percentage was checked by computing count / 7,442 x 100 and rounding to one decimal place (derived). All 20 cells reproduce. The largest distance between an exact value and its printed value is 0.0063 points (pre-pregnancy BMI, overweight: 17.2937 against 17.3 printed). No cell sits within 0.04 points of its rounding bound of plus or minus 0.05, so no cell is near a threshold.

The sibling-variable rule was applied: all six splits in Table 2 were run, and none failed. No sibling failure needs listing.

Results of the six checks, with the exact derived percentages:

| Split | Counts (printed) | Sum | Exact % (derived) | Printed % |
|---|---|---|---|---|
| Race | 4,339 / 1,875 / 1,228 | 7,442 | 58.3042 / 25.1948 / 16.5009 | 58.3 / 25.2 / 16.5 |
| Education | 1,764 / 3,252 / 1,414 / 1,012 | 7,442 | 23.7033 / 43.6979 / 19.0003 / 13.5985 | 23.7 / 43.7 / 19.0 / 13.6 |
| Parity | 3,051 / 2,538 / 1,853 | 7,442 | 40.9970 / 34.1037 / 24.8992 | 41.0 / 34.1 / 24.9 |
| Region | 1,228 / 1,816 / 2,828 / 1,570 | 7,442 | 16.5009 / 24.4020 / 38.0005 / 21.0965 | 16.5 / 24.4 / 38.0 / 21.1 |
| Pre-pregnancy BMI | 566 / 4,956 / 1,287 / 633 | 7,442 | 7.6055 / 66.5950 / 17.2937 / 8.5058 | 7.6 / 66.6 / 17.3 / 8.5 |
| Date of pregnancy | 5,998 / 1,444 | 7,442 | 80.5966 / 19.4034 | 80.6 / 19.4 |

Checks sealed: 6 (chk-1 to chk-6), all REPRODUCED_CLEAN. Each check has the required methods quote from the Methods section.

The regression estimates were not sealed as checks. The printed values give confidence intervals but no t statistic, standard error, or p-value, so the only available test is interval containment, which is not substantive. The midpoint of each printed interval was computed (derived) and is consistent with its printed coefficient within the rounding of the printed bounds. The SRD underweight/normal coefficient (0.77) sits at the edge of its rounding window: the printed bounds give a midpoint of 0.775, and the window for the midpoint is 0.770 to 0.780. This is an interval-containment result only, and no kernel check is sealed for it. The FRD first stage has no printed coefficients and cannot be checked.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the route the checks take: the stated sample size, then the category sums, then the printed percentages. Holding N = 7,442 fixed, a printed percentage at one decimal place reproduces only if the count lies within a window of plus or minus 0.05 percentage points of the printed value. For the BMI underweight cell (printed 7.6), that window is 561.9 to 569.3 pregnancies (derived), and the printed count of 566 lies inside it. For the normal cell (printed 66.6), the window is 4,952.7 to 4,960.1 pregnancies (derived), and the printed count of 4,956 lies inside it.

The kernel flags a row only when the derived and printed values differ by more than two half-units, that is 0.10 percentage points (derived). Holding N fixed, a single cell would have to be off by more than about 7.4 pregnancies (0.10 / 100 x 7,442 = 7.44, derived) before any row flagged. The derived half-unit window is about 3.7 pregnancies (derived). These are sensitivity bounds for the printed percentages, not claims about the study's estimates.

The denominator choice was tested. If the percentages were computed on the 4,173-woman base instead of the 7,442-pregnancy base, the race row would give 4,339 / 4,173 = 103.98 percent (derived), which is impossible for a share. The footnote's pregnancy base is the one that reproduces the printed percentages.

## Falsification Checks & Alternative Explanations

The denominator checks pass under the paper's stated base, so no alternative denominator is needed to explain the printed figures. Several discrepancies were seen. They are recorded here for transparency, and no kernel check is sealed for any of them, because each one is a text-level or disclosure-level mismatch rather than a failed recomputation.

First, the Results section says "Fifty-seven percent were white," while Table 2 prints 58.3 percent for the "White/Other" category. The Methods section defines that category as including over 90 percent white individuals, so 57 percent white is not contradicted by the table. No kernel check is sealed for this row.

Second, the sample flow does not reconcile on its face. The Methods give 8,869 pregnancies before restriction, with 87.5 percent of pregnancies kept as term births and 0.3 percent excluded for births after 2000. Applying both printed shares gives about 7,737 pregnancies (8,869 x 0.997 x 0.875, derived), against the 7,442 analysed. About 295 pregnancies (derived) are not accounted for by the printed exclusions. The paper prints no count for the missing or non-reported GWG exclusion, which the paper does not disclose and could account for the difference. No kernel check is sealed for this row, and the reviewer should weigh it directly.

Third, the Methods section gives "N = 8,869 pregnancies to 4,573 women," while the Abstract, Results, and Table 2 give 4,173 women. The gap of 400 women is not explained in the text. The text difference is consistent with a single-digit typing error, and no kernel check is sealed for it.

Fourth, the Hispanic race cell and the Northeast region cell both print 1,228 (16.5). These are different variables with different rows, not a duplicated row of values, so this is not a cloned-tuple pattern. No kernel check is sealed for this row.

Alternative explanations for the null DID and RD results are not tested here. The paper's own discussion offers mixed messaging and dissemination as candidate explanations, and neither is recomputable from the printed material. This audit does not weigh them.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers only the six Table 2 denominator reconciliations (six substantive checks, all passing). It does not establish that the DID, SRD, or FRD estimates are correct, since none of them was recomputed from the NLSY microdata, which this audit did not have. The DID coefficients, the bin-width F-statistic, the heterogeneity tests, the BMI cut-off sensitivity analysis, and the compliance proportions are not printed in the paper's text and could not be checked. The two figure images were not read, and the supplementary file was not opened, so no value from either appears here. The regression intervals were checked only for containment of the midpoint, and no kernel check is sealed for that.

Printed values are taken from the JATS full text. Derived values (percentages, sums, intervals, midpoints, sample-flow products, and sensitivity windows) were computed in this audit from printed counts. No value was taken from a figure image.
