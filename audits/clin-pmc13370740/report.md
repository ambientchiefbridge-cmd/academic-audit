# Audit Report: Abdominal-only Compression Garments Reduce Orthostatic Tachycardia and Improve Symptoms in Patients With Postural Orthostatic Tachycardia Syndrome

- Work ID: `clin-pmc13370740`
- Track: `clinical-trials`
- DOI: `10.1016/j.cjca.2025.11.038`
- PMCID: `PMC13370740`
- Journal: Canadian Journal of Cardiology (author manuscript, NIHPA)

## Target Work & Canonical Source Anchors

This audit covers one open-access clinical trial report on commercially available abdominal compression garments in adults with postural orthostatic tachycardia syndrome (POTS). The canonical text is the PMC JATS XML for PMC13370740 (`https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13370740&retmode=xml`, SHA-256 `38f06e6f0100f3569dcfe238310c441e09c3aa3f7c632fadddfcc1492ec74a00`). The trial registration record used as a second anchor is NCT04881318 on ClinicalTrials.gov (`https://clinicaltrials.gov/api/v2/studies/NCT04881318`, SHA-256 `c32a612bbdbabe45933516ce61afdf14faba294847bdef0318ec7c3a9ed2e0fa`). The registration record was retrieved and cached but was not compared field by field with the paper in this audit. The article carries a CC BY 4.0 license, which permits the verbatim quotations used below with attribution.

The design is a before-versus-after study with four standing tests on one study day (AM-OFF, AM-ON, PM-ON, PM-OFF). The participant counts that drive the checks are: 25 enrolled, 3 withdrawn, 22 completers, 4 removed during data analysis, and 18 analysed. The analysed group is described as 18 female patients. The text cites Figure 1 for the analysed count. Figure 1 was not inspected, because no figure image was cached for this bundle.

## Audited Claims & Verbatim Quotes

The audited claims are the printed participant counts and the printed percentages that depend on them. Each claim below is tied to a verbatim passage extracted with `desk.py quote`.

- Enrolment: "Twenty-five participants between 19 and 54 years of age were enrolled in the study" (Methods, Study participants).
- Withdrawals: "Three participants withdrew from the study before completing the protocol" (Methods, Study participants).
- Removals: "Of the 22 participants who completed the study protocol, 4 were removed during data analysis" (Methods).
- Analysed group: "Therefore, 18 participants were included in the analysis" (Methods, Types of compression garments section).
- Denominator for the pre-study questionnaire: "Prior to the study, all participants (n = 18) reported regular use of compression garments" (Results).
- Use frequency: "39% (n = 7) reported only when doing specific activities; 28% (n = 5) reported every day; 17% (n = 3) reported every day for only part of the day; and 17% (n = 3) reported only when symptoms were worse" (Results).
- Race: "Most participants (n = 16, 89%) identified their race as White" (Results).
- Garment type worn most often: "56% (n = 10) reported abdominal compression (shapewear or shorts); 28% (n = 5) reported waist-high tights; and 16% (n = 3) reported knee-high or thigh-high stockings" (Results).

Table 1 reports paired comparisons as medians with 25th to 75th percentile ranges and P values from paired t tests or Wilcoxon signed-rank tests. The abstract restates several of these medians and P values. Those values were read and compared by eye, but they were not run through a kernel check, for the reasons given in the falsification section.

## Deterministic Forensic Verification

Four kernel rows were run and four were sealed. All four use integer counts printed in the text, and each carries a verbatim methods quotation. The enrolment count is printed in words ("Twenty-five"), so it cannot be bound to a numeric token, and the 25 to 22 stage was therefore not sealed as a check. The 22 completers are the stage that was checked.

- chk-1 (`claim_consistency`, flow): the completers (22) split into 18 analysed and 4 removed, with 18 + 4 = 22 computed from the printed counts. Result: consistent.
- chk-3 (`contingency`, one row): use-frequency counts 7, 5, 3, 3 sum to 18. Each printed percentage reproduces at integer precision: 7/18 = 38.89 rounds to 39; 5/18 = 27.78 rounds to 28; 3/18 = 16.67 rounds to 17 (both printed as 17). Result: consistent.
- chk-4 (`contingency`, one row): race counts 16, 1, 1 sum to 18. The printed 89 percent reproduces from 16/18 = 88.89. Result: consistent.
- chk-5 (`contingency`, one row): garment-type counts 10, 5, 3 sum to 18. The printed 56 percent reproduces from 10/18 = 55.56, and the printed 28 percent from 5/18 = 27.78. The printed 16 percent is not checked here; see the sensitivity section.

