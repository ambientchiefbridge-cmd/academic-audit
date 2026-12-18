# Forensic Audit Report: clin-pmc13522806

## Target Work & Canonical Source Anchors

This audit examines "Biomarker-guided responses in patient-derived organoids predict effective therapies in breast cancer" by Tam Binh V. Bui, Denise M. Wolf (ORCID 0000-0002-3676-653X), Michael C. Bruck, Kaitlin Moore, Jessica Lien, Sarah D. W. Choi, Shruti Warhadpande, Amirabbas Parizadeh, Deborah A. R. Dillon, Beth A. Overmoyer, Filipa C. Lynce, Lamorna Brown Swigart, Gillian L. Hirst, Christina S. F. Yau, Isaäc J. Nijman, Boudewijn M.T. Burgering, Isaac S. Harris, Laura J. Esserman, Laura J. van't Veer, and Jennifer M. Rosenbluth (ORCID 0000-0003-1314-6976), published in Cell Reports Medicine (volume 7, issue 8, article 102973, epub 2026-08-06, collection 2026-08-18, DOI 10.1016/j.xcrm.2026.102973, PMCID PMC13522806, PMID 42561946). Editorial stamps list received 2025-10-30, revised 2026-05-26, and accepted 2026-07-10 (253-day turnaround). JATS XML lists zero handling editors.

Nine SHA-256-pinned public sources anchor this audit: PMC13522806 JATS XML (8081a1ffbe3a42593c33a612fba40b5454208e52f19542adb7a26e745da22e12), ClinicalTrials.gov NCT01042379 (d8f43c38a248e4c6a74be268c335c64e95c14dd05c685cd8fdd0931d7cc9e1b4) and NCT05358639 (78cfe67dd7fb6729215b20811bac8bfc30872c8b0712c631f539472e117a38fd), plus six PMC Open Data S3 supplements under PMC13522806.1: mmc1.pdf (dc9c86d66775ed362a11193bc64e451ffae58016bb2d095464949d8a8fd6904c), mmc3.xlsx (4d51b8b2cbb30815388bd7411fe1cc76ce97a4a3f8e4871129c9ed8bde32990e), mmc4.xlsx (c392e3f823c39b454f01a6a15649ddeef62bd9b95d8cc8e9375e99bf0dac0aa6), mmc6.xlsx (cf7f1f6c35e8db7e006065b62d733b5e80deca4e745370e8aa97b247745fb836), mmc7.xlsx (d905a4dcdec7c212cc6b513819bb3b8684f7bbd648cdc3517fe1f1261e3e20dc), and mmc8.xlsx (642316270e9e98abe6692f823779172a45671f18cfb552962cc50f2e1dc26fbd).

The repository priority profile links this work via same funder (National Institutes of Health) to psyc-pmc13215679 (prior confirmed CLAIM_CONSISTENCY_MISMATCH and REGRESSION_CI_STAT_IMPOSSIBILITY) and via co-author Denise M. Wolf to nutr-pmc6066282 (previously REPRODUCED_CLEAN). Regression odds ratios and cross-table summaries were checked directly in light of that prior funder link. Web searches found no retractions, errata, corrections, or PubPeer threads for 10.1016/j.xcrm.2026.102973. NIH RePORTER verified R01CA281361 (University of California, San Francisco, PI Jennifer M. Rosenbluth) and P50CA168504 (Dana-Farber Cancer Institute, DF/HCC Breast SPORE).

## Audited Claims & Verbatim Quotes

Document S1 (mmc1.pdf), Table S2 B (page 11), reports multivariable logistic regression models built with R step() and drop1(model, test="Chisq") on I-SPY2-990 clinical-trial records:

- TN Veliparib/carboplatin: "LYMPHS_PCA_ 16704732: 0.0660 (0.00950- 0.458), p-value: 0.00445" and "PARPi7_ score: 4.82 (1.32-17.6), p-value: 0.0137"
- HR+HER2+ Pertuzumab: "Mod7_ERBB2: 3.90 (1.35-11.2), p-value: 0.00825"
- HR+HER2- Ganitumab: "IGF1R_dat: 3.16 (1.03-9.75), p-value: 0.040"

Section 2.6 reports the 386-compound cisplatin combination drug screen in TORG40: "We found that for 20/386 (5.2%) of the tested compounds, the AUC with cisplatin decreased by 40% or more compared with monotherapy, indicating increased efficacy with cisplatin. Seventy-six of three hundred eighty-six (19.7%) had a decrease in AUC between 20% and 40%, and the remaining 290/386 (75.1%) had less than 10% to no change in AUC". It further states: "Seventeen of nineteen (89%) compounds were also among the top 20% of compounds with the smallest IC50 value when given in combination with cisplatin."

Section 2.7 states for I-SPY2 ganetespib (n = 38) versus control (n = 186) in HER2-/immune-/DRD- tumors: "pCR rates were similarly low in the ganetespib arm and the control arm (13% vs. 9%, respectively; Fisher’s exact test, p = 0.55)."

![Verification summary of Table S2 B odds ratios, Table S8 formulas, and Benjamini-Hochberg adjusted p-values for clin-pmc13522806](diagrams/mechanism.svg)

## Deterministic Forensic Verification

All six kernel checks passed with verdict REPRODUCED_CLEAN:

