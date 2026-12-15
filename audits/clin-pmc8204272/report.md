# Audit Report: Triple artemisinin-based combination therapies versus artemisinin-based combination therapies for uncomplicated Plasmodium falciparum malaria (TRACII)

- Work ID: `clin-pmc8204272`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(20)30552-3`
- PMCID: `PMC8204272`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper reports the TRACII multicentre open-label randomised controlled trial evaluating two triple artemisinin-based combination therapies (dihydroartemisinin-piperaquine plus mefloquine and artemether-lumefantrine plus amodiaquine) versus standard ACTs across 18 hospitals and clinics in eight countries. Canonical sources anchored in `source_snapshot.json` are the PubMed Central JATS XML (`pmc_pmc8204272`) and the primary ClinicalTrials.gov record NCT02453308 (`ctgov_nct02453308`).

Between Aug 7, 2015, and Feb 8, 2018, 1100 patients were randomly assigned across five treatment groups: dihydroartemisinin-piperaquine (n=183), dihydroartemisinin-piperaquine plus mefloquine (n=269), artesunate-mefloquine (n=73), artemether-lumefantrine (n=289), and artemether-lumefantrine plus amodiaquine (n=286). Four tables appear in the JATS XML (Tables 1 through 4). A footnote in the article notes that an online correction appeared on March 30, 2020; all quoted values here come from the cached corrected JATS XML.

## Audited Claims & Verbatim Quotes

Seven deterministic checks examine safety percentages in Table 4, pooled day-42 PCR-corrected efficacy in Tables 2 and 3, baseline sex proportions in Table 1, an adverse-event incidence rate ratio in Results, and registration alignment with NCT02453308. Verbatim locators in `proof.json` anchor Table 4 Grade 3-4 anaemia ("5/159 (1·4%)"), Table 4 Grade 3-4 leucocytopenia ("0/160 (0·6%)"), Table 2 overall efficacy ("109/183 (60%; 52 to 67) 191/198 (97%; 93 to 99)"), Table 1 sex ("Male 151 (83%) ... Female 32 (18%)"), Table 3 total efficacy ("279/289 (97%; 94 to 98) 281/286 (98%; 96 to 99)"), the adverse-event incidence rate ratio ("incidence rate ratio 1·3, 95% CI 1·0-1·6"), and registration ("NCT02453308").

## Deterministic Forensic Verification

1. `chk-t4-anaemia-dhappq` (contingency). In Table 4 under Grade 3-4 anaemia (haemoglobin) for dihydroartemisinin-piperaquine, the cell prints 5/159 (1.4%). Exact computation gives 5/159 = 3.1447% (3.1% at one decimal), a 1.74 percentage point shortfall. Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
2. `chk-t4-leucocytopenia-alaq` (contingency). In Table 4 under Grade 3-4 leucocytopenia for artemether-lumefantrine plus amodiaquine, the cell prints 0/160 (0.6%). Zero events out of 160 patients is 0.0%, whereas 0.6% matches 1/160 (0.625%) in the Grade 1-2 row directly above. Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
3. `chk-t2-overall-dhappq-tact` (contingency). In Table 2 Total Overall (n=381), dihydroartemisinin-piperaquine plus mefloquine prints 191/198 (97%; 93 to 99). Exact calculation gives 191/198 = 96.4646%, which rounds to 96%. The printed two-sided Fisher exact p (<0.0001) reproduces cleanly (exact p = 3.20e-20). Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
4. `chk-t1-sex-dhappq` (contingency). In Table 1 for dihydroartemisinin-piperaquine (n=183), Male prints 151 (83%) (exact 82.51%) and Female prints 32 (18%) (exact 17.49%, which rounds to 17%, and 83% + 18% = 101%). Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
5. `chk-t3-efficacy-total` (contingency). Table 3 Total (n=575) prints 279/289 (97%) vs 281/286 (98%) with p=0.30. Both percentages and the two-sided Fisher exact p (0.2954) reproduce cleanly. Verdict: REPRODUCED_CLEAN.
6. `chk-irr-ae-alaq` (table_ratio_and_subgroup). The adverse-event incidence rate ratio of 1.3 (95% CI 1.0-1.6) has a log-scale geometric midpoint of 1.265, consistent with 1.3 at one decimal place. Verdict: REPRODUCED_CLEAN.
7. `chk-registry-nct02453308` (registry_diff). NCT02453308 was first submitted on 2015-04-20, 103 days before the 2015-08 start date, with matching primary outcome (42-day PCR-corrected ACPR) and analyzed N (1100 vs 1110 registered, ratio 0.991). Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across the four confirmed percentage discrepancies, the printed numerators and denominators themselves are internally consistent with other printed figures. In Table 2, summing the nine site-level dihydroartemisinin-piperaquine arms gives exactly 109/183, and summing the ten dihydroartemisinin-piperaquine plus mefloquine comparator arms gives exactly 191/198. Because 191/198 = 96.4646%, rounding to the nearest integer yields 96%, whereas 97% would require at least 192/198 (96.97%). In Table 4, 1.4% matches 1/73 (1.37%) in the adjacent artesunate-mefloquine Grade 3-4 anaemia cell, and 0.6% matches 1/160 (0.625%) in the Grade 1-2 leucocytopenia row immediately above 0/160, pointing to adjacent-cell percentage carry-over rather than altered event counts.

## Falsification Checks & Alternative Explanations

Before confirming the four Table 1, 2, and 4 discrepancies, table footnotes and denominator rules were checked. Table 4's footnote specifies that values are n/N (events over patients) with a normalized incidence per 100 patients; this explains why "Total Grade 1-2" symptom rows exceed 100% (for example 272/269 = 101.1%), so those rows are valid and were not flagged. However, the laboratory rows print explicit patient denominators (159 and 160) with single events per patient category, ruling out event-count normalization as an explanation for 5/159 (1.4%) or 0/160 (0.6%). Six other Table 4 percentages (such as 2/232 [0.8%] vs 0.862% and 32/286 [11.1%] vs 11.189%) reflect one-decimal truncation rather than rounding and were not counted as findings. Similarly, in Table 2, the Myanmar total row reverses the risk-difference sign convention compared with individual Myanmar sites, which is noted without elevating to a kernel finding.

## Limitations & Scope of Verdict

The FINDING_CONFIRMED verdict rests on four deterministic percentage mismatches in Tables 1, 2, and 4 where printed percentages violate standard rounding and truncation of the printed counts and denominators. All 22 Fisher exact p-values across Tables 2 and 3, the site-summed efficacy denominators, the pharmacokinetic and adverse-event rate ratios, and the NCT02453308 registry alignment were verified clean or consistent. Appendix tables and figure panels were not extracted.
