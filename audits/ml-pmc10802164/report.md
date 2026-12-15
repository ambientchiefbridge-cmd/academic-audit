# Audit Report: Gene signatures associated with prognosis and chemotherapy resistance in glioblastoma treated with temozolomide.

- Work ID: `ml-pmc10802164`
- Track: `ml-compbio`
- DOI: `10.3389/fgene.2023.1320789`
- PMCID: `PMC10802164`
- Journal: Frontiers in genetics

## Target Work & Canonical Source Anchors

- `pmc_pmc10802164` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10802164&retmode=xml` (SHA-256: `2e3d06d79bfec75c78a5ec9104dc978e53b7355cc5aae90b56b0ff18e8642a01`)
- `ctgov_nct03158389` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03158389` (SHA-256: `c9a461e7bf23e1ab0d61aba0b798d05dacf65f9a43c149f05e4c6a80eeb0faf0`)

The target is a 2023 Frontiers in Genetics study on gene signatures in glioblastoma treated with temozolomide. The canonical source is the PMC JATS full text, which contains four tables and four figures. Its metadata lists one NCT identifier (NCT03158389). That ClinicalTrials.gov record is anchored above for reference, but no check in this audit uses it. The track `ml-compbio` comes from the scaffold and was not changed.

## Audited Claims & Verbatim Quotes

The audit checked five printed odds ratios with 95% confidence intervals from Table 2, a Cox proportional hazards table covering the 221 TCGA glioblastoma cases and the 206 cases without IDH1/2 variants. Each row was located with `desk.py quote` against the JATS table cells:

- All subjects, NBS subgroup 1 versus subgroup 4: printed `2.05 (1.07, 3.93)`.
- All subjects, NBS subgroup 3 versus subgroup 4: printed `1.60 (1.07, 2.37)`.
- All subjects, other surgery versus biopsy: printed `12.06 (1.48, 98.12)`.
- Subjects without IDH1/2 variants, NBS subgroup 1 versus subgroup 4: printed `2.06 (1.04, 4.09)`.
- All subjects, age at diagnosis per year: printed `1.02 (1.01, 1.03)`.

Table 2 labels these values as odds ratios, although the model is a Cox regression. The checks use the printed label. The printed estimates and bounds are source values. The midpoints and p-value ranges below are derived values. No value was read off a figure image.

## Deterministic Forensic Verification

Each row was tested with the `table_ratio_and_subgroup` kernel in `log_ratio_ci_midpoint` mode at two decimals, with the printed p-value supplied for a confidence-interval and p-value decision check. The derived midpoint is the square root of the product of the printed bounds. The range is the derived midpoint under half-unit rounding of both bounds.

| Check | Printed OR | Printed CI | Derived midpoint | Derived range | Absolute difference | Verdict |
|---|---|---|---|---|---|---|
| All subjects (N = 221), NBS subgroup 1 vs subgroup 4 | 2.05 | 1.07 to 3.93 | 2.0506 | 2.0445 to 2.0567 | 0.0006 | REPRODUCED_CLEAN |
| All subjects (N = 221), NBS subgroup 3 vs subgroup 4 | 1.60 | 1.07 to 2.37 | 1.5925 | 1.5870 to 1.5979 | 0.0075 | REPRODUCED_CLEAN |
| All subjects (N = 221), other surgery vs biopsy | 12.06 | 1.48 to 98.12 | 12.0506 | 12.0299 to 12.0713 | 0.0094 | REPRODUCED_CLEAN |
| Subjects without IDH1/2 variants (N = 206), NBS subgroup 1 vs subgroup 4 | 2.06 | 1.04 to 4.09 | 2.0624 | 2.0562 to 2.0686 | 0.0024 | REPRODUCED_CLEAN |
| All subjects (N = 221), age at diagnosis per year | 1.02 | 1.01 to 1.03 | 1.0200 | 1.0150 to 1.0250 | 0.0000 | REPRODUCED_CLEAN |

All five checks are `REPRODUCED_CLEAN`, which meets the two-check minimum. Each recomputes the midpoint from the printed bounds rather than testing containment alone.

Wald p-values were also computed from the printed intervals, as a computation that was not sealed. Each printed p lies inside the range obtained by applying half-unit rounding to the printed estimate and bounds:

- All subjects (N = 221), NBS subgroup 1 vs subgroup 4: printed p 0.0308; Wald p from the printed bounds 0.0305; range under rounding bounds 0.0292 to 0.0319.
- All subjects (N = 221), NBS subgroup 3 vs subgroup 4: printed p 0.0205; Wald p from the printed bounds 0.0205; range under rounding bounds 0.0187 to 0.0225.
- All subjects (N = 221), other surgery vs biopsy: printed p 0.02; Wald p from the printed bounds 0.0200; range under rounding bounds 0.0198 to 0.0201.
- Subjects without IDH1/2 variants (N = 206), NBS subgroup 1 vs subgroup 4: printed p 0.0379; Wald p from the printed bounds 0.0386; range under rounding bounds 0.0371 to 0.0401.
- All subjects (N = 221), age at diagnosis per year: printed p 0.0068; Wald p from the printed bounds 0.0001; range under rounding bounds 0.0000 to 0.0472.

