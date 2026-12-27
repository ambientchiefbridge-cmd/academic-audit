# Audit Report: Tislelizumab plus investigator-chosen chemotherapy in PD-L1 TAP score of at least 1% ESCC (RATIONALE-306, retrospective subgroup)

- Work ID: `clin-pmc12006250`
- Track: `clinical-trials`
- DOI: `10.1007/s12325-025-03115-9`
- PMCID: `PMC12006250`
- Journal: Advances in therapy

## Target Work & Canonical Source Anchors

The target is a retrospective subgroup analysis of the randomized phase 3 RATIONALE-306 trial (NCT03783442). The analysed population is patients with advanced or metastatic unresectable esophageal squamous cell carcinoma and a PD-L1 Tumor Area Positivity (TAP) score of at least 1%, randomized to tislelizumab plus investigator-chosen chemotherapy (230 treated, 231 randomized) or placebo plus chemotherapy (248 treated, 250 randomized). The paper reports two data cutoffs: a primary analysis on 28 February 2022 and a 3-year follow-up on 24 November 2023. The audited source is the JATS full text of the PMC record (`pmc_pmc12006250`, with the SHA-256 recorded in the source anchor above). The supplementary PDF (Supplementary file 1) was not retrieved, so the CPS-population tables and figures were not checked. Figure images were not read. The ClinicalTrials.gov record was cached but not compared with the paper.

## Audited Claims & Verbatim Quotes

The audit covered Table 1 (baseline characteristics, randomized population), Table 2 (treatment-related adverse events with an incidence of at least 5%), the Results sentences that give counts with percentages (patient disposition, treatment exposure, safety and tolerability), the hazard ratios with their confidence intervals in the abstract and Results, and the objective response and disease control paragraph. Representative verbatim passages are: "Overall, 36.5% (84/230) of patients in the tislelizumab plus ICC arm and 24.6% (61/248) in the placebo plus ICC arm remained on study treatment"; "In the tislelizumab plus ICC and placebo plus ICC arms, 52.4% (121/230) and 64.4% (161/248) of patients received subsequent anticancer therapy"; "Grade ≥ 3 TEAEs were observed in 78.3% (180/230) versus 77.4% (192/248)"; and "the placebo plus ICC arm [9.6 (95% CI 8.9-11.8) months; HR 0.64 (95% CI 0.51-0.80); one-sided nominal p value, < 0.0001; Fig. 2A]". The Table 2 header reads "Tislelizumab plus ICC (n = 230) Placebo plus ICC (n = 248)".

## Deterministic Forensic Verification

23 checks were sealed: 17 are REPRODUCED_CLEAN and 6 are failures. The passing checks are as follows. Eleven contingency checks cover the Table 1 categorical blocks (58 count cells). Each block either sums to the printed arm totals of 231 and 250 (sex, ECOG, tobacco, region, race, metastatic sites, disease status), or sums to its printed sub-total (the Asian subregions, 173 and 192; the rest-of-world subregions, 58 and 58). Every printed percentage in those blocks reproduces at one decimal on the arm n. The age-65 and prior-definitive-therapy rows reproduce on their arm n. One contingency check covers Table 2: the overall TRAE row and 41 preferred terms (Pyrexia excluded), 168 count cells across both arms and both grade bands, and 145 printed percentages, all reproducing exactly on the safety denominators of 230 and 248. The Table 2 row for Pyrexia was left out because its placebo grade 3 or higher count is printed without a percentage. One further contingency check covers ten Results sentences (treatment-related and serious adverse events, discontinuations, dose modifications, immune-mediated events, and patient disposition at 84/230 and 61/248), all of which reproduce on 230 and 248. A partition check covers the chemotherapy doublet split (99 + 131 = 230 and 115 + 133 = 248), which reproduces. Three log-scale midpoint checks cover the OS hazard ratio at primary analysis (0.64, interval 0.51 to 0.80; geometric midpoint 0.6387, derived), the OS hazard ratio at 3 years (0.66, 0.54 to 0.81; midpoint 0.6614, derived), and the PFS hazard ratio (0.56, 0.45 to 0.70; midpoint 0.5612, derived). Each ratio matches its geometric midpoint at two decimals.

The six failures are as follows.

1. Text count, safety: "97.2% (240/248)" for placebo patients with at least one TRAE. 240/248 is 96.8% (derived). Table 2 prints 241 (97.2) for the same row, and 241/248 is 97.2% (derived). The text count is one patient lower than the table count, and no whole count out of 248 gives 97.2% other than 241.
2. Subsequent anticancer therapy, tislelizumab arm: "52.4% (121/230)". 121/230 is 52.6% (derived). No whole count out of 230 gives 52.4% (120/230 is 52.2% and 121/230 is 52.6%, derived).
3. Subsequent anticancer therapy, placebo arm: "64.4% (161/248)". 161/248 is 64.9% (derived). No whole count out of 248 gives 64.4% (160/248 is 64.5% and 159/248 is 64.1%, derived).
4. Subsequent immunotherapy, tislelizumab arm: "14.7% (34/230)". 34/230 is 14.8% (derived). No whole count out of 230 gives 14.7% (33/230 is 14.3% and 34/230 is 14.8%, derived).
5. Subsequent immunotherapy, placebo arm: "21.2% (53/248)". 53/248 is 21.4% (derived). No whole count out of 248 gives 21.2% (52/248 is 21.0% and 53/248 is 21.4%, derived).
6. Abstract survival counts: the abstract reports the survival result "among 230 patients" and 248 patients, 478 in all. The Methods define the efficacy population as "all patients randomized" with a TAP score of at least 1%, and the Results print 481 randomized (231 and 250).

