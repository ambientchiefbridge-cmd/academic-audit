# Audit Report: Mortality from different causes associated with meat, heme iron, nitrates, and nitrites in the NIH-AARP Diet and Health Study

- Work ID: `nutr-pmc5423547`
- Track: `nutrition-epi`
- DOI: `10.1136/bmj.j1957`
- PMCID: `PMC5423547`
- Journal: BMJ (Clinical research ed.), 2017

## Target Work & Canonical Source Anchors

This audit covers a prospective cohort report from the NIH-AARP Diet and Health Study on meat type, heme iron, and nitrate/nitrite from processed meat, and their associations with mortality. The canonical source is the PMC JATS XML record `pmc_pmc5423547` (`jats_xml`), SHA-256 `8fc783b680606c90847c2384f4141be9ee50df53c0f3e1337bdce8e7f8e58e82`, as recorded in `source_snapshot.json`. The paper states a final analytic cohort of 536 969 people and follow-up to 31 December 2011, with 128 524 deaths. Those two totals are printed in the text and in Table 1.

The audit used only the printed tables and text of the JATS XML. Figures 1 to 3 are image files and were not read; no hazard ratio taken from a figure is used in any check. The supplementary tables were not retrieved.

## Audited Claims & Verbatim Quotes

Table 1 reports the cohort split into fifths of red meat intake. Its header row gives the fifth sizes, `1 (n=107 393) | 2 (n=107 394) | 3 (n=107 394) | 4 (n=107 394) | 5 (n=107 394)`, and its cause-of-death rows give counts per fifth, for example `Total deaths (n=128 524) | 22 075 | 23 765 | 25 532 | 27 321 | 29 831`. The quote used for both checks is the Table 1 locator returned by `desk.py quote` for the phrase `Total deaths (n=128 524)`.

The sex row reads `Male sex | 48 818 (45.5) | 55 869 (52.0) | 63 012 (58.7) | 70 343 (65.5) | 78 463 (73.1)`. The methods section states that `cause of death information came from follow-up searches of the National Death Index`. That sentence is the methods quote for both checks.

## Deterministic Forensic Verification

Check `chk-1` is a `contingency` check on a 10 by 5 matrix. Rows are the ten printed cause-of-death categories (cancer, heart disease, respiratory disease, stroke, diabetes, infections, Alzheimer disease, chronic kidney disease, chronic liver disease, other causes) and columns are the five fifths. The matrix was checked against the printed row totals (for example cancer 45 740) and the printed column totals (total deaths 22 075, 23 765, 25 532, 27 321, 29 831). All ten row sums and all five column sums matched the printed values exactly. The grand total is 128 524, which equals the printed total and the text figure of 84 848 men plus 43 676 women. The five printed fifth sizes sum to 536 969, which equals the printed cohort total. These are printed values summed by the audit, so the totals are derived.

Check `chk-2` is a `contingency` check on male and female counts by fifth. Only the male counts are printed. The female counts were derived as the printed fifth size minus the printed male count: 58 575, 51 525, 44 382, 37 051, and 28 931. The recomputed male percentages are 45.4573, 52.0225, 58.6737, 65.4999, and 73.0609 for the five fifths. Rounded to one decimal these are 45.5, 52.0, 58.7, 65.5, and 73.1, matching the printed percentages. The percentages are derived; the counts and fifth sizes are printed.

Both checks are verified clean. The audit did not run any p-value, hazard ratio, or mediation calculation, because the printed raw data are not available (the paper states that no additional data are available).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the mediation pathway that the paper reports in its Table 2. The percentages in the diagram are printed values and were not recomputed. The check results depend on the printed counts being exact. If one cause-specific count in Table 1 were changed by one, the row total or the column total of `chk-1` would fail, and the verdict would change. The audit did not identify any such change.

For the rounding sensitivity of the printed hazard ratio intervals, the audit computed the geometric midpoint of each interval, which should equal the point estimate for a log-symmetric Cox interval. For all-cause red meat intake the printed value 1.26 with interval 1.23 to 1.29 gives a geometric midpoint of 1.2596. Allowing each printed bound to vary by plus or minus 0.005 gives a midpoint range of 1.2546 to 1.2646. For all-cause white meat intake, the printed value 0.75 with interval 0.74 to 0.77 gives a midpoint of 0.7549, with a range of 0.7498 to 0.7599. Both ranges contain the printed point estimate at its own rounding bound. These values were computed by the audit from printed numbers. They are not counted as checks, because the verdict does not rely on them.

## Falsification Checks & Alternative Explanations

Table 2 reports the respiratory disease estimate for processed meat nitrite as `14.9 (3.9 to 43.3)` with `P=0.1`. A printed interval whose lower bound is above zero is usually associated with a p value below 0.05 under the same test, so the two printed values may not be read on one scale. The paper does not state which test produced the p value, and the mediation macro used by the authors is not described in the text. The printed p value and interval were therefore not counted. This is a discrepancy the audit saw and did not count.

Several other printed values were checked for internal consistency and were not counted as discrepancies. The text gives the processed red meat share of red meat as about 25 percent. Table 1 gives 2.3 of 9.3 in the lowest fifth (24.7 percent) and 17.2 of 67.5 in the highest fifth (25.5 percent), which is consistent with the text at that precision. The printed nitrate mediation range in the text, 37.0 to 72.0 percent, and the heme iron range, 20.9 to 24.1 percent, match the overall and cause-specific rows of Table 2.

The main alternative explanation for the mediation figures is that they depend on the SAS macro and its assumptions, which cannot be recomputed from the printed tables. The audit made no claim about the mediation proportions beyond their printed values.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN with two verified checks, which meets the minimum for that verdict. The checks cover only the arithmetic internal to Table 1: its cause-of-death margins and its male-sex percentages. They do not test the hazard ratios, the mediation proportions, the p values, or the sensitivity analyses, because those require individual-level data or figure values that were not used. Figures 1 to 3 were not read, and no value from a figure is used. The verdict is limited to the printed tables and text of the JATS XML source. It makes no claim about the study design, the exposure measurement, or the adequacy of the adjustment.
