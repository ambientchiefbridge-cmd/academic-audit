# Audit Report: Heterogeneity within and between physician-diagnosed asthma and/or COPD: NOVELTY cohort.

- Work ID: `clin-pmc8459130`
- Track: `clinical-trials`
- DOI: `10.1183/13993003.03927-2020`
- PMCID: `PMC8459130`
- Journal: The European respiratory journal

## Target Work & Canonical Source Anchors

- `pmc_pmc8459130` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8459130&retmode=xml` (SHA-256: `1540fa6fe9b8bb5dca2b5afd40e10b005c401c4a59a6aa8104897ae7d5825144`)
- `ctgov_nct02760329` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02760329` (SHA-256: `520b9740c3e6acb49b4c3fcd1b6d51535f474844da49d0811bbe4f3fac42bbc2`)

This bundle recomputes the printed tables of a baseline cross-sectional analysis of the NOVELTY cohort (asthma, asthma+COPD and COPD, by physician-assigned diagnosis and physician-assessed severity). The cached full text is the JATS XML of the article (PMC8459130). The registry record NCT02760329 was retrieved and is listed above; no registered outcome is compared in this bundle, because the paper's Methods do not state a registered outcome that a table reports.

The audited scope is Tables 1, 2 and 3 and the numbers quoted in the Abstract and Results text that restate those tables. Supplementary tables S1 to S6 and supplementary figures were not retrieved; the supplement is referenced only where a text claim depends on it.

## Audited Claims & Verbatim Quotes

The footnote that governs every percentage in the three tables is quoted as printed: "For percentages, the denominator is given when different from the total number of patients (N with data, excluding “unknown”)." Each check below uses the printed N with data row of its block as the denominator, or the printed Subjects N row where the block has no N row.

The Abstract states that "23%, 62% and 64% of patients, respectively, having a ratio of post-bronchodilator forced expiratory volume in 1 s to forced vital capacity below the lower limit of normal." Recomputed from Table 2 (summed across severity columns), the asthma value is 1,118 / 4,820 = 23.2%, the asthma+COPD value is 709 / 1,147 = 61.8%, and the COPD value is 2,046 / 3,200 = 63.9%. Each reproduces the stated rounded figure.

The Abstract also states that "24.3% with mild asthma and 20.4% with mild COPD had experienced ≥1 exacerbation in the past 12 months." Table 2 prints 527 (24.3) and 227 (20.4) with N with data 2,166 and 1,112, and both reproduce.

The Results state that "Only 38.1% of patients with severe asthma and 24.3% with severe COPD reported their health to be very good/good, and 14.4% and 24.1%, respectively, described their health as poor/very poor (table 2)." From the printed counts, very good/good is 450 / 1,182 = 38.1% (asthma) and 272 / 1,121 = 24.3% (COPD), and poor/very poor is 170 / 1,182 = 14.4% and 270 / 1,121 = 24.1%. All four reproduce.

The Results state that among patients with COPD "only 63.9% had persistent airflow limitation, defined as post-bronchodilator FEV1/FVC <LLN (or 75.0% with FEV1/FVC <0.7)", and that among patients with asthma "23.2% (<LLN) and 28.3% (<0.7)". Recomputed from the printed counts these are 63.9%, 75.0%, 23.2% and 28.3%, all reproducing.

The Results state that bronchodilator responsiveness above 12% and 200 mL was "13.1% of patients with COPD", "19.1% with asthma+COPD" and "15.9% of patients with asthma". Summed across the severity columns of Table 2 these are 409 / 3,119 (13.1%), 217 / 1,135 (19.1%) and 759 / 4,775 (15.9%), which reproduce.

The Results state that "38.1% of patients with asthma were current or former smokers". The printed current and former smoker counts are 1,787 and 478, a sum of 2,265. On the N with data of 5,917 that is 38.3%; on the total asthma count of 5,940 it is 38.1%. The paper does not state which denominator the sentence uses, so this sentence is listed as unsealed in the verification section below.

The Results state that "of patients with severe asthma or severe COPD, 48.3% and 50.6%, respectively, were not reported to have had an exacerbation in the previous 12 months". The printed counts give 798 / 1,652 = 48.3% and 796 / 1,574 = 50.6% for patients with one or more exacerbations, not for patients without one. Listed as unsealed below.