Substantive checks: three contingency checks (chk-3, chk-4, chk-5) and one flow check (chk-1). All seven printed percentages in these checks reproduce at integer precision except one, which is excluded below.

The Table 1 rows could not be run. The table prints medians and interquartile ranges, and the P values depend on the paired-sample data and the Wilcoxon statistic, neither of which is printed. Percentage changes in heart rate are also printed only as medians, and medians of ratios cannot be recombined from the printed medians of their components. These rows are therefore listed as not recomputable rather than as passing or failing.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the participant funnel and the three garment-count tables that were checked. Printed values are the 25, 22, 18, 4, 3 counts and every printed percentage. Derived values are the reconciliation sums and every percentage recomputed from a count over 18. No value was read off a figure image.

The one printed percentage that does not reproduce is the 16 percent (n = 3) for knee-high or thigh-high stockings in the garment-type sentence. Three of 18 is 16.67 percent, which rounds to 17, so the printed 16 misses its rounding bound of 15.5 to 16.5 by 0.17 points. Under the 0.2-point rule that governs non-findings in this audit, this discrepancy is listed here and kept out of the checks. The same three-count row gives 17 percent in the use-frequency paragraph, which is consistent with 3/18.

A second percentage that was examined is the statement that most participants used abdominal shapewear, printed as 80 percent with a reference to Figure 1. No integer count out of 18 gives 80 percent. The nearest values are 14 of 18 (77.78 percent) and 15 of 18 (83.33 percent), so the printed figure does not match the analysed denominator. The value 20 of 25 is exactly 80.00 percent, which would match a denominator of 25 enrolled participants. The text does not state which denominator the 80 percent uses, and the figure was not read, so this is recorded as an unresolved denominator question and not counted.

Sensitivity of the flow checks is zero, because both are exact integer subtractions with no rounding. Sensitivity of the percentage checks is large at this sample size: at 18 analysed participants, one participant changes a percentage by about 5.6 points, so each printed integer percentage is informative only at the level of single participants.

## Falsification Checks & Alternative Explanations

Each conservation-style check was run on its sibling tables in the same section, as the bundle rules require. The garment-type table (10 + 5 + 3 = 18), the use-frequency table (7 + 5 + 3 + 3 = 18), and the race table (16 + 1 + 1 = 18) all sum to the analysed denominator. The garment-type 16 percent is the only sibling percentage that fails, and it is listed in the sensitivity section above. The medication rows (beta-blockers 56 percent, n = 10; ivabradine 11 percent, n = 2; midodrine 22 percent, n = 4; methyldopa 11 percent, n = 2; pyridostigmine 11 percent, n = 2) are printed as multi-select categories, so they are not a partition, and they were not summed. Each printed percentage in that list reproduces from its count over 18.

Alternative denominators were considered. For the garment-type percentages, a denominator of 25 would reproduce 56, 28, and 16 percent exactly, but only with counts of 14, 7, and 4, which differ from the printed counts of 10, 5, and 3 and sum to 25 rather than 18. The paper states n = 18 for the same questionnaire paragraph and names the count 3 for the 16 percent, so the 25 alternative is not treated as a benign explanation of the printed counts. For the shapewear 80 percent, the 25 alternative does reproduce, which is why that item is recorded as an unresolved denominator question.

Explanations that would produce a mismatch without an error in the paper were also considered. The participant flow reconciles without any unexplained step: three withdrawals are listed with reasons, four removals are listed with reasons, and the analysed count of 18 matches the Methods statement. Medication-related heart-rate effects were not re-estimated. The paper reports that one participant did not hold methyldopa and still met the POTS heart-rate criterion on the study day. The removal reasons listed in the text (a junctional rhythm and three protocol errors) do not include medication use. No retraction, expression of concern, or prior public scrutiny was flagged by precheck. The reference-level citation lookup returned an HTTP 400 error and checked zero references, so that part of the screen is incomplete.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the five count and percentage checks listed above. It does not extend to the Table 1 P values, the medians and interquartile ranges, the abstract's paired-test statistics, or the sample-size statement that 20 participants would give 80 percent power, because none of these can be recomputed from the printed summaries. The power statement is a design claim that would need the assumed standard deviation and the test specification, which are described in prose but are not recomputed here.

The supplementary material was identified by precheck (Supplemental Tables S1 to S5 are cited in the text) but was not fetched or audited. Figure 1 and the other figures were not read. Results that depend on individual participant data, including the Holter-derived heart-rate traces and the orthostatic index, cannot be checked from this bundle.

The verdict is limited to internal consistency of the printed counts and percentages. It makes no statement about the clinical effect of the garments, about the trial design, or about the reported symptom scores.
