# Audit Report: Long-term follow-up and combined Phase 2 results of eprenetapopt and azacitidine in patients with TP53 mutant MDS/AML.

- Work ID: `clin-pmc12255903`
- Track: `clinical-trials`
- DOI: `10.1002/hem3.70164`
- PMCID: `PMC12255903`
- Journal: HemaSphere

## Target Work & Canonical Source Anchors

- `pmc_pmc12255903` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12255903&retmode=xml` (SHA-256: `bb9ca0731a1cacca465738ec0fc1fe1542c0e3c8f2dcf4c4b086c515bd0730ae`)
- `ctgov_nct03072043` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03072043` (SHA-256: `d14a15ecd5ae90e4d999a40562fbd70e05be884c1e5d8cb6a932d5c83e1b0fc8`)

The paper is a combined analysis of two parallel Phase 2 trials (NCT03072043 and NCT03588078) of eprenetapopt with azacitidine in hypomethylating-agent-naive TP53-mutant higher-risk MDS and oligoblastic AML. The printed population is 100 patients: 74 MDS, 22 AML and 4 MDS-MPN/CMML. The primary objective is complete remission by IWG 2006 criteria. The cached full text contains two tables: Table 1 (baseline characteristics) and Table 2 (response in the intention-to-treat cohort). Both were used. The two supporting figures (survival curves) and the supporting information were not read for values.

## Audited Claims & Verbatim Quotes

Table 1 cells, as printed in the JATS XML: "Female, n (%) 53 (53) 36 (49) 13 (59) 4 (100)"; "Therapy-related, n (%) 22 (22) 18 (24) 4 (18) 0 (0)"; "Isolated TP53 mutation 63 (63) 47 (64) 13 (59) 3 (75)"; "Multihit TP53 mutation, n (%) 88 (88) 65 (88) 19 (87) 4 (100)"; "MDS 74 (74) ... AML 22 (22) ... MDS-MPN/CMML 4 (4)"; and "IPSS-R: intermediate 5 (7), IPSS-R: high 11 (15), IPSS-R: very high 56 (78)".

Table 2 cells: "ORR, n (%) by IWG 2006 criteria 69 (69%)"; "ORR, n (%) by IWG 2023 criteria 66 (66%)"; "CR 41 (41)/42 (42)", "mCR + HI 13 (13)/NA", "mCR 6 (6)/NA", "CR L NA/2 (2)", "CRh NA/6 (6)", "CR L and CRh NA/10 (10)", "HI 9 (9)/6 (6)", "SD 6 (6)/9 (9)", "NE 18 (18)/18 (18)", "PD 7 (7)/7 (7)", and "TP53 NGS negative [5% VAF cutoff, n (%)] 40 (40)".

Results text: "The nonevaluable reasons were 11 deaths, 3 AEs, 2 withdrawals of consent, 1 other, and 1 allo-HCT." Also: "the ORR was 66% with 42% CR and 60% CRc (i.e., CR or CR L or CRh)." Methods: "The intention-to-treat (ITT) and safety populations included all patients who received at least one dose of eprenetapopt."

## Deterministic Forensic Verification

Rows examined: nine. Rows sealed as supplement_conservation with denominator_conservation: seven. The sealed rows are Table 1 female, therapy-related, isolated TP53, and disease type; Table 2 IWG 2006 and IWG 2023 best-response partitions; and the nonevaluable reasons in the Results text against the Table 2 NE row.

- Female by disease group: 36 + 13 + 4 = 53, equal to the printed total of 53. Percentages 49, 59 and 100 reproduce on subgroup denominators 74, 22 and 4.
- Therapy-related: 18 + 4 + 0 = 22. Percentages 24 and 18 reproduce on 74 and 22; 0 reproduces on 4.
- Isolated TP53: 47 + 13 + 3 = 63. Percentages reproduce: 47/74 = 63.51 printed as 64; 13/22 = 59.09 printed as 59; 3/4 = 75.
- Disease type: 74 + 22 + 4 = 100, with printed 74, 22 and 4 percent of 100.
- IWG 2006 best response: 41 + 0 + 13 + 6 + 9 + 6 + 18 + 7 = 100. Overall response 41 + 13 + 6 + 9 = 69, matching the printed ORR of 69%.
- IWG 2023 best response: 42 + 0 + 2 + 6 + 10 + 6 + 9 + 18 + 7 = 100. Overall response 42 + 2 + 6 + 10 + 6 = 66, matching the printed 66%. Complete remission or CRc is 42 + 2 + 6 + 10 = 60, matching the printed 60%.
- Nonevaluable reasons: 11 + 3 + 2 + 1 + 1 = 18, matching the printed NE row of 18.

Sibling-variable rule. Table 1 has four count splits that were sealed, and two more rows that were not sealed. The IPSS-R split within MDS is a sibling variable of the disease-type split. Its categories sum to 72 (5 + 11 + 56), against 74 MDS patients printed in the same column. Printed percentages 7, 15 and 78 reproduce only on a denominator of 72 (5/72 = 6.9, 11/72 = 15.3, 56/72 = 77.8). The Methods list "intermediate, high, or very high" as the eligibility range, so the two patients without a printed category are undisclosed in the table. This failure is listed here and the row is not sealed.

