# Audit Report: A History of Pregnancy Loss is a Risk Factor for Severe Maternal Morbidity in a First Live Birth: A Retrospective Cohort Study.

- Work ID: `appl-pmc13573780`
- Track: `applied-econ`
- DOI: `10.2147/ijwh.s627052`
- PMCID: `PMC13573780`
- Journal: International journal of women's health

## Target Work & Canonical Source Anchors

The target is a retrospective cohort study of severe maternal morbidity (SMM) at a first recorded live birth. The authors used Medicaid claims from seventeen states for 1999 through 2021. The canonical source is the PMC JATS XML record, anchored as `pmc_pmc13573780` (`jats_xml`) with SHA-256 `aa1d1ce548d90dae81da15beee0341f0c38fd896734625084e36896d141e72f2`. The printed metadata give a receipt date of 2026-06-09, an acceptance date of 2026-09-01, and a publication date of 2026-09-10. The paper contains eight tables and no figures, so no figure image was read or used.

The abstract states an analytic cohort of 1,774,910 women with a first live birth after 2015. Table 1 splits that cohort into 1,574,818 women with no prior recorded pregnancy (the live-birth-only group, LBO) and 200,092 women with one prior pregnancy loss (PLH). The Methods state that 75 women lacking age at first birth were excluded from the regression models only, leaving 1,774,835 in the regression sample. The arithmetic 1,774,910 minus 75 equals 1,774,835, so the two printed counts agree.

The audit covered the arithmetic of the printed tables and of the rates the text reports from them. The precheck found no supplementary files (supplement_files_found = 0) and no figure blobs. The citation lookup returned HTTP 429, so none of the 41 extracted reference DOIs were checked (references_checked = 0). The funding and competing-interest statements were surfaced by the precheck but were not evaluated here.

## Audited Claims & Verbatim Quotes

Five claims were carried into sealed checks. Each quote was located with `python tools/desk.py quote`.

1. Table 1 total row: "Total first live births 1,246,343 528,567 1,774,910 (70.2%) (100.0%)". The vaginal and cesarean column totals are 1,246,343 and 528,567.
2. Abstract rates for the two prior-pregnancy groups: "SMM occurred at 1,347.7 per 100,000 first live births with no prior recorded pregnancy and 2,095.0 after one prior loss".
3. Abstract delivery-mode rates: "SMM rates were 817.3 versus 1,281.8 per 100,000 vaginal deliveries and 2,617.5 versus 3,801.4 per 100,000 cesarean deliveries".
4. Table 4 total row for patients with one or more SMM events: 867.8 per 100,000 for vaginal deliveries and 2,762.2 per 100,000 for cesarean deliveries.
5. Table 5 (vaginal) row for ventilation: LBO 147.91, PLH 152.02, with Table 4 printing 148.4 for all vaginal deliveries.
6. Table 6 (cesarean) row for ventilation: LBO 663.17, PLH 754.08, with Table 4 printing 674.3 for all cesarean deliveries.

Tables 5 and 6 do not print the delivery mode in their headers. The vaginal and cesarean labels were assigned from the denominators: the Table 5 rates fit integer counts over the vaginal LBO and PLH denominators in 38 of 38 rows, and fail for 35 rows over the cesarean denominators. The Table 6 rates fit the cesarean denominators in 37 of 38 rows, and fail for 32 rows over the vaginal denominators.

## Deterministic Forensic Verification

Five checks were sealed. Each returned REPRODUCED_CLEAN from the kernel functions used by `tools/desk.py`.

