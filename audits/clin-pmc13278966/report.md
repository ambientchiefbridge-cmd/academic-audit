# Audit Report: First-line zolbetuximab plus mFOLFOX6 and nivolumab in unresectable CLDN18.2-positive gastric or gastroesophageal junction adenocarcinoma: a phase 2 trial.

- Work ID: `clin-pmc13278966`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-026-04306-9`
- PMCID: `PMC13278966`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

The target is the final analysis of cohort 4 of the phase 2 ILUSTRO study, registered as NCT03505320. Cohort 4 is a single-arm trial of first-line zolbetuximab with mFOLFOX6 and nivolumab in HER2-negative, locally advanced unresectable or metastatic gastric or gastroesophageal junction adenocarcinoma. The audited text is the PubMed Central JATS full text (PMC13278966). The three ClinicalTrials.gov JSON records in source_snapshot.json (NCT03505320, NCT03528629 and NCT06901531) were used only as registry comparison anchors. Each source hash is recorded in source_snapshot.json at retrieval time.

Cohort 4 has two subcohorts. Subcohort 4A (n = 6, the safety lead-in) and subcohort 4B (n = 71, the expansion phase) together give the 77 patients in the safety analysis set. Table 1 prints two columns, cohort 4B (n = 71) and cohort 4A + 4B (n = 77). The ad hoc tumor-response analysis in Table 2 uses 58 patients with measurable disease in cohort 4B. The data cutoff was 2 September 2025.

Figure images and Extended Data Tables 1 to 7 are present in the JATS record only as image files. The CONSORT diagram, the Kaplan-Meier curves and those seven tables were therefore not parsed, and no value in this report was read off a figure image.

## Audited Claims & Verbatim Quotes

The following quotes were extracted with `desk.py quote`. Spacing inside the quotes follows the extractor's normalization of the JATS text.

1. Table 2 response counts and percentages, cohort 4B measurable disease: "In ad hoc analyses of patients in cohort 4B with measurable disease at baseline ( n = 58), objective response rate (ORR) was 62.1% (95% CI: 48.4-74.5), with two complete responses (3.4%), 34 partial responses (58.6%) and"

2. Table 1 baseline counts by cohort: "Table 1 Baseline demographic and clinical characteristics in the safety analysis set Parameter, n (%) a,b Cohort 4B ( n = 71) Cohort 4A + 4B ( n = 77) Age, median (range) 61.0"

3. Endpoint definition and amendment: "The main efficacy endpoint of interest for ILUSTRO cohort 4 was PFS, and other secondary endpoints of interest were ORR, DCR, DOR, OS and safety and tolerability." The Endpoints section adds that ORR was "initially defined as the primary endpoint in cohort 4 during early study planning" and was "amended to PFS through a prospectively implemented protocol amendment prior to dosing in cohort 4B."

4. Response analysis method: "ORR was defined as the proportion of patients with complete response or partial response based on BOR and summarized using an exact 95% CI."

5. Analysis status: "No formal hypothesis testing was prespecified; analyses were descriptive and exploratory."

6. Safety summary: "Nearly all patients (98.7%) experienced at least one treatment-emergent adverse event (TEAE)." The Table 3 counts behind this sentence (76 of 77) were checked arithmetically and are not a separate check.

## Deterministic Forensic Verification

Four checks of type `contingency` were run. Each verified the printed row totals and printed percentages against integer counts, and each returned REPRODUCED_CLEAN with no margin or percentage anomaly.

- chk-1 (Table 2, responders by CLDN18.2 subgroup): the table is [[32, 15], [4, 6]]. The row totals 47 and 10 match the printed subgroup sizes. The five printed percentages 68.1, 40.0, 62.1, 89.7 and 89.4 were all feasible. The responder counts were derived from the printed best-response rows (CR plus PR). Derived and not printed: a two-sided Fisher exact p-value of 0.148 for high versus intermediate response. It is reported for reference only, because the Methods state that no hypothesis testing was prespecified.
- chk-2 (Table 2, best overall response by subgroup): the table is [[2, 30, 10, 5], [0, 4, 6, 0]], with row totals 47 and 10. The six printed percentages 4.3, 63.8, 21.3, 10.6, 40.0 and 60.0 matched. The overall column was not supplied to the check. Its printed progressive-disease count of 6 differs from the subgroup sum of 5, and footnote a explains the gap as one patient with missing CLDN18.2 status.
- chk-3 (Table 1, sex by cohort): the table is [[44, 27], [4, 2]]. The cohort 4A row (4 male, 2 female) is derived by subtracting cohort 4B from cohort 4A + 4B, and the row totals 71 and 6 agree with the printed n = 6 for cohort 4A. The four printed percentages 62.0, 38.0, 62.3 and 37.7 matched.
- chk-4 (Table 1, ECOG status by cohort): the table is [[46, 25], [5, 1]], with the cohort 4A row again derived by subtraction. The four printed percentages 64.8, 35.2, 66.2 and 33.8 matched.

Other arithmetic, which is not a check verdict: I compared 75 printed percentages from Tables 1 and 3 and from the Results text with integer count and denominator pairs. Every printed value falls within its rounding window of one decimal place. Several Table 1 rows use non-missing denominators that the footnote describes but does not print, such as 64 for previous treatment in cohort 4B. These were inferred and labelled as inferred. I also recomputed the exact Clopper-Pearson 95% intervals for the printed response rates and disease control rates in Table 2 and for the two PD-L1 subgroup response rates in the text. Each matches its printed interval to one decimal place. These intervals are derived values, not checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how the printed subgroup counts combine into the printed overall counts. The overall responder count of 36 of 58 equals the high-subgroup count of 32 of 47 plus the intermediate-subgroup count of 4 of 10. The overall n of 58 exceeds the subgroup sum of 57 by one. Footnote a attributes that one patient to missing CLDN18.2 status. The overall CR, PR and SD columns sum exactly. Derived: the overall PD count of 6 equals the subgroup sum of 5 only if that one patient had progressive disease as the best response. The printed sums do not show that this patient's category is PD, so the attribution is an inference.

For sensitivity, each single patient changes the overall response rate by 1.72 percentage points on the denominator of 58, and the high-subgroup response rate by 2.13 points on 47. One additional high-subgroup responder would give 70.21 percent, and one fewer would give 65.96 percent. One patient in the intermediate group of 10 moves its response rate by 10 points. The intermediate result is therefore unstable, a point the paper itself makes about the small intermediate group.

The printed values admit few integer counts. Among denominators up to 47, the printed 68.1 percent admits only 32 of 47. The printed 62.1 percent admits 36 of 58 among denominators up to 58, and also 18 of 29. Because the paper reports n = 58, the value 36 of 58 is the only count consistent with that denominator. The PD-L1 subgroup counts of 23 of 31 and 9 of 15 are derived from the printed 74.2 and 60.0 percent. Their sum of 32 equals the printed high-subgroup responder count, which is consistent with one high-subgroup patient lacking PD-L1 CPS, since 31 plus 15 gives 46 of 47.

Rounding bounds were computed, not asserted. For 68.1 percent the exact ratio must lie in the window 68.05 to 68.15. The value 32 of 47 is 68.085 and lies inside. For 62.1 percent the window is 62.05 to 62.15, and 36 of 58 is 62.069, inside. For 89.7 percent the window is 89.65 to 89.75, and 52 of 58 is 89.655, inside. The mechanism is arithmetic only. No value in this section comes from a figure image.

## Falsification Checks & Alternative Explanations

Denominator differences were examined as an alternative explanation. Table 1 reports 59 patients with measurable disease in cohort 4B and 63 in cohort 4A + 4B. Table 2 and the Results text use 58 for cohort 4B and 62 for cohort 4A + 4B. A one-patient difference in each case is consistent with the patient who lacked a post-baseline assessment and so fell outside the full analysis set of 70 of 71 in cohort 4B. The paper does not state this reconciliation. It was recorded and not counted as a defect.

The registry comparison was examined. The ClinicalTrials.gov umbrella record NCT03505320 lists one primary outcome, ORR for cohort 1, and an enrollment count of 143. The paper's Methods disclose that the cohort 4 endpoint was changed from ORR to PFS before dosing in cohort 4B, and the amendment history lists amendment 6 as the change that revised cohort 4 to PFS. Because the record is an umbrella record and the change is disclosed in the paper, the difference is recorded here and not counted as a registered-endpoint divergence. The stated first submission date of 29 March 2018 matches the registry first-submit date of 2018-03-29.

The Methods give a power of 70.37 to 76.13 percent for 50 patients with high CLDN18.2 expression, a one-sided 15 percent type I error, medians of 12 and 8.5 months, exponential survival, 12 months of accrual, 3 to 6 months of follow-up, and 20 to 25 events. The accrual model and the event-timing rule are not specified, so the power values were not recomputed and are not counted. Progression-free survival and overall survival medians and landmark rates depend on the Kaplan-Meier figures, which are images. They were not verified.

Because the design is single-arm, the randomized baseline-balance test (baseline_carlisle) does not apply. The cross-cohort comparisons in Table 1 are descriptive.

## Limitations & Scope of Verdict

REPRODUCED_CLEAN covers four contingency checks on printed counts in Tables 1 and 2, together with arithmetic consistency of the printed percentages and of the Table 2 confidence intervals. It does not assess trial validity, the appropriateness of the endpoint amendment, or the sample size. The survival estimates, the CONSORT figure and Extended Data Tables 1 to 7 are available in the JATS record only as images and were not parsed. The Table 3 counts were checked arithmetically and not as a contingency table, because that table has no cross-classification. Supplementary protocol and statistical analysis plan documents were not in the cached sources. Derived values in this report include the cohort 4A counts, the Fisher p-value, the Clopper-Pearson intervals, the rounding windows and the subgroup counts of 23 of 31 and 9 of 15. Each is labelled as derived where it appears. The verdict describes only whether the printed numbers reproduce from the printed inputs.
