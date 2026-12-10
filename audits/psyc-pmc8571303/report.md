# Forensic Audit Report: psyc-pmc8571303

## Target Work & Canonical Source Anchors

This audit examines Drennan, Karoly, Bryan, Hutchison, and Bidwell (2021), "Acute objective and subjective intoxication effects of legal-market high potency THC-dominant versus CBD-dominant cannabis concentrates," in Scientific Reports (DOI: 10.1038/s41598-021-01128-2; PMCID: PMC8571303; received 2021-07-19, accepted 2021-10-20, published 2021-11-05). All checks anchor to canonical PubMed Central JATS XML (`pmc_pmc8571303`, SHA-256 `b6ce1c018b57...`) and OpenAlex records. Metadata linkage records prior audited work `clin-pmc12066606` sharing co-authors A. D. Bryan and K. E. Hutchison and institution University of Colorado Boulder; these corpus links reflect metadata overlap only.

## Audited Claims & Verbatim Quotes

Three quantitative claims and three controls were extracted verbatim. In Table 1 (`sec[3]/sec[1]/p/table-wrap/table/tbody/tr[17]`, header `Overall (n = 54)`, `THC Concentrate (n = 28)`, `CBD Concentrate (n = 26)`), row 17 reports: "Prescribed psychiatric medications a , No. (%) 2 (3.4) 2 (6.3) 0". Footnote a (`table-wrap-foot/p[1]`) states: "aThe 2 participants (2.5%) endorsing psychiatric medications reported taking prescriptions for attention-deficit/ hyperactivity disorder (ADHD)." In Results (`sec[3]/sec[4]/p[1]`), drug liking reports: "A significant difference between groups was seen immediately post-use for overall drug liking, with a higher rating in the THC concentrate group (F1,51 = 6.28, p = 0.01; Fig. 1c)." Controls include Table 1 row 3 ("Women, No. (%) 26 (48.1) 12 (42.9) 14 (53.8)"), `t25 = -2.42, p = 0.02`, and Reference 3 (DOI 10.1016/j.abrep.2018.08.004).

## Deterministic Forensic Verification

Deterministic arithmetic confirmed two percentage impossibilities in Table 1 row 17 and one minor p-value drift. For overall `n = 54`, 2 participants equals 3.704% (rounding to 3.7%), outside the rounding interval for 3.4%. For THC `n = 28`, 2 participants equals 7.143% (rounding to 7.1%), outside the interval for 6.3%. For `F(1, 51) = 6.28`, exact upper-tail `p = 0.01544` (range 0.01541 to 0.01548), rounding to 0.02 rather than 0.01 while remaining significant at alpha = 0.05. Controls reproduced cleanly: 26/54 = 48.148% (reported 48.1%), `t(25) = -2.42` gives `p = 0.0231` (reported 0.02), and all 48 DOI references matched OpenAlex.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Section 3.1 documents participant attrition: 81 enrolled, minus 17 COVID-19 shutdown losses and 6 missing-blood exclusions (58 remaining), minus 4 baseline-THC outlier exclusions (54 analyzed). Dividing 2 by those earlier denominators reproduces all three discordant percentages: `2/58 = 3.45%` (3.4%), `2/32 = 6.25%` (6.3%, with the 4 exclusions in THC), and `2/81 = 2.47%` (2.5%). For `F(1, 51) = 6.28`, `p = 0.01` matches two-decimal truncation of 0.01544.

## Falsification Checks & Alternative Explanations

Missing item responses cannot explain Table 1 row 17 because smaller denominators raise `2/n` above 3.7% and 7.1%, and footnote a discloses no missingness. Automated flags in Table 1 rows 9 and 18 (`17 (11.9)` and `19 (6.7)`) were rejected as continuous means and SDs. Apparent GRIM discrepancies in Table 1 alcohol days and Table 2 TLFB means were not escalated because item missingness makes them feasible.

## Limitations & Scope of Verdict

This audit checks internal consistency without raw participant files and does not overturn primary cannabinoid or intoxication results. Findings describe verifiable arithmetic discrepancies without attributing intent.

Audit artifacts released under CC0-1.0 (data/reports) and Apache-2.0 (code) via antigravity-batch50.
