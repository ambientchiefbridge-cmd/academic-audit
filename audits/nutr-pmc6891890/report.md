# Audit Report: Comparative efficacy and tolerability of 32 oral antipsychotics for the acute treatment of adults with multi-episode schizophrenia: a systematic review and network meta-analysis

- Work ID: `nutr-pmc6891890`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(19)31135-3`
- PMCID: `PMC6891890`
- Journal: The Lancet (2019)

## Target Work & Canonical Source Anchors

This audit examines the systematic review and Bayesian network meta-analysis by Huhn et al. published in The Lancet on Sept 14, 2019 (DOI `10.1016/s0140-6736(19)31135-3`, PMCID `PMC6891890`; online correction noted Sept 12, 2019). The review synthesizes 402 randomized controlled trials (550 reports, 53,463 participants) across 32 oral antipsychotics and placebo on 17 efficacy and safety outcomes, registered in PROSPERO (`CRD42014014919`).

Two canonical sources are anchored with SHA-256 hashes in `source_snapshot.json`: the PMC JATS XML full text (`pmc_pmc6891890`) and the peer-reviewed Supplementary Appendix PDF (`supp_pmc6891890`, `mmc1.pdf`, 287 pages). Because the JATS XML has no `<table-wrap>` elements, verification draws on the Results text, Appendix Table 21.1/21.2 (pages 282-284), and Appendix 12 Figure 12 (page 222).

## Audited Claims & Verbatim Quotes

Five claims were checked directly from the canonical sources:

1. **Quality-of-life study count and percentage**: Results (`cesec70`) states `"Only ten studies (3%) with 3341 participants (6%) reported usable quality-of-life data (eight antipsychotics)."`.
2. **Overall participant sex split**: Results (`cesec70`) states `"29 949 (56·02%) participants were male and 23 514 (43·98%) female"`.
3. **Primary-outcome coverage**: Results (`cesec70`) states `"218 (54%) studies with 40 815 (76%) participants presented usable results for change in overall symptoms"`.
4. **Comparator-level sample conservation**: Appendix Table 21.2 (`supp_pmc6891890`, pages 283-284) lists `n (s)` participant totals across all 33 comparators (`All 887 53463 29949 56.02`).
5. **Pairwise quality-of-life SMD**: Results (`cesec70`) states `"SMDs ranging from −0·49 (95% CI −0·72 to −0·26) for aripiprazole to −0·18 (−0·34 to −0·02) for paliperidone"`.

## Deterministic Forensic Verification

Five deterministic checks were executed:

1. `chk-qol-study-pct` (`contingency`): **CONTINGENCY_MARGIN_IMPOSSIBILITY**. Out of 402 included studies, 10 studies equals `10 / 402 = 2.4876%`, which rounds to `2%` at zero decimal places under both half-up and half-even rounding. The printed figure is `3%`, a 0.51 percentage-point discrepancy. In the same sentence, `3341 / 53,463 = 6.249%` rounds cleanly to the printed `6%`.
2. `chk-sex-split` (`contingency`): **REPRODUCED_CLEAN**. Male (`29,949`) plus female (`23,514`) participants equal `53,463`, and `56.02%` (`56.018%`) and `43.98%` (`43.982%`) match at two decimals.
3. `chk-primary-outcome-counts` (`contingency`): **REPRODUCED_CLEAN**. Overall symptom coverage (`218 / 402 = 54.23%`, printed `54%`; `40,815 / 53,463 = 76.34%`, printed `76%`) reproduces cleanly.
4. `chk-supp-comparator-n` (`supplement_conservation`, `denominator_conservation`): **REPRODUCED_CLEAN**. The 33 comparator sample counts in Appendix Table 21.2 sum to exactly `53,463` (`discrepancy_raw = 0`), matching the main-text N.
5. `chk-qol-smd-aripiprazole` (`regression_consistency`): **REPRODUCED_CLEAN**. The pairwise SMD `-0.49` sits at the exact midpoint of its 95% CI `[-0.72, -0.26]`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Why does `10 / 402` yield `2.4876%` while the paper prints `3%`? Either double-rounding (`2.4876%` rounded first to `2.5%`, then rounded up to `3%`) or a clerical rounding slip accounts for the 1-percentage-point shift. At `N = 402`, `10` studies would require a denominator of at most `400` (`10 / 400 = 2.50%`) to round half-up to `3%`, or `11` studies (`11 / 402 = 2.74%`) at denominator `402`. Inspection of Appendix 12 Figure 12 (`mmc1.pdf`, page 222) confirms there are indeed exactly 10 unique studies (Davidson 2007, Johnson NCT00524043, Marder 2007c, Grootens 2009, Loebel 2015a, NCT01104766, Schmidt 2014, Study 233, Study RGH-MD-05, and Tollefson 1997), whose arms sum to `3,341` participants (`230 + 123 + 314 + 56 + 276 + 604 + 136 + 482 + 292 + 828 = 3,341`), confirming the numerator (`10`) and participant count (`3,341`) are exact while only the printed integer percentage (`3%` vs `2%`) is off.

One additional minor rounding adjustment was noted in the prose but not counted as a separate defect: for rater blinding risk of bias (`cesec70`), the printed percentages (`13.9%`, `34.8%`, `51.3%`) correspond to integer study counts `56`, `140`, and `206` out of `402` (`13.93%`, `34.83%`, `51.24%`), where `51.24%` appears nudged to `51.3%` so the three shares sum to `100.0%` rather than `99.9%`.

## Falsification Checks & Alternative Explanations

We tested whether `ten studies (3%)` could use the 337 double-blind studies (`10 / 337 = 2.97% -> 3%`) rather than 402 total studies as its denominator, because Methods (`cesec20`) restricts subjective outcomes to double-blind trials. That explanation is falsified by every other subjective outcome in the exact same Results section: overall symptoms (`218 / 402 = 54%`, vs `65%` of `337`), positive symptoms (`117 / 402 = 29%`, vs `35%` of `337`), negative symptoms (`132 / 402 = 33%`, vs `39%` of `337`), depressive symptoms (`89 / 402 = 22%`, vs `26%` of `337`), and social functioning (`16 / 402 = 4%`, vs `5%` of `337`, also printed as `N_T=16 [4%]` in Figure 2E). Moreover, the same quality-of-life sentence uses the full 53,463-participant denominator (`3341 / 53,463 = 6.25% -> 6%`).

All 13 other outcome study percentages (`92/402`, `218/402`, `117/402`, `132/402`, `89/402`, `16/402`, `226/402`, `116/402`, `136/402`, `116/402`, `90/402`, `51/402`, `162/402`, `134/402`) and all 15 participant percentages out of `53,463` reproduce cleanly. Protocol changes from PROSPERO `CRD42014014919` are explicitly documented in Appendix 2.2 and 2.3 (`mmc1.pdf`, pages 23-24).

## Limitations & Scope of Verdict

This `FINDING_CONFIRMED` verdict (`does_not_affect_headline`) reflects a single 1-percentage-point rounding discrepancy on quality-of-life study coverage (`10/402 = 2.49%` printed as `3%`). Bayesian credible intervals (`95% CrI`) from the `rjags` hierarchical model are not flagged for log-scale asymmetry, and trial-level effect estimates were not re-pooled from raw RCT extractions.
