# Audit Report: Association of Life's Essential 8 with Hepatic Fibrosis, MASLD, and MetALD in the Framingham Heart Study.

- Work ID: `nutr-pmc13118321`
- Track: `nutrition-epi`
- DOI: `10.3390/nu18081276`
- PMCID: `PMC13118321`
- Journal: Nutrients

## Target Work & Canonical Source Anchors

- `pmc_pmc13118321` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13118321&retmode=xml` (SHA-256: `e07c72a7ae2161aeb86aab8bc69fa93aeae17ba1d61e84bbbbe747d41f0d7f63`)

The target is a 2026 cross-sectional analysis of Framingham Heart Study Generation 2 and Generation 3-based participants who had vibration-controlled transient elastography. The cached JATS XML contains seven tables (Appendix Tables A1 to A3, and main Tables 1 to 4) and two figures. Printed group sizes are 2962 in the analytic group, 2704 with mild alcohol intake, 258 with moderate alcohol intake, and 2841 in the combined group with complete LE8 component data. The precheck found no supplement files and no linked code repositories. The two figures were not used for any value in this audit, and every number below is either printed in a table or derived from printed numbers by the audit.

## Audited Claims & Verbatim Quotes

The methods state the model family and the grouping used for each association. The verbatim sentence is:

> We used multivariable-adjusted logistic regression models to relate the LE8 score with hepatic fibrosis in the combined group, and the LE4 score with MASLD and MetALD in the mild and moderate alcohol use groups, respectively

The results report the LE8 continuous association in these words: "Each 10-point increase in LE8 score was associated with 17% lower odds of hepatic fibrosis." The printed Table 3 value for that row is OR 0.83 (95% CI 0.78 to 0.89). The 17 percent figure is derived as 1 minus 0.83.

The discussion describes the sleep health association as follows: "The modest direct association between sleep health scores and odds of hepatic fibrosis is intriguing and counterintuitive." The corresponding printed row is OR 1.08 (95% CI 1.00 to 1.17), p 0.04 (Table 3).

The discussion also states: "We did not observe any effect modification by genetic risk on these associations."

Four printed cells were selected for verification. They are the continuous LE4 row for MetALD in Table 2 (OR 1.03, 95% CI 0.87 to 1.22, p 0.76), the sleep health row in Table 3 (OR 1.08, 95% CI 1.00 to 1.17, p 0.04), the Low LE4 and Low GRS cell for MetALD in Table 4 (OR 0.41, 95% CI 0.20 to 0.87, p 0.02), and the LE8 category counts for the mild and moderate alcohol groups in Table 1 (201, 1457 and 1046 for mild; 34, 151 and 73 for moderate).

## Deterministic Forensic Verification

Each odds ratio was tested for log-scale midpoint symmetry. The geometric mean of the printed CI bounds was compared with the printed point estimate, using rounding tolerance of half a unit in the last printed decimal. The Wald p-value implied by the CI was compared with the printed p. Because the printed values are rounded, the audit also computed the range of p-values reachable across the rounding box. That range was searched on a grid over the unrounded bounds, and the grid was restricted to combinations whose geometric-mean point falls within the printed rounding interval.

Check 1, Table 2 MetALD continuous LE4 (OR 1.03, CI 0.87 to 1.22, p 0.76). The log-midpoint of the printed bounds is 1.0302. The Wald p implied by the printed OR is 0.73. Across the rounding box, the reachable p runs from 0.688 to 0.774, so the printed 0.76 is consistent. The kernel recorded no asymmetry and no CI and p conflict. Verdict: REPRODUCED_CLEAN.

Check 2, Table 3 sleep health (OR 1.08, CI 1.00 to 1.17, p 0.04). The log-midpoint of the printed bounds is 1.0817. Using the printed point estimate 1.08 directly, the Wald p is 0.055, which is above the printed value. Across the rounding box, the reachable p runs from 0.036 to 0.066. The printed p of 0.04 is reachable, but only in the part of that box where the unrounded lower bound is above about 1.002. On the grid, 28 percent of combinations give p below 0.045. The reported nominal significance of this row therefore sits at the threshold and depends on rounding. Verdict: REPRODUCED_CLEAN.

Check 3, Table 4 MetALD Low LE4 and Low GRS (OR 0.41, CI 0.20 to 0.87, p 0.02). The log-midpoint is 0.4171. The reachable p runs from 0.019 to 0.021, consistent with the printed 0.02. Verdict: REPRODUCED_CLEAN.

Check 4, Table 1 LE8 category counts. The mild column sums to 2704 and the moderate column to 258, matching the printed group sizes. The six integer percentages printed in the table are reproduced when the exact shares 7.43, 53.88, 38.68, 13.18, 58.53 and 28.29 are rounded. Verdict: REPRODUCED_CLEAN.

Four checks were verified clean. No check produced an arithmetic impossibility, so no defect verdict is asserted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the association structure that the tables describe. A higher LE4 or LE8 score is associated with lower printed odds of MASLD or hepatic fibrosis, and the genetic risk score is examined as a median-split stratifier in Table 4. The arrows are associations only, because the design is cross-sectional and the paper says so.

For the sleep health row, the sensitivity analysis is the most informative. With the upper bound fixed at the printed 1.17, the Wald p reaches 0.05 when the lower bound is at 1.000, and it falls to 0.045 when the lower bound reaches about 1.0018. The printed lower bound of 1.00 covers the interval 0.995 to 1.005, so the reported p of 0.04 corresponds to an unrounded lower bound somewhere in roughly the upper third of that interval. The row is therefore consistent with the printed values, but the claim of a nominal association at the 0.05 level is not robust to rounding alone.

For the other three rows the sensitivity is small. The reachable p ranges are 0.688 to 0.774 for Table 2, and 0.019 to 0.021 for Table 4 MetALD Low LE4 and Low GRS. These ranges contain the printed values, so no counterfactual adjustment to the printed numbers is needed to reproduce them.

## Falsification Checks & Alternative Explanations

Rounding is the first alternative explanation for any mismatch between a printed CI and a printed p. The kernel and the grid both found that every selected row is reproducible within rounding, so rounding does not require an unexplained shift. The second alternative is a different p-value method, for example a score or likelihood-ratio test instead of a Wald test. The methods state logistic regression with two-sided tests but do not name the test used for each p-value, so the Wald comparison is an approximation, and the audit does not treat a difference from it as a defect.

Three further observations were derived from the printed tables and are reported here without being counted as checks. First, the combined-group LE8 counts (114 poor, 1608 intermediate, 1119 ideal) equal the sums of the mild and moderate columns exactly for the intermediate and ideal categories, and fall short of the poor-category sum (235) by 121. The footnote attributes the 121 exclusions to missing LE8 component data, yet the mild and moderate columns assign an LE8 category to every participant in those groups. Under the printed numbers, all 121 excluded participants would need to be in the LE8 poor category, which the paper does not state. The LE4 counts, by contrast, fall by 26, 80 and 15 across the three categories. Second, the combined-group type 2 diabetes count is 140, against 249 in the mild and moderate columns together, so 109 of the 121 excluded participants would have type 2 diabetes if the groups are nested. Third, the Table 1 CVH and GRS moderate cell for the Low LE4 and High GRS group prints 24 percent, while 65 of 258 is 25.19 percent. This is a one-point difference that may reflect the rounding convention used for that column.

These observations are not evidence of a defect in the printed associations. They are stated so that a reader can check the combined group definition against the source. The audit does not know how the combined group was built.

## Limitations & Scope of Verdict

The verdict covers four selected printed cells, not the whole paper. The audit did not refit any adjusted model, because individual-level data are not in the open-access source. Covariate adjustment, interaction tests, and the Table 4 effect-modification question were not recomputed. The verdict of REPRODUCED_CLEAN therefore means only that the four selected printed values are arithmetically consistent with one another within rounding.

No supplementary tables were available beyond the three appendix tables embedded in the XML. The two figures were not read, and no value was taken from them. The precheck found no retrospective registration flags. The reference retraction lookup returned an HTTP 400 error, so no reference retraction status was checked.

Because the four checks reproduce, the verdict does not speak to whether the associations are causal, to the representativeness of the cohort, or to the choice of LE8 components. The paper states its own limitations, including the cross-sectional design and predominantly European ancestry, and those statements are not re-evaluated here.
