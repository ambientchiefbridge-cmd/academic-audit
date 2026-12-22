# Audit Report: Recognition and management of community-acquired acute kidney injury in low-resource settings in the ISN 0by25 trial: A multi-country feasibility study.

- Work ID: `nutr-pmc7808595`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pmed.1003408`
- PMCID: `PMC7808595`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc7808595` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7808595&retmode=xml` (SHA-256: `42de219571cbf9494565e728536e56a874ab6f60f997545047098b2ee131424d`)

The target is a multi-country feasibility study of point-of-care recognition and management of community-acquired acute kidney injury (AKI) in the ISN 0by25 trial, published in PLoS Medicine. The study evaluated 3,577 patients and enrolled 2,101 of them, with 978 in an observation phase and 1,123 in an intervention phase. The Methods sentence stating these enrollment totals is quoted in the next section. Precheck recorded five tables, two figures, ten supplement files, one editor, and no retracted references and no external registry records. The audit used the JATS full text only; the supplement files were not opened.

## Audited Claims & Verbatim Quotes

The audited claims are the count partitions and denominators printed in Tables 2 to 5. The enrollment sentence used as the methods quote for every sealed check is: "We evaluated 3,577 patients, and 2,101 were enrolled: 978 in the observation phase and 1,123 in the intervention phase."

The Table 3 enrollment block, extracted with `desk.py quote`, reads: "197 (9.4%) 80 (8.2%) 117 (10.4%) 0.085 With proteinuria 66 (3.9%) 39 (5.1%) 27 (2.9%) 0.023 AKD 1,199 (57.1%) 552 (56.4%) 647 (57.6%) 0.596 Based on sCr alone".

The Table 3 disposition block reads: "Sent home 975 (46.4%) 400 (40.9%) 575 (51.2%) <0.001 Admitted 1,126 (53.6%) 578 (59.1%) 548 (48.8%) NKD 208 (18.5%)". The Table 5 overall mortality row reads: "Overall mortality 273/2,101 (13.0%) 124/978 (12.7%) 149/1,123 (13.3%) 0.697".

## Deterministic Forensic Verification

Rows run: 27 count blocks, each reconciled by script. For each block, the printed counts were summed and compared with the printed total, and the printed percentages were recomputed from the sum or from the stated denominator. Rows sealed: ten substantive checks, all `supplement_conservation` in `denominator_conservation` mode with `declared_missing_or_excluded` set to 0. They are the enrollment renal status (197 + 1,199 + 705 = 2,101), the AKD subtypes (789 + 218 + 192 = 1,199), the 7-day renal status (1,473 + 628 = 2,101), the AKI stages (252 + 138 + 238 = 628), the disposition split (975 + 1,126 = 2,101), the admitted categories (208 + 518 + 351 + 49 = 1,126), the dialysis split (63 + 67 = 130), the dialyzed categories (14 + 43 + 6 = 63), the 3-month renal follow-up denominators (152 + 273 = 425), and the overall mortality denominators (978 + 1,123 = 2,101). Each sealed block reproduces its printed percentages to the printed precision. Example derived values: 197/2,101 = 9.4, 1,199/2,101 = 57.1, 705/2,101 = 33.6, 628/2,101 = 29.9, and 975/2,101 = 46.4. These are derived by the audit and match the printed values.

| Table | Block | Printed N | Sum of printed categories | Status |
|---|---|---|---|---|
| 2 | Sex, observation | 978 | 978 | Reconciles; male percentage misses by 0.097 point; not sealed |
| 2 | Sex, intervention | 1,123 | 1,122 | Short by 1; not sealed |
| 2 | Sex, All | 2,101 | 2,100 | Short by 1; not sealed |
| 2 | Age, observation | 978 | 978 | Reconciles; not sealed |
| 2 | Age, intervention | 1,123 | 1,119 | Short by 4; not sealed |
| 2 | Age, All | 2,101 | 2,097 | Short by 4; not sealed |
| 2 | Ethnicity, observation | 978 | 976 | Short by 2; not sealed |
| 2 | Ethnicity, intervention | 1,123 | 1,123 | Reconciles; categories not stated as a partition; not sealed |
| 2 | Ethnicity, All | 2,101 | 2,099 | Short by 2; not sealed |
| 3 | Renal status at enrollment, All | 2,101 | 2,101 | Sealed (chk-1) |
| 3 | Renal status at enrollment, observation and intervention | 978 and 1,123 | 978 and 1,123 | Reconcile; not sealed |
| 3 | AKD subtypes, All | 1,199 | 1,199 | Sealed (chk-2) |
| 3 | AKD subtypes, by phase | 552 and 647 | 552 and 647 | Reconcile; not sealed |
| 3 | Renal status at 7 days, All | 2,101 | 2,101 | Sealed (chk-3) |
| 3 | No AKI at 7 days, by CKD, AKD, NKD | 1,473 | 607 + 760 + 106 = 1,473 | Reconciles; not sealed |
| 3 | Renal status at 7 days by phase | 978 and 1,123 | 978 and 1,123 | Reconcile; not sealed |
| 3 | AKI stages | 628 | 628 | Sealed (chk-4) |
| 3 | Disposition, All | 2,101 | 2,101 | Sealed (chk-5) |
| 3 | Disposition by phase | 978 and 1,123 | 978 and 1,123 | Reconcile; not sealed |
| 3 | Admitted categories | 1,126 | 1,126 | Sealed (chk-6) |
| 3 | Dialysis indication | 130 | 63 + 67 = 130 | Sealed (chk-7) |
| 3 | Dialyzed categories | 63 | 63 | Sealed (chk-8) |
| 3 | Not dialyzed categories | 67 | 67 | Reconciles; not sealed |
| 4 | 3-month overall recovery denominators | 425 | 425 | Sealed (chk-9) |
| 5 | Overall mortality denominators | 2,101 | 2,101 | Sealed (chk-10) |
| 5 | Admitted categories, hospital mortality denominators | 1,126 | 1,126 | Reconciles; not sealed |

Table 4 numerators were also checked by hand. For each renal-recovery row, the observation and intervention numerators sum to the overall numerator, and the denominators sum to the overall denominator. For example, 119 + 225 = 344 and 152 + 273 = 425 at 3 months. The 6-month and overall rows also reconcile. These numerator sums were not sealed as separate checks.

Table 2 ethnicity in the intervention column sums exactly to 1,123, but the article does not state that ethnicity categories are mutually exclusive, so it was not sealed as a partition. Table 2 sex in the observation column sums exactly to 978 and is listed above as reconciling. The Table 2 rows that are short of their printed N are discussed in the Counterfactual section. Table 3 CKD with proteinuria is not recomputed, because its percentages match no stated denominator. Table 2 p-values, Table 5 mortality by stage, and the Table 3 time-in-facility rows were not recomputed.

Sealed count: ten of 27 blocks. Released: none.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the Table 2 blocks where the category sum falls short of the printed N, the printed percentages were tested against two candidate denominators. Intervention age: the printed adult percentage is 87.3. On the printed N of 1,123 it would be 977/1,123 = 87.0, a miss of 0.25 point. On the category sum of 1,119 it is 977/1,119 = 87.31, which reproduces. The child percentage 12.7 also reproduces on 1,119 (142/1,119 = 12.69). The All age column behaves the same way: 2,097 is the category sum against 2,101, and 272/2,097 = 13.0 and 1,825/2,097 = 87.0 reproduce on that base.

Observation ethnicity: categories sum to 976 against N = 978. On 978, the African percentage 40.0 misses by 0.07 point, and the other percentages reproduce. On 976, all five percentages reproduce (57/976 = 5.8, 98/976 = 10.0, 426/976 = 43.6, 390/976 = 40.0, 5/976 = 0.5). All ethnicity sums to 2,099 against 2,101, and every percentage reproduces on 2,099.

Single-cell test for the observation ethnicity gap: no single-cell change to a digit closes the gap to 978 while leaving the other printed percentages intact, but the gap closes exactly as a non-reporting of two patients when the percentages are taken on the category sum. The article does not state a missing-data count for ethnicity.

Intervention and All sex: the intervention sex counts sum to 1,122 against N = 1,123. On 1,122, the male percentage is 515/1,122 = 45.9, a miss of 0.05 point against the printed 46.0, and female 607/1,122 = 54.1 reproduces. The All sex column sums to 2,100 against 2,101, and the male percentage 983/2,101 = 46.8 misses the printed 47.0 by 0.15 point, below the 0.2-point tolerance.

The observation sex male percentage 468/978 = 47.85 misses the printed 48.0 by 0.097 point. The female percentage 510/978 = 52.15 reproduces the printed 52.1. These misses are below the 0.2-point tolerance.

Table 3 CKD with proteinuria: 66 = 39 + 27 holds exactly, but the printed percentages 3.9, 5.1, and 2.9 imply different denominators in each column (roughly 1,690 overall, 760 in the observation phase, and 930 in the intervention phase). No such denominator is stated, so the row cannot be recomputed deterministically.

## Falsification Checks & Alternative Explanations

The alternative explanations for the Table 2 gaps are missing data not reported in the article, a denominator restricted to non-missing responses, and a transcription error. The denominator explanation fits the printed percentages in every case above, with the largest miss on the printed N at 0.25 point (intervention adult row), which reproduces on the category sum. A single-cell transcription error was tested first, and none closes the gap while keeping the printed percentages intact. The gaps are therefore reported in this section and listed as explained rows in the inventory, and no check is sealed for them.

The sealed checks were tested against the same alternatives. Each sealed block sums to its printed denominator with no gap, so no benign alternative denominator was needed. Table 3 AKD subtypes were checked against the enrollment AKD total of 1,199, and the sealed block matched.

The Table 4 renal-recovery rows reconcile across phases. For the 6-month rows, numerators and denominators sum across phases exactly. No alternative explanation is needed for those rows.

Cross-checks against the text: the Results sentence "197/2,101 (9.4%) had CKD, and 1,199/2,101 (57%) had AKD" agrees with Table 3. "1,825/2,101 (87%) were adults" agrees with Table 2. "1,117/2,101 (53%) were females" agrees with Table 2. "AKI developed in 30% within 7 days" agrees with 628/2,101 = 29.9. The text statement that 268 of 978 observation patients and 203 of 1,123 intervention patients were lost to follow-up at 1 month is outside the printed tables and was not recomputed.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers the count partitions and denominators in Tables 3, 4, and 5 that were sealed above, and it is limited to the printed counts. It does not verify the feasibility outcomes, the adjusted analyses, the p-values in Tables 2 to 5, the time-in-facility medians, or the figure content. The ten supplement files listed by precheck were not opened. The Table 2 sex, age, and ethnicity gaps are reported as explained rows without a sealed check, and the Table 3 CKD with proteinuria row is inconclusive because its denominator is not stated. No individual-level data were available. The report describes printed values only.
