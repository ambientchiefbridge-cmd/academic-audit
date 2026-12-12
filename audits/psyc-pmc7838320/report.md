# Audit Report: Maternal stress during pregnancy alters fetal cortico-cerebellar connectivity in utero and increases child sleep problems after birth.

- Work ID: `psyc-pmc7838320`
- Track: `psych-behavior`
- DOI: `10.1038/s41598-021-81681-y`
- PMCID: `PMC7838320`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC7838320, recorded in `source_snapshot.json` as `pmc_pmc7838320` with SHA-256 `37fe036e5da902fc77a7caba78d4a0136ec16e00f090b8bd37a8dd7bffe53d5a`. The study reports a final sample of 64 mother-child dyads, 39 of them male (printed, Section 8). A subset with actigraphy at age 5 years is described as N = 25 in the abstract (printed).

Values are labelled as printed (taken from the JATS text or tables), derived (computed in Python from printed values, using the t distribution for p-values), or read from a figure. No figure image was used for any number in this report.

## Audited Claims & Verbatim Quotes

Three statements are counted. The Results report two independent-samples t-tests for sex differences, printed as t(62) = 0.221, p = 0.826 for maternal prenatal stress scores and t(62) = -0.716, p = 0.477 for mother-reported sleep problems. They also report a correlation between maternal prenatal stress and the ratio of circadian to ultradian power, printed as r = -0.408, p = 0.043, in the actigraphy subset whose size is printed as N = 25. Each quote was extracted with `python tools/desk.py quote` and is anchored in `proof.json`.

## Deterministic Forensic Verification

All three were checked with the `nhst` kernel. The two-tailed p for t = 0.221 on 62 degrees of freedom is 0.8258 and for t = -0.716 it is 0.4767 (derived), which round to the printed 0.826 and 0.477. For the correlation, converting r = -0.408 with 23 degrees of freedom (N = 25) to a t statistic gives a two-tailed p of 0.0429 (derived), and the rounding interval of r gives 0.0426 to 0.0432, consistent with the printed 0.043. All inputs are printed in the text; no value was read from a figure.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

No counted check needs a counterfactual. The correlation check depends on the sample size: with N = 24 the same r would give p = 0.0478 (derived), which does not match, so the match supports the printed N = 25 for this analysis.

## Falsification Checks & Alternative Explanations

Two descriptive discrepancies were found and are not counted. First, the sample description prints clinical depression in 20 of 64 mothers as 31.7 percent; 20 of 64 is 31.25 percent, and 20 of 63 is 31.75 percent (derived), so one missing questionnaire would explain the printed value. Second, the Table 1 income rows (27, 14, 10, 2, 11 and an Undeclared row of 4) sum to 68 against a stated sample of 64, and the printed percentages sum to 106.3 (derived). Excluding the Undeclared row leaves exactly 64, and the table omits a $30,000-$40,000 band, so a row-entry slip is a plausible explanation. Neither value enters the tested statistics.

## Limitations & Scope of Verdict

The verdict covers the three counted test statistics in the cached JATS record. It does not re-run the fetal connectivity or mediation analyses, which need imaging and individual-level data, and it does not resolve the two descriptive discrepancies described above. A clean result means the checked printed statistics are internally consistent.
