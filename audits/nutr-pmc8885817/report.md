# Audit Report: Global, regional, and national prevalence estimates of physical or sexual, or both, intimate partner violence against women in 2018

- Work ID: `nutr-pmc8885817`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)02664-7`
- PMCID: `PMC8885817`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the WHO global prevalence study of physical and sexual intimate partner violence (IPV) against women in 2018, published in The Lancet (DOI `10.1016/s0140-6736(21)02664-7`, PMCID `PMC8885817`). The canonical anchor is the PubMed Central JATS full-text XML (`pmc_pmc8885817`), hashed in `source_snapshot.json`. No ClinicalTrials.gov trial identifier applies because this is a systematic review and Bayesian meta-regression of population-based surveys from 2000 to 2018.

The JATS XML contains four tables (`tbl1` through `tbl4`) and four figures. No figure image was digitized; all audited quantities were extracted directly from `tbl2`, `tbl3`, `tbl4`, and the Results prose. Bayesian uncertainty intervals (UIs) in `tbl3` and `tbl4` are integer-rounded percentages.

## Audited Claims & Verbatim Quotes

Four sets of claims were extracted and verified against the JATS XML:

1. Table 2 (`tbl2`) distribution of included studies across four time periods (`2000–04`, `2005–09`, `2010–14`, `2015–18`): `53/307 (17%)`, `67/307 (22%)`, `115/307 (37%)`, and `72/307 (23%)` for lifetime IPV; `65/332 (20%)`, `67/332 (20%)`, `119/332 (36%)`, and `81/332 (24%)` for past-year IPV.
2. Table 2 (`tbl2`) nationally representative study counts: `260/307 (85%)` for lifetime IPV and `292/332 (88%)` for past-year IPV.
3. Table 3 (`tbl3`) global lifetime IPV prevalence among ever-partnered women aged 15–49 years: `27% (23-31%)`.
4. Table 3 (`tbl3`) global past-year IPV prevalence among ever-partnered women aged 15–49 years: `13% (10-16%)`.

## Deterministic Forensic Verification

Four deterministic checks were run with the repository kernel:

1. `chk-t2-studies-by-period` (`contingency`): Verifies that the four period counts sum exactly to `307` for lifetime IPV and `332` for past-year IPV, and that all eight integer-rounded percentages (`17`, `22`, `37`, `23`, `20`, `20`, `36`, `24`) reproduce at zero decimals. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t2-nat-rep` (`contingency`): Verifies `260/307 = 84.69%` (`85%`) and `292/332 = 87.95%` (`88%`) at zero decimals. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t3-global-lifetime-15-49` (`regression_consistency`): Verifies `27%` inside `[23%, 31%]`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t3-global-pastyear-15-49` (`regression_consistency`): Verifies `13%` inside `[10%, 16%]`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All remaining Table 2 proportions (`n/N` and integer-rounded percentages across all 19 rows) and all Table 3 and Table 4 Bayesian prevalence estimates and uncertainty intervals were also checked programmatically. Every `n/N` percentage in Table 2 matched integer rounding within `0.5` percentage points, and every point estimate in Tables 3 and 4 lay strictly inside its printed 95% UI. Results prose study-exclusion totals also reconciled (`359 - 2 - 23 - 27 = 307` lifetime studies; `392 - 2 - 29 - 29 = 332` past-year studies), and country counts summed exactly (`77 + 41 + 16 + 20 = 154` and `81 + 33 + 19 + 26 = 159`).

## Falsification Checks & Alternative Explanations

In Table 2, the period percentages for lifetime IPV (`17% + 22% + 37% + 23% = 99%`) sum to `99%` rather than `100%` solely because of standard integer rounding (`53/307=17.26%`, `67/307=21.82%`, `115/307=37.46%`, `72/307=23.45%`), where all four fractions round down (`0.26 + 0.18?` wait: `0.26 + 0.82?` actually `0.26 - 0.18 + 0.46 + 0.45 = 0.99`, wait: each rounded value is `17, 22, 37, 23` -> `53/307=17.26` down by 0.26, `67/307=21.82` up by 0.18, `115/307=37.46` down by 0.46, `72/307=23.45` down by 0.45 -> sum 99). Because every individual percentage matches exact rounding to the nearest integer, this is expected rounding behaviour rather than an arithmetic discrepancy.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers the Table 2 systematic-review sample totals and proportions, the Results study-exclusion flow arithmetic, and interval containment for the Tables 3 and 4 Bayesian estimates. Online appendix country tables (pp 6–10) and the external GitHub modeling repository (`pop-health-mod/vawstats-release`) were not re-executed as part of this audit.
