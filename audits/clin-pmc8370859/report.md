# Audit Report: Integrated Safety Analysis of Abrocitinib for the Treatment of Moderate-to-Severe Atopic Dermatitis From the Phase II and Phase III Clinical Trial Program.

- Work ID: `clin-pmc8370859`
- Track: `clinical-trials`
- DOI: `10.1007/s40257-021-00618-3`
- PMCID: `PMC8370859`
- Journal: American journal of clinical dermatology

## Target Work & Canonical Source Anchors

- `pmc_pmc8370859` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8370859&retmode=xml` (SHA-256: `9485e6463cefd67d589fa40c7922bb853726c3090f8e10f5003de75fc0960a35`)
- `ctgov_nct02163161` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02163161` (SHA-256: `fe43d0fe3590bce816236bb919814d21a44079ef52bcfdd9c0159cc2e46b96c2`)
- `ctgov_nct02780167` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02780167` (SHA-256: `2a7311750187b5d368cdd85730ad3d0cb9d4bd22fe58d6d3bf886070dad9d2ad`)
- `ctgov_nct03349060` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03349060` (SHA-256: `832c63297f477577a9563f7dd52301ddbb4760142dc0d36512af31087c2b1dcd`)
- `ctgov_nct03422822` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03422822` (SHA-256: `1ed8e7310fb783d715cef68593cb673f8eed90ab62d73a0b4ac0bdbd5317f713`)
- `ctgov_nct03575871` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03575871` (SHA-256: `bfe6b3d89998aa115456bd070c32687723435abf08bfb4989c1b0782e157b184`)
- `ctgov_nct03627767` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03627767` (SHA-256: `cf73e1035a704048b3c545021f75027f2112c05e5e46ec9a35d3976f9e04e7e5`)
- `ctgov_nct03720470` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03720470` (SHA-256: `ba37479f8b5bafd2b8d667066d9fcbe5949bfb4714cfe047879c8608e06a979c`)
- `ctgov_nct04065633` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04065633` (SHA-256: `1aa675b28ccf3a6d28fa295839d6c0054cdc855f3a88a972c8da59cd927a902d`)

The paper reports an integrated safety analysis of abrocitinib, an oral JAK1-selective inhibitor, in adults and adolescents with moderate-to-severe atopic dermatitis. The pooled data come from one phase IIb study, four phase III studies (MONO-1, MONO-2, COMPARE and the open-label REGIMEN period) and one long-term extension (EXTEND). The data cutoff was April 22, 2020. Two analysis sets are used: a placebo-controlled cohort of 1,540 patients (590 at 200 mg, 608 at 100 mg and 342 on placebo) and an all-abrocitinib cohort of 2,856 patients (1,971 at 200 mg and 885 at 100 mg), with 1,614 patient-years of total exposure. The article was published in 2021. Crossref lists a correction dated 2021-10-13 (10.1007/s40257-021-00638-z), and the cached JATS change history refers to the same correction. The text of that correction was not retrieved.

The cached JATS XML was the only source used for quotations and table values. The registry records were cached but were not compared with the text. The supplementary files were not retrieved. The paper prints no p values or test statistics; the precheck scan counted zero, and the text and all four tables were read to confirm this.

## Audited Claims & Verbatim Quotes

The audit covered the count-and-percentage pairs in Tables 1 to 4, the percentages stated in the Results and Abstract, and the cohort sizes that recur across the text and tables.

Quotation 1, Results, Herpes Simplex and Eczema Herpeticum section: "Among the 23 events of eczema herpeticum, 21 (91.2%) occurred in patients with uncontrolled AD (IGA >1)." This sentence is the only printed percentage in the paper that failed a recalculation.

Quotation 2, Table 3 (all-abrocitinib cohort): "Patients evaluable for AEs 885 1971 Number of AEs 1968 4315 Patients with AEs 627 (70.8) 1420 (72.0) Patients with SAEs 48 (5.4) 74 (3.8) Patients with severe AEs 69 (7.8) 102 (5.2) Deaths 1 (0.1) 2 (0.1)."

Quotation 3, Table 1 (age groups, both cohorts): "Age group, y, n (%) < 18 124 (8.1) 364 (12.7) 18-64 1322 (85.8) 2347 (82.2) ≥ 65 94 (6.1) 145 (5.1)," with the cohort sizes "N = 1540" and "N = 2856" from the same table header.

Abstract and Results values checked against the tables: nausea 14.6%, 6.1% and 2.0%; headache 7.8%, 5.9% and 3.5%; acne 4.7%, 1.6% and 0%; three deaths across the all-abrocitinib cohort; 23 total eczema herpeticum cases, which equals the sum of the 15 events at 100 mg and the 8 events at 200 mg in Table 4; and seven NMSC cases, split four at 200 mg and three at 100 mg. All of these agree with the tables.

## Deterministic Forensic Verification

The recalculation covered every printed count-and-percentage cell in Tables 1 to 4 (103 cells, counted by script after the final edit). All 103 reproduce at their printed decimals under half-up rounding. Of these, 14 cells were sealed as two passing contingency checks: the age-group block of Table 1 (six cells, with both cohort sizes as column totals) and the all-abrocitinib block of Table 3 (eight cells, with 885 and 1,971 as denominators). The remaining 89 cells reproduced and were not sealed, because the kernel's conservation test does not apply to rows that are not a partition, and the paper prints no column totals for the AE and infection rows.

One percentage in the text failed. The check `chk-f1-eh-uncontrolled-percent` tests the sentence quoted above. The count 21 and the base 23 are both printed. 21 divided by 23 is 91.30%, which rounds to 91.3 at one decimal, while the paper prints 91.2. The kernel reproduces this mismatch and reports that no integer denominator gives 91.2% from the count 21. The check is sealed as a discrepancy with severity tier 3 (minor rounding) and headline impact `does_not_affect_headline`.

The Results also state that "91.7% resolved" for the same 23 events. No base for that proportion is printed. On 23 events, the nearest values are 91.3% (21/23) and 95.7% (22/23), and 91.7% is reproduced only by 11 of 12. That sentence is listed as inconclusive and was not sealed.

Three further text values were tested and are not sealed. The Discussion gives "four patients (0.2%)" with confirmed lymphocyte counts below 0.5 × 10^3/mm^3; the Results give "Four of 2832 (0.1%)". Four of 1,971 is 0.20% and four of 2,832 is 0.14%. The Results place all four events in the 200 mg group, which supports the 1,971 base, but the Discussion does not state its base. The herpes zoster discontinuations are given as "0.2%; all in the abrocitinib 200-mg group." Four of 1,971 reproduces that value, while four of the 590 placebo-controlled 200 mg patients gives 0.68%. The paragraph does not state which cohort it uses. Finally, the herpes simplex and eczema herpeticum rate at 200 mg is printed as 16.21 in the text and 16.22 in Table 4 (for herpes simplex alone). The two values differ by 0.01, which is inside the half-unit rounding tolerance of two decimal places, so it is not a finding.

The lab-based percentages in the text have no printed denominator. Most reproduce on a printed arm size. Two do not: 2.7% for placebo at 5 times the upper limit of normal (342 patients) and 3.8% for the 200 mg group (590 patients). Each reproduces on a smaller base (for example 1 of 37, or 22 of 578 for 3.8%), and the paper does not print the laboratory-evaluable count. Both were left unsealed for that reason.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The printed value 91.2% has a rounding interval of [91.15, 91.25). The recalculated value 21/23 = 91.304% lies 0.054 percentage points above the upper limit of that interval, so no rounding of the printed count can close the gap. Holding the denominator at 23 and letting the count vary, 20 gives 86.96%, 21 gives 91.30% and 22 gives 95.65%; no count gives 91.2%. Changing the base to 22 gives 95.45% for the count 21, and to 24 gives 87.50%. None of these reproduces the printed value.

The only bases that reproduce 91.2% are ones the paper does not print: 31/34 (91.18%) and 52/57 (91.23%). Neither is a plausible reading of the sentence, which names the 23 events as the denominator. The printed count of 21 is correct for the stated base, and the percentage is the value that does not reproduce. Correcting 91.2% to 91.3% would bring the sentence into agreement with both printed numbers.

Sensitivity to rounding is small. The gap is 0.10 percentage points, about twice the half-unit tolerance at one decimal (0.05). The headline safety claims, including the statements about infections, venous thromboembolism and malignancy, do not cite this percentage, so the sentence does not affect any headline result.

## Falsification Checks & Alternative Explanations

The kernel was rerun for the failing sentence under each alternative denominator that the paper could plausibly use (22, 23 and 24 events). Each gave a mismatch. The check was also run with the integer-denominator search enabled, and the kernel reported that the count 21 cannot yield 91.2% on any integer denominator. No alternative correction or averaging scheme applies to a raw proportion.

The missing-data question was checked against the methods and footnotes. The Statistical Analyses section states that analyses used the safety analysis set, which included all patients who received at least one dose of study treatment. No footnote to the eczema herpeticum sentence reports missing or excluded events. The table footnotes for Tables 1 to 4 were read and contain no exclusion for this count.

The REPRODUCED_CLEAN checks rest on the same methods statement. Table 3 and Table 1 each form a partition of their printed totals where that is the case. The Table 3 percentages reproduce on the printed denominators of 885 and 1,971; the Table 1 age groups reproduce on the printed cohort sizes of 1,540 and 2,856, and those groups sum to those totals exactly.

Exact Poisson confidence intervals for the incidence rates were not tested by the kernel, because no person-time is printed by group. As a consistency check only, the four rates of venous thromboembolism (5 events), pulmonary embolism (3), deep venous thrombosis (2) and major adverse cardiovascular events (3) fit a single person-time near 1,670 to 1,679 patient-years with their printed intervals. This is not a verdict. It shows that the rates are mutually consistent with one denominator.

## Limitations & Scope of Verdict

The verdict rests on the cached JATS XML and the recalculations above. The supplementary files (Tables S1 to S9 and the electronic supplementary material) were not retrieved, so the exposure table, the multivariate models and the adjudication tables were not checked. The correction dated 2021-10-13 was identified from its Crossref entry; its text was not retrieved, so its content is not known and is not assessed here.

The verdict concerns only whether the printed values agree with each other under the kernel's rounding rules. It does not assess the trial design, the choice of analysis set, the adjudication process or the clinical interpretation. One sentence has a percentage that does not reproduce, and the correction to it is one tenth of a point. The remaining printed counts and percentages that were recomputed reproduce at their printed decimals.