The Multihit row was also examined. Its sum (65 + 19 + 4 = 88) matches, but the AML cell is printed 87%, while 19 of 22 is 86.36%. That miss is 0.14 point, below the 0.2 point threshold, and is listed here only. The row is not sealed.

Rows near a rounding edge. Isolated TP53 MDS (47/74 = 63.51, printed 64) sits 0.01 above the 63.5 lower bound. Disease type and the Table 2 partitions have no rounding issues, since counts over 100 equal their percentages.

Discrepancies recorded in this report and not scored in proof.json:

1. Complete remission and NGS statements. Results say 62% of CRc patients achieved NGS negativity. CRc is 60 (Table 2). A 62% share of 60 requires 37 patients (61.7%). The sentence also says 95% of the 40 NGS-negative patients achieved CRc, which requires 38 patients. Thirty-eight of 60 is 63.3%. The two statements point to 38 CRc patients with NGS negativity, which is 63%, so the printed 62% is a single-value mismatch that the other statement contradicts.
2. Biomarker remission rates. The text reports 52% complete remission for isolated TP53 and 30% for co-occurring mutations. Those percentages imply 33 + 11 = 44 remissions, against 41 (IWG 2006) or 42 (IWG 2023) in Table 2. The biomarker denominators are not printed, so an analysis subset cannot be excluded.
3. Denominator wording. The text says "Of responders, 6% were marrow CR alone." Six of 69 responders is 8.7%; 6 is 6% of all 100 patients.
4. Methods versus Discussion. Methods state "Patients with >30% blasts were excluded (n = 7 from GFM)." The Discussion says "only seven patients with >30% blasts were included in the study by the GFM."
5. Consistent statements checked. 28 of 41 CR patients (68.3%) and 28 of 40 NGS-negative patients (70%) reproduce the printed 68% and 70%. 35 of 40 (87.5%) reproduces the printed 88%, at the rounding edge.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the reconciliation chain used for each sealed row: the printed subgroup counts are summed, the sum is compared with the printed total, and each printed percentage is compared with its count divided by the stated denominator.

Sensitivity to a single count. A one-count change in any sealed cell breaks its sum by one, so each sealed sum would then report a mismatch. The printed sums match exactly, so no single-count change is supported by the printed values.

Kernel tolerance. Each printed percentage is an integer, so its half-unit is 0.5 point. Under the kernel rule a row flags only when derived and printed values differ by more than 2 times the half-unit, which is a band of plus or minus 1.0 point. The IPSS-R cell of 5 patients (5/74 = 6.76, printed 7) sits inside that band, as do 11/74 (14.86, printed 15) and the very high cell (56/74 = 75.68, printed 78) falls outside the band, reproducing only on a denominator of 72 (77.78). The Multihit AML cell (19/22 = 86.36, printed 87) lies 0.64 point from its printed value, inside the band, so it would not flag under the kernel rule. It is nevertheless listed above because it misses its own rounding bound by 0.14 point.

Count indicated by the printed percentage. For the CRc statement, the printed 62% with a denominator of 60 indicates 37, while the printed 95% with a denominator of 40 indicates 38. Those two values point to different counts, so the report states the count the NGS statement indicates only as an inference: 38 patients, which is 63.3% of 60.

## Falsification Checks & Alternative Explanations

Alternative denominators. For the IPSS-R row, the printed percentages reproduce on 72, the sum of the printed categories. That reading is an undisclosed exclusion of two patients, and it is recorded above rather than sealed. For the sealed rows, no alternative denominator was needed, since each printed percentage reproduces on the printed subgroup denominator.

Benign explanation for the biomarker remission rates. The biomarker analysis may use an evaluable subset with its own denominators, which would explain the gap to Table 2. The paper does not print those denominators, so this explanation cannot be excluded or tested.

Duplication. No whole row of Table 1 or Table 2 duplicates another. Each row carries its own counts.

Missing-data rule. Both tables print an explicit nonevaluable or total category, so no declared missing count was assumed. The declared count is set to 0 from the printed categories, not inferred from the sum. The Methods state that analysis populations were the ITT and safety populations, which supports treating the 100 patients as the denominator for Table 2.

Unrun checks. No survival estimate, hazard ratio, confidence interval, or p-value was recomputed. The landmark survival estimates require individual-patient survival data that are not printed.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers seven count-sum checks on printed counts and percentages from Table 1 and Table 2, and one reconciliation between Results text and the Table 2 nonevaluable row. It does not verify survival, safety rates, hazard ratios, confidence intervals, or the ClinicalTrials.gov endpoint lists, and it does not read the two survival figures or the supporting information. Several printed statements (listed above) do not agree with each other within the paper, and those are recorded here rather than sealed. The verdict makes no claim about efficacy, safety, or causal interpretation.