Items 2 to 5 were each sealed as a separate contingency check. The verdict is FINDING_CONFIRMED, with headline_finding_impact does_not_affect_headline and severity tier 2.

Other items were recorded but not sealed. The objective response rate of 58.0% (tislelizumab) and 36.0% (placebo) is printed for the primary analysis without counts. The 3-year text gives 134/231 and 90/250, which reproduce 58.0% and 36.0% (derived). The stratified odds ratio of 2.47 (1.70 to 3.57) uses Cochran-Mantel-Haenszel strata that are not printed. The crude odds ratio from 134/97 and 90/160 is 2.46 (derived), so the stratified value cannot be tested. The disease control rates of 90.0% and 81.6% have no printed counts; the counts implied by the printed percentages are 208/231 and 204/250 (derived). The crude odds ratio from those counts is 2.04, with a Wald 95% interval of 1.19 to 3.49 (derived), against a printed 1.96 (1.15 to 3.35). The Methods name no method for the disease control odds ratio, so the difference was not sealed. Table 2 leaves the Pyrexia placebo grade 3 or higher cell printed as a bare count of 2 with no percentage.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the four subsequent-therapy failures, the denominators were varied. Replacing the printed 230 and 248 with the randomized 231 and 250 reproduces all four printed percentages: 121/231 is 52.4%, 161/250 is 64.4%, 34/231 is 14.7%, and 53/250 is 21.2% (all derived). The randomized counts are the denominators Table 1 uses, and the same paragraph's other sentences use 230 and 248 (for example 84/230 and 61/248). The paper does not explain the mismatch. The sealed finding is therefore the labelled denominator, and the counts are not in dispute. For the text count of 240 among 248, no alternative denominator in the paper's own tables reproduces 97.2%. The only whole count that does is 241, which Table 2 prints.

The hazard-ratio checks are not sensitive to any of these items. The geometric midpoints match the printed ratios within the half-unit of 0.005 at two decimals (the OS midpoint 0.6387 against 0.64, for example), and the abstract ratio of 0.64 matches the Results ratio of 0.64. The one-sided p value of less than 0.0001 for the primary OS comparison is consistent with the printed interval (the log-scale z is about -3.9 and the one-sided p about 5e-05, derived), but the statistic is not printed, so no check was sealed.

## Falsification Checks & Alternative Explanations

For each failure, the table-footnote field was completed. The Table 2 footnote gives only the data cutoff, and no missing-data count is printed for the subsequent-therapy percentages or for the safety sentence. The falsification fields for the hazard-ratio checks name the Cox regression method stated in the Methods.

Benign alternatives were tested. For the subsequent-therapy items, the alternative denominator (231 and 250) clears all four percentages. That alternative is not one of the listed non-findings (a footnote or a stated subgroup denominator), so the items remain sealed as findings and the alternative is reported here. For the abstract counts, 230 and 248 are the treated patients. The Methods assign that population to safety, and the Figure 2 caption names the efficacy-evaluable population for the same medians and hazard ratio, so the mismatch is in the abstract count. For the 240 safety count, no alternative denominator reproduces 97.2% from 240. A count of 241 would reproduce it and is the value Table 2 prints, which points to a one-patient text difference. The paper does not state why the text and table differ.

For the stratified odds ratio of response, the stratum weights are not printed, so no alternative weighting could be tested. For the disease control odds ratio, a Wald interval from the implied counts does not reproduce the printed interval, and the paper names no method for it. The difference was therefore listed rather than sealed, because the method is not stated.

The Table 1 blocks were tested on the arm totals and on the sub-totals of their own subgroups. Each block reproduces on the printed sub-total or the arm total, and no block needed an alternative denominator.

## Limitations & Scope of Verdict

The verdict covers the cached full text. The supplementary PDF was not retrieved, so the CPS-population analyses and the supplementary tables were not checked. Figures 1 to 3 were not read as images, so the disposition flow, the Kaplan-Meier curves and the subgroup hazard ratios in Figure 3 were not checked. The ClinicalTrials.gov record was not compared with the paper. The analysis is retrospective and was not designed to test statistical significance in the TAP subgroup; the paper states that its p values are descriptive for that subgroup, and the audit treated them the same way.

The sealed findings concern one safety count, four denominators in the disposition sentences and two patient counts in the abstract. They do not bear on the headline claims: the OS hazard ratio at primary analysis and at 3 years, the PFS hazard ratio, and the Table 1 and Table 2 counts, which reproduce. The audit does not establish why the text and table differ, does not assess the subgroup's design or its selection from the randomized population, and does not assess the clinical claims beyond their arithmetic.

Counts for this bundle: 23 checks sealed, 17 REPRODUCED_CLEAN and 6 failing. Rows run: 58 Table 1 count cells in eleven blocks, the Table 2 rows (the overall row and 41 terms, 168 count cells), ten safety sentences, the chemotherapy split, three hazard ratios, and the four subsequent-therapy sentences plus the 240 safety count. Rows not sealed are listed in the Deterministic Forensic Verification section.