- chk-1, `contingency`, on the LBO and PLH rows of Table 1 by delivery mode. Recomputed row totals (1,574,818 and 200,092) and column totals (1,246,343 and 528,567) match the printed values. The printed percentages reproduce: LBO vaginal 70.5 percent (computed 70.537), PLH vaginal 67.7 percent (67.724), all vaginal 70.2 percent (70.220), and LBO share of all births 88.7 percent (88.727). All four values are derived from printed counts.
- chk-2, `subgroup_weighted_mean_conservation`, vaginal patient rate. Using the abstract's subgroup rates (817.3 for LBO with n = 1,110,833; 1,281.8 for PLH with n = 135,510), the implied weighted mean is 867.803. Table 4 prints 867.8. Derived bounds from the half-unit of each printed input are 867.753 to 867.853, which contain the printed value.
- chk-3, `subgroup_weighted_mean_conservation`, cesarean patient rate. Subgroup rates 2,617.5 (n = 463,985) and 3,801.4 (n = 64,582) give an implied weighted mean of 2,762.153. Table 4 prints 2,762.2. Derived bounds are 2,762.103 to 2,762.203.
- chk-4, `subgroup_weighted_mean_conservation`, vaginal ventilation. Table 5 subgroup rates 147.91 (n = 1,110,833) and 152.02 (n = 135,510) give 148.357, with derived bounds 148.352 to 148.362. Table 4 prints 148.4.
- chk-5, `subgroup_weighted_mean_conservation`, cesarean ventilation. Table 6 subgroup rates 663.17 (n = 463,985) and 754.08 (n = 64,582) give 674.278, with derived bounds 674.273 to 674.283. Table 4 prints 674.3.

Further recomputations were run but are not sealed as checks.

- Weighted conservation for every outcome. All 19 outcomes with numeric rates were checked in both delivery modes, which is 38 pairs of Table 4 against Tables 5 and 6. Every printed Table 4 value lies within its derived bounds.
- Tables 2 and 3 per-100,000 rates. Each group's printed count divided by its Table 1 denominator, scaled to 100,000, reproduces the printed rate. The LBO Table 2 rate is 21,224 divided by 1,574,818, which gives 1,347.7 (printed 1,348). The PLH Table 2 rate is 4,192 divided by 200,092, which gives 2,095.0 (printed 2,095). All nine groups reproduce in both tables. The ME row uses the Table 1 MAB denominator of 5,845.
- Printed totals. LBO plus PLH SMM counts give 25,416 (Table 2) and 30,532 (Table 3), which match the printed totals. The Table 2 and 3 mifepristone rows are internally consistent: MM (43) plus MO (43) equals ME (86).
- Table 1 hierarchy. PLH (200,092) equals NPL (163,858) plus IAB (36,234). IAB equals INAB (15,468) plus PAB (14,921) plus MAB (5,845).
- Event totals across tables. Table 4's vaginal event rate of 995.6 applied to 1,246,343 vaginal births gives 12,408.6 events. The cesarean rate of 3,428.7 applied to 528,567 gives 18,123.0. The sum, 30,531.6, lies within its derived bound (plus or minus 0.887) of the Table 3 printed total of 30,532.
- Patient totals from the text. The text's subgroup rates applied to Table 1 subgroups give 10,815.8 vaginal and 14,599.8 cesarean patients, a sum of 25,415.6. Table 4's printed rates give 25,415.8. The printed total is 25,416.
- Crude odds ratio. From Table 2 counts, the crude odds ratio of PLH against LBO is 1.566, which rounds to the 1.57 that the text calls a crude OR.
- Printed ratios and confidence intervals. All 169 printed odds and rate ratios with confidence intervals in the body text and tables were tested for log-scale midpoint symmetry. None was flagged.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a denominator-weighted average. Each Table 4 rate should equal the weighted mean of the LBO and PLH subgroup rates, with Table 1 counts as weights. The diagram shows that chain. Every value in the chain is printed, except the weighted means, which are derived.

The kernel flags a printed value only when the implied value and the printed value differ by more than twice the printed half-unit. For a one-decimal total, that is 0.1 per 100,000. Under that tolerance:

