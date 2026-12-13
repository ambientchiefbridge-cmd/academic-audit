# Audit Report: Phase Ib Study of Combination Therapy with MEK Inhibitor Binimetinib and PI3K Inhibitor Buparlisib in Patients with Advanced Solid Tumors with RAS/RAF Alterations

- Work ID: `clin-pmc6964137`
- Track: `clinical-trials`
- DOI: `10.1634/theoncologist.2019-0297`
- PMCID: `PMC6964137`
- Journal: The Oncologist

## Target Work & Canonical Source Anchors

The target is a 2019 phase Ib open-label study in The Oncologist that combined the MEK inhibitor binimetinib with the PI3K inhibitor buparlisib in advanced solid tumors with RAS or RAF alterations. The canonical article source is the PMC JATS record `pmc_pmc6964137`, and the registry record for the study is ClinicalTrials.gov `NCT01363232`, whose hash is listed in the scaffold source snapshot. The article reports 89 enrolled patients, and the registry record lists an actual enrollment of 89 with a study phase of PHASE1. The article also cites a second registration, NCT01849874, for a separate phase 3 trial in low-grade serous ovarian cancer. That record is discussed in the article as a cited trial and was not treated as a registration of this study.

The audit uses two printed tables. Table 1 reports baseline characteristics by dose cohort, and Table 2 reports adverse events by dose cohort with grade 3 and 4 counts. All counts and percentages in this bundle are printed in the article unless they are marked as derived. No figure image was used, and no values were read from a figure.

## Audited Claims & Verbatim Quotes

The primary objective is quoted from the Introduction: "a phase Ib basket trial was conducted to evaluate the safety and MTD of binimetinib/buparlisib combination therapy in patients with advanced solid tumors harboring selected genomic alterations." The Statistical Analyses section states that the dose-escalation model was "fitted on Cycle 1 DLT data accumulated throughout the dose escalation". The enrollment claim is quoted from the Results: "89 patients were enrolled and received at least one dose of the buparlisib/binimetinib combination (Table 1 )."

The Table 1 sex row is quoted as "Sex, male/female, n (%) 5 (46)/6 (55) 3 (60)/2 (40) 2 (40)/3 (60) 1 (17)/5 (83) 3 (50)/3 (50) 17 (34)/33 (66) 3 (50)/3 (50) 34 (38)/55 (62)". The All-patients column of that row is the one used by the contingency check. The same table header lists the seven dose-cohort sizes as 11, 5, 5, 6, 6, 50 and 6, with an All-patients total of 89.

## Deterministic Forensic Verification

Check chk-1 is a registry comparison. The paper's stated primary outcome, safety and MTD assessed through Cycle 1 dose-limiting toxicities, was compared with the registry primary outcome, incidence of dose limiting toxicities during Cycle 1. The paper's analyzed count of 89 was compared with the registry actual enrollment of 89. Both comparisons agree, and the verdict is clean.

Check chk-2 is a contingency check on the sex row of Table 1. The seven dose-cohort columns were entered as a two-by-seven table of male and female counts. The verifier recomputed the row totals and column totals. Row totals are 34 male and 55 female (derived sums of the printed cells), and they match the printed All-patients counts of 34 and 55. Column totals are 11, 5, 5, 6, 6, 50 and 6 (derived sums), and they match the printed cohort sizes. The grand total is 89 (derived), which matches the stated subject count. The All-patients percentages were recomputed: 34 of 89 is 38.20 percent (derived), which rounds to the printed 38, and 55 of 89 is 61.80 percent (derived), which rounds to the printed 62.

Several further arithmetic checks were run and are not counted. All twelve All-patients percentages in Table 2 that were recomputed as count divided by 89 round to their printed one-decimal values. The evaluable count of 69 of 89 gives 77.5 percent (derived), which matches the printed 77.5 percent in the Results. The Table 2 denominators for the two cohorts that differ from Table 1 are discussed in the next section.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the two verified paths. The registry path compares the stated primary outcome and the stated analyzed count with the registry record. The margin path recomputes row and column totals from the printed cohort cells. The sensitivity question for the margin path is whether a single cell could change a total. For the male row, changing any one of the seven cells by one would change the printed male total of 34, so the printed total would expose that change. The same holds for the female row total of 55.

The table contains one cell that does not reproduce. The cell reading 5 (46) for male patients in the 50/30 cohort is 5 of 11, which is 45.45 percent (derived). The printed 46 is 0.55 points away from that value, which is beyond a 0.2 point rounding allowance. The paired female cell in the same column, 6 (55), reproduces as 54.55 percent (derived). The printed pair therefore sums to 101 percent. Because a single printed cell contradicts both its own count and the other cell in the same pair, this is recorded as a single-cell discrepancy and not counted as a finding. The margins of the table are unaffected by it, because the counts were used and the percentage was not.

Table 2 gives a second possible denominator issue. The 80/45 cohort is listed as n = 49 in Table 2 and n = 50 in Table 1, and the 90/45 cohort is listed as n = 7 in Table 2 and n = 6 in Table 1. The Table 2 percentages reproduce with the Table 2 denominators, and with the Table 1 denominators they do not. For example, 44 of 49 is 89.80 percent (derived), while 44 of 50 is 88.00 percent (derived). The two tables sum to the same total of 89, so the disagreement is a reallocation of one patient between two cohorts. Because each table is internally consistent with its own denominators, this is not counted as a finding.

## Falsification Checks & Alternative Explanations

The registry check was tested against the alternative that the primary outcome wording differs only in phrasing. The article describes the BLRM as fitted on Cycle 1 DLT data, which corresponds to the registry's Cycle 1 DLT incidence outcome. No registry amendment was searched in this bundle, so this check does not establish that the registry text was unchanged over the study's life.

The margin check was tested against the alternative that a patient-level exclusion explains the sex counts. The printed row and column totals reproduce with no exclusion, so no undisclosed exclusion is needed to explain the table.

The article states that 89 patients were enrolled and received at least one dose, and also that one patient withdrew consent before the first dose. It then states that 48 and 41 patients were treated in the escalation and expansion phases, which sums to 89. Taken literally, one withdrawal before dosing and 89 treated patients cannot both hold for 89 enrolled patients. The registry, Table 1 and Table 2 all use 89, so the check set does not depend on the resolution of this sentence. It is recorded here as a wording discrepancy and was not counted.

A further discrepancy is the expansion-arm response statement, which reports six partial responses as 12.0 percent. Six of 50 is 12.0 percent (derived), which matches the 80/45 cohort size in Table 1. Six of 41, the expansion treated count given in the text, is 14.6 percent (derived). The 12.0 percent figure is reproduced under a plausible denominator the paper does not define, so it is not counted.

## Limitations & Scope of Verdict

The verdict covers two registry and table checks, and it does not cover the efficacy, pharmacokinetic or pharmacodynamic results, the dose-escalation model fit, or the safety tables beyond the arithmetic noted above. The second registration, NCT01849874, is cited in the article for a different trial and was not audited as a claim of this study. The registry amendment history was not searched, and the registry text was read from the cached record only. The scaffold track is clinical-trials, which matches the article type. Supplemental online tables were not available to this bundle, so the dose-escalation decision table is outside the verdict.
