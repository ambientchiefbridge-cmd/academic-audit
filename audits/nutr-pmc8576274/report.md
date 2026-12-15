# Audit Report: Global, regional, and national mortality among young people aged 10–24 years, 1950–2019: a systematic analysis for the Global Burden of Disease Study 2019

- Work ID: `nutr-pmc8576274`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)01546-4`
- PMCID: `PMC8576274`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the Global Burden of Disease Study 2019 (GBD 2019) demographic analysis of adolescent and young-adult mortality (ages 10–24 years) across 204 countries and territories by Ward et al., published in The Lancet in October 2021 (DOI `10.1016/s0140-6736(21)01546-4`, PMCID `PMC8576274`). The canonical anchor is the NCBI PMC JATS XML full text (`pmc_pmc8576274`), recorded with its SHA-256 digest in `source_snapshot.json`.

The study analyzes all-cause mortality from 1950 to 2019 and cause-specific mortality from 1980 to 2019 across ages 10–14, 15–19, and 20–24 years by sex, seven GBD super-regions, and Socio-demographic Index (SDI) using GBD 2019 posterior draw estimates and 95% uncertainty intervals (UIs).

## Audited Claims & Verbatim Quotes

Four deterministic checks were anchored to exact XML XPaths in `proof.json`. Table 1 (`tbl1`) reports 2019 global deaths and mortality rates per 100,000 population in people aged 10–24 years by sex and across all seven GBD super-regions: `Females Global 581 311 (531 162–634 825)`, rate `63·99 (58·47–69·88)`; `Males Global 909 678 (846 675–974 477)`, rate `95·41 (88·80–102·20)`. The Results section (`cesec70`) reports `around 1·49 million deaths in 2019 (95% UI 1·39–1·59)` within a population of `1·86 billion`, broken down into `692 000` (ages 20–24 years), `499 000` (ages 15–19 years), and `299 000` (ages 10–14 years), with `61·0%` of all deaths occurring in males (`910 000`).

## Deterministic Forensic Verification

All four kernel checks returned `REPRODUCED_CLEAN`:

1. `chk-t1-female-regional-shares` (`contingency`): All seven GBD super-region female death shares (`2.2%`, `3.4%`, `5.7%`, `6.7%`, `38.6%`, `11.7%`, `31.6%`) reproduce exactly at one decimal place against the Table 1 female global total of `581 311`.
2. `chk-t1-male-regional-shares` (`contingency`): All seven GBD super-region male death shares (`3.4%`, `5.3%`, `10.6%`, `8.1%`, `27.9%`, `17.3%`, `27.3%`) reproduce exactly at one decimal place against the Table 1 male global total of `909 678`.
3. `chk-results-male-share-global` (`contingency`): Global male (`909 678`) plus female (`581 311`) deaths sum to `1 490 989` (printed `1.49 million`), and `909 678 / 1 490 989 = 61.01%`, matching the printed `61.0%` male share in Results.
4. `chk-t1-female-global-ui` (`regression_consistency`): The Table 1 global female mortality rate (`63.99` per 100,000) lies strictly inside its printed 95% UI (`58.47` to `69.88`), as do all remaining 15 rows of Table 1.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across Table 1, summing the seven rounded GBD super-region death counts yields `581 310` for females (vs `581 311` global, a `1`-death rounding difference) and `909 677` for males (vs `909 678` global, also a `1`-death rounding difference). Printed super-region percentages sum to `99.9%` for both females (`2.2 + 3.4 + 5.7 + 6.7 + 38.6 + 11.7 + 31.6`) and males (`3.4 + 5.3 + 10.6 + 8.1 + 27.9 + 17.3 + 27.3`), consistent with standard one-decimal rounding. In Results, the three rounded age-band death totals (`692 000 + 499 000 + 299 000`) sum to `1 490 000` (`1.49 million`), matching `581 311 + 909 678 = 1 490 989` within significant-figure rounding.

## Falsification Checks & Alternative Explanations

We tested all 16 Table 1 rows (global plus seven super-regions for females and males) for UI containment and percentage-share accuracy. Every point estimate for both death counts and rates per 100,000 lies strictly inside its 95% UI, and all 14 super-region percentage shares match exact division by the global total to `0.1%`. The 1-death gap between the sum of rounded regional death counts and the rounded global total is an expected artifact of rounding posterior draw means independently to integers and was not flagged as an error. Likewise, 95% UIs in GBD 2019 are asymmetric posterior draw quantiles rather than Wald CIs.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers Table 1 mortality counts, regional percentage shares, sex composition, and 95% UI containment in the cached JATS XML. It does not inspect supplementary appendices (`appendix 1` and `appendix 2`), extract values from Figures 1–8, or re-run the underlying GBD 2019 mortality and YLL estimation models.
