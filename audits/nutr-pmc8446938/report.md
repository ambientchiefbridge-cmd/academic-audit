# Audit Report: Worldwide trends in hypertension prevalence and progress in treatment and control from 1990 to 2019: a pooled analysis of 1201 population-representative studies with 104 million participants

- Work ID: `nutr-pmc8446938`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)01330-1`
- PMCID: `PMC8446938`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the 2021 NCD Risk Factor Collaboration (NCD-RisC) pooled analysis of hypertension prevalence, detection, treatment, and control from 1990 to 2019 across 200 countries and territories (DOI 10.1016/s0140-6736(21)01330-1, PMCID PMC8446938). The canonical anchor is the Europe PMC JATS XML full text (`pmc_pmc8446938`), recorded with its SHA-256 hash in `source_snapshot.json`.

The article contains zero JATS tables and six figures, reporting estimates derived from a Bayesian hierarchical model fitted via Markov chain Monte Carlo (MCMC) methods with 95% credible intervals (CrIs) and posterior probabilities. In line with forensic auditing guidelines for Bayesian hierarchical models, asymmetric 95% CrIs are not tested against frequentist log-Wald midpoint symmetry; instead, deterministic checks target printed study-level and country-level counts and percentages.

## Audited Claims & Verbatim Quotes

Two deterministic claims in the Results and Introduction were anchored verbatim in the JATS XML:

1. Study-level prior diagnosis availability: "We used 1201 studies carried out from 1990 to 2019 with data on 104 million participants aged 30-79 years. Of these, 986 (82·1%) studies also had information on previous diagnosis." (`.//sec[@id='cesec70']`).
2. Country-level data-source coverage across the 200 modelled countries and territories: "184 countries, covering 99% of the global population, had at least one data source ( figure 1 ), and 131 countries, covering 94% of the world's population, had two or more data sources." (`.//sec[@id='cesec70']`), linked to the scope statement "for 200 countries and territories" (`.//sec[@id='cesec10']`).

## Deterministic Forensic Verification

Two checks were executed using the `contingency` kernel:

1. `chk-studies-diagnosis-availability`: Treating the 1201 pooled studies as a binary partition between 986 studies with prior-diagnosis information and 215 without yields a row sum of 1201. The exact proportion 986/1201 is 82.0983%, which rounds cleanly to the printed 82.1% at one decimal place. Verdict: REPRODUCED_CLEAN.
2. `chk-country-data-source-partition`: Across the 200 modelled countries and territories, 131 countries had two or more data sources, 53 had exactly one data source (131 + 53 = 184 with at least one source), and 16 had zero data sources, yielding a valid non-negative integer partition summing to 200. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For `986/1201`, 1201 is tight enough that adjacent numerators (985/1201 = 82.015% and 987/1201 = 82.182%) fall outside the `[82.05%, 82.15%]` rounding interval for 82.1%, confirming exact integer consistency. For global absolute counts, the Results report 331 million women and 317 million men with hypertension in 1990 (total 648 million) rising to 626 million women and 652 million men in 2019 (total 1278 million, a 1.97-fold increase consistent with the text statement "doubled"), and "over 1 billion people with hypertension (82% of all people with hypertension in the world) lived in low-income and middle-income regions" (0.82 * 1278 million = 1.048 billion, consistent with "over 1 billion").

## Falsification Checks & Alternative Explanations

We checked whether any printed treatment-cascade percentages or Bayesian credible intervals showed impossible bounds or internal contradictions. Globally in 2019, women had 41% unaware (59% diagnosed), 47% treated, and 23% controlled (23/47 = 48.9%, consistent with "Less than half of those treated had achieved hypertension control"); men had 51% unaware (49% diagnosed), 38% treated, and 18% controlled (18/38 = 47.4%, also less than half). Because all intervals are explicitly disclosed as Bayesian 95% CrIs from MCMC posterior draws, asymmetry relative to normal-approximation Wald bounds is expected and does not indicate an arithmetic defect.

## Limitations & Scope of Verdict

This REPRODUCED_CLEAN verdict covers the verified study counts, country data-source partitions, and internal consistency of printed global aggregates in the JATS XML. Primary survey microdata, country-level numerical estimates in the supplementary appendix (pp 33-46), and external Stan/MCMC model code hosted on the NCD-RisC website were not fetched or re-executed.