## Deterministic Forensic Verification

Every count and percentage pair in Tables 1, 2 and 3 was recomputed at the printed precision. Of the 370 count and percentage pairs, 366 reproduce at one decimal and 4 do not. The 4 failing cells are sealed as separate checks and are the only defects in this bundle:

1. Table 1, asthma, Moderate severity: 2,108 (printed 35.6%) on the printed N with data of 5,935. 2,108 / 5,935 = 35.52%, which rounds to 35.5. The gap of 0.08 points is outside the half-unit tolerance of 0.05. Sealed as chk-t1-asthma-moderate-pct. Count-sum consistency holds: 2,175 + 2,108 + 1,652 = 5,935.
2. Table 2, physician-assigned asthma, Severe: exacerbations ≥1 in the past 12 months, 798 (printed 50.9%) on the printed N with data of 1,635. 798 / 1,635 = 48.81%. The gap is 2.1 points. Sealed as chk-t2-asthma-severe-exacerbation-ge1-pct. The same row's ≥2 cell (434, 26.5%) reproduces on 1,635, and the COPD severe cell (796, 50.9%) reproduces on its own N with data of 1,565.
3. Table 2, physician-assigned asthma, Severe: hospital admission for an exacerbation, 147 (printed 8.9%) on the printed N with data of 1,635. 147 / 1,635 = 8.99%, which rounds to 9.0. The gap of 0.09 points is outside the half-unit tolerance. Sealed as chk-t2-asthma-severe-hospital-pct.
4. Table 2, asthma+COPD, Severe: allergy testing performed, 153 (printed 29.1%) on the printed Subjects N of 523. 153 / 523 = 29.25%, which rounds to 29.3. Sealed as chk-t2-asthmacopd-severe-allergy-testing-pct.

The other 366 pairs are sealed in 14 passing contingency checks, grouped by printed block. Each passing check reproduces every one of its printed percentages at one decimal and checks that the counts in each row sum to the printed N or total. These are: Table 1 female, onset, family history and allergies; Table 1 ethnicity; Table 1 smoking; Table 1 severity excluding the asthma moderate cell; Table 2 subject-N rows (female sex, emphysema, allergy reported, allergy testing excluding one cell, nasal polyps); Table 2 BMI; Table 2 smoking; Table 2 health status; Table 2 spirometry thresholds and bronchodilator responsiveness; Table 2 atopic; Table 2 exacerbations excluding one cell; Table 2 hospital admissions excluding one cell; Table 3 medication rows; Table 3 ICS-dose rows.

Weighted means were checked as well. The asthma age of 52.0 in Table 1 reproduces from the three severity-column means (52.00). The asthma+COPD age of 64.7 reproduces (64.72). The COPD age of 66.6 in Table 1 is 66.65 when recomputed from the severity columns, whose N totals 3,905 rather than 3,907. The 0.05 gap is within the two-half-unit allowance for a weighted mean, and it is attributed to the two patients with missing severity, so it is not sealed. The total age of 58.7 reproduces from the diagnosis-column means (58.65).

Substantive checks: 14 passing contingency checks reproduce every printed value they cover, so the bundle has more than the minimum needed; the failing checks are the defects. The overall verdict is FINDING_CONFIRMED with headline_finding_impact does_not_affect_headline.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the four sealed defects, the value that would reproduce the printed percentage on the printed denominator is: a count from 2,111 to 2,115 for the asthma moderate cell (35.57% to 35.64%), 832 or 833 for the severe-asthma exacerbation cell (50.9% on 1,635 gives 831.4 to 833.1), 145 or 146 for the severe-asthma hospital cell (8.9% on 1,635), and 152 for the asthma+COPD severe allergy-testing cell (29.06%). The printed denominators are the paper's own. For the asthma moderate cell the count reconciles with the printed totals (2,108 + 626 + 1,206 = 3,940, the printed Total moderate count), so the defect is in the percentage. The other three cells have no printed total row, so no count sum can test them.

For the exacerbation cell, the printed COPD severe value of 50.9% is the same figure, and its own count and denominator (796 / 1,565 = 50.86%) reproduce. This is consistent with the severe-asthma figure having been carried over from the adjacent row, but the bundle does not establish how the value was produced. The hospital-admission cell reproduces on the subject N of 1,652 (147 / 1,652 = 8.90%), but the paper's footnote gives the N with data as the denominator for that block, so that alternative is not treated as the paper's denominator.

