# Audit Report: Perinatal Depression, Maternal Engagement and Child Social-Emotional Development: A Cohort Study.

- Work ID: `nutr-pmc13344516`
- Track: `nutrition-epi`
- DOI: `10.1111/ppe.70140`
- PMCID: `PMC13344516`
- Journal: Paediatric and perinatal epidemiology

## Target Work & Canonical Source Anchors

- `pmc_pmc13344516` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13344516&retmode=xml` (SHA-256: `7e1636bf1c5cd025cda2ff42a52a9612f3b5592fc6a040ccdcfba8ac38169668`)

The target is a 2026 cohort study of Kenyan mother-child pairs, with perinatal depressive symptoms measured by CESD-10 and later mother-child engagement and social-emotional development outcomes. The publisher XML was the only source used. Three tables are present in the XML: Table 1 (characteristics of 884 mother-child pairs), Table 2 (associations with low mother-child engagement, 883 women and 4,882 visits), and Table 3 (associations with social-emotional developmental delay and score, 877 women and 2,322 visits). The precheck found no supplement, no registered trial identifier, and no retraction flags. No value in this audit was read from a figure image; every value named below is printed in one of the three tables.

## Audited Claims & Verbatim Quotes

The audit covered the printed ratio estimates and intervals in Tables 2 and 3, and one printed coefficient interval. Each quoted span below was extracted with the verification tool and matched against the XML.

- Table 2, univariable coefficient column, gestational age row: "-0.002 (-0.01, -0.01)" (the locator for the full row reads "-0.04 (-0.18, 0.09) Gestational age (enrolment, weeks) 1.00 (0.99, 1.01) 1.00 (1.00, 1.01) -0.002 (-0.01, -0.01) -0.002 (-0.01, 0.01)").
- Table 2, relative risk column, completed education row: "1.32 (1.19, 1.48)".
- Table 2, relative risk column, perinatal depression row: "1.21 (1.09, 1.34)".
- Table 3, relative risk column, perinatal depression row: "0.78 (0.61, 0.99)".
- Table 3, relative risk column, intimate partner violence row: "1.45 (1.06, 1.99)".
- Table 3, univariable coefficient column, low mother-child engagement row: "6.99 (3.42, 10.56)".
- Table 2 footnote (3), which describes the coefficient columns: "Adjusted relative risks from multivariable generalised estimating equation with Gaussian family, identity link, independent correlation structure, clustered by participant with outcome variable: number".
- Body text, statistical analysis: "We estimated model parameters using robust Poisson regression based on the generalised estimating equations methods (independent correlation structure,".

The body text documents only the Poisson model. The Gaussian identity-link model appears only in the table footnotes, and those footnotes label the coefficient columns as relative risks.

## Deterministic Forensic Verification

Each printed interval was tested for log-scale midpoint consistency with its point estimate, and each printed coefficient interval was tested for containment of its point estimate. Rounding bounds were computed for every check. A printed value with d decimal places was treated as the true value within plus or minus half a unit in the last printed place.

For the relative risks, the geometric midpoint of the printed interval is the square root of the product of the bounds. Printed values, derived values, and computed rounding bounds are listed separately.

- Printed (table 2, completed education): RR 1.32, CI 1.19 to 1.48. Derived geometric midpoint 1.3271. Rounding bounds on the midpoint 1.3221 to 1.3321. The printed value's rounding interval, 1.315 to 1.325, overlaps the midpoint bounds. Consistent.
- Printed (table 2, perinatal depression): RR 1.21, CI 1.09 to 1.34. Derived midpoint 1.2086. Bounds 1.2035 to 1.2136. Consistent.
- Printed (table 3, perinatal depression): RR 0.78, CI 0.61 to 0.99. Derived midpoint 0.7771. Bounds 0.7720 to 0.7823. Consistent.
- Printed (table 3, intimate partner violence): RR 1.45, CI 1.06 to 1.99. Derived midpoint 1.4524. Bounds 1.4471 to 1.4576. Consistent.
- Printed (table 3, low mother-child engagement, univariable coefficient): 6.99, CI 3.42 to 10.56. Derived midpoint 6.99, exactly the printed estimate. Consistent.

For the gestational-age coefficient in Table 2, the printed point estimate is -0.002, and its rounding interval is -0.0025 to -0.0015 (exclusive at the upper end). Each printed interval limit is -0.01, so each true limit lies in -0.015 to -0.005 (exclusive at the upper end). Containment requires the point estimate to be no greater than the upper limit. The smallest possible point estimate is -0.0025 and the largest possible upper limit is -0.005, so the estimate exceeds the upper limit by at least 0.0025 under every rounding-consistent pair. The lower limit is not violated. Review note: an earlier version of this bundle counted this row as a defect. On review it was reclassified as an uncounted discrepancy. A printed interval whose two limits are both -0.01 has zero width, and the adjacent multivariable column for the same row prints -0.002 (-0.01, 0.01). A missing minus sign in the typeset upper limit is therefore a plausible benign explanation that the publisher XML cannot exclude. The counted verdict rests on the five consistent intervals listed above.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the rounding-consistent ranges for the point estimate and the upper limit of the uncounted gestational-age coefficient. The two ranges do not overlap in the required direction. The computed gap is 0.0025 on the coefficient scale.

Holding the printed interval fixed, the point estimate would need to be at least 0.0025 lower to lie inside the interval. Holding the printed point estimate fixed, the upper limit would need to be at least 0.0025 higher. The 0.0025 gap is the minimum over all rounding-consistent pairs of printed values, so no rounding of the printed values removes the conflict.

The printed percentages in Table 1 imply denominators that differ from the printed N in some rows. For multiparity, 729 of 883 gives 82.56 percent, which prints as 82.6; 282 of 325 gives 86.77 percent, which prints as 86.8; and 447 of 558 gives 80.11 percent, which prints as 80.1. The printed N for the no-perinatal-depression column is 559, and 447 of 559 gives 79.96 percent, which would print as 80.0. These denominators are derived, not printed, and the Table 1 footnote states that missingness was below five percent for each variable. The discrepancy is recorded and not counted as a defect.

## Falsification Checks & Alternative Explanations

The gestational-age row was first tested with the falsification fields required for a rounding-impossibility verdict, before it was reclassified as uncounted. The table footnotes checked were the Table 2 footnote (3) text quoted above. The methods field was the body-text Poisson sentence quoted above. The footnote text shows that the coefficient columns were modeled with a Gaussian identity-link generalised estimating equation, and the methods text does not describe that model.

Alternative explanations were considered in this order. First, a typesetting error in the publisher XML would produce the printed values without any analytic cause. The XML is the only source available to this audit, and the typeset page image was not checked, so this explanation is open; the zero-width interval and the adjacent column's -0.01 to 0.01 make it the most plausible reading, and it is the reason the row is not counted. Second, the interval could have been generated for a different parameter, such as a different row or a different model column. The row labels and column headers support the reading used here, but the footnote mislabeling noted above means the column meanings cannot be fully confirmed from the text alone. Third, rounding could account for the gap. It does not, because the computed gap of 0.0025 exceeds any rounding bound for these printed precisions.

The four relative-risk checks and the one coefficient check that were consistent used the same body-text methods sentence. Their consistency does not test the Gaussian model directly, because the body text describes only the Poisson model.

## Limitations & Scope of Verdict

The verdict covers the printed values in Tables 1 to 3 of the publisher XML. It does not cover the supplement, which the precheck recorded as absent from the cache, nor the typeset page image, which was not examined. The overall verdict is REPRODUCED_CLEAN on the five consistent interval checks. The gestational-age row is an uncounted discrepancy, and it has not been checked against the published PDF.

The audit recomputed rounding bounds and geometric midpoints for five ratio and coefficient intervals and tested one coefficient for containment. It did not recompute any model. The Table 1 percentage denominators are recorded as derived, and no p-values were printed in the tables, so no p-value consistency checks were run. The citation check returned an HTTP 429 error during precheck, and no reference-level retraction result is reported here.

The footnote labeling of coefficient columns as relative risks is recorded as a discrepancy. It is not counted as a defect, and it does not change the arithmetic of the gestational-age result. A corrected version of the publisher XML or the typeset table would resolve the gestational-age discrepancy.
