# Audit Report: Middle East respiratory syndrome

- Work ID: `nutr-pmc7155742`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(19)33221-0`
- PMCID: `PMC7155742`
- Journal: The Lancet (2020)

## Target Work & Canonical Source Anchors

The target is a Lancet Seminar review article on Middle East respiratory syndrome (MERS) published in The Lancet (DOI 10.1016/s0140-6736(19)33221-0, PMCID PMC7155742). The canonical source anchor is the full JATS XML (`pmc_pmc7155742`), verified by SHA-256 against the live NCBI PMC E-utilities record in `source_snapshot.json`.

Although the Seminar is a narrative clinical and epidemiological review with no data tables and no primary clinical trial conducted by the authors, it reports multiple explicit epidemiological death counts and case-fatality percentages from WHO surveillance and published outbreak cohorts. Ongoing ClinicalTrials.gov identifiers mentioned in the review (`NCT02627378`, `NCT02845843`, `NCT03301090`) belong to external studies cited in passing and are not part of the authors' primary results.

## Audited Claims & Verbatim Quotes

Three sets of explicit count-and-percentage claims were audited: (1) the 2015 South Korean MERS outbreak overall case-fatality rate in Management outcomes and mortality rates (`cesec270`); (2) the three companion 2015 South Korean outbreak mortality fractions in the same sentence; and (3) the WHO global MERS-CoV mortality figure in Geographical distribution (`cesec40`) alongside the SARS global mortality figure in Introduction (`cesec10`).

The audited Korean outbreak sentence reads: `In the 2015 Korean outbreak, the case-fatality rate was 20·4% (39 of 186 patients died), the in-hospital mortality was 19·4% (36 of 186 patients), 7-day mortality (from symptom onset) was 3·8% (seven of 186), and 28-day mortality was 17·7% (33 of 186).` The WHO MERS sentence reads: `2499 laboratory-confirmed human cases of MERS-CoV infection, including 858 deaths (34·3% mortality) were reported from 27 countries in all continents`.

## Deterministic Forensic Verification

1. `chk-korea-2015-cfr` (`contingency`). Dividing `39` deaths by `186` cases gives `20.968%`, which rounds to `21.0%` at 1 decimal place and cannot round or truncate to the printed `20.4%`. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
2. `chk-korea-2015-companion-rates` (`contingency`). The three companion fractions in the same sentence—`36/186` (`19.35%` -> `19.4%`), `7/186` (`3.76%` -> `3.8%`), and `33/186` (`17.74%` -> `17.7%`)—all reproduce exactly at 1 decimal place. Verdict: `REPRODUCED_CLEAN`.
3. `chk-who-global-mers-sars-cfr` (`contingency`). Global WHO MERS mortality (`858/2499 = 34.33%` -> `34.3%`) and global SARS mortality (`774/8098 = 9.56%` -> `9.6%`) reproduce cleanly at 1 decimal place. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In the 2015 South Korean MERS outbreak of 186 confirmed cases, an earlier tally of `38` fatalities yields `38 / 186 = 20.430%` (`20.4%`), whereas the later reconciled tally of `39` fatalities yields `39 / 186 = 20.968%` (`21.0%`). Because all three companion rates in the same sentence (`19.4%`, `3.8%`, `17.7%`) use `186` as the exact denominator, the printed expression `20·4% (39 of 186 patients died)` combines the `39`-death numerator with the `38/186` percentage (`20.4%`), producing a 0.6-percentage-point arithmetic inconsistency.

## Falsification Checks & Alternative Explanations

We checked whether an alternative denominator could reconcile `39` deaths with `20.4%`. A numerator of `39` yields `20.4%` only if the denominator is `191` (`39/191 = 20.42%`), yet the sentence explicitly states `186` in all four clauses (`39 of 186`, `36 of 186`, `seven of 186`, `33 of 186`) and contains no exclusion note. Thus, a numerator/percentage pairing from two tally updates (38 vs 39 deaths out of 186) is the direct explanation.

## Limitations & Scope of Verdict

This audit verified the explicit numerator-denominator-percentage pairs printed in the Seminar prose. Because the article is a narrative review without primary data tables or statistical models, regression estimates, randomization checks, and clinical trial registry comparisons were not applicable. As summarized in `what_still_stands`, the Seminar's broader clinical and epidemiological synthesis and all other checked global and Korean mortality figures remain consistent.
