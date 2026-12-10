# Audit Report: Blood-Brain Barrier Breakdown in the Aging Human Hippocampus

- Work ID: `alzh-pmc4350773`
- Track: `alzheimers-neuro`
- DOI: `10.1016/j.neuron.2014.12.032`
- PMCID: `PMC4350773`
- Journal: Neuron (2015)

## Target Work & Canonical Source Anchors

This computational audit evaluates the open-access PubMed Central JATS XML manuscript of Montagne et al. (2015), "Blood-Brain Barrier Breakdown in the Aging Human Hippocampus," published in Neuron (`10.1016/j.neuron.2014.12.032`, `PMC4350773`). The study analyzes dynamic contrast-enhanced magnetic resonance imaging (DCE-MRI) permeability constants and cerebrospinal fluid pericyte-injury biomarkers across four clinical cohorts totaling 64 human participants: young participants with no cognitive impairment (`NCI`, `n = 6`), older `NCI` participants (`n = 18`), participants with mild cognitive impairment (`MCI`, `n = 21`), and multiple sclerosis (`MS`, `n = 19`) controls.

- `pmc_pmc4350773` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4350773&retmode=xml` (SHA-256: `18e12338b5da0b890b3250164b0a032e3805bd8151c7e2459f80d4905dbea7f4`)

## Audited Claims & Verbatim Quotes

Table 1 (`.//table-wrap[@id='T1']`) reports cohort sizes, female proportions, age ranges, DCE-MRI completion fractions, lumbar puncture participation fractions, and mean (SD) age at lumbar puncture:

> "NCI, older MCI MS Clinical Dementia Rating scale 0 0 0.5 0 Number of participants 6 18 21 19 Female, % 50 55.6 52.4 63.2 Age range 23-47 55-91 55-85 26-53 DCE-MRI 6/6 18/18 20/21 19/19 Lumbar puncture"

> "Lumbar puncture 0/6 15/18 17/21 0/6 15/18 17/21 0/19 Age at lumbar puncture, Mean (SO) N/A 73.2 (10.6) 72.0 (8.5) N/A NCI, no cognitive impairment; MCI, mild cognitive impairment; MS, multiple"

## Deterministic Forensic Verification

Four deterministic kernel checks were executed against the canonical Table 1 values in `PMC4350773`:

1. `chk-1` (`contingency`, female proportions across all four cohorts): every printed percentage maps exactly to a unique integer female count within each stated group denominator: `3/6 = 50.0%` (Young NCI), `10/18 = 55.56%` rounding to `55.6%` (Older NCI), `11/21 = 52.38%` rounding to `52.4%` (MCI), and `12/19 = 63.16%` rounding to `63.2%` (MS), summing to `N = 64` (`REPRODUCED_CLEAN`).
2. `chk-2` (`contingency`, DCE-MRI scan coverage): stated scan counts (`6/6`, `18/18`, `20/21`, `19/19`) conserve every cohort denominator cleanly, yielding `63/64` scanned participants with `1` unscanned MCI participant (`REPRODUCED_CLEAN`).
3. `chk-3` (`grimmer`, Older NCI lumbar puncture age): for `n = 15` participants with integer ages in `[55, 91]`, the reported mean `73.2` (`73.2 * 15 = 1098.0`, exact integer sum) and standard deviation `10.6` satisfy exact GRIM and GRIMMER parity and variance bounds (`REPRODUCED_CLEAN`).
4. `chk-4` (`grimmer`, MCI lumbar puncture age): for `n = 17` participants with integer ages in `[55, 85]`, the reported mean `72.0` (`72.0 * 17 = 1224.0`, exact integer sum) and standard deviation `8.5` satisfy exact GRIM and GRIMMER parity and variance bounds (`REPRODUCED_CLEAN`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under integer participant counts, the smallest denominator (`n = 6`) steps in increments of `16.67` percentage points, while `n = 18`, `21`, and `19` step in increments of `5.56`, `4.76`, and `5.26` percentage points. All four printed percentages fall within `0.05` percentage points of exact integer ratios, leaving zero unexplained rounding drift. Similarly, shifting either lumbar puncture mean by a single tenth of a year (`73.1` or `73.3` for `n = 15`; `71.9` or `72.1` for `n = 17`) breaks exact integer sum divisibility unless fractional ages were used, whereas both published means (`73.2` and `72.0`) correspond to exact whole-year integer sums (`1098` and `1224`) well inside the reported age ranges `[55, 91]` and `[55, 85]`.

## Falsification Checks & Alternative Explanations

Two minor typographical quirks in the PMC XML rendering of Table 1 were inspected and confirmed to be benign XML formatting artifacts rather than numerical discrepancies: the row header prints `"Mean (SO)"` instead of `"Mean (SD)"` (an OCR typo in the NIH author manuscript conversion, while the table footnote defines `"SD, standard deviation"`), and the XML flattens a repeated `<td/>` block `"0/6 15/18 17/21"` in the lumbar puncture row. Neither artifact alters the stated cohort denominators (`15/18` and `17/21`) or the numerical feasibility of any reported summary statistic. Automated JATS screening also returned zero NHST mismatches, zero spinbot tells, and zero correlation-matrix violations.

## Limitations & Scope of Verdict

This clean control audit verified the complete demographic, imaging-coverage, and lumbar-puncture summary statistics in Table 1 of `PMC4350773`. Individual-level DCE-MRI permeability maps, CSF ELISA raw concentrations, and original journal figure image files (not archived in the PMC Open Data S3 bucket for this NIH author manuscript) were not re-executed. Within the audited open-access JATS XML record, all four deterministic checks reproduced cleanly (`REPRODUCED_CLEAN`).