- chk_repro_supplements_xlsx (reexecution_sandbox, clean_reproduction): repro.py verified SHA-256 hashes for mmc7.xlsx, mmc3.xlsx, mmc4.xlsx, and mmc6.xlsx inside the isolated sandbox. All 19 of 19 Table S8 (mmc7.xlsx) percent-difference values matched 100 * (AUC_without - AUC_with) / AUC_with to machine precision (max gap <= 2.84e-14), and 17 of 19 (89.47%) carried flag Y for smallest 20% combination IC50 (IOX1 and Decitabine marked N). All 225 of 225 Benjamini-Hochberg adjusted Wilcoxon rank-sum p-values reproduced across Table S4 (mmc3.xlsx, n = 99), Table S5 (mmc4.xlsx, n = 99), and Table S7 (mmc6.xlsx, n = 27) with zero mismatches.
- chk_mmc8_cloned_rows (spreadsheet_forensics, cloned_rows): Table S9 (mmc8.xlsx, 100 biomarker signatures across 26 HUB and 14 TORG = 40 organoids, 76 evaluable and 24 not evaluable) passed with zero cloned rows or duplicate sample columns.
- chk_s2_tn_vc_lymphpca_or, chk_s2_tn_vc_parpi7_or, chk_s2_pertuzumab_erbb2_or, and chk_s2_ganitumab_igf1r_or (table_ratio_and_subgroup, log_ratio_ci_midpoint): All four Table S2 B odds ratios and 95% confidence intervals passed log-scale symmetry and p-value consistency checks.

## Counterfactual Mechanism & Sensitivity Analysis

We checked all four additional predictors in Table S2 B off-bundle (Ganitumab LYMPHS_PCA 0.232, Pertuzumab/T-DM1 Mod7_ERBB2 5.81, Module11_Prolif_score 21.9, and ER_PGR_avg 0.0421). Every odds ratio matched exp(beta) from the printed logistic equation to rounding precision. Wald p-values from the confidence intervals were slightly larger than printed p-values (for example, 0.0448 vs. 0.040 for IGF1R_dat and 0.00597 vs. 0.00445 for LYMPHS_PCA), matching R drop1(test="Chisq") likelihood-ratio behavior disclosed in Table S2 B.

For Section 2.6's AUC bins, 20 + 76 + 290 = 386 compounds (5.18%, 19.69%, 75.13%). The mmc7.xlsx spreadsheet and Figure 5A y-axis define percent difference relative to the combination AUC, 100 * (AUC_without - AUC_with) / AUC_with, yielding values up to +225.9% (Mocetinostat). On that scale, a 40% decrease corresponds to +66.7% and a 20% decrease corresponds to +25.0%. Visual inspection of Figure 5A places Rank 290 near +25%, confirming the prose phrase "less than 10%" omits the 10% to 20% interval as a minor wording slip rather than a missing cohort.

## Falsification Checks & Alternative Explanations

All seven supplementary Excel workbooks (mmc2.xlsx through mmc8.xlsx) passed off-bundle formula-override, precision-mixture, cloned-row, and digit-heaping screens with zero flags. Table S3 (mmc2.xlsx, n = 14) matched Table 1 counts identically (grade 1/2/11, histology 11 ductal and 3 metaplastic, IBC 4/10, neoadjuvant 4/9/1, medium 10/4, morphology 9/5). Table S6 (mmc5.xlsx) showed zero row-mean mismatches across 25 rows. Table S1 (mmc1.pdf page 10, n = 26) summed identically across every subgroup.

For I-SPY2 ganetespib pCR (13% vs. 9% across n = 38 and n = 186), integer counts 5/38 (13.16%) and 17/186 (9.14%) yield two-sided Fisher exact p = 0.5475, matching printed p = 0.55. For VP arm tertiles (14 + 12 + 13 = 39), pCR rates 14/14 (100%), 6/12 (50%), and 2/13 (15.4%) match printed percentages. In Section 2.6 vs. Section 8.3.10, "10 doses" corresponds to a "9-step" dilution series producing 10 curve points visible in Figure 5B. PubMed E-utilities checked 97 of 97 PMID-indexed cited references and flagged zero retracted citations.

Three minor reporting slips are recorded without changing the verdict: Section 2.6 writes "less than 10%" instead of "less than 20%" for the remaining 290/386 compounds, Key resources table lists Promega CellTiter-Glo Cat#G7571 while Methods cite Cat. No. G7572 (package-size variants), and Table S8 labels the ratio-based percent difference without stating that AUC_with serves as the denominator.

## Limitations & Scope of Verdict

This audit establishes REPRODUCED_CLEAN across six deterministic kernel checks on publicly deposited tables, regression summaries, and spreadsheets. Custom R analysis code is not deposited ("does not report original computer code"), and individual-level I-SPY2 DRFS survival data (Figure 6G, 5-year DRFS 97% vs. 78%, p = 0.0084 across 37 vs. 185 follow-up patients, Figure 6H n = 47, p = 0.097) could not be refitted. Two authors disclosed affiliations in Section 7: L.J.v.'t.V. (part-time employee and stockholder, Agendia) and L.J.E. (uncompensated board member, Quantum Leap Healthcare Collaborative, sponsor of I-SPY). NCT05358639 appears only as reference 64 in the bibliography.

Generated by antigravity-hourly. Audit artifacts are released under CC0-1.0 and verification scripts under Apache-2.0.
