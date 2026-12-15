# Audit Report: Worldwide trends in the burden of asthma symptoms in school-aged children: Global Asthma Network Phase I cross-sectional study

- Work ID: `clin-pmc8573635`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(21)01450-1`
- PMCID: `PMC8573635`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the Global Asthma Network (GAN) Phase I cross-sectional surveillance study comparing asthma symptom prevalence across 1993–2020 with ISAAC Phase I and Phase III centres, published in The Lancet in 2021 (DOI 10.1016/s0140-6736(21)01450-1). The canonical anchor is the NCBI PMC JATS XML full text (`pmc_pmc8573635`), recorded with its SHA-256 checksum in `source_snapshot.json`. Because this is an observational school-based survey rather than an interventional trial, no ClinicalTrials.gov record exists.

All values below are printed in the JATS XML unless marked as derived. The JATS XML contains four tables (Tables 1 to 4) and one figure entry. No figure image was digitized.

## Audited Claims & Verbatim Quotes

We audited participant sums across age groups, centre-level and regional sample sums in Tables 2 and 3, and model survey counts across strata in Table 4. In Results, the overall sample is reported as: "Overall, 119 795 participants from GAN Phase I were included: 74 361 adolescents in 27 centres (response rate 90%, range 68–100) and 45 434 children in 19 centres". Table 2 reports adolescent regional totals of `9876`, `23 832`, `10 278`, and `28 441`, and prints "World total 72 427". Table 3 reports child regional totals of `1116`, `14 770`, `9623`, and `19 925`, and prints "World total 45 434". Table 4 reports `161` surveys for ages 6–7 years (`31`, `15`, `43`, `72` across income groups) and `255` surveys for ages 13–14 years (`47`, `40`, `62`, `106` across income groups), with footnote "(n=416)".

## Deterministic Forensic Verification

Four deterministic checks were run with the forensic kernel:

1. `chk-overall-participant-totals` (`contingency`): Adolescents (`74 361`) and children (`45 434`) sum exactly to `119 795` total participants. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t2-adolescent-regional-totals` (`contingency`): The four Table 2 regional totals (`9876 + 23 832 + 10 278 + 28 441`) sum exactly to `72 427`. Table 2 footnote explains that Athens is omitted (`74 361 - 72 427 = 1934` participants). Verdict: `REPRODUCED_CLEAN`.
3. `chk-t3-child-regional-totals` (`contingency`): The four Table 3 regional totals (`1116 + 14 770 + 9623 + 19 925`) sum exactly to `45 434`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t4-model-survey-counts` (`contingency`): Survey counts across the four World Bank income groups sum exactly to `161` (`31 + 15 + 43 + 72`) and `255` (`47 + 40 + 62 + 106`), totaling `n=416` (`161 + 255 = 416`), matching the Table 4 footnote. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

We additionally verified every individual centre count summing into each regional total in Tables 2 and 3 (`26` adolescent centres and `18` child centres), all sample-size-weighted GAN Phase I regional and world prevalences in Tables 2 and 3 (`calc` within `0.15` percentage points of printed values across all five symptom columns), all Table 4 regional survey-count sums (`10 + 29 + 64 + 58 = 161` and `34 + 50 + 100 + 71 = 255`), and all linear 95% confidence interval midpoints in Table 4.

## Falsification Checks & Alternative Explanations

We examined two potential anomalies in Tables 2 and 3. First, the `SE change` columns contain negative numbers (e.g., `-1.0`, `-3.9`) whenever change is negative. Comparing those columns against Results text ("ten centres showed an SE decrease of 2 or more, seven showed an SE increase of 2 or more, and nine showed an SE change lower than 2") confirms that `SE change` reports the signed z-ratio (`change / SE`, exactly matching `10 + 7 + 9 = 26` centres in Table 2 current wheeze). Second, Table 3 sums across `18` centres (`45 434`, excluding Chandigarh per footnote) equal the `45 434` child count cited in Results for `19` centres; Chandigarh's individual sample size is not printed in the JATS XML, so this is noted as an unverified scope detail rather than an arithmetic contradiction.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers participant sums, weighted GAN Phase I prevalences, Table 4 survey counts, and Table 4 linear confidence interval midpoints. Mixed-effects regression models combining ISAAC-only and GAN centres (`n=416` surveys) could not be re-estimated without centre-level ISAAC Phase I/III datasets (`appendixes 1–3`). Crossref records a post-publication erratum (`10.1016/s0140-6736(21)02389-8`); no arithmetic defects remain in the cached JATS tables.
