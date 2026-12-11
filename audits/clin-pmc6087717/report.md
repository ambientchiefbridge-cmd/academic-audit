# Audit Report: Moxetumomab pasudotox in relapsed/refractory hairy cell leukemia.

- Work ID: `clin-pmc6087717`
- Track: `clinical-trials`
- DOI: `10.1038/s41375-018-0210-1`
- PMCID: `PMC6087717`
- Journal: Leukemia

## Target Work & Canonical Source Anchors

- `pmc_pmc6087717` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6087717&retmode=xml` (SHA-256: `0bc6e8b7480b56b14d032ae043512991580af85152588fde50f2f92ef589e6a2`)

The target is a single-arm, open-label pivotal study (ClinicalTrials.gov NCT01829711) of moxetumomab pasudotox in adults with relapsed or refractory hairy cell leukemia, published in Leukemia in 2018. Eighty patients were enrolled and treated across 32 centers. The primary end point is durable complete response assessed by blinded independent central review, with hematologic remission maintained for more than 180 days. The cached JATS record contains three tables. Table 1 gives baseline characteristics, Table 2 gives response and minimal residual disease (MRD) status with exact 95 percent intervals, and Table 3 gives adverse events. The cached ClinicalTrials.gov record lists enrollment of 80 (actual), which matches the paper.

## Audited Claims & Verbatim Quotes

Flattened table text is quoted as returned by `desk.py quote`. Spacing around superscripts and parenthetical percent signs follows that output.

- Table 2, blinded and investigator response rows: "Complete response, n (%) 33 (41.3) 41 (51.3) 95% confidence interval 30.4, 52.8 39.8, 62.6 Complete response, minimal residual disease negative, n (%) 27 (33.8) 26 (32.5) 95% confidence interval 23.6, 45.2 22.4, 43.9 Partial response, n (%) 27 (33.8) 27 (33.8) Objective response rate (complete or partial response), n (%) a 60 (75.0) 63 (78.8)"
- Table 2, footnote a: "Two-sided confidence interval was calculated using the exact probability method based on the binomial distribution"
- Table 1, ECOG: "Eastern Cooperative Oncology Group performance status—no. (%) 0 49 (61.3) 1 29 (36.3) 2 2 (2.5)"
- Table 1, race: "Race (excluding patients enrolled in France [ n = 8] White, n (%) 70 (97.2) Black, n (%) 1 (1.4) Asian, n (%) 1 (1.4)"
- Table 3, all-grade adverse events: "Edema peripheral 31 (38.8%) 0 Nausea 28 (35.0%) 2 (2.5%) Fatigue 27 (33.8%) 0 Headache 26 (32.5%) 0 Pyrexia 25 (31.3%) 1 (1.3%)"
- Results text, MRD among complete responders: "Among complete responders, 27 (85%) patients achieved minimal residual disease negativity as assessed by immunohistochemistry"
- Statistical analysis: "Durable complete response rate was constructed using the exact probability method (Clopper-Pearson exact interval)."

The audited claims are the printed counts, denominators, percentages and exact intervals in Tables 1 to 3, and the Results sentence quoted above, which repeats a value that also appears in the abstract.

## Deterministic Forensic Verification

Four contingency checks are counted in the bundle. The kernel reruns each check during sealing.

- chk-1 (REPRODUCED_CLEAN): blinded-review complete responses (33) and partial responses (27) sum to the printed objective response count of 60, and the printed percentages 75.0, 41.3 and 33.8 reproduce from the counts over 80.
- chk-2 (REPRODUCED_CLEAN): the three ECOG groups (49, 29 and 2) sum to 80, and their printed percentages reproduce.
- chk-3 (REPRODUCED_CLEAN): ten all-grade adverse event rows from Table 3 reproduce at one decimal over 80.
- chk-4 (REPRODUCED_CLEAN): the race categories (70, 1 and 1) sum to 72, which is 80 minus the 8 French patients named in the row label. The printed percentages reproduce on 72.

Beyond the counted checks, I computed exact Clopper-Pearson 95 percent intervals (derived) for all eight printed Table 2 intervals. Each reproduces at one decimal, including 30.4 to 52.8 for 33 of 80, 39.8 to 62.6 for 41 of 80, and 68.2 to 87.1 for 63 of 80. I also tested 49 printed Table 3 percentages over the denominator 80 (derived). None fails under half-up or half-even rounding. Twelve values are exact ties (for example 25 of 80 prints as 31.3), and the printed value follows half-up rounding. The one-sided exact binomial p for 24 of 80 against 13 percent is about 5.4e-5 (derived), which is consistent with the statement that the lower bound exceeds 13 percent.

Two discrepancies were found and are reported without being counted as defects. First, in the investigator column of Table 2 the printed complete response (41) and partial response (27) sum to 68 (derived), while the printed objective response is 63 (78.8 percent). 63 of 80 is 78.75 percent (derived), so the objective response count and its percentage agree with each other, and the printed intervals for 41 and for 63 both reproduce. The investigator partial-response row prints 27 (33.8), identical to the blinded-review row, and a partial-response count of 22 would make the column add up. Second, the Results text gives "27 (85%)" for MRD-negative complete responders; 27 of 33 is 81.8 percent (derived), and the printed 85 percent corresponds to 28 of 33 (84.8 percent, derived).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces the investigator-column arithmetic. The printed investigator complete response (41) and partial response (27) sum to 68 (derived), while the printed objective response count is 63, a gap of 5 patients. The exact interval printed for the objective response (68.2 to 87.1) reproduces for 63 of 80 and not for 68 of 80, which gives 75.3 to 92.0 (derived). The exact interval printed for the investigator complete response (39.8 to 62.6) reproduces for 41 of 80 and not for 36 of 80, which gives 33.8 to 56.5 (derived). The two values with printed intervals therefore agree with the analysed counts, and the partial-response count, which has no printed interval, is the one value that cannot be checked independently. Because it repeats the blinded-review value exactly, a duplicated table cell is a direct and benign explanation.

For the 85 percent figure, a change of one patient (27 to 28) or a change of the printed percentage (85 to 82) would remove the discrepancy. Table 2 prints 27 for this count, so the percentage is the more likely location of the difference. Neither discrepancy touches the primary blinded-review endpoint, whose counts, percentages and exact intervals all reproduce.

## Falsification Checks & Alternative Explanations

For the investigator objective response, alternative explanations were considered. An alternative definition of the investigator objective response (for example, excluding some complete responses) would need a different count, and no such definition is printed in Table 2 footnote a or in the Results text. A transcription difference in one printed cell is the most direct explanation, and the interval arithmetic above points to the partial-response cell. The cached record cannot establish the correct value, and the published PDF and any erratum were not compared. Because a typesetting-level explanation fits the printed values and the difference does not affect the primary endpoint, it is reported here as an uncounted discrepancy rather than a finding.

For the 85 percent claim, the most plausible explanation is a rounding or transcription slip from 28 to 27, or from 85 to 82. No table footnote defines a different denominator for complete responders. It is also reported as uncounted.

The primary-endpoint definition was checked against the cached registry record. The registry lists two primary outcomes, durable complete response assessed by blinded independent central review and durable complete response by investigator assessment, both with a 180-day hematologic remission criterion. The paper reports both, so no endpoint divergence was found. The registry enrollment (80, actual) matches the paper. The registry start date (2013-04-29) precedes the publication, and no retrospective-registration finding was made. The precheck flag for registration timing was not counted.

## Limitations & Scope of Verdict

The audit covers Tables 1 to 3 of the cached JATS record, the Table 2 footnote, the Statistical analysis paragraph, and the Results sentence quoted above. Figure 1 and Figure 2 images, the supplementary appendix, and Table S1 to S3 were not available in the cached record and were not used. Patient-level data were not available, so the immunohistochemistry and flow results were not recomputed. The sample-size calculation (77 patients for 90 percent power) was not recomputed, because the planning assumptions beyond the stated 13 and 28 percent rates are not printed. Treatment-related adverse event percentages cited in the Results text were not checked, because no table in the cached record reports them. Citation-integrity lookups returned HTTP 429 during precheck, so references were not checked.

The verdict is REPRODUCED_CLEAN and rests on the four counted checks. These are arithmetic checks of printed counts and percentages; they do not evaluate the efficacy conclusions or the trial design. The two uncounted discrepancies described above (the investigator column summing to 68 against a printed 63, and 85 percent printed for 27 of 33) remain in the printed article and are disclosed here so that readers can weigh them.
