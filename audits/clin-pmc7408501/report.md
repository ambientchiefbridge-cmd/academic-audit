# Audit Report: Cytosponge-trefoil factor 3 versus usual care to identify Barrett's oesophagus in a primary care setting: a multicentre, pragmatic, randomised controlled trial

- Work ID: `clin-pmc7408501`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(20)31099-0`
- PMCID: `PMC7408501`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the BEST3 pragmatic randomised controlled trial report published in The Lancet in 2020 (DOI `10.1016/s0140-6736(20)31099-0`, PMCID `PMC7408501`, cited 293 times). The canonical source anchor is the JATS full-text XML (`pmc_pmc7408501`), recorded with its SHA-256 digest in `source_snapshot.json`. The trial is registered at ISRCTN (`ISRCTN68382401`).

Values in this section are printed unless labelled otherwise. Between March 20, 2017, and March 21, 2019, 113 general practice clinics were enrolled; four withdrew early, leaving 109 clinics with 13 657 eligible patients. After 143 patients opted out, 13 514 were randomly assigned, and 292 post-randomisation withdrawals and exclusions left 13 222 analysed participants (6388 usual care, 6834 intervention). The JATS file contains four tables and two figures. No figure image or supplementary appendix file was read.

## Audited Claims & Verbatim Quotes

Five claims covering participant flow, Table 1, Table 2, and Table 4 were audited against verbatim JATS locators stored in `proof.json`. In Results, the recruitment passage reads `"leaving 109 clinics, comprising 13 657 patients. These patients were sent an introductory letter and given 14 days to opt out of the study."` In Table 1, practice size counts read `"Small (48-90 patients) 2083 (16%) 1038 (16%) 1045 (15%) .. Medium (91-160 patients) 6746 (51%) 3071"`. In Table 4, adverse-event severity counts begin `"Low (n=112) Moderate (n=23) High (n=7) Adverse event Sore throat 57 (51%) 5 (22%) 1 (14%) 63 (44%)"`. In Table 2, the primary outcome row prints `"Rate of Barrett's oesophagus, per 1000 person-years 2·0 20·2 ‡ 18·3 (14·8-21·8) 10·2 (5·8-18·1) ... 10·6 (6·0-18·8); p<0·0001"`.

## Deterministic Forensic Verification

Five deterministic checks were run and all five returned `REPRODUCED_CLEAN`.

1. `chk-consort-flow` (`clinical_psych_algebra`, mode `consort_and_km_conservation`). Subtracting 143 opt-outs from 13 657 leaves 13 514 randomly assigned; subtracting 136 + 122 withdrawals, 17 pre-randomisation deaths or Barrett's diagnoses, and 17 missing-contact exclusions (292 total) yields exactly 13 222 analysed (6388 + 6834). Verdict: `REPRODUCED_CLEAN`.
2. `chk-t1-practice-size` (`contingency`). Table 1 practice-size counts across usual care (1038, 3071, 2279) and intervention (1045, 3675, 2114) sum exactly to row totals (6388, 6834), column totals (2083, 6746, 4393), and grand total (13 222), with all six printed percentages reproducing at zero decimals. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t4-ae-severity` (`contingency`). Table 4 row sums for sore throat (57 + 5 + 1 = 63), dyspepsia/reflux (16 + 3 + 0 = 19), and oesophageal/gastric pain (11 + 2 + 2 = 15) reproduce exactly, and all 11 percentages against denominators 112, 23, 7, and 142 reproduce at zero decimals. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t2-overall-rr` (`table_ratio_and_subgroup`). For the unadjusted overall rate ratio `10.2 (95% CI 5.8–18.1)`, the geometric midpoint of the bounds is `10.246`, consistent with `10.2` within one-decimal rounding, and the raw person-year ratio `(140/6952) / (13/6579)` equals `10.19`. Verdict: `REPRODUCED_CLEAN`.
5. `chk-t2-adj-rr` (`table_ratio_and_subgroup`). For the overall adjusted rate ratio `10.6 (95% CI 6.0–18.8; p<0.0001)`, the geometric midpoint is `10.621`, consistent with `10.6`, and the implied Wald `p < 0.0001` agrees with the printed `p < 0.0001`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how participant conservation across screening, opt-out, and post-randomisation exclusions ties into Table 1 totals, Table 2 rate ratios, and Table 4 adverse-event margins. Sensitivity to one-decimal rounding on the Table 2 rate ratios is small: the derived geometric midpoints (`10.246` and `10.621`) lie within `0.05` of the printed estimates (`10.2` and `10.6`), and the cluster-randomised (`10.0 [5.0–20.0]`) and individual-randomised (`12.0 [4.3–33.2]`) rate ratios also align with log-scale symmetry (`10.000` and `11.948`).

## Falsification Checks & Alternative Explanations

In Table 1, sex and age-band counts sum to `13 185` rather than `13 222`, and medication counts sum to `12 844`. Footnotes `*` and `†` explicitly disclose that baseline data were aggregated by clinic and missing from one site (37 participants) for age and sex and from six sites (378 participants) for medication. Dividing each printed count by `13 185` and `12 844` reproduces every printed integer percentage (`46%, 54%, 24%, 30%, 32%, 12%, 2%` and `92%, 5%, 3%`). In Table 2, the intervention-arm rate per 1000 person-years is printed as `20.2` rather than `140 / 6.952 = 20.14`, which footnote `‡` explains as a 1:2 weighted average of the first four months and subsequent follow-up months.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers the five audited checks across CONSORT flow, Table 1, Table 2, and Table 4. It does not independently verify individual patient records, clinic-level clustering models, or supplementary appendix tables. Prospective registration at ISRCTN (`ISRCTN68382401`) is noted without a cached registry JSON file.
