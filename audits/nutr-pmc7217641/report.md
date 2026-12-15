# Audit Report: Estimating excess 1-year mortality associated with the COVID-19 pandemic according to underlying conditions and age: a population-based cohort study

- Work ID: `nutr-pmc7217641`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)30854-0`
- PMCID: `PMC7217641`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper is Banerjee et al. (2020) in *The Lancet* (DOI `10.1016/s0140-6736(20)30854-0`, PMCID `PMC7217641`), a population-based cohort study using linked English primary care, hospital, and mortality records (HDR UK–CALIBER) from 1997 to 2017 to estimate baseline 1-year mortality by age and underlying conditions and project 1-year excess COVID-19 mortality across suppression, mitigation, and unmitigated scenarios. The canonical source anchors are the JATS XML full text (`pmc_pmc7217641`, SHA-256 `800d553c9220259e9fe9358bc0abab6ada0060509e08dc257816d399f7ddd628`) and canonical OpenAlex snapshots for two foundational CALIBER phenotype references (`oa_bib14_caliber` and `oa_bib15_chronmap`), all recorded in `source_snapshot.json`.

The JATS XML contains one table (`tbl1`) and four figures. No figure image was digitized, and all checked figures come from the Results narrative, Table 1, and reference list.

## Audited Claims & Verbatim Quotes

Four claims were extracted verbatim from the Results section (`cesec80`) and reference list (`bib14` and `bib15`):

1. Cohort sex composition (`cesec80`): `We included 3 862 012 individuals aged 30 years or older. 1 957 935 (50·7%) were women and 1 904 077 (49·3%) were men`.
2. Cohort age composition (`cesec80`): `3 331 280 (86·3%) were aged 70 years or younger (mean age 43·5 years [SD 11·7] in both sexes) and 530 732 (13·7%) were older than 70 y[ears]`.
3. Reference 14 (`bib14`): `Denaxas S Gonzalez-Izquierdo A Direk K UK phenomics platform for developing and validating electronic health record phenotypes: CALIBER J Am Med Inform Assoc 26 2019 1545 1559 31329239 10.1093/jamia/ocz105 PMC6857510`.
4. Reference 15 (`bib15`): `Kuan V Denaxas S Gonzalez-Izquierdo A A chronological map of 308 physical and mental health conditions from 4 million individuals in the English National Health Service Lancet Digital Health 1 2019 e63 e77 10.1016/S2589-7500(19)30012-3 PMC6798263`.

## Deterministic Forensic Verification

1. `chk-cohort-sex` (`contingency`): `1 957 935 + 1 904 077` sums exactly to `3 862 012`, and the exact percentages (`50.697%` and `49.303%`) reproduce `50.7%` and `49.3%` at one decimal place. Verdict: `REPRODUCED_CLEAN`.
2. `chk-cohort-age` (`contingency`): `3 331 280 + 530 732` sums exactly to `3 862 012`, and the exact percentages (`86.258%` and `13.742%`) reproduce `86.3%` and `13.7%` at one decimal place. Verdict: `REPRODUCED_CLEAN`.
3. `chk-ref-bib14-caliber` (`citation_forensics`): DOI `10.1093/jamia/ocz105` resolves in OpenAlex to Denaxas et al. (2019) with matching author surnames and title. Verdict: `REPRODUCED_CLEAN`.
4. `chk-ref-bib15-chronmap` (`citation_forensics`): DOI `10.1016/S2589-7500(19)30012-3` resolves in OpenAlex to Kuan et al. (2019) with matching author surnames and title. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

We also recomputed the cross-country baseline projections in Table 1 (`tbl1`) and the UK scenario excess-death projections in Results (`cesec80`). Applying Table 1's footnote parameters (`63.25%` older than 30 years, `13.74%` older than 70 years, `6.32%` aged `<=70` years with an underlying condition, `20.06%` total high-risk, and `4.46%` 1-year high-risk mortality) reproduces every printed population count and baseline death count across all eight countries (for example, UK `66.44M * 0.6325 * 0.2006 * 0.0446 = 375 972` vs printed `376 001` before rounding of percentages). In the Results text, all twelve UK excess-death projections across full suppression (`0.001%`), partial suppression (`1%`), mitigation (`10%`), and do-nothing (`80%`) scenarios at relative risks `1.5`, `2.0`, and `3.0` (`2`, `4`, `7`; `1837`, `3675`, `7350`; `18 374`, `36 749`, `73 498`; `146 996`, `293 991`, `587 982`) scale linearly from a common age-stratified UK baseline of `367 489` annual deaths (`367 489 * 0.10 * 0.5 = 18 374.45`).

## Falsification Checks & Alternative Explanations

We examined the `2.3%` difference between Table 1's UK baseline high-risk deaths (`376 001`) and the implied baseline behind the Results excess-death scenarios (`367 489`). Methods explain that scenario excess deaths were summed across 5-year age bands and condition-count cells using Kaplan-Meier cell estimates, whereas Table 1 applies a uniform aggregate high-risk percentage (`20.06%`) and mortality rate (`4.46%`) across all countries; thus both sets of calculations are internally consistent.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers the cohort demographic counts, OpenAlex resolution of the two CALIBER phenotype citations, and arithmetic scaling of the published table and scenario projections. Individual-level primary and secondary care CALIBER records and the online risk-calculator code were not part of the canonical JATS XML snapshot.