Table 3 accuracies were checked against the sample sizes stated in the Methods. GSE151680 has three resistant and three control samples for each of two cell lines, so n = 12. GSE193957 has three and three, so n = 6. GSE145128 has seven matched patients with two samples each, so n = 14. Each printed accuracy equals a count over that n when rounded to the printed precision. For example, 10 of 12 is 83.3%, 11 of 14 is 78.6%, and 5 of 14 is 35.7%. These proportion checks were computed but not sealed, because the kernel has no proportion mode.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under the tolerance stated in the brief, a row flags only when the derived midpoint and the printed estimate differ by more than two half-units of the printed decimal place, which is 0.010 at two decimals. The differences among the five sealed rows range from 0.0000 (age row) to 0.0094 (12.06 row). So no sealed row exceeds the tolerance, although the 12.06 row is close to it. Derived flag bands for each row are its derived midpoint plus or minus 0.010. For the 1.60 row, a printed value outside 1.5825 to 1.6025 would be flagged.

The 12.06 row has the widest interval, with bounds of 1.48 and 98.12. Its derived midpoint of 12.0506 is 0.0094 from the printed value, just under the 0.010 tolerance. Its rounding range of 12.0299 to 12.0713 contains the printed 12.06.

In the code, a flag also requires that the rounding-bound intervals fail to overlap, and the difference must exceed the larger of 2.5 half-units and 3% of the ratio. The 3% term exceeds the brief's 0.010 tolerance for every ratio above about 0.33, so for these rows the code is more lenient than the brief's rule. Both rules give REPRODUCED_CLEAN for the five sealed rows.

## Falsification Checks & Alternative Explanations

Each sealed check carries a `methods_quote` taken from the sentence that states Table 2 was produced by Cox proportional hazards regression for NBS subgroups with clinical covariates. One alternative explanation is that Table 2 reports hazard ratios under a Cox model, while the header says odds ratio. The log-scale midpoint is the same test for either scale, so the label does not change the arithmetic result. The label mismatch is recorded here and not counted.

A second alternative is that the printed intervals are not Wald intervals. The paper does not state the interval method, and the symmetry test assumes a log-scale Wald form. The five midpoints agree within 0.0075 of their printed estimates, which is what a Wald form would produce, so the assumption is consistent with the table but not confirmed by it.

## Limitations & Scope of Verdict

The verdict covers only the internal arithmetic of five printed Table 2 odds ratios and their intervals, plus the rounding-bound consistency of their p-values. It does not rerun the Cox models, the Kaplan-Meier analyses, the gene-signature selection, or any classifier. It does not recompute the Spearman correlations in Table 4 from the underlying data. The verdict makes no claim about the rest of the paper.

Discrepancies that were seen and not counted are listed here.

- Table 3, GSE193957, J48 specificity printed 0.75. The Methods describe three control samples, so specificity can only take the values 0, 0.333, 0.667 and 1. The printed accuracy of 83.3% and sensitivity of 1.00 imply a specificity of 0.667. This is a single-cell mismatch against the other cells and the Methods, so it was not counted.
- Table 3, GSE151680, J48 sensitivity printed as "080", which is most likely a typographic form of 0.80. Not counted.
- Table 3, GSE151680, several printed values (for example the random forest specificity of 0.85 and the J48 specificity of 0.74) cannot be written as a count over 6 controls or 6 resistant samples. The Methods do not state how the values were estimated, for example by cross-validation averages, so the procedure cannot be recomputed. Not counted and recorded as unresolved.
- Table 4, Spearman p-values. Using the t-approximation at the dataset sizes stated in the text (81 and 43), the recomputed p-values differ from the printed ones by about 5 to 22 percent, in both directions. The significance decision is unchanged in every row, and the Methods do not name the p-value procedure, so these were not counted.
- Results text reports Spearman rho values of 0.64 and 0.58 for two signatures. Neither value appears in Table 4, whose rho values are 0.45 to 0.74. The text may refer to other signatures, so this was not counted.

The following values were computed as well.

- GSE108474 survival set, signature from GSE151680: rho 0.45, printed p 2.82e-05, t-approximation at n = 81 gives 2.5e-05.
- GSE108474 survival set, signature from GSE193957: rho 0.52, printed p 7.92e-07, t-approximation at n = 81 gives 6.52e-07.
- GSE108474 survival set, signature from GSE145128: rho 0.46, printed p 1.22e-05, t-approximation at n = 81 gives 1.56e-05.
- GSE7696 survival set, signature from GSE151680: rho 0.53, printed p 0.00027, t-approximation at n = 43 gives 0.000257.
- GSE7696 survival set, signature from GSE193957: rho 0.74, printed p 1.35e-08, t-approximation at n = 43 gives 1.43e-08.
- GSE7696 survival set, signature from GSE145128: rho 0.67, printed p 8.06e-07, t-approximation at n = 43 gives 8.92e-07.