- chk-2 (vaginal patient rate): implied 867.803. A printed value of 867.7 would be flagged, because it lies 0.103 away. A printed value of 867.9 would not be flagged, because it lies 0.097 away. The printed 867.8 lies 0.003 away.
- chk-3 (cesarean patient rate): implied 2,762.153. Printed values outside 2,762.053 to 2,762.253 would be flagged. The printed 2,762.2 lies 0.047 away.
- chk-4 (vaginal ventilation): implied 148.357. Printed values outside 148.257 to 148.457 would be flagged. The printed 148.4 lies 0.043 away.
- chk-5 (cesarean ventilation): implied 674.278. Printed values outside 674.178 to 674.378 would be flagged. The printed 674.3 lies 0.022 away.

No counterfactual value was needed for a reproduction, because each printed Table 4 value already falls inside its threshold.

The text excludes 75 women from the regression models only. Table 1 and Table 4 counts use the full cohort of 1,774,910, so the sealed checks use that denominator. As a sensitivity bound, if those 75 women had been removed from the Table 4 denominators with the most extreme event assignment, the vaginal rate could move by up to 5.97 per 100,000 and the cesarean rate by up to 13.80 per 100,000. The paper does not state that Table 4 excludes them, and this audit does not assume that it does.

## Falsification Checks & Alternative Explanations

Each sealed check carries a methods quote. The data-source sentence ("Data from 1999 through 2021 were obtained from the US Centers for Medicare and Medicaid Services (CMS)") and the rate-definition sentence ("Crude rates per 100,000 births and odds ratios (ORs) and fitted age-adjusted logistic models were calculated relative to the types of prior pregnancy loss") were used as the methods anchors.

Alternative explanations were tested against the arithmetic.

- Whole-row duplication. No row of Table 5 or Table 6 duplicates another row in its table, and no row of Table 5 is identical to a row of Table 6. The subgroup checks therefore do not rest on copied tuples.
- Denominator choice. The integer-count test separates the two delivery modes cleanly, so the Table 5 and Table 6 denominators are the Table 1 vaginal and cesarean totals. Using the other delivery mode's denominators fails for 35 and 32 rows respectively.
- Crude versus adjusted labels. Table 2 labels the PLH odds ratio as ORa (adjusted), while the abstract calls 1.57 a crude OR. The crude odds ratio computed from Table 2 counts is 1.566, which rounds to 1.57, so the number matches the abstract's crude label. The adjusted label cannot be tested without the model, so the table header is the only point of mismatch. Not counted, because the numbers do not conflict.
- Crude rate ratio. The crude rate ratio from the same counts is 1.5545, which is not 1.57. The 1.57 figure is an odds ratio, and the paper's text describes it as one, so this is not a discrepancy.
- Table 2 header. The header reads "SSM Diagnosis" where the rest of the paper uses SMM. This is a label discrepancy only. Not counted.
- Table 6, AMI, live-birth-only cell. The printed rate of 13.3 per 100,000 over the cesarean LBO denominator of 463,985 does not correspond to an integer count. The nearest integer count, 62, gives 13.36, which would print as 13.4. The gap is 0.06 per 100,000, below the 0.2-point threshold for a finding. The subgroup-weighted Table 4 value (14.9) is unaffected at the printed precision. Not counted and reported here only.
- Regression outputs. The adjusted odds and risk ratios in Tables 2, 3, 7, and 8 cannot be recomputed without the individual-level model. Only their log-scale midpoint symmetry was tested.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers the arithmetic consistency of the printed counts, denominators, and rates in Table 1, Table 4, Table 5, Table 6, and the rates stated in the abstract, under the printed rounding. It covers five sealed checks. It does not test the regression models, the adjusted estimates, or the choice of covariates. It does not test the Medicaid claims source, the seventeen-state selection, the classification of pregnancy losses, or the causal reading the authors give to the association. The paper describes its comparisons as hypothesis-generating; that framing is not evaluated here.

No supplementary data and no figure images were used. The reference list was not checked because the citation lookup returned HTTP 429. The funding and competing-interest statements were not evaluated.

The one cell noted above, the cesarean AMI live-birth-only rate, is recorded as a discrepancy that was not counted. Its effect on the reproduced totals is below the printed precision.
