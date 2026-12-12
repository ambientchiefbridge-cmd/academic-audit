# Audit Report: Project Khanya: results from a pilot randomized type 1 hybrid effectiveness-implementation trial of a peer-delivered behavioural intervention for ART adherence and substance use in HIV care in South Africa.

- Work ID: `clin-pmc8222840`
- Track: `clinical-trials`
- DOI: `10.1002/jia2.25720`
- PMCID: `PMC8222840`
- Journal: Journal of the International AIDS Society
- Verdict status: REPRODUCED_CLEAN

## Target Work & Canonical Source Anchors

The target work reports a pilot randomized hybrid type 1 effectiveness-implementation trial of Khanya, a peer-delivered behavioural intervention for antiretroviral therapy adherence and alcohol and other drug use, compared with enhanced treatment as usual (ETAU). The canonical source is the PubMed Central JATS XML record `pmc_pmc8222840`, retrieved from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8222840&retmode=xml` with SHA-256 `3dca8ad175ca9759af2d5033faa920276b9f92dcdd8c671cf337d692b295184e`. The trial registration NCT03529409 is cached as a ClinicalTrials.gov record, but no registry comparison was run in this audit. The article reports N = 61 randomized participants, with 30 in Khanya and 31 in ETAU (Table 1). It contains three tables in the main text and cites supplementary Tables S1 to S6 for the drug-subsample models. The supplementary files were not used. No figure image was read for any value in this report.

## Audited Claims & Verbatim Quotes

Five statements are counted. Three are Table 1 baseline rows for the Khanya (n = 30) and ETAU (n = 31) arms: suppressed viral load, printed 50.0 (15), 77.4 (24) and 63.9 (39) overall; female sex, printed 43.3 (13), 64.5 (20) and 54.1 (33); and a positive alcohol urine test, printed 86.7 (26), 90.3 (28) and 88.5 (54). The Results print the treatment-by-time interaction for ART adherence as estimate = -0.287 [95% CI = -0.507, -0.066], and Table 3 gives its standard error as 0.110 with t = -2.61. The abstract prints a subgroup result as F(2,31) = 3.28, p = 0.05. Each quote was extracted with `python tools/desk.py quote` and is anchored in `proof.json`.

## Deterministic Forensic Verification

The three Table 1 rows were checked with the `contingency` kernel. The arm sizes 30 and 31 sum to the printed N of 61, and each printed percentage reproduces at one decimal from its count (for example 15 of 30 is 50.0 and 24 of 31 is 77.4, derived). The ART adherence interval was checked with `regression_consistency`: -0.287 divided by 0.110 gives t = -2.61 (derived), matching the printed t, and the printed limits have midpoint -0.2865 and half-width 0.2205, implying a multiplier of about 2.00 (derived), consistent with a 95 percent interval. The abstract F-test was checked with `nhst`: F = 3.28 on 2 and 31 degrees of freedom gives an upper-tail p of 0.0510 (derived), which rounds to the printed 0.05.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

No counted check needs a counterfactual. The abstract F-test sits on the boundary: at three decimals its p is 0.051, so the abstract's p = 0.05 is a rounded value above the conventional threshold, and the Results describe it as marginally significant.

## Falsification Checks & Alternative Explanations

Two items were found and are not counted. Table 2 prints the Khanya six-month urine-test cell as 83.3 (20) under a column header of N = 27; 20 of 27 is 74.1 percent, while 20 of 24 is 83.3 percent (derived), so the percentage was most likely computed over participants who gave a urine sample, a missing-data denominator. Table 3 prints the TLFB treatment-by-time interaction as F = 0.05 on (2, 102) with p = 0.94; the upper-tail p is 0.951 (derived), a 0.011 drift that does not change the non-significant conclusion. Neither item is a deterministic impossibility.

## Limitations & Scope of Verdict

The verdict covers the five counted statements in the cached JATS record. It does not re-estimate the mixed models, which need individual-level data, and it does not test the registry record or the remaining Table 2 cells. A clean result means the checked printed values are internally consistent within rounding.
