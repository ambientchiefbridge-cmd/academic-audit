# Audit Report: Community-based mental health treatments for survivors of torture and militant attacks in Southern Iraq: a randomized control trial

- Work ID: `appl-pmc4605204`
- Track: `applied-econ`
- PMCID: `PMC4605204`
- Journal: BMC Psychiatry (2015)

## Target Work & Canonical Source Anchors

- `pmc_pmc4605204` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4605204&retmode=xml` (SHA-256 as recorded in `source_snapshot.json`)

The trial is a parallel, two-site, two-arm, single-blinded, wait-list controlled randomized trial in Southern Iraq. Community mental health workers delivered CETA at one site (99 CETA intervention, 50 wait-list controls), and cognitive processing therapy (CPT) was delivered at a second site (129 CPT intervention, 64 wait-list controls). The Results text states 193 persons were randomized, 22 intervention participants dropped out, and the analysis was intention-to-treat. The Methods describe multilevel models with community mental health worker and client as random effects, and a time-by-group interaction, to estimate the net difference. The trial is registered as NCT01177072. Five tables are present: Table 1 (CETA baseline), Table 2 (CPT baseline), Table 3 (CPT controls against CETA controls), Table 4 (CETA intervention against controls) and Table 5 (CPT intervention against controls).

## Audited Claims & Verbatim Quotes

Three claims were sealed. The first is the CPT intervention sample size: Table 2 prints "N 129 64", the Results text gives 129 intervention participants and 64 controls, and the Table 5 column header prints "CPT Intervention ( N = 154)". The second is the Table 5 column arithmetic: the header and caption print "CPT Controls ( N = 64)" and "( N = 193)", and 154 + 64 = 218, not 193. The third is the CETA intervention education 'None' cell in Table 1, printed as "15 (15.0)" with the column total "N 99 50".

Claims relied on but not sealed: the Methods sentence describing the multilevel models and the net difference; the Table 4 and Table 5 footnote "Model-estimated difference at post-test" (the Methods describe an interaction, not a post-test difference); and the Results statement that all 99 and 50 CETA participants were included in the ITT analysis.

## Deterministic Forensic Verification

Rows run and sealed. Three rows were sealed (listed above). Sixty-six count-and-percentage pairs in Tables 1 and 2 were run through the contingency kernel: 65 reproduce at one decimal, and the one that does not is the education cell sealed as a finding. Column totals reconcile to 99, 50, 129 and 64. Ninety cross-table matched comparisons were run for the control arms (Table 3 against Table 4 for CETA controls, 36 comparisons; Table 3 against Table 5 for CPT controls, 36 comparisons; Tables 1 and 2 baseline means against Tables 3, 4 and 5, 18 comparisons). Forty-one of the 90 were flagged by the matched kernel at the 0.01 tolerance (two two-decimal cells) or 0.055 (one-decimal against two-decimal). Net effects were checked against the difference between the two arms' pre-post changes for all twelve printed rows across Tables 3, 4 and 5; all twelve agree within the 0.01 rounding tolerance of two-decimal change values.

Flagged cells not sealed. The flagged set comprises 18 CETA-control cells (Table 3 against Table 4: baseline and follow-up, mean and both CI bounds, for anxiety, depression and function), 20 CPT-control cells (Table 3 against Table 5: a subset of baseline and follow-up mean and CI bounds across all four scales), and three one-decimal cells (Table 1 CETA control depression 1.3 against 1.24 in Table 4 and 1.20 in Table 3; Table 2 CPT control Harvard 1.5 against 1.57 in Table 3). In every control-arm comparison the offset is the same at baseline and follow-up within each scale, and the pre-post change is identical across tables. For the means, Table 3 is lower than Table 4 for CETA controls by 0.01 to 0.04, and higher than Table 5 for CPT controls by 0.02 to 0.04. The Methods say the treatment effects come from multilevel models, but the paper does not state whether the level columns in these tables are raw means or model-estimated marginal means, and no adjusted values are printed. The tables print different intraclass correlations for the same scale (for example 0.30 in Table 3, 0.12 in Table 4 and 0.24 in Table 5 for the Harvard scale), so each table comes from a separately fitted model on a different sample. Model-estimated levels for the same controls can differ between such models. The matched kernel check requires both cells to share the same adjustment, and that condition is not met here, so its flags on these cells are not valid failures and were not sealed. If the columns were raw means, the cells should agree, and the paper does not say which they are. The inventory records each family separately.

Non-sealed numeric results. The participant-flow counts in the Figure 1 text (587 screened, 165 eligible, 149 randomized for CETA; 265 screened, 218 eligible, 193 randomized for CPT) were checked only where they coincide with printed table counts (149 = 99 + 50 and 193 = 129 + 64). The effect-size column could not be recomputed because the pooled standard deviations are not printed. The categorical percentages in Tables 1 and 2 are covered by the contingency check above.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Counterfactual for the sealed sample-size discrepancy: if the CPT intervention arm were 154, the arm sizes in Table 5 would total 218, which is the printed number eligible in the Results text, and the printed total of 193 would then be inconsistent with Table 5's own columns. If it were 129, Table 5's header would be wrong and the column sum would be 193, matching the caption, Table 2, and the Results text. The derived sum 154 + 64 = 218 and the difference from 193 (25 participants) are derived values; the 129, 64 and 193 values are printed.

Sensitivity of the control-arm offsets. The offsets are derived from printed values: CETA controls, Table 3 minus Table 4 is -0.01 (Harvard), -0.02 (anxiety), -0.04 (depression) and -0.04 (function) at baseline, with the same offsets at follow-up. CPT controls, Table 3 minus Table 5 is +0.02, +0.02, +0.02 and +0.04 at baseline, with the same offsets at follow-up. Pre-post changes are identical in each pair. This audit does not reproduce either basis, so the offsets cannot be attributed to one.

The net-effect arithmetic was checked as a sensitivity test: the printed net effects equal the difference between the two arms' pre-post changes for all twelve rows, within the rounding tolerance of the printed changes. The net effects therefore do not depend on which level columns are used.

## Falsification Checks & Alternative Explanations

For the CPT sample size, the matched-context fields were checked: the Table 2 and Table 5 cells describe the same ITT arm, endpoint and population. The alternative explanations considered were: (a) rounding, which cannot account for a difference of 25; (b) a different analysis population of 154, which the Methods and Results do not describe; (c) the 22 intervention dropouts stated in the Results, which give 107 rather than 154 if subtracted from 129; the one printed figure that yields 154 is the 218 participants eligible minus the 64 controls (218 - 64 = 154), a derived coincidence that the paper does not state as an explanation; and (d) a typographical error in the Table 5 header, which the printed total of 193 and the text's 129 are consistent with. The paper does not explain 154, and the sealed finding is stated without assigning a cause.

For the Table 5 column arithmetic, the alternative of omitted or excluded participants was checked: exclusions would make the column counts sum to less than the total, while here they sum to 25 more. The text's 193 is consistent with the caption, so the total itself is not in doubt.

For the education percentage, the contingency kernel's margin check was run on the printed column with a single reported total of 99, and the only anomaly was the percentage mismatch. The footnote in the cached JATS carries no missing-data or rounding statement, so no footnote can explain the difference.

For the 41 unsealed control-arm cells, the alternatives checked were: rounding (exceeds the tolerance), a different arm or subset (the N values match), and a changed time point (labels match). The remaining alternative, an unstated estimation basis for the level columns, cannot be rerun because no adjusted values are printed. These cells are recorded in the examination inventory as inconclusive with that reason.

## Limitations & Scope of Verdict

The audit used the cached JATS article only. Supplementary files were not in the cached source and were not reviewed. Figure 1 and Figure 2 are image-only in the cached source, and no value read from a figure was used in any sealed row. The ClinicalTrials.gov record for NCT01177072 was not retrieved, so registry comparison was not performed. Individual-level data are not in the cached source, so the multilevel models could not be re-estimated; the net effects and effect sizes were not reproduced beyond the arithmetic check above.

The verdict is limited to the printed tables and text. The three sealed findings are count and percentage discrepancies within the printed material. The forty-one unsealed control-arm cells are reported with the reason that they depend on an estimation basis the paper does not state. The audit makes no claim about the cause of any discrepancy, and it does not assess the trial's conclusions beyond the arithmetic checks described.
