# Audit Report: CPAP treatment persistence following nasal procedures in obstructive sleep apnea: a real-world claims-based analysis of 1.3 million patients.

- Work ID: `appl-pmc13282823`
- Track: `applied-econ`
- DOI: `10.1080/13696998.2026.2671550`
- PMCID: `PMC13282823`
- Journal: Journal of medical economics

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record, retrieved as `pmc_pmc13282823` (`jats_xml`) from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13282823&retmode=xml` (SHA-256: `1936b764e1335e636946f57b9f1f65d2f1d5617f3223e7656aeb7c770697694e`).

The study is a retrospective cohort analysis of the Komodo Health Sentinel Database for 2020 to 2026. Adults with sleep apnea (ICD-10 G47.3x) who initiated CPAP were assigned to six mutually exclusive cohorts by the nasal procedure performed after CPAP initiation. The printed cohort sizes in Table 1 are 1,297,292 (no nasal surgery), 24,575 (septoplasty), 12,995 (other nasal surgery), 758 (functional rhinoplasty), 3,910 (functional rhinoplasty with septoplasty), and 920 (temperature-controlled radiofrequency, TCRF, nasal valve remodeling). The abstract prints the total as 1,340,450. The primary outcome is CPAP discontinuation, a gap of 180 days or more between PAP-related claims.

Three kinds of values appear below. Printed values are copied from the article's abstract or tables. Derived values were computed in this audit from printed values. No values were read from figure images; the three figures were not used.

## Audited Claims & Verbatim Quotes

The abstract states the overall rate: "Among 1,340,450 CPAP initiators, the overall discontinuation rate was 29.0%." This is a printed value.

Table 2 prints the cohort counts and rates. The verbatim row for the no-surgery cohort reads: "No Surgery 1,297,292 378,178 29.2% 76.1% 61.2% 52.5%". The TCRF row reads: "TCRF 920 162 17.6% 84.2% 72.9% 72.0%". The table footnote states: "TCRF 3-year estimate based on 1 patient at risk; interpret with caution."

Table 1 prints the cohort sizes in its header row, beginning: "Baseline characteristics of the study population. Characteristic No Surgery ( n = 1,297,292)". The Methods state: "OSA patients were classified into six mutually exclusive cohorts based on the type of nasal procedure performed after CPAP initiation."

Table 3 prints unadjusted, adjusted, and stratified hazard ratios with 95% intervals. Table 4 prints primary adjusted and IPCW hazard ratios with a delta column and p-values. Table 5 prints sensitivity hazard ratios. These hazard ratios were read as printed and were not re-estimated, because patient-level claims data are not available to this audit.

## Deterministic Forensic Verification

Two checks were sealed, both at REPRODUCED_CLEAN.

chk-1 (`contingency`) takes the six cohort rows as event and non-event counts. Row totals equal the printed cohort sizes. Each printed discontinuation rate was recomputed as events divided by cohort size: No Surgery 378,178 / 1,297,292 = 29.1513 percent (printed 29.2); septoplasty 6,255 / 24,575 = 25.4527 (printed 25.5); other nasal surgery 3,356 / 12,995 = 25.8253 (printed 25.8); functional rhinoplasty 215 / 758 = 28.3641 (printed 28.4); functional rhinoplasty with septoplasty 990 / 3,910 = 25.3197 (printed 25.3); TCRF 162 / 920 = 17.6087 (printed 17.6). The summed events are 389,156 and the summed cohort sizes are 1,340,450, giving 29.0317 percent (printed 29.0 in the abstract). All seven printed values reproduce at one decimal.

chk-2 (`supplement_conservation`, mode `denominator_conservation`) takes the six Table 1 cohort sizes as mutually exclusive subgroups. They sum to 1,340,450 (derived), which equals the abstract total with zero declared exclusions. The Methods statement of mutual exclusivity is quoted in the check.

The two checks use the same six cohort sizes as inputs. chk-1 tests printed event rates against those sizes, and chk-2 tests whether the sizes conserve the printed total. They are counted as two checks because they test different printed statistics. If the orchestrator treats them as one check, the REPRODUCED_CLEAN verdict does not meet the two-check floor.

Derived values not counted as checks: the unadjusted functional rhinoplasty hazard ratio 0.89 (0.75 to 1.06) with printed p = 0.192. Using the corner values of the rounding intervals for the hazard ratio and both interval limits, the derived two-sided p lies between 0.152 and 0.224, and the printed value is inside that range. The E-value of 2.61 for the TCRF hazard ratio of 0.62 is reproduced (derived 2.607), and the E-value for the upper interval limit of 0.72 is reproduced at 2.12 (derived 2.124). No check type in the kernel covers E-values, so these are recorded but not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from the printed cohort counts to the two sealed checks. The rounding margin for each rate is the distance from the derived value to the nearest rounding midpoint. The margins are small for two rates. The no-surgery rate is 29.1513 (derived), 0.0013 above the 29.15 midpoint, so it rounds to the printed 29.2 with little room. The septoplasty rate is 25.4527 (derived), 0.0027 above the 25.45 midpoint, so it rounds to the printed 25.5. The other rates sit further from their midpoints: other nasal surgery 0.0247, functional rhinoplasty 0.0141, functional rhinoplasty with septoplasty 0.0303, TCRF 0.0413, and the overall rate 0.0183, each measured as derived distance to the nearest midpoint.

The Table 4 delta column for other nasal surgery prints -0.03. The printed IPCW hazard ratio is 0.83 and the printed primary hazard ratio in Table 4 is 0.88. Their difference is -0.05 (derived). Using the corner values of the rounding intervals, the difference lies between -0.06 and -0.04, so the printed -0.03 falls outside. A primary hazard ratio of 0.86, the value printed in the abstract, gives a difference of -0.03 and falls inside the corresponding range of -0.04 to -0.02. This is a counterfactual check of which primary value the delta column appears to use. It is not counted as a finding.

## Falsification Checks & Alternative Explanations

Abstract and table values disagree for three cohorts. The abstract gives other nasal surgery as HR 0.86 (0.83-0.89), while Table 3 and Table 4 give 0.88 (0.84-0.92) in every column. The abstract gives functional rhinoplasty as HR 0.90 (0.78-1.02), while the stratified column of Table 3 gives 0.90 (0.79-1.03). The abstract gives septoplasty as 0.87 (0.84-0.89), while Table 3 gives 0.87 (0.85-0.89). These mismatches are in the text and in single table cells that the other cells contradict, so they are recorded as discrepancies and not counted as findings.

The design gives an alternative explanation that is not a computational error. Surgical cohorts were indexed at the first qualifying nasal procedure after CPAP initiation. The no-surgery control group was assigned a pseudo-index date by random selection from nine offsets after CPAP initiation. The Methods describe this design difference, and the authors add early offsets so that controls populate the zero-to-six-month tenure window. Differences in index timing and in how controls were identified could contribute to the reported hazard ratios, and this audit does not test that.

The paper notes that the 180-day gap definition may misclassify patients who obtain supplies outside the claims system. The paper's sensitivity analyses vary the gap threshold from 90 to 365 days, and those values were read as printed. The TCRF 3-year persistence of 72.0 percent rests on one patient at risk, as the table footnote states, and it is not used in any check here.

## Limitations & Scope of Verdict

The verdict covers only the deterministic recomputation of the cohort counts and rates in Tables 1 and 2 and the abstract total. The two sealed checks show that the printed counts and rates are arithmetically consistent with one another. They do not test the hazard ratios, the coarsened exact matching, the inverse probability of censoring weighting, the sensitivity analyses, or the causal interpretation.

Precheck flagged one supplement for this article. The supplement was not examined in this audit. Patient-level claims data are not available to this audit, so no re-estimation of the hazard ratios was possible. The verdict does not evaluate whether the chosen comparator or the claims coding is appropriate for the question.
