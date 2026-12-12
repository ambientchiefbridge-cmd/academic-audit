# Audit Report: Intermittent calorie restriction alters T cell subsets and metabolic markers in people with multiple sclerosis.

- Work ID: `clin-pmc9283513`
- Track: `clinical-trials`
- DOI: `10.1016/j.ebiom.2022.104124`
- PMCID: `PMC9283513`
- Journal: EBioMedicine

## Target Work & Canonical Source Anchors

- `pmc_pmc9283513` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9283513&retmode=xml` (SHA-256: `51afe4d1adf092cf8f1a21972f9ba7701f28cff528f88a55cd7960c08aec5729`)
- `ctgov_nct02647502` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02647502` (SHA-256: `365b19292ae46dd38c2765730860eb5902282359f09a5e9fb32ee38e6b4fffd0`)

The target is a 2022 article on a randomised feeding study with three arms (intermittent calorie restriction, daily calorie restriction, and control) in 36 people with relapsing-remitting multiple sclerosis over 8 weeks. The article's baseline Table 1 prints 12 participants per arm. The registry record lists enrollment of 36 with type ACTUAL, randomised allocation, parallel assignment, and single masking of the outcomes assessor. The precheck found two tables, three figures, six supplement entries, and 38 reference DOIs. The figures, supplements, and the registry results section were not read. The reference-integrity check was not run.

## Audited Claims & Verbatim Quotes

The audit used the baseline Table 1 (locator `.//table-wrap[@id='tbl0001']`), which prints counts and percentages for relapse in the previous 12 months, disease-modifying therapy, sex, race, and ethnicity by arm. The methods sentence used as the falsification quote is from the abstract: "Participants were randomised to 1 of 3 diets" (locator `.//abstract`). Both locators were produced with `desk.py quote`. The printed relapse row reads "5 (41.2)", "6 (50.0%)", and "5 (41.2)" across the three arms.

## Deterministic Forensic Verification

Two checks were counted, both of type `contingency`. Each uses the printed arm size of 12 as the denominator for every printed percentage. For the sex check, the table holds the printed male counts (2, 2, 3) and derived female counts (10, 10, 9), which are the arm size minus the male count. The derived female counts are not printed. The kernel verdict for each check was REPRODUCED_CLEAN, with no anomalies.

Disease-modifying therapy (`chk-1`): nine printed percentages were checked against counts out of 12 (glatiramer acetate, interferon beta, and none, by arm). All nine reproduce at one decimal place. The printed arm totals (12, 12, 12) and the stated total of 36 are consistent with the table.

Sex, race, and ethnicity (`chk-2`): nine printed percentages (males, self-reported Black race, and Hispanic/Latino, by arm) were checked against counts out of 12. All nine reproduce at one decimal place.

The kernel's uncorrected chi-square p values for the two tables are 0.567 and 0.837. These are derived from the counts, not printed in the paper, and no p value was compared.

Not counted: the relapse row. The printed count of 5 out of 12 gives 41.67 percent, which rounds to 41.7, not 41.2. The kernel returned CONTINGENCY_MARGIN_IMPOSSIBILITY, because no whole-number denominator gives 41.2 percent from a count of 5 (the search covered denominators up to 5000). The printed 50.0 percent for the daily arm (6 of 12) reproduces. A different count and denominator that gives 41.2 percent is 7 of 17, which gives 41.18 percent. A one-digit transcription error from 41.7 to 41.2 is a plausible benign explanation that the source XML cannot exclude. For that reason the discrepancy is reported here and is not counted as a finding. It is flagged for reviewer judgement.

Other derived consistency checks, not counted: the mean of the three printed arm ages is 37.44, consistent with the text's 37.4 years. The printed 81 percent female is consistent with 29 of 36 (80.6 percent).

Registry comparison, not counted: the registry enrollment (36) and randomised design match the paper. The registry's only primary outcome is adverse events, while the paper says its primary outcomes were "safety and feasibility." Feasibility does not appear among the registry's primary outcomes. This is recorded as an observation only, because the paper states the primary results were previously reported.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the chain used in the two counted checks: arm size of 12, printed count, exact percentage, and comparison with the printed value at one decimal place. For the relapse row, the same chain gives 5 divided by 12, which is 41.67 percent. The value that reproduces the printed relapse count and arm size is therefore 41.7 percent at one decimal place, not 41.2. The alternative count and denominator (7 of 17) is reported only as an arithmetic example, not as an inference about the study. The counted checks have no sensitivity to rounding at one decimal place, because every counted percentage is a whole-number fraction of 12 or 36 that rounds to the printed value. No other counterfactual is required for the verdict.

## Falsification Checks & Alternative Explanations

The first alternative for the relapse discrepancy is a typo in the printed count or percentage. This cannot be excluded from the XML, so the discrepancy is not counted. The second alternative is a different denominator for the relapse item, for example participants with available relapse history. No whole-number denominator reproduces 41.2 from a count of 5, so this alternative does not explain the printed pair by itself. The third alternative is that the table was built from a different arm size. The printed N row (12, 12, 12) and the stated total of 36 are consistent with the counted checks, which argues against that alternative for the counted rows.

The methods quote ("Participants were randomised to 1 of 3 diets") was confirmed against the cached JATS abstract.

## Limitations & Scope of Verdict

The verdict covers the disease-modifying therapy and sex, race, and ethnicity percentages in Table 1. It does not cover the age, EDSS, or disease-duration rows, the Table 2 changes and CIs, the adipokine and metabolomic results, the immune-cell FDR results, the figures, or the six supplement entries, which were not accessed. Recomputation of the continuous-variable rows was not counted because those rows do not support a deterministic count-based test. The relapse discrepancy and the registry primary-outcome wording are unresolved and are flagged for reviewer judgement. The reference-integrity check was not run. The verdict is limited to internal arithmetic consistency of the baseline counts and percentages. It does not assess the trial design, analysis, or the interpretation of results.
