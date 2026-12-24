# Audit Report: Phase II randomised study of magrolimab combined with bevacizumab-FOLFIRI in patients with previously treated advanced inoperable metastatic colorectal cancer.

- Work ID: `nutr-pmc13098452`
- Track: `nutrition-epi`
- DOI: `10.1016/j.esmogo.2026.100324`
- PMCID: `PMC13098452`
- Journal: ESMO gastrointestinal oncology

## Target Work & Canonical Source Anchors

- `pmc_pmc13098452` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13098452&retmode=xml` (SHA-256: `1597f409bb86222ab4d859c2f68bbf66466c6e7a0ba2ff391504cae05fc52d8f`)
- `ctgov_nct05330429` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05330429` (SHA-256: `e1d61cb7e84ebb045b2b3fd2a99035d379ead7232d4cfdc57b635a09dab36506`)
- `ctgov_nct05382442` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05382442` (SHA-256: `4ca5901c554831e3fe8feb99f1143bc42ace9a74ed1e3ba61d18f10bcb39eba9`)

The target is a 2026 ESMO Gastrointestinal Oncology report of a randomized Phase II study of magrolimab plus bevacizumab-FOLFIRI in previously treated metastatic colorectal cancer (DOI 10.1016/j.esmogo.2026.100324). The text states that 77 patients had enrolled at data extraction on 26 July 2024: 10 in the safety run-in cohort, 44 randomly assigned to the magrolimab arm, and 23 randomly assigned to the control arm. Two control-arm patients did not receive treatment, which is consistent with the adverse-event denominator of 21 in Table 2. The precheck parsed three tables in the JATS XML, one figure, and two registry records (NCT05330429 and NCT05382442). The registry records were not compared with the paper in this audit. No figure image was read. Every value in this report is either printed in a table or text (labelled printed), or computed from printed values by the code described in each section.

## Audited Claims & Verbatim Quotes

The primary response claim is that the confirmed objective response rate was 13.6% in the magrolimab arm and that no responses were observed in the control arm. The Results state: "In the magrolimab arm, the confirmed ORR was 13.6% (all PRs)" and "No responses were observed in the control arm." Table 3 prints "ORR (95% CI), % 13.6 (5.2-27.4) 0 (0-14.8)" and "PR, n (%) 6 (13.6) 0". The Methods state: "For ORR, 95% CIs were based on the Clopper-Pearson exact method." The Table 1 race claim is tested through the printed rows "Asian 0 5 (11.4) 5 (9.3) 2 (8.7)" and "Black or African American 1 (10.0) 4 (9.1) 5 (9.3) 1 (4.3)", with the arm sizes printed in the header "Randomised cohort (n = 23)". The Results also state that "most patients had received at least one prior regimen in the metastatic setting (95.5% and 95.7%)." Each quote used by a sealed check is carried in that check's source locator in proof.json.

## Deterministic Forensic Verification

Rows run and sealed. Two checks were run under the contingency kernel and sealed, both returning REPRODUCED_CLEAN:
1. Table 3 response partition, two arms by five categories (CR, PR, SD, PD, discontinued before first assessment), with row totals 44 and 23 and seven printed percentages. Computed sums: magrolimab 0 + 6 + 28 + 5 + 5 = 44; control 0 + 0 + 16 + 3 + 4 = 23. The discontinued counts (5 and 4) come from footnote c, which prints them with percentages 11.4 and 17.4. Recomputed percentages: 6/44 = 13.6, 28/44 = 63.6, 5/44 = 11.4, 5/44 = 11.4, 16/23 = 69.6, 3/23 = 13.0, 4/23 = 17.4. All match at one decimal.
2. Table 1 race, two randomised arms by four categories, with row totals 44 and 23 and eight printed percentages. Computed sums: magrolimab 5 + 4 + 31 + 4 = 44; control 2 + 1 + 19 + 1 = 23. Recomputed percentages: 5/44 = 11.4, 4/44 = 9.1, 31/44 = 70.5, 4/44 = 9.1, 2/23 = 8.7, 1/23 = 4.3, 19/23 = 82.6, 1/23 = 4.3. All match at one decimal.

Sibling variables in Table 1, run on the same partition logic before counting the race check. Sibling blocks that reconcile exactly: prior regimens in all four columns (44, 54, 23, and 10); ECOG in the randomised and combined columns (44 and 54), with the control column listing 21 of 23 and 2 missing as disclosed in footnote c. Sibling blocks that fail, listed without being counted: (a) prior lines in the metastatic setting sum to 42 of 44 in the randomised magrolimab column, 52 of 54 in the combined column, and 22 of 23 in the control column; (b) region sums to 44 of 54 in the combined column, and KRAS sums to 44 of 54 in the combined column, because the SRI cohort is marked NA in those rows while the printed percentages use denominator 54. Sex and liver metastases are single-category rows, so no partition check applies to them.

Other rows run, reported only. Table 2 contains 122 printed percentages at one decimal. All 122 reproduce from the printed count and column denominator, with zero mismatches; 54 cells carry no percentage. The adverse-event rows are not a partition, so this is not a conservation check. The exact binomial 95% intervals for the ORR and DCR rows of Table 3 were recomputed. Magrolimab ORR 6/44 gives 5.17 to 27.35 (printed 5.2 to 27.4). Magrolimab DCR 34/44 gives 62.16 to 88.53 (printed 62.2 to 88.5). Control ORR 0/23 gives 0.00 to 14.82 (printed 0 to 14.8). Control DCR 16/23 gives 47.08 to 86.79 (printed 47.1 to 86.8). All four match at one decimal. No check type in the kernel covers binomial intervals, so these were not sealed.

Row counts: 8 Table 1 blocks were examined (race, region, ECOG, KRAS, prior regimens, prior lines, sex, and liver metastases), 1 Table 3 response partition with 2 arms was examined, 122 Table 2 percentages were recomputed, and 4 binomial intervals were recomputed. Rows run through the kernel: 2. Rows sealed: 2. Checks sealed: 2 of 2 partition checks, and both returned REPRODUCED_CLEAN. Rows near a threshold: the magrolimab ORR upper bound of 27.35 sits at the rounding boundary for printed 27.4, but it rounds to 27.4 at one decimal and so matches.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path used by both sealed checks: printed counts, then the arm denominator, then recomputed percentages, then the printed percentage. The percentages are sensitive to single-count changes. A PR count of 7 in the magrolimab arm would give 15.9 percent, not the printed 13.6. In the race check, a White count of 32 in the magrolimab column would give 72.7 percent, not the printed 70.5. These sensitivities are arithmetic only. They show that the printed percentages pin the counts, and they do not test whether the response assessments were correct.

The prior-lines discrepancy is most consistent with a zero-prior-line group that the table does not print. The text's 95.5% and 95.7% equal 42 of 44 and 22 of 23, which are exactly the listed prior-line totals. If the missing 2 (magrolimab) and 1 (control) patients had no prior metastatic line, the table would sum to the arm sizes, but that category is not printed, so the explanation is an inference and is not sealed.

## Falsification Checks & Alternative Explanations

The following discrepancies were found and not counted. None is sealed as a finding, and each is recorded here for the reader.

1. Prior lines in the metastatic setting. Listed counts are 42, 52, and 22 against arm sizes 44, 54, and 23. The shortfall of 2, 2, and 1 is not explained by any printed row. The text's percentages of 95.5 and 95.7 are consistent with a zero-line group that is not printed. This is treated as an unresolved omission, not as a single-cell typo, because changing one printed cell to close the gap would contradict the combined column, which implies zero randomised patients in the 2-line category.
2. Region and KRAS, combined column. Listed counts sum to 44 against 54. The SRI cohort is marked NA in those rows, and the footnote for region says the variable was assessed in the randomised cohort only. The printed percentages in the combined column, such as 37.0 for US region (20 of 54), use the full 54, while the stated assessment base would be 44 (20 of 44 gives 45.5). The printed percentages are arithmetically correct for denominator 54 but do not match the footnote's assessment base. This is recorded as a denominator choice the paper does not state in the percentage rows.
3. Table 1 ECOG, control column. Two missing values are disclosed in footnote c, so this is an explained gap, not a finding.
4. Registration status is not part of this audit. The two registry records were present in the cache but were not compared with the paper's outcomes or enrollment.
5. Supplementary Figure S1 and Table S2 were not retrieved. The patient flow and protocol deviations could not be checked against the printed counts.

Alternative explanations for the sealed checks: the sealed checks confirm internal arithmetic only. They do not test the assessment of response, the independence of the randomisation, or the handling of discontinued patients beyond the printed counts.

## Limitations & Scope of Verdict

The verdict covers two partition checks in this paper, one for the Table 3 response categories and one for the Table 1 race split in the two randomised arms, plus the arithmetic of the printed percentages those checks use. It does not verify the trial's efficacy analyses, hazard ratios, survival curves, or safety tabulations beyond the percentages printed in Table 2. The prior-lines and combined-column discrepancies are recorded and not counted, so the verdict does not depend on them. No supplementary file was retrieved, and no figure image was read. The verdict makes no statement about the clinical meaning of the response rate, which the authors describe with a small number of responders.
