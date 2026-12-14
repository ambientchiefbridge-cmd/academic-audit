# Audit Report: An integrated germline and somatic genomic model for coronary artery disease.

- Work ID: `nutr-pmc13187175`
- Track: `nutrition-epi`
- DOI: `10.1038/s41467-026-70379-2`
- PMCID: `PMC13187175`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

The audited article is a 2026 Nature Communications paper that builds an integrated genomic model (IGM) for coronary artery disease (CAD). The IGM combines two germline composites (GermRisk: CAD polygenic risk score, a metabolome score, a proteome score, and familial hypercholesterolemia variant carriage) with two somatic composites (SomaRisk: clonal hematopoiesis carriage and leukocyte telomere length). The canonical source is the PMC JATS full text cached for this audit, and the trial registry record NCT00608764 is listed in the work metadata. The discovery cohort is UK Biobank with 391,536 analyzed individuals, and the validation cohort is TOPMed with 34,177 analyzed individuals.

The TOPMed participant flow was recomputed from the printed Methods counts: 80,588 minus 49 sex-conflict samples, minus 1 sample without principal components, minus 17,237 kinship exclusions gives 63,301, and minus 29,124 participants without a CAD phenotype gives 34,177. The flow reconciles exactly with the printed analytic N. These counts are printed; the subtractions are derived.

## Audited Claims & Verbatim Quotes

Four printed effect-size statements were audited. Each is a Results-section odds ratio (OR) or hazard ratio with a 95% confidence interval, or a UK Biobank ancestry count set. The verbatim source locators for these statements are stored in `proof.json` and were produced with `desk.py quote`. The claims audited were: (1) the prevalent-CAD OR for FH variant carriers, printed as 3.08 with CI 2.46 to 3.85; (2) the prevalent-CAD OR per standard deviation for the CAD polygenic score, printed as 2.15 with CI 2.11 to 2.19; (3) the prevalent-CAD OR for the top quintile of GermRisk, printed as 3.6 with CI 3.47 to 3.73; and (4) the UK Biobank ancestry counts, printed as counts with one-decimal percentages.

## Deterministic Forensic Verification

Four checks were run, all with the verdict REPRODUCED_CLEAN.

Check chk-1 (table_ratio_and_subgroup, log-scale midpoint): the geometric midpoint of 2.46 and 3.85 is 3.0775 (derived), which rounds to the printed 3.08. Allowing each printed bound to move within its rounding half-unit gives a feasible midpoint range of 3.0724 to 3.0826, which contains 3.08.

Check chk-2 (same mode): the geometric midpoint of 2.11 and 2.19 is 2.1496 (derived), which rounds to the printed 2.15. The feasible range is 2.1446 to 2.1546.

Check chk-3 (same mode, one decimal): the geometric midpoint of 3.47 and 3.73 is 3.5977 (derived), which rounds to the printed 3.6. The feasible range is 3.5926 to 3.6027.

Check chk-4 (contingency, count totals with percentages): 368,296 + 9,106 + 6,237 + 7,897 = 391,536, exactly the printed UK Biobank N. The derived shares are 94.06%, 2.33%, 1.59%, and 2.02%, which reproduce the printed 94.1, 2.3, 1.6, and 2.0 at one decimal.

The rounding and midpoint values above are derived from printed numbers only. No value was read off a figure image for these four checks. The Figure 2 forest-plot values were not used.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how the two germline and two somatic composites feed the IGM, and which cohort sizes the checks above use. Because each audited OR and its CI are reported on the log scale with symmetric Wald intervals, the CI midpoint should equal the point estimate. The rounding-feasible ranges above are the bounds within which the printed point estimate could sit given the printed bounds. In every case the printed value lies inside that range, so no counterfactual value was needed to reproduce a printed figure. The counterfactual summaries stored in `proof.json` restate these ranges.

The LTL hazard ratio of 0.94 with CI 0.92 to 0.95 was also examined but not counted as a check. Its geometric midpoint is 0.9349 (derived), which rounds to 0.93, and the feasible range of 0.9299 to 0.9399 reaches the printed 0.94 only at its upper edge. This is within the rounding bounds, so it is not a finding.

## Falsification Checks & Alternative Explanations

Alternative explanations for each clean result were considered. For the ORs, the most plausible benign explanation for a midpoint mismatch would be an asymmetric interval or a non-Wald method, but the Methods state Wald tests and the midpoints reproduce, so that explanation is not needed. For the ancestry counts, a mismatch could come from a different denominator such as a non-missing subset, but the printed N equals the sum of the four counts exactly, which rules out that alternative for this table.

Two discrepancies were seen but not counted as findings. First, the TOPMed ancestry counts 23,333 + 8,858 + 737 + 1,250 sum to 34,178, one more than the printed N of 34,177. The printed percentages (68.3, 25.9, 2.2, 3.7) reproduce against 34,177, so the mismatch is a single-count difference and not a percentage conflict. Second, the TOPMed incident CAD count of 3,972 divided by the printed incident N of 27,520 (Figure 2 caption) gives 14.43 percent (derived), while the text prints 14.3 percent. The miss beyond the upper rounding bound is 0.08 point, below the 0.2 point threshold, so it is not counted.

## Limitations & Scope of Verdict

The verdict covers four printed statistics: three odds ratios with confidence intervals and one UK Biobank ancestry count set. It does not cover the Cox hazard-ratio estimates in full, the supplementary tables (Supplementary Tables 3 to 16 were not fetched), the individual-level Table 1, or the figure-derived values in Figures 2 and 3. No individual-level data were available, so no re-estimation of any model was attempted. The statistics checked are printed values recomputed from printed bounds, and the verdict does not assess model specification, validity of the polygenic scores, or the clinical claims. The verdict is limited to arithmetic consistency of the four audited statements under the rounding bounds described above.
