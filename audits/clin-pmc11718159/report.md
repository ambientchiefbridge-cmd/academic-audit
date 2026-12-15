# Audit Report: Feasibility, safety, and impact of the RTS,S/AS01E malaria vaccine when implemented through national immunisation programmes: evaluation of cluster-randomised introduction of the vaccine in Ghana, Kenya, and Malawi

- Work ID: `clin-pmc11718159`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(24)00004-7`
- PMCID: `PMC11718159`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the 24-month evaluation of cluster-randomised introduction of the RTS,S/AS01E malaria vaccine across 158 clusters in Ghana, Kenya, and Malawi published in The Lancet (DOI `10.1016/s0140-6736(24)00004-7`), audited under the clinical-trials track. Canonical source anchors are the Europe PMC JATS full-text XML (`pmc_pmc11718159`) and ClinicalTrials.gov record `NCT03806465` (`ctgov_nct03806465`), with SHA-256 digests recorded in `source_snapshot.json`. By April 30, 2021, 652 673 children had received at least one dose, 29 356 children aged 1–59 months were included in sentinel hospital surveillance analyses, and 13 198 non-injury deaths (4748 eligible, 8450 non-eligible) were recorded in mortality surveillance.

## Audited Claims & Verbatim Quotes

Five claims were anchored verbatim in the canonical XML: (1) safety IRR for probable or confirmed meningitis, `"0·63 (95% CI 0·22–1·79; figure 3 )"`; (2) impact IRR for hospital admissions with severe malaria among RTS,S-3-eligible children, `"IRR 0·68 [95% CI 0·49–0·95]"`; (3) relative mortality ratio comparing girls versus boys, `"1·03 (0·88–1·21, p=0·71"`; (4) mortality surveillance death counts by eligibility and sex, `"4748 deaths (excluding those due to injury) in children eligible for RTS,S-1: 2386 from implementation areas (1220 girls and 1166 boys) and 2362 from comparison areas (1265 girls and 1097 boys"`; and (5) registration alignment with `"NCT03806465"`.

## Deterministic Forensic Verification

1. `chk-irr-meningitis` (`table_ratio_and_subgroup`): For probable or confirmed meningitis in RTS,S-1-eligible children, the geometric midpoint of `0.22` and `1.79` is `0.628`, matching the reported IRR `0·63` within two-decimal rounding. Verdict: `REPRODUCED_CLEAN`.
2. `chk-irr-severe-malaria` (`table_ratio_and_subgroup`): For hospital admissions with severe malaria in RTS,S-3-eligible children (`427` vs `697`), the geometric midpoint of `0.49` and `0.95` is `0.682`, matching the reported IRR `0·68`. Verdict: `REPRODUCED_CLEAN`.
3. `chk-irr-relative-mortality` (`table_ratio_and_subgroup`): For the girls-to-boys relative mortality ratio (`1·03`, 95% CI `0·88–1·21`, `p=0·71`), the geometric midpoint is `1.032` and the implied Wald p value (`0.715`) matches `0.71`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-mortality-sex-counts` (`contingency`): Eligible-age non-injury death counts sum cleanly (`1220 + 1166 = 2386` in implementation areas; `1265 + 1097 = 2362` in comparison areas; total `4748`). Verdict: `REPRODUCED_CLEAN`.
5. `chk-registry-nct03806465` (`registry_diff`): Record `NCT03806465` (registered as `OBSERVATIONAL`) was submitted on 2018-12-14, 73 days before the 2019-02-25 start date. Registered primary endpoints match the evaluation's mortality, meningitis, cerebral malaria, and coverage outcomes, and hospital surveillance analyzed N (`29 356`) aligns with registry enrollment (`30 124`; ratio `0.9745`). Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Ten additional printed IRRs in the Results section (cerebral malaria `1·03 [0·61–1·74]`, cerebral malaria excluding unknown meningitis status `0·82 [0·39–1·72]`, overall mortality ratio `0·93 [0·84–1·02]`, girls `0·95 [0·85–1·07]`, boys `0·91 [0·80–1·04]`, all-cause admissions `0·91 [0·80–1·03]`, positive malaria test admissions `0·78 [0·66–0·94]`, 3-dose mortality `0·91 [0·82–1·00]`, and tracer conditions `1·04 [0·93–1·17]` and `1·04 [0·92–1·17]`) were also checked via log-scale CI midpoint symmetry, and every one passed cleanly (`asymmetry_z <= 0.11`). Vaccine dose sums across Ghana, Kenya, and Malawi (`652 673` first dose, `494 745` third dose, `79 523` fourth dose) and non-eligible deaths (`2304 + 2115 + 2149 + 1882 = 8450`; `4748 + 8450 = 13 198`) all sum identically.

## Falsification Checks & Alternative Explanations

In the severe malaria subset analysis excluding cases of unknown meningitis status (`333` implementation vs `557` comparison), the Results text prints `IRR 0·63 [44–0·91]`, omitting the leading `0·` on the lower bound (`0·44`). Because `sqrt(0.44 * 0.91) = 0.633` matches both the printed `0·63` and the stated `37%` reduction, this is recorded as a minor typographical omission in the JATS XML rather than an analytical inconsistency.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict applies to the verified IRRs, 95% CIs, mortality surveillance counts, Table 1 cluster totals, and `NCT03806465` registry alignment in the canonical JATS XML. Country-specific strata in the supplementary appendix and individual household survey datasets were outside this bundle's source snapshot.
