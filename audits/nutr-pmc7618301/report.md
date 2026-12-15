# Audit Report: A multifaceted intervention to improve diagnosis and early management of hospitalised patients with suspected acute brain infections in Brazil, India, and Malawi: an international multicentre intervention study

- Work ID: `nutr-pmc7618301`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(25)00263-6`
- PMCID: `PMC7618301`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is an international multicentre before-versus-after intervention study conducted at 13 hospitals across four study centres in Brazil, India (Bangalore and Vellore), and Malawi (DOI 10.1016/s0140-6736(25)00263-6). The canonical anchors recorded in `source_snapshot.json` are the JATS XML full text (`pmc_pmc7618301`) and the ClinicalTrials.gov record NCT04190303 (`ctgov_nct04190303`). Between Jan 5, 2021, and Nov 30, 2022, 10 462 patients were screened, 2233 were enrolled (1376 pre-intervention and 857 post-intervention), and 2154 patients (96%) had primary outcome assessment (1330 pre-intervention and 824 post-intervention).

## Audited Claims & Verbatim Quotes

Five claims were extracted for deterministic audit: (1) Table 1 baseline HIV infection fractions and percentages in Malawi, reading `65/191 (31%)` pre-intervention and `45/94 (45%)` post-intervention; (2) the Summary and Results demographic statement reading `with 1276 (59%) being adults aged 16 years or older and 888 (41%) children aged between 29 days and 15 years`; (3) the Table 2 overall syndromic diagnosis adjusted odds ratio (`1·81 [1·40-2·34]`); (4) the Table 2 overall microbiological diagnosis adjusted odds ratio (`1·46 [1·18-1·79]`, `p=0·00040`); and (5) trial registration `NCT04190303`.

## Deterministic Forensic Verification

![Mechanism diagram](diagrams/mechanism.svg)

1. `chk-t1-hiv-pct-mismatch` (`contingency`): CONFIRMED (`CONTINGENCY_MARGIN_IMPOSSIBILITY`). In Table 1 (`HIV infection*`), the printed fractions `65/191 (31%)` and `45/94 (45%)` fail arithmetic verification against the printed non-missing denominators: `65/191 = 34.03%` (rounds to 34%, not 31%) and `45/94 = 47.87%` (rounds to 48%, not 45%). In the same row, `113/1295 (8%)` equals `8.73%` (9%, not 8%).
2. `chk-prose-age-overcount` (`contingency`): CONFIRMED (`CONTINGENCY_MARGIN_IMPOSSIBILITY`). Both the Summary and Results state 1276 adults and 888 children within the 2154-patient cohort (`2154 patients (96%) had assessment of the primary outcome`). Summing `1276 + 888` gives `2164`, exceeding 2154 by 10 patients. In Table 1, age groups sum to `521 + 367 = 888` children and `809 + 457 = 1266` adults (`1266 + 888 = 2154`).
3. `chk-t2-syndromic-aor` (`table_ratio_and_subgroup`): REPRODUCED_CLEAN. The geometric midpoint of `(1.40, 2.34)` is `1.810`, matching the printed aOR `1.81`.
4. `chk-t2-micro-aor` (`table_ratio_and_subgroup`): REPRODUCED_CLEAN. The geometric midpoint of `(1.18, 1.79)` is `1.453`, within rounding bounds of `1.46`, and the implied Wald p value agrees with `p=0.00040`.
5. `chk-registry-nct04190303` (`registry_diff`): REPRODUCED_CLEAN. NCT04190303 registered both coprimary outcomes (`Microbiological diagnosis` and `Syndromic diagnosis`), submitted on 2019-12-01 (444 days before the 2021-02-17 start date), and recorded actual enrollment of 2233 against 2154 analyzed (96.46%).

## Counterfactual Mechanism & Sensitivity Analysis

The Table 1 HIV percentage discrepancies follow a consistent denominator swap: dividing 65 by the total Malawi pre-intervention sample (`209`, which includes 18 missing HIV values) gives `31.10%` (31%), dividing 45 by the total Malawi post-intervention sample (`100`, including 6 missing values) gives `45.00%` (45%), and dividing 113 by `1330` gives `8.50%` (8%). However, the authors did not apply that full-cohort denominator convention uniformly across Table 1: in `Duration of illness` for Malawi post-intervention, `73/99 (74%)` uses the non-missing denominator `99` (`73.74% -> 74%`) rather than `100` (`73.0%`). For the prose age count, replacing 1276 with the Table 1 adult sum of 1266 restores exact conservation (`1266 + 888 = 2154`, `58.77%` vs `41.23%`).

## Falsification Checks & Alternative Explanations

Missing-data footnotes in Table 1 (`* 60 patients (3%) had a missing value for HIV infection`) account for the difference between `191` and `209` and between `94` and `100`, explaining how the percentages arose mechanically, but the printed cell literally pairs `65/191` with `31%` and `45/94` with `45%`. Similarly, `PMC7618301_fullText.xml` contains minor OCR substitutions (`n=38O`, `18/227` for `18/277`), yet `65/191`, `45/94`, `113/1295`, and `1276` appear cleanly and consistently across Summary, Results, and Table 1 row sums (`378+449+277+191=1295`, `368+246+91+94=799`).

## Limitations & Scope of Verdict

This audit does not re-estimate multivariable logistic regression or interrupted time series models from individual patient records, which are not included in the JATS XML. All primary and secondary outcome odds ratios, hazard ratios, and confidence intervals reported in Tables 2 and 3, along with trial registration in NCT04190303, remain arithmetically consistent and unaffected by the Table 1 baseline denominator and prose count errors.
