# Audit Report: DunedinPACE, a DNA methylation biomarker of the pace of aging.

- Work ID: `nutr-pmc8853656`
- Track: `nutrition-epi`
- DOI: `10.7554/elife.73420`
- PMCID: `PMC8853656`
- Journal: eLife

## Target Work & Canonical Source Anchors

The canonical source for this audit is the PMC JATS XML record for PMC8853656, retrieved from the NCBI eUtils efetch endpoint and recorded in `source_snapshot.json` with SHA-256 `9935e59e0d6b2d4c6480f322324677ed81a9a0b548ed69502ddadb0c4a33d681`. The article is an eLife 2022 report of DunedinPACE, a DNA-methylation measure of the pace of biological aging. The primary analysis sample is the Dunedin Study birth cohort (N = 1037, members born April 1972 to March 1973). The replication and validation samples named in the text are Understanding Society (n = 1175), the Normative Aging Study (771 men with DNA methylation data, of whom 536 had repeated assessments), the Framingham Heart Study Offspring cohort (n = 2471), the E-Risk Longitudinal Study (n = 1,658), and technical replicate datasets from GEO accession GSE55763.

The precheck found zero HTML or JATS table elements (`tables=0`) and sixteen figure blobs. The record lists three supplementary files and one linked preprint, and no newer published version was reported. Every checkable number in this audit therefore comes from running text, not from a table. The audit does not read figure images, and it does not open the supplementary files. Values in this report are labelled as printed (typed in the article text), derived (computed by the audit from printed values), or figure-derived (none in this bundle).

## Audited Claims & Verbatim Quotes

Fourteen ratio statements of the form estimate with 95 percent interval are counted, all from running text, because the record has no table elements. They include the Normative Aging Study mortality hazard ratio, printed as DunedinPACE HR = 1.26 95% CI [1.14-1.40]; the prevalent chronic disease rate ratio RR = 1.16 [1.12-1.20]; incident chronic disease HR = 1.23 [1.07-1.42]; the Framingham hazard ratios for CVD (1.39 [1.26-1.54]), stroke or TIA (1.37 [1.19-1.58]) and mortality (1.65 [1.51-1.79]); the GrimAge-adjusted CVD HR = 1.18 [1.05-1.34]; the stroke HR = 1.33 [1.05-1.69]; and six incidence rate ratios for ADL disability, three unadjusted and three adjusted for GrimAge. Each quote was extracted with `python tools/desk.py quote` and is anchored in `proof.json`.

## Deterministic Forensic Verification

Each statement was checked with `table_ratio_and_subgroup` in mode `log_ratio_ci_midpoint`. Under a symmetric interval on the log scale, the point estimate equals the geometric mean of the limits. The midpoints (derived) are 1.2633, 1.1593, 1.2326, 1.3930, 1.3712, 1.6440, 1.1862, 1.3321, 1.4012, 1.3322, 1.3908, 1.2695, 1.2533 and 1.2728. After widening each printed value by half a unit in its last decimal, every midpoint range overlaps the rounding interval of its printed ratio. The GrimAge-adjusted Katz IRR is the closest case: its midpoint of 1.2533 reaches the rounding interval of the printed 1.26 only through the rounding of its limits. All inputs are printed; nothing was read from a figure.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

No counted check needs a counterfactual. The midpoint rule assumes Wald-type intervals; the methods name Cox, Poisson and negative binomial regression and do not describe an asymmetric interval method, and the fourteen statements behave as Wald intervals would.

## Falsification Checks & Alternative Explanations

The Results also print the GrimAge-adjusted mortality association as HR = 1.24 [1.49-1.74]. The point estimate lies below its own lower limit, and the midpoint of the printed limits is 1.6102 (derived). Keeping the upper limit and setting the midpoint to 1.24 would put the lower limit near 0.88, and keeping the lower limit would put the upper limit near 1.03 (derived); neither matches the sentence's statement that the association remained different from zero. One of the three printed numbers is therefore wrong as printed, but the text cites a supplementary file for all model results, which the audit did not open, and a transcription slip is the most likely cause. The statement is noted and not counted.

## Limitations & Scope of Verdict

The verdict covers the fourteen counted statements in the cached JATS record. It does not cover figures, the supplementary files, or the cohort data, and it does not re-estimate any model. A clean result means the checked printed ratios are internally consistent within rounding; it does not resolve the GrimAge-adjusted mortality statement described above.