Sensitivity to rounding: the tolerance used is the printed-decimal half unit (0.05 points at one decimal). The gaps between printed and recomputed values are 0.08 points (asthma moderate, 35.6 against 35.52), 2.09 points (severe exacerbation, 50.9 against 48.81), 0.09 points (severe hospital admission, 8.9 against 8.99) and 0.15 points (allergy testing, 29.1 against 29.25). The defect with the smallest gap (asthma moderate, 35.52% against 35.6%) would close with a denominator between 5,914 and 5,929; two denominators printed in the asthma column fall in that range, the N with data for ethnicity (5,925) and for smoking (5,917). They belong to other blocks of Table 1. The severity block prints its own N with data of 5,935, which equals the sum of its three counts, so the printed percentage does not match its own block.

## Falsification Checks & Alternative Explanations

For each sealed defect the falsification fields record that the table footnotes were checked and quote the footnote on percentage denominators. Alternatives considered:

- Another plausible denominator. For the asthma moderate cell, the total asthma count of 5,940 gives 35.49%, still 35.5. For the severe exacerbation cell, the subject N of 1,652 gives 48.31%, still short of 50.9. For the severe hospital cell, the subject N of 1,652 gives 8.90%, which would reproduce; it is treated as not the paper's denominator because the block's printed N with data (1,635) is the stated denominator. For the allergy-testing cell, the count 153 reproduces 29.1% only on a denominator of 525 or 526; neither is printed for that column, where the printed Subjects N is 523.
- Missing data. Table 1 and Table 2 print different N with data for the same subgroup (for example, the severity N for asthma is 5,935 against the diagnosis N of 5,940). Such differences are explained by the printed N with data rows and are not treated as errors in the four sealed cells, because each sealed cell uses the N with data printed in its own block.
- Rounding. The four defects are not explained by the half-unit tolerance (0.05 at one decimal).

Listed as unsealed, with reasons:

- Results sentence "38.1% of patients with asthma were current or former smokers". Reproduces on 5,940 (38.13%) and not on the printed smoking N with data of 5,917 (38.28%). The sentence does not state its denominator, so it is not deterministic; the table itself is consistent (see the passing smoking check).
- Results sentence "48.3% and 50.6% ... were not reported to have had an exacerbation". The printed counts of patients with one or more exacerbations are 48.3% (798 / 1,652) and 50.6% (796 / 1,574). The "not reported" reading would be 51.7% and 49.4%. The sentence describes Figure 3, whose denominators are not printed in the tables, so the reading cannot be settled from the tables; not sealed.
- Supplementary-table values quoted in the text: "10.9%, 15.9% and 44.0% ... were not taking any ICS-containing therapy (supplementary table S6)". Table S6 is not in the cached text, so these cannot be recomputed from printed tables. The "No ICS" rows of Table 3 are not a partition (they do not sum to a total), so they cannot stand in for S6.
- Table 2 female counts across severity columns. The female counts in the severity columns sum to 3,711 (asthma), 653 (asthma+COPD) and 1,504 (COPD). These differ from the Table 1 sex counts by the patients with missing severity. The missing-severity count is not printed, so the difference is not deterministic and is not sealed.
- Age at diagnosis, FENO and blood biomarker means are not weighted-mean checked, because the paper prints no n for the exact subgroup and the medians and geometric means do not conserve.

## Limitations & Scope of Verdict

The verdict covers only the printed numbers in the three tables and the text sentences that restate them. It does not evaluate the statistical models in the paper (ordinal logistic regression on physician-assessed severity), the supplementary tables or figures, or the NOVELTY registry record beyond its identifier. Denominators were taken from the printed N rows; where a block printed no N row, the Subjects N row was used, and this choice is stated per check. The four sealed defects are arithmetic differences in printed numbers. They do not show how the values were produced, and no intent is inferred. The four cells are rated does_not_affect_headline because the paper's headline claims rest on the spread of values within and across groups, and the Abstract's exacerbation figures (24.3% and 20.4%, mild groups) reproduce. The severe-asthma exacerbation cell is not quoted in the Abstract or Results text.
