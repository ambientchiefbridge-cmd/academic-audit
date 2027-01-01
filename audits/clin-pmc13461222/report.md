# Audit Report: A Physical Exercise Program Significantly Boosts the Impact of Cognitive Training on Attention Deficits After a First Episode of Schizophrenia.

- Work ID: `clin-pmc13461222`
- Track: `clinical-trials`
- DOI: `10.1093/schbul/sbag136`
- PMCID: `PMC13461222`
- Journal: Schizophrenia Bulletin

## Target Work & Canonical Source Anchors

- `pmc_pmc13461222` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13461222&retmode=xml` (SHA-256: `cdc3ffc78b2adbe1b38a3745039c18220100800f109819f13c9c027f51faca14`)
- `ctgov_nct02823041` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02823041` (SHA-256: `226e0403c4fd2da50f642b9ea7816847dee3f73ab602222a70e9bb289f0ed10a`)

The article reports a randomized clinical trial in 90 participants with a recent first episode of schizophrenia. Participants received six months of cognitive training and were randomized to an aerobic exercise program (cognitive training and exercise, n=48) or a healthy living group (n=42). The primary outcome is the MATRICS Attention/Vigilance score at 3 and 6 months. Table 1 describes the sample, and Table 2 gives means and standard errors by group and time. The PMC JATS record is the primary source; the registry record NCT02823041 was used only to compare the enrollment count. The CONSORT flow diagram (Figure 1) and the attention figure (Figure 2) were not retrieved, and the PMC record lists no supplement.

## Audited Claims & Verbatim Quotes

The audit checked the sample description in Table 1 and the Results sentence that summarizes it, together with the Table 2 gains and the group-by-time statistics in the Abstract and Results.

1. Table 1, marital status, Single row, exercise column: "Single 43 (94%) 38 (95%) 81 (94%)". The marital counts in this column are 43, 2 and 1, which add to 46. 43 of 46 is 93.5%, which prints as 93% (derived). On the column n of 48 it is 89.6%.
2. Table 1, Sex, exercise column: "18 (37%) female". 18 of 48 is exactly 37.5%, which rounds to 38% (derived). The male cell of the same column, 30 of 48 or 62.5%, is printed as 63%.

The Results sentence "Most are male (66%) and single (94%)" reproduces: 59 of 90 is 65.6%, and 81 of the 86 patients with a printed marital status is 94.2% (derived). The Table 2 gains in attention (42.3 minus 37.7 = 4.6 for exercise, and 37.5 minus 37.7 = -0.2 for healthy living) match the Abstract and Results. The Group by Time F(2,164)=4.78 gives P=0.0096, below the printed .01, and the telehealth F(2,164)=1.97 gives P=0.143, printed .14 (derived).

## Deterministic Forensic Verification

Percentages were checked against the column n (48, 42 and 90) and against the sum of their own block. The Sex, Race, Ethnicity and Diagnosis blocks each sum to the column n, and their percentages reproduce on it, apart from the female cell above. The marital status counts sum to 46, 40 and 86. Every marital percentage except the first Single cell reproduces on those sums: 38/40 is 95%, 81/86 is 94.2%, 2/46 is 4.3%, 2/40 is 5%, 4/86 is 4.7%, 1/46 is 2.2% and 1/86 is 1.2% (derived). The marital block therefore uses patients with a printed status as its base, and only the cell that fails on both bases is sealed. Two contingency-percentage checks are sealed, and both fail.

Two items are unsealed. The marital counts fall 2, 2 and 4 short of the column n; marital status can be left unanswered, so the shortfall is not a finding. The daily defined dosage comparison (P=.58) names no test; a two-sample t-test from the printed means and SDs gives P of about 0.40, and the model used is not stated, so that value is inconclusive.

Recomputed p values from the printed t and F statistics reproduce at their printed precision: attendance t(87)=0.23 (P=0.82), bridging attendance t(87)=-1.76 (P=0.08), and the group-by-time F. Weighted means of the two groups reproduce the total-column means at one decimal, and the total SD of MCCB attention/vigilance (about 11.4) matches the printed value.

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism diagram traces the two sealed checks. Each starts from a printed count, takes the base from the column, and recomputes the percentage.

For the Single cell, no whole-number base gives 94% for a count of 43: 43 of 46 is 93.5% and 43 of 45 is 95.6% (derived). A count of 44 would not help on a base of 46 (95.7%), and 45 of 48 would be 93.75%, which prints as 94% but is not the printed count. The printed column does add to 100% (94, 4 and 2), and the recomputed values (93, 4 and 2) add to 99%, so an adjustment made to reach 100% is one way the printed value could arise. The paper does not state one.

For the female cell, the exact value is a half, and the male cell of the same column is also a half. The male cell is rounded up and the female cell down, which keeps the pair at 100%. Under either standard rule for halves the female cell would print 38%.

Neither value enters the trial's primary outcome analysis. The sample description is used to show baseline comparability, and the checks do not reach the Table 2 means or the F statistics.

## Falsification Checks & Alternative Explanations

Each sealed check names the table note that was read. Table 1 carries one note, which states that none of the demographic or baseline variables differed significantly between groups. It says nothing about a different base, a different test, or missing data for the marital status rows. No missing-data note appears under Table 1 or in the Methods excerpt audited.

The main alternative explanation for a marital status mismatch is that the percentages use only patients with a known status. That base was tested, and it explains every marital cell except the one sealed. The Results sentence giving 94% single is explained the same way, since it repeats the total column.

The main alternative explanation for both sealed cells is an adjustment so that each block adds to 100%. Table 1 does not say that its percentages were adjusted, and the Race block in the same column adds to 99% (31, 8, 25, 2, 2 and 31), so the table does not apply such an adjustment throughout.

## Limitations & Scope of Verdict

The audit covers the PMC JATS text, Table 1 and Table 2, the Abstract and the Results as retrieved. Figure 1 (the CONSORT flow) and Figure 2 were not retrieved, so the enrollment path from 100 registry enrollments to 90 analysed participants could not be traced. The raw participant data are not public, so no row was recomputed from individual records and the mixed-model estimates were taken as printed. The verdict FINDING_CONFIRMED rests on the two sealed checks. Both are one-point misses in the sample description, carry the minor-rounding tier, and have no effect on the headline finding. It is not a judgement on the trial's conclusions or on the authors' intent.

![Mechanism diagram](diagrams/mechanism.svg)
