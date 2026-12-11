# Audit Report: Effects of ketone bodies supplementation in patients with heart failure: A systematic review and meta-analysis.

- Work ID: `clin-pmc13248031`
- Track: `clinical-trials`
- DOI: `10.5492/wjccm.v15.i2.117717`
- PMCID: `PMC13248031`
- Journal: World journal of critical care medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc13248031` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13248031&retmode=xml` (SHA-256: `ecd45c0e3b7506013c48ff255fba3c8cef47e788deca6ee856bf33389e94e311`)

The target is a systematic review and meta-analysis of randomized controlled trials comparing ketone body supplementation with placebo in patients with heart failure. The article states that four randomized controlled trials involving 94 patients were included. The abstract reports pooled weighted mean differences (MDs) with 95% confidence intervals for cardiac output, systemic vascular resistance, LVEF, venous oxygen saturation, pulmonary capillary wedge pressure and heart rate. The methods state a random-effects model in RevMan 5.4. The cached JATS XML is the only text source used. Its precheck reported one table and two figures. The two figures were not read, so no per-study forest-plot values are used anywhere in this audit.

## Audited Claims & Verbatim Quotes

The audited claims are the six pooled p-values printed in the abstract. Each is paired with its printed MD and 95% CI. The quotes below were extracted with `desk.py quote` and are verbatim from the abstract (XML element `.//abstract`):

- Cardiac output: "CO (MD = 1.11, 95%CI: 0.13-2.09, P = 0.03)"
- Systemic vascular resistance: "MD = -252.61, 95%CI: -475.72 to -29.50, P = 0.03"
- LVEF: "MD = 3.31, 95%CI: 0.39-6.22, P = 0.03"
- Venous oxygen saturation: "MD = 3.33, 95%CI: -0.01 to 6.68, P = 0.05"
- Pulmonary capillary wedge pressure: "MD = -1.09, 95%CI: -1.60 to -0.59, P < 0.0001"
- Heart rate: "MD = 4.08, 95%CI: 3.00-5.17, P < 0.0001"

The methods sentence used as the falsification anchor is "Statistical analyses were performed using a random-effects model in RevMan 5.4 to calculate weighted mean differences (MDs) with 95% confidence intervals (CIs)." The sample-size claim "Four randomized controlled trials involving a total of 94 patients" is also verbatim from the abstract.

## Deterministic Forensic Verification

The check type is `nhst` (test_type `z`, two-sided). The source does not print a z statistic. For each pooled MD, the z value was derived as MD divided by SE, where SE = (upper CI minus lower CI) divided by (2 x 1.959964). The derived z values, recomputed two-sided p-values, and printed p-values are:

- Cardiac output: derived z = 2.2200, recomputed p = 0.0264, printed P = 0.03, consistent at 2 decimals.
- Systemic vascular resistance: derived z = -2.2191, recomputed p = 0.0265, printed P = 0.03, consistent.
- LVEF: derived z = 2.2256, recomputed p = 0.0260, printed P = 0.03, consistent.
- Venous oxygen saturation: derived z = 1.9512, recomputed p = 0.0510, printed P = 0.05, consistent.
- Pulmonary capillary wedge pressure: derived z = -4.2304, recomputed p = 2.3e-5, printed P < 0.0001, consistent.
- Heart rate: derived z = 7.3702, recomputed p = 1.7e-13, printed P < 0.0001, consistent.

All six checks returned REPRODUCED_CLEAN in the bundle. Rounding bounds were computed by perturbing each printed MD and CI endpoint by plus or minus 0.005 (the last printed digit). Under those bounds the recomputed p-values span 0.0250 to 0.0279 for cardiac output, 0.0256 to 0.0265 for LVEF, and 0.0503 to 0.0517 for venous oxygen saturation. Each range stays on the same side of the printed p-value at its stated precision. The printed MD should equal the midpoint of the printed CI. For LVEF, the midpoint is 3.305 against a printed 3.31. For venous oxygen saturation it is 3.335 against 3.33. For pulmonary capillary wedge pressure it is -1.095 against -1.09, and for heart rate it is 4.085 against 4.08. Each gap is exactly 0.005, which is within endpoint rounding.

Table 1 was checked by hand. The gender counts sum to the listed sample sizes: 31 plus 3 equals 34, 17 plus 7 equals 24, 11 plus 1 equals 12, and 22 plus 2 equals 24. The four sizes sum to 94, which matches the abstract. Table 1 medication percentages are a separate matter. Each count divided by its printed percentage implies a denominator. For the Nielsen 2019 row, that denominator is 16 against a listed n of 34. For Gopalasingam 2023 it is 24 against n of 12, except the beta blocker row, which implies 16. For Gopalasingam 2024 it is 12 against n of 24, except the MRA row, which implies about 16. The Berg-Hansen 2024 row is consistent with n of 24. The text does not state the denominators, and crossover periods or subgroup analyses could explain them. These are noted only and are not counted as a verdict.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram summarizes the path from the canonical JATS source, through the nhst check on each printed MD and CI, to the verdict. The sensitivity question is how much the printed interval would have to change for a printed p-value to fail. For cardiac output, holding the MD at 1.11, the interval would include zero once its half-width reached 1.11, which is the point where the two-sided z equals 1.96 and p equals 0.05. The printed half-width is 0.98, computed as (2.09 minus 0.13) divided by 2. For venous oxygen saturation, the printed interval (-0.01 to 6.68) already includes zero and the recomputed p is 0.0510. This is the closest of the six values to the 0.05 boundary. Its rounding range of 0.0503 to 0.0517 lies entirely inside the range that rounds to the printed 0.05, which is 0.045 to 0.055.

No counterfactual value of the MD itself was needed to reproduce a printed p-value, because all six were reproduced within rounding. Figures were not read, so no forest-plot value is a reported input here.

## Falsification Checks & Alternative Explanations

The falsification field required for REPRODUCED_CLEAN is the methods quote, which is carried in every nhst check. The alternative explanation is that the printed p-values were computed from a different reference distribution than the normal approximation implied by the derived z. A t-based reference would change the p-values, but the degrees of freedom needed for that test are not printed, so no t-based value was computed. The normal-approximation result is therefore the only one tested here, and the comparison rests on that assumption.

A second alternative is that the Table 1 denominator mismatches reflect a crossover design, in which each patient contributes two treatment periods. The abstract conclusion calls the trials crossover designs. That explanation would account for Gopalasingam 2023 (12 patients, 24 observations) but not for every row. No check here tests it. The text does not establish which denominators are correct, so the observation stays unresolved.

The subgroup statements in the abstract are described by the authors as exploratory and hypothesis-generating. They were not audited because the subgroup estimates are not printed in the text.

## Limitations & Scope of Verdict

The verdict covers only the six pooled abstract statistics, which were recomputed from printed MD and CI values. The z statistic is derived, not printed, so each nhst check tests internal consistency between the printed CI and printed p-value. It does not test the underlying per-study data. The two figures were not read. Per-study effect sizes, heterogeneity statistics, and the pooled I-squared values were not available in the text and were not recomputed. The meta-analysis recalculation mode requires per-study inputs, so it was not run.

Table 1 sample sizes were checked by hand for internal arithmetic only. The medication denominator discrepancies are reported as unresolved observations, not as defects. The verdict does not assert that the trials are correctly reported or that the pooled effects are correct. It states only that the printed p-values agree with the printed intervals at their stated precision. The paper's clinical conclusions, which the authors frame as hypothesis-generating, are outside this audit.
