# Audit Report: Modern contraceptive use, unmet need, and demand satisfied among women of reproductive age who are married or in a union in the focus countries of the Family Planning 2020 initiative: a systematic analysis using the Family Planning Estimation Tool

- Work ID: `nutr-pmc5854461`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(17)33104-5`
- PMCID: `PMC5854461`
- Journal: The Lancet (2018)

## Target Work & Canonical Source Anchors

The target paper is a 2018 systematic Bayesian hierarchical modelling analysis in The Lancet (DOI 10.1016/s0140-6736(17)33104-5) assessing modern contraceptive prevalence rate (mCPR), unmet need, and demand satisfied from 2012 to 2017 across 68 of 69 Family Planning 2020 (FP2020) focus countries using the Family Planning Estimation Tool (FPET). The canonical anchor is the Europe PMC JATS full-text XML (`pmc_pmc5854461`), recorded with its SHA-256 hash in `source_snapshot.json`.

## Audited Claims & Verbatim Quotes

Three deterministic checks verify the Table 3 counterfactual commitment breakdown, the Table 3 attainment-probability strata, and the 68-country post-2012 data coverage split. In the Results (`cesec90`), the text states: "The counterfactual analysis is presented for the 47 countries with data after 2012, 33 of which have made commitments to FP2020 ( appendix p 5 ). The distribution of FP2020 commitment countries versus non-commitment countries shown in figure 4 shows that overall, 27 (57%) countries had levels of mCPR greater than or equal to pre-FP2020 expectations (ie, in 2012 the probability that they would reach current levels of mCPR was ≤50%), including 20 (61%) of the commitment countries in the analysis. The distribution also shows that 12 (26%) countries reached levels of mCPR that had less than or equal to 25% probability of attainment pre-FP2020. Conversely, only two (4%) dropped to levels of mCPR that had greater than 75% probability of attainment pre-FP2020." All verbatim quotes are stored in `proof.json`.

## Deterministic Forensic Verification

One check returned `CONTINGENCY_MARGIN_IMPOSSIBILITY`, and two returned `REPRODUCED_CLEAN`.

1. `chk-t3-fp2020-commitment-mismatch` (`contingency` -> `CONTINGENCY_MARGIN_IMPOSSIBILITY`). Tabulating all 47 country rows in Table 3 (`tbl3`) by `Country commitment to FP2020` (`Yes` vs `No`) and `Attainment probability` (`<=50%` vs `>50%`) yields 20 `Yes` and 7 `No` at `<=50%` (27 total), and 12 `Yes` and 8 `No` at `>50%` (20 total). Thus Table 3 prints **32 `Yes`** and **15 `No`** rows, contradicting the Results text statement of **33** commitment countries (leaving 14 non-commitment countries). In the text, `20 / 33 = 60.61%` rounds to the printed `61%`, whereas Table 3's 32 `Yes` rows yield `20 / 32 = 62.50%` (which rounds to `63%` or `62%`, not `61%`).
2. `chk-t3-attainment-strata` (`contingency` -> `REPRODUCED_CLEAN`). Table 3 lists 12 countries in the `<=25%` stratum (`12/47 = 25.53% -> 26%`), 33 in `26-74%`, and 2 in `>=75%` (`2/47 = 4.26% -> 4%`), summing to 47.
3. `chk-fp2020-data-coverage-68` (`contingency` -> `REPRODUCED_CLEAN`). The 47 countries with data after 2012 and the 21 countries lacking data after 2012 noted in the Discussion sum exactly to 68.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across all 68 countries in Table 1, the deterministic identity linking mCPR and unmet need to demand satisfied, `100 * mCPR / (mCPR + unmet need)`, matches the printed demand satisfied within 0.54 percentage points (maximum gap 0.54 pp for Solomon Islands; all others <= 0.30 pp), consistent with taking posterior medians separately across MCMC draws. All posterior `95% UI` bounds in Tables 1 and 2 are Bayesian hierarchical credible intervals and were not subjected to frequentist log-ratio symmetry checks.

## Falsification Checks & Alternative Explanations

Two additional checks were performed on Table 2 and Table 3. First, in Table 2, 46 country rows carry the `*` footnote ("Country with survey or service statistics data available after 2012"), whereas Table 3 lists 47 countries with post-2012 data. Cross-matching row names shows that **Yemen** (`Year of most recent data = 2013` in Table 3) lacks the `*` marker in Table 2. Including Yemen reconciles the Results counts of 44 post-2012 countries with increased mCPR and demand satisfied (`43 + 1`) and 37 with reduced unmet need (`36 + 1`). Second, for the Table 3 commitment discrepancy (`32 Yes` vs `33`), Table 3's `<=50%` rows already contain `20 Yes` and `7 No`, matching the text's `20` commitment countries at `<=50%`; therefore the one mislabelled `No` row (a commitment country printed as `No` in Table 3 while counted among the 33 commitment countries in appendix p 5 and the Results text) lies among the 8 `No` rows with attainment probability `>50%`.

## Limitations & Scope of Verdict

This `FINDING_CONFIRMED` verdict applies strictly to the one-country mismatch between Table 3's `Country commitment to FP2020` column (32 `Yes` / 15 `No`) and the Results text (33 commitment countries; `20/33 = 61%`). What still stands: all 68 Bayesian FPET country indicator estimates in Table 1, the 47-country attainment-probability rankings in Table 3, the regional and overall aggregate trends, and the paper's substantive conclusions on FP2020 progress remain unaffected. Appendix p 5 and individual survey microdata were not part of this audit.
