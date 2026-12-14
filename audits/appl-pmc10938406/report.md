# Audit Report: Absolute lung cancer risk increases among individuals with >15 quit-years: Analyses to inform the update of the American Cancer Society lung cancer screening guidelines.

- Work ID: `appl-pmc10938406`
- Track: `applied-econ`
- DOI: `10.1002/cncr.34758`
- PMCID: `PMC10938406`
- Journal: Cancer

## Target Work & Canonical Source Anchors

- `pmc_pmc10938406` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10938406&retmode=xml` (SHA-256: `088a48184857ce328ca44328b029e1dd6537fff44e483c1efeaed2b9032e11ac`)

The target is a projection study in the journal Cancer (2024). It fits Cox models to lung cancer risk among ever-smokers in the Prostate, Lung, Colorectal and Ovarian Cancer Screening Trial (PLCO) and the National Lung Screening Trial (NLST), and projects absolute five-year risk and gainable life-years for adults aged 50 to 80 in the National Health Interview Survey (NHIS) 2015 to 2018. The screening rules compared are the USPSTF 2013 and 2021 criteria, variants that drop or relax the quit-year criterion, and an augmentation that adds people whose estimated life-year gain from screening exceeds a threshold under the LYFS-CT model.

The printed tables are Table 1 (eligible counts, lung cancer deaths prevented over five years, and life-years gained, by rule), Table 2 (the NHIS composition of each eligible group by age, race, smoking status, sex, pack-years, and quit-years), Table 3 (the composition of ever-smokers aged 50 to 80), and Table 4 (eligibility and projected outcomes by race and ethnicity). The paper has four tables, three figures, and two supplement files. The precheck listed the two supplement files, which were not retrieved or used, and no figure image was read.

The Table 2 shares use their group totals: 8,084,495 for the USPSTF 2013 group, 6,207,906 for the additional USPSTF 2021 group, and 14,292,401 for the USPSTF 2021 group as a whole. The ever-smoked population aged 50 to 80 is 44,753,213 in Table 3 (current plus former smokers), which is the denominator that reproduces the Table 1 shares.

## Audited Claims & Verbatim Quotes

Four count reconciliations were sealed. Each quote was located with `python tools/desk.py quote`.

1. Table 2, age by eligibility group: "2,140,252 26 1,089,647 18", the 55 to 59 row for USPSTF 2013 eligible and for the additional USPSTF 2021 eligible.
2. Table 1, quit-year bins: "16-20 quit-years 1,561,777 3 2914 4 536", with the 21 to 25 and 26 to 30 bins following.
3. Table 2, sex: "Female 3,179,646 39 2,906,244 47 6,085,890 43" alongside the male row (8,206,511 for the USPSTF 2021 eligible group).
4. Table 2, race and ethnicity: "White 6,814,944 84 4,949,350 80 11,764,293 82", with the African American (1,222,341), Hispanic American (890,977), and Asian American or other (414,790) rows.

Each sealed check uses the abstract's methods sentence as its methods anchor: "Absolute lung cancer risk and gainable years of life from screening for individuals aged 50 to 80 in the US-representative National Health Interview Survey (NHIS) 2015-2018 who ever smoked were projected."

## Deterministic Forensic Verification

Four checks were sealed. Each returned REPRODUCED_CLEAN from the contingency kernel in `tools/forensics/stat_consistency.py`.

- chk-1, age composition of the eligible groups in Table 2. The six age rows of the USPSTF 2013 column and the additional-USPSTF 2021 column add exactly to the printed "everyone eligible under USPSTF 2021" row totals (for example, 2,140,252 plus 1,089,647 equals 3,229,899). The printed age shares reproduce: 2,140,252 of 8,084,495 is 26.47 percent (printed 26); 2,773,604 of 6,207,906 is 44.68 percent (printed 45). All eleven printed shares were recomputed.
- chk-2, quit-year bins in Table 1. The four bins 16 to 20, 21 to 25, 26 to 30, and 31 or more quit-years sum to 4,899,630 eligible persons and 8,275 lung cancer deaths prevented. Both match the printed row for the no-quit-year rule versus USPSTF 2021.
- chk-3, sex composition of the USPSTF 2021 eligible group. Male (8,206,511) plus female (6,085,890) equals 14,292,401. The shares are 57.42 percent (printed 57) and 42.58 percent (printed 43).
- chk-4, race and ethnicity composition of the same group. White (11,764,293), African American (1,222,341), Hispanic American (890,977), and Asian American or other (414,790) sum to 14,292,401. The shares are 82.31 percent (printed 82), 8.55 percent (printed 9), 6.23 percent (printed 6), and 2.90 percent (printed 3).

Further recomputations were run but are not sealed as checks.

- Cumulative differences in Table 1. USPSTF 2021 with at most 20 quit-years minus USPSTF 2021 equals 1,561,777, and the next three cumulative differences (959,962, 1,188,665, and 1,189,226) also reproduce exactly. The 2021 versus 2013 differences reproduce exactly: 14,292,401 minus 8,084,495 is 6,207,906; 50,217 minus 40,424 is 9,793; and 729,866 minus 550,630 is 179,236.
- Derived ratios. Number needed to screen per lung cancer death prevented is 6,207,906 divided by 9,793, which is 633.91 (printed 634). Per ten life-years gained, 6,207,906 divided by 179,236 times ten is 346.35 (printed 346). For the no-quit-year rule, 4,899,630 divided by 8,275 is 592.09 (printed 592).
- Eligibility shares against Table 3. Dividing the Table 1 eligible counts by 44,753,213 gives 18.06 percent for USPSTF 2013 (printed 18), 31.94 for USPSTF 2021 (printed 32), 42.88 for no quit-year criteria (printed 43), and 35.78 for the LYFS-CT 16.2-day augmentation (printed 36).
- Table 4 absolute differences. White eligibility is 11,764,293 of 34,973,814 ever-smoked White adults, or 33.64 percent (printed 34). African American eligibility is 1,222,341 of 4,301,164, or 28.42 percent (printed 28). The difference, computed from unrounded shares, is 5.22 points (printed 5). The printed difference uses White minus the comparison group.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a set of exact partitions. Each eligible group in Table 2 is partitioned by age, race, sex, and smoking status, and each partition must sum to the group total. The printed shares are then counts divided by that total. A share is reproduced when its unrounded value falls within half a unit of the printed integer.

The kernel accepts a printed share when its exact value rounds to the printed integer, so for whole-number shares the tolerance is half a point. Two shares sit closer to their boundary than the rest. The African American share of 8.55 percent prints as 9. It would print as 8 if the count fell below 1,214,854, which is 8.5 percent of 14,292,401, a shift of 7,487 persons. The Hispanic American share of 6.23 percent prints as 6, and it would print as 5 if the count fell below 786,082, which is 5.5 percent of 14,292,401. Neither boundary is crossed by the printed counts.

For the quit-year reconciliation, a printed total would flag if it differed from the bin sum by any amount, because the kernel compares integers. The printed 4,899,630 and 8,275 match the bin sums exactly, so no counterfactual adjustment was needed.

## Falsification Checks & Alternative Explanations

Each printed share was recomputed against the denominator it is printed beside, and each reproduced. The sex and race columns of Table 2 both sum to 14,292,401, the USPSTF 2021 total in Table 1. The Table 1 shares reproduce against the Table 3 ever-smoked denominator of 44,753,213, and no other denominator was needed to reproduce any printed share.

Four one-unit mismatches were found in other printed totals. They are recorded here and were not counted as findings. Each is a difference of exactly one person or one life-year, and none changes a printed percentage or rounded rate.

- Table 2, age column for everyone eligible under USPSTF 2021. The six age rows sum to 14,292,402, while Table 1 and the race, sex, and smoking columns give 14,292,401. The smoking-status column also sums to 14,292,402.
- Table 2, additional USPSTF 2021 age column. The six rows sum to 6,207,907, while Table 1 prints 6,207,906. The age rows of this column are used in chk-1 only through their shares, which reproduce.
- Table 1, life-years gained for the no-quit-year rule. The difference between the no-quit-year row (844,973) and the row with at most 30 quit-years (821,053) is 23,920, which the table prints as 23,919. The four life-years-gained quit-year bins sum to 115,106, which the table prints as 115,107.
- Table 3, ever-smoked population. The age column sums to 44,753,212 and the sex column sums to 44,753,212, while the smoking column sums to 44,753,213.

The cause of these differences cannot be determined from the printed tables. They are consistent with separately rounded cells, and the audit does not assume a cause.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers four count reconciliations in Table 1 and Table 2 with their printed shares. It does not test the Cox models, the PLCO or NLST risk estimates, or the projected sensitivity and life-years gained, because those depend on model inputs that are not printed. Sensitivity percentages in Table 1 cannot be recomputed, since their denominators (total lung cancer deaths in each population) are not printed. The NHIS survey weights and the LYFS-CT model were not reproduced.

Two supplement files and three figures were not used. The citation lookup returned HTTP 429, so the 31 extracted reference DOIs were not checked (references_checked = 0). The funding and disclosure statements were not evaluated.

The scope of the verdict is arithmetic consistency of the printed counts and shares under the printed rounding. It does not evaluate the clinical or policy conclusions the authors draw from the projections.
