# Audit Report: Variations in the quality of tuberculosis care in urban India: A cross-sectional, standardized patient study in two cities.

- Work ID: `nutr-pmc6155454`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pmed.1002653`
- PMCID: `PMC6155454`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc6155454` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6155454&retmode=xml` (SHA-256: `3b8c3be22f0493b78ef91baf021a1a6462b8cfd458fba9a9f808ac874913e804`)

The target is a 2018 PLoS Medicine cross-sectional standardized-patient study of adult tuberculosis care among private health providers in Patna and Mumbai, India. The canonical source is the PMC JATS XML listed above. The cached text contains two tables (Table 1, sampling and weighting; Table 2, case descriptions), four figure references, and twelve supplementary file links. The main text reports 2,652 SP-provider interactions across 1,203 facilities, of which 50 micro-experiment interactions were removed, leaving 2,602 interactions for analysis. Table 1 prints the sampling weight for each city, qualification, PPIA and case stratum, but the outcome counts by stratum are not printed, and the supplementary S1 Text and analysis plan were not in the canonical source, so the weighted estimates and the logistic regression specifications could not be reconstructed.

Every number below is labelled as printed (quoted from the canonical source), derived (computed from printed values by this audit), or read from a figure image. No figure image was read for this audit, so no value is labelled as read from a figure.

## Audited Claims & Verbatim Quotes

Three claims were selected because the printed values contain enough information for deterministic recomputation.

1. Claim 1 (printed): the weighted odds ratio for correct management by MBBS qualification is 2.80, with 95% CI 2.05 to 3.82 and p below 0.0001. The sentence reads "weighted OR 2.80; 95% CI 2.05-3.82; p < 0.0001", in the Results section.
2. Claim 2 (printed): the weighted odds ratio for CXR ordering in Mumbai relative to Patna among non-MBBS providers is 3.62, with 95% CI 1.85 to 7.10 and p = 0.0002. The sentence reads "weighted OR 3.62; 95% CI 1.85-7.10; p = 0.0002".
3. Claim 3 (printed): 709 of 1,304 MBBS interactions were correctly managed (54%; 95% CI 52% to 57%), 959 of 2,602 interactions overall were correctly managed (37% unweighted), and 118 of 2,602 interactions included an anti-TB prescription (4.5% unweighted). The sentence reads "MBBS providers only correctly managed 709 of 1,304 interactions (54% of interactions; 95% CI 52%-57%)."

The verbatim source locators for each check are stored in `proof.json`, and each was confirmed with `desk.py quote` against the cached canonical source.

## Deterministic Forensic Verification

Three checks were run with the kernel verifiers in `tools/desk.py`. All three reproduced within rounding bounds.

Check chk-1 (`table_ratio_and_subgroup`, log-ratio midpoint mode) used the printed OR of 2.80 and CI bounds of 2.05 and 3.82. The geometric midpoint of the bounds is 2.798 (derived), which rounds to the printed 2.80. The printed p below 0.0001 was compared with a z statistic derived from the printed interval, giving z of about 6.48 (derived), so the reported decision agrees with the interval. Rounding bounds on the OR and both limits give a z range of 6.43 to 6.54 (derived), which keeps the implied two-sided p far below 0.0001.

Check chk-2 (`table_ratio_and_subgroup`, same mode) used the printed OR of 3.62 and bounds of 1.85 and 7.10. The geometric midpoint is 3.624 (derived), which rounds to 3.62. The implied z ranges from 3.736 to 3.763 across rounding bounds (derived), and the implied two-sided p ranges from 0.00017 to 0.00019 (derived). The printed p of 0.0002 falls inside that range.

Check chk-3 (`contingency`, percentage-feasibility mode) used the printed unweighted counts with printed denominators. The printed 54% for 709 of 1,304 is reproduced: 709 divided by 1,304 is 54.4 percent (derived). The printed 37% for 959 of 2,602 is reproduced: 36.9 percent (derived). The printed 4.5% for 118 of 2,602 is reproduced: 4.5 percent (derived). The 2x2 table passed to the kernel has cells 709, 595, 250 and 1,048; the last three cells were derived by subtraction from printed totals and are not independently printed.

Not every printed percentage in the text is reproduced by its count ratio, and this audit did not count those differences. For example, 677 of 959 is 70.6 percent (derived) against a printed 53 percent, and 194 of 959 is 20.2 percent (derived) against a printed 36 percent. The text states that the 2,602 interactions were weighted; Table 1 prints the stratum weights, but the stratum-level outcome counts needed to apply them are not printed, so these differences are recorded as unresolved in the Limitations section rather than as defects.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces the three checks from the printed values to the verdict. The sensitivity analysis below uses only values computed in this audit.

For the MBBS odds ratio, the printed 2.80 agrees with the geometric midpoint 2.798 (derived), while the arithmetic midpoint 2.935 (derived) would not round to 2.80. This supports the reading that the interval was computed on the log scale.

For the MBBS percentage, a correct-management count of 719 instead of 709 over the same 1,304 denominator would give 55.1 percent (derived), which rounds to 55 rather than the printed 54. Each single interaction in the denominator of 1,304 moves the percentage by about 0.08 points (derived), so the printed integer percentage is consistent only with the printed count.

For the unweighted crude comparison, the 2x2 counts derived from printed values give an unadjusted odds ratio of about 4.99, with Wald interval 4.19 to 5.96 (all derived). The printed adjusted, weighted estimate is 2.80. The two are not directly comparable because the printed estimate uses sampling weights and an unstated regression specification. No sensitivity conclusion is drawn about which estimate is correct.

For the unweighted 95% interval on 959 of 2,602, the Wilson interval is 35.0 to 38.7 percent (derived). The printed interval of 32 to 37 percent appears to be the weighted interval reported alongside the 35 percent weighted estimate, and it cannot be reproduced without stratum-level outcome counts.

## Falsification Checks & Alternative Explanations

Every REPRODUCED_CLEAN check requires a methods quote. The logistic regression description in the Results section is the closest methods statement in the canonical text: "Fig 4 highlights selected cross-case variation using logistic regressions." The covariates, the weighting method, and the clustering of interactions within providers are not described in that sentence, so the methods were only partly verifiable.

Alternative explanations for the unreproduced percentages include the sampling weights (the text states that the 2,602 interactions were weighted for city-representative interpretation), an unstated denominator for some percentages, and rounding or truncation. Among the printed values checked, 99 of 385 is 25.7 percent (derived) against a printed 25 percent, and 284 of 385 is 73.8 percent (derived) against a printed 72 percent. These are consistent with either weighting or rounding and were not counted.

Two internal count identities were confirmed. The 2,652 interactions less 50 micro-experiment interactions gives the printed 2,602 (derived). The printed city subtotals 996 (Mumbai non-MBBS) and 302 (Patna non-MBBS) sum to 1,298 (derived), and 1,304 plus 1,298 gives 2,602 (derived). The Case 1 breakdown of 834 non-correct interactions into 183, 294, 185 and 172 also sums to 834 (derived).

## Limitations & Scope of Verdict

The verdict covers three statistics: two odds ratios with their intervals and one set of unweighted counts with printed percentages. It does not cover the weighted estimates in general, the ANOVA decompositions in supplementary figures, the micro-experiment results, or the consistency analysis, because those depend on weights, regression specifications, or supplementary data that were not in the canonical source.

The deposited data at a public GitHub repository linked in the precheck were not retrieved, so no reexecution of the weighted analysis was attempted. Several printed weighted percentages (for example 53 percent for CXR ordering among correctly managed interactions, and 36 percent for referral) differ from their unweighted count ratios by amounts that the printed sample sizes alone cannot explain. These are recorded here as unresolved discrepancies. They are not a finding of error, because the weights could account for them, and no verdict is given on them.

The study is described by its authors as representative of two cities in 2014 to 2015. The verdict applies only to the arithmetic and internal consistency of the printed statistics listed above. It makes no claim about the quality of tuberculosis care in these cities beyond what the authors report.
