# Audit Report: Efficacy of metformin in combination with immune checkpoint inhibitors (anti-PD-1/anti-CTLA-4) in metastatic malignant melanoma.

- Work ID: `nutr-pmc6027578`
- Track: `nutrition-epi`
- DOI: `10.1186/s40425-018-0375-1`
- PMCID: `PMC6027578`
- Journal: Journal for immunotherapy of cancer (2018)

## Target Work & Canonical Source Anchors

- `pmc_pmc6027578` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6027578&retmode=xml` (cached PMC JATS XML, SHA-256 recorded in `source_snapshot.json`).

This is a retrospective chart-review cohort of 55 adults with stage IIIC or IV melanoma treated with ipilimumab, nivolumab and/or pembrolizumab. Cohort A (no metformin) has 33 patients and cohort B (metformin taken for at least one week) has 22. The primary endpoint is objective response rate; disease control rate, overall survival and progression-free survival are secondary. The study enrolled from January 2011 through December 2017 at two institutions in the United States. The Results report five tables and two figures; the three trial registrations cited in the introduction (NCT01638676, NCT01840007, NCT02143050) belong to other studies, so no registration of this cohort exists to compare against the paper, and the registry comparison check does not apply.

The cached source is the JATS full text. Supplementary material was not retrieved, and the figures (Kaplan-Meier curves in Figures 1 and 2) were not used for any number. The audit covers the counts and percentages in Tables 1, 4 and 5, the p-values printed beside them, the count and percentage pairs quoted in the Results and Discussion text, and the cross-references between text and tables.

## Audited Claims & Verbatim Quotes

The primary claims are that objective response rate was 68.2% in cohort B against 54.5% in cohort A (P = 0.31), and disease control was 77.3% against 60.6% (P = 0.19). The Results also state a median overall survival of 46.7 against 28 months and a median progression-free survival of 19.8 against 5 months, and describe a significantly higher number of new metastatic sites in cohort A. The verbatim source passages for the sealed checks are recorded in `proof.json`. The main sealed quotations are:

- Table 1, Dead row: "Dead 11 (36.4%) 5 (22.7%) P = 0.28".
- Table 1, Progression row: "Progression 20 (60.6%) 10 (45.4%) P = 0.26".
- Table 1, Ipilimumab/Nivolumab row: "Ipilimumab/Nivolumab 9 (27.2%) 6 (27.3%)".
- Table 4, metformin duration above 5 months block: "ORR 54.5% 68.7% P = 0.34".
- Table 5, Ipilimumab/Nivolumab block: "ORR 77.7% 50% P = 0.26" and "DCR 77.7% 50% P = 0.26".
- Results text: "Fatigue ... [23 (69.7%) vs. 9 (40.1%), P = 0.034]" and "A higher proportion of patients (27.7%) achieved CR in cohort B".
- Results text: "Seventeen (77.3%) patients had diabetes in cohort B compared to only one (4.3%) patient in cohort A", set against Table 1, "History of Diabetes 1 (3%) 17 (77.3%) P < 0.001".
- Discussion: "significantly higher in cohort A (A:0.59 vs. B:1.51, P = 0.009)", set against Table 1, where cohort A is 1.51 and cohort B is 0.59.

## Deterministic Forensic Verification

Each contingency row was run through the kernel with its printed counts, its cohort denominators and its printed percentage at the printed number of decimals. Each p-value row was run with the uncorrected chi-square, Yates-corrected chi-square and Fisher exact p-values from the kernel, and with the likelihood-ratio p-value, which the paper does not name. For the tables with more than two categories, the exact Fisher-Freeman-Halton p-value was computed by hand enumeration in place of the two-by-two forms. A row is sealed only when no variant rounds to the printed value. The sealed rows declare the uncorrected Pearson chi-square as the test, the form the Methods name for categorical comparisons; the same rows also fail under the Yates, Fisher and likelihood-ratio forms.

Twenty-two checks are sealed as FINDING_CONFIRMED. Nine are percentage rows and eleven are p-value rows. Two are text-to-table claim comparisons. Each sealed percentage lies outside the rounding interval of its printed value; the smallest excess is 0.0045 percentage points (Table 1 progression, 45.4545 against a printed interval ending at 45.45). No sealed p-value crosses the 0.05 threshold relative to its recomputed value.

Percentage rows (sealed):

- Dead, cohort A: printed 36.4%; 11 of 33 is 33.33%. Twelve deaths give 36.36%, which rounds to 36.4. The printed P = 0.28 also matches 12 deaths (uncorrected chi-square 0.2837) and does not match 11 (0.3962). The count printed as 11 is therefore the one that does not reproduce.
- IAE, cohort A: printed 60%; 20 of 33 is 60.61%, which rounds to 61 at whole-number precision.
- Ipilimumab/Nivolumab, cohort A: printed 27.2%; 9 of 33 is 27.27%, which rounds to 27.3. Table 5 prints 27.3% for the same count.
- Progression, cohort B: printed 45.4%; 10 of 22 is 45.45%, which rounds to 45.5. The Results text prints 45.45%.
- Results text, fatigue, cohort B: printed 40.1%; 9 of 22 is 40.91%. The printed value differs from the recomputed value in the tenths digit.
- Results text, complete response, cohort B: printed 27.7%; 6 of 22 is 27.27%, which Table 4 prints as 27.27%.
- Table 4, metformin duration above 5 months block, ORR in the metformin group: printed 68.7%; 11 of 16 is 68.75%, which rounds to 68.8 under both half-up and half-even rounding.
- Table 5, Ipilimumab/Nivolumab block, ORR and DCR in cohort A: printed 77.7% for both; 7 of 9 is 77.78%, which rounds to 77.8.

P-value rows (sealed; the printed value is compared with the four variants):

- Table 1, sex: printed 0.42; chi-square 0.4277, Yates 0.6101, Fisher 0.5726, likelihood-ratio 0.4254.
- Table 1, deaths: printed 0.28; 0.3962, 0.5855, 0.5468, 0.3916 (with 12 deaths the chi-square is 0.2837).
- Table 1, TNM stage IV: printed 0.23; 0.2395, 0.6591, 0.5111, 0.1479.
- Table 1, immunotherapy type (three categories: 20, 9, 4 against 14, 6, 2; the table prints one P for the block): printed 0.93; chi-square 0.9367, likelihood-ratio 0.9356, exact Fisher 1.0.
- Table 1, progression: printed 0.26; 0.2689, 0.4070, 0.2865, 0.2688.
- Table 1, skeletal metastasis during therapy: printed 0.69; 0.6553, 0.9407, 0.7270, 0.6524.
- Table 1, new brain metastasis during therapy: printed 0.21; 0.2164, 0.4269, 0.3841, 0.1923.
- Table 1, prednisone: printed 0.73; 0.7391, 0.9557, 0.7872, 0.7389.
- Results text, pneumonitis: printed 0.02; 0.0288, 0.0726, 0.0486, 0.0293. Both printed and recomputed values are below 0.05.
- Results text, transaminitis (one decimal): printed 0.7; 0.7831, 1.0, 1.0, 0.7822.
- Table 4, overall best response (four categories): printed 0.39; chi-square 0.3977, likelihood-ratio 0.3968, exact Fisher 0.3790.

Claim rows (sealed):

- Diabetes, cohort A: Table 1 prints 1 (3%), which is 1 of 33 (3.03%). The Results text prints one (4.3%), which is 1 of 23. The count is the same, so the two printed percentages use different denominators, and the paper does not state a second denominator for this quantity. The kernel's matched comparison fails with a gap of 1.3 percentage points against a combined half-unit tolerance of 0.55.
- New metastatic sites during therapy, cohort A: Table 1 prints 1.51 for cohort A and 0.59 for cohort B, and the Results text says the same. The Discussion sentence prints A:0.59 and B:1.51 and describes cohort A as higher. The matched comparison fails with a gap of 0.92 against a tolerance of 0.01.

Rows run and not sealed. The 89 count-and-percentage pairs in Tables 1, 4 and 5 were rerun by regular expression and by hand; four of the Table 1 pairs fail (Dead, IAE, Ipilimumab/Nivolumab and Progression, all sealed above). Tables 4 and 5 contain 39 pairs, and none of those pairs fails. Two pairs pass only under one of the two accepted rounding conventions: 31.2% (5 of 16 is 31.25%, which rounds to 31.2 under half-even) and 81.3% (13 of 16 is 81.25%, which rounds to 81.3 under half-up). Three percentages printed without counts fail (sealed above). Table 1 has 21 two-group p-values. Ten are sealed. Two (acute kidney injury and colitis) are unsealed because their group counts are printed as words ("Three" and "Six"), which cannot be bound to a numeric input, and the paper prints no digit for those counts elsewhere. Six pass (diabetes, prior chemotherapy, skeletal metastasis before therapy, IAE, fatigue and hospitalization), and 3 are reproduced only by the likelihood-ratio test (radiation, brain metastasis before therapy and rash, all printed 0.34 and all from the same 6/33 vs 2/22 counts). Tables 4 and 5 contain 12 response-proportion p-values (best response, ORR and DCR in each of the four blocks). One is sealed (overall best response), one is reproduced by the exact Fisher test that the Methods name (metformin-block best response, printed 0.12, exact 0.1153, chi-square 0.1271), seven pass (overall ORR, metformin-block ORR, anti-PD-1 best response and ORR, Ipilimumab/Nivolumab best response, ORR and DCR), and three are reproduced only by the likelihood-ratio test (overall DCR at 0.19, metformin-block DCR at 0.14 and anti-PD-1 DCR at 0.17). The four-category best-response tests were run after dropping the all-zero SD column of the Ipilimumab/Nivolumab block, which does not change the statistic. The median-time p-values were not tested because the paper prints no distribution.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each sealed percentage row, the printed value would reproduce with the counts shown in the previous section: 12 deaths (not 11) for the cohort A death row, 61 (not 60) for the whole-number IAE row, 27.3 (not 27.2) for Table 1 Ipilimumab/Nivolumab, 45.5 (not 45.4) for Table 1 progression, 40.9 (not 40.1) for the fatigue text, 27.3 (not 27.7) for the complete-response text, 68.8 (not 68.7) for the Table 4 metformin ORR, and 77.8 (not 77.7) for the Table 5 ORR and DCR in cohort A. Each of these is a single unit or a one-digit difference in the printed value.

The rounding bounds are the printed interval for each value. A printed 45.4 covers exact values from 45.35 up to but excluding 45.45; the exact 10/22 (45.4545) lies 0.0045 above that interval. The printed 27.2 covers 27.15 to 27.25 and the exact 9/33 (27.2727) lies 0.0227 above it. The printed 60 covers 59.5 to 60.5 and the exact 20/33 (60.606) lies 0.106 above it. The printed 68.7 covers 68.65 to 68.75 and the exact 11/16 (68.75) lies on the upper boundary, which rounds to 68.8 under either convention. The printed 77.7 covers 77.65 to 77.75 and the exact 7/9 (77.778) lies 0.028 above it. These bounds were computed from the counts, not asserted.

For the p-values, the absolute gap between the printed and recomputed values runs from 0.006 (new brain metastasis) to 0.12 (deaths), using the chi-square value. None of them moves a value across 0.05. Truncation is the simplest explanation for most of them. Nine of the eleven sealed p-values equal the uncorrected chi-square value with the extra digits cut off (sex, stage IV, immunotherapy type, progression, new brain metastasis, prednisone, pneumonitis, transaminitis and overall best response), and so do six of the nine sealed percentages (IAE, Ipilimumab/Nivolumab, progression, the Table 4 ORR, and the Table 5 ORR and DCR). The paper does not state that values were truncated, and truncated values fall outside the rounding tolerance, so the rows stay sealed. Truncation does not explain the death count, percentage and p-value, the skeletal metastasis p-value, the fatigue percentage or the complete-response percentage. The printed p-values for radiation, brain metastasis before therapy, rash and the three DCR rows agree with the likelihood-ratio test at printed precision, so they are listed as unsealed rather than as findings.

The age comparison in Table 1 (60.8 plus or minus 15.3 against 67.4 plus or minus 12.6, printed P = 0.08) was derived from the printed means, standard deviations and group sizes. The Welch test gives P = 0.087 and the Student test gives P = 0.099. Neither rounds to the printed 0.08 at two decimals, but the paper does not state which t-test was used for this row, so the derived values are reported and the row is not sealed. The weighted mean of the two age groups is 63.44 years, which rounds to the printed 63 (within the half-unit tolerance), so the printed overall mean reconciles.

## Falsification Checks & Alternative Explanations

For each sealed percentage or p-value row, the table footnote check was recorded as no printed footnote on denominators, and the missing-data sentence was quoted from the paper. The only missing-data statement in the paper is the sentence that two patients from cohort A were lost to follow up. That statement was tested as an alternative denominator for the death row: with 31 patients, 11 deaths gives 35.5%, which still does not match the printed 36.4%, and only 12 deaths over 33 reproduces it. The sentence therefore does not explain the death mismatch.

A second alternative is that some percentages use a subgroup denominator. The paper gives mutation status without a denominator. The BRAF row (14 of 58.3%, and 11 of 73.3%) fits denominators of 24 and 15, and the NRAS row (5 of 21.7%, and 4 of 26.7%) fits 23 and 15. The text also states that 9 (20%) patients had an NRAS mutation, which implies 45 patients with known status. None of these denominators is printed, and they are not consistent with each other, so the mutation rows are unsealed as not deterministic.

A third alternative is the test used for each p-value. The Methods name "Chi-square and Fisher exact tests" without assigning them to rows, so each sealed row was checked against all four variants. The likelihood-ratio test was computed for each row as an additional form. A row is listed as unsealed only where the likelihood-ratio value or the exact Fisher value rounds to the printed p. Three Table 1 rows and three block-level rows meet the first condition, and the metformin-block best response meets the second. The six likelihood-ratio rows also equal the uncorrected chi-square value with the extra digits cut off.

A further limit concerns counts printed as words. The acute kidney injury row ("Three (13.6%)" in cohort B, against 1 in cohort A) and the colitis row ("Six patients from cohort A", against 5 in cohort B) cannot be bound to a numeric input, and no digit form of those counts appears elsewhere in the paper, so both p-values are unsealed as printed as a word, cannot be bound. Both are non-significant at the printed value and do not change the decision under any recomputed form.

A fourth alternative is the handling of the metformin-duration subgroup in Table 4. The second block prints the no-metformin arm as N = 33 (67.3%) and the metformin arm as N = 16 (32.7%), which are percentages of 49. The Results say that patients who received metformin for five months or less were excluded. Cohort B has 22 patients and 16 remain, so the 6 exclusions explain the difference in denominators, and this block reconciles.

The Discussion text states that ORR was 77.8% in N-RAS mutant patients and 63.3% in non-N-RAS patients, and DCR was 88.9% and 70%. The 77.8% and 88.9% values reproduce from the per-cohort N-RAS percentages in the Results (ORR 4 of 5 in cohort A and 3 of 4 in cohort B, giving 7 of 9; DCR 4 of 5 and 4 of 4, giving 8 of 9). The non-N-RAS values imply denominators of 30 that the paper does not print, so they are listed as untested. The statement that excluding prior-ICI patients yields ORR of 77% and DCR of 93% gives no counts, so it is also untested.

Survival estimates (Tables 2 and 3, and the median survival and progression-free survival figures) were not recomputed. Kaplan-Meier percentages depend on censoring times that the paper does not print, and the hazard ratios and confidence intervals depend on the Cox model specification. The rows are listed as untested rather than as reconciled.

The overall text-to-table comparison of immune-related adverse events (Results: 60.6%; Table 1: 60%) reproduces the same kernel failure as the IAE row above and is not sealed a second time. The fatigue P = 0.034 and the Table 1 prior-chemotherapy P = 0.91 match the uncorrected chi-square exactly and are reconciled.

## Limitations & Scope of Verdict

The verdict is limited to the printed numbers in the cached JATS full text. The supplementary material was not retrieved, so any value that depends on it is not assessed. The Kaplan-Meier figures were not digitised. The study is small and retrospective, and its conclusions about benefit are stated by the authors as not statistically significant; this audit does not evaluate whether those conclusions are justified by the design.

No finding in this bundle changes a significance decision. Each sealed p-value is non-significant or significant on both the printed and the recomputed value, and each sealed percentage differs from its recomputed value by a small rounding or digit-level amount. The bundle is therefore a FINDING_CONFIRMED bundle of arithmetic and reporting mismatches. The headline_finding_impact is recorded as does_not_affect_headline, because no sealed mismatch changes a reported significance decision or the direction of the main comparisons.

The count of checks in this report (22 sealed: 9 percentage rows, 11 p-value rows and 2 claim rows) matches the checks list in `proof.json`. The likelihood-ratio results determined which rows were sealed and which were left unsealed; they were not used to alter any printed value. Rows that depend on untested survival estimates, unreported denominators or unnamed tests are listed above and are not counted.
