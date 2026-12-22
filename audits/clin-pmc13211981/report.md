# Audit Report: The effects of high-intensity interval training versus continuous moderate-intensity exercise on body composition among older adults with HIV.

- Work ID: `clin-pmc13211981`
- Track: `clinical-trials`
- DOI: `10.1093/gerona/glag113`
- PMCID: `PMC13211981`
- Journal: The journals of gerontology. Series A, Biological sciences and medical sciences

## Target Work & Canonical Source Anchors

- `pmc_pmc13211981` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13211981&retmode=xml` (SHA-256: `ddf738451a61a7a4807e25afbc6ae7c7736c53134dc65ce5928c6a69f572b015`)
- `ctgov_nct04550676` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04550676` (SHA-256: `25628a879a0c6cb3e8d92bfb9015026d185fdb43d3962b28127e5f1e99db98b2`)

The target paper is a pre-specified secondary analysis of the HEALTH trial (NCT04550676). It compares 16 weeks of high-intensity interval training (HIIT) with continuous moderate-intensity exercise (CME) in older adults with HIV. The analysis set is 95 participants, 49 in HIIT and 46 in CME, all of whom completed pre- and post-training DXA scans. Tables 1 and 2 were read from the PMC full-text JATS XML. The ClinicalTrials.gov record was used only for the registry leads that precheck returned; it was not compared with the paper's primary outcome. Figure images were not read. Every number in this report is either printed in the text or tables, or derived from them as stated in the sections below.

## Audited Claims & Verbatim Quotes

Three kinds of printed statement were audited.

1. The Table 1 baseline counts and percentages. The design sentence reads "participants were randomized 1:1 to 16 weeks of either HIIT or CME training", and it was used as the methods quote for every sealed check.
2. The Table 1 thymidine analogue row, which reads "Exposure to 1 or more 31 (32.6) 17 (34.7) 14 (30.4)". Its counts are one of the six sealed blocks.
3. The Results statement on statin subgroups. It reads "those on statins had significantly greater decreases in body fat %", followed by a percent change and a 95% interval for each group. The sentence was checked against Table 2 and is discussed under the falsification checks.

Table 2 was checked for interval containment and interval midpoints. No p-value, t statistic or standard error is printed for any subgroup contrast, so the claims that the statin and thymidine subgroups differed at p < .05 could not be recomputed.

## Deterministic Forensic Verification

Rows run and rows sealed:

- Table 1 categorical blocks: 15 run. For each block the arm counts were summed (HIIT 49, CME 46, overall 95), and each printed percentage was recomputed as 100 times count divided by its denominator and compared with the printed one-decimal value.
- Six multi-row blocks were sealed as `contingency` checks: chk-1 race/ethnicity, chk-2 education, chk-3 employment, chk-4 smoking status, chk-5 categorical BMI, and chk-6 prior thymidine analogue exposure. Together they contain 69 printed percentage cells, and all 69 reproduce within the half-unit tolerance of 0.05 points. The largest derived-versus-printed gap is 0.049 points (11 of 49 gives 22.449, printed 22.4). Four cells sit at 0.048 points (for example 21 of 46 gives 45.652, printed 45.7). These are inside tolerance and are listed here because they sit near the threshold.
- Nine single-row blocks were run by arithmetic and not sealed: birth sex female, marijuana use, illicit drug use, hypertension, depression/anxiety/bipolar, diabetes, current statin use, current testosterone use, and current GLP-1RA. Their arm counts sum to the printed overall counts, and their percentages reproduce except for the GLP-1RA row, which is listed under the discrepancies. A single-row block has no complementary count printed, so sealing it would have required counts that are not printed.
- Table 2 subgroup rows: 16 body fat and total fat mass intervals were checked for containment and midpoint. Fifteen have the printed estimate inside the interval and a midpoint equal to the estimate within rounding. One row, no prior thymidine analogue exposure for total fat mass, fails the midpoint test and is listed under the discrepancies. No Table 2 row was sealed, because only intervals are printed.
- Sibling rule: every sibling variable of Table 1 was run. Failures are listed in the falsification section, and the counted checks are limited to blocks whose printed percentages reproduce.

Printed values are the Table 1 counts and percentages, the Table 2 estimates and intervals, and the text values quoted above. Derived values are the recomputed percentages, the interval midpoints, and the gaps between derived and printed values. Figure values were not read.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The discrepancy in the GLP-1RA row is a denominator effect. The printed HIIT value of 2.1% and CME value of 1.1% reproduce when the denominator is 95: 2 of 95 gives 2.105, and 1 of 95 gives 1.053. At the group denominators they do not reproduce. Two of 49 gives 4.082 and 1 of 46 gives 2.174. The gaps at group denominators are 1.982 and 1.074 points. The brief's threshold for flagging a row is a difference greater than 2 times the half-unit, which is 0.10 points here, so both gaps would flag. No integer count at denominator 49 rounds to 2.1 (1 of 49 gives 2.041 and 2 of 49 gives 4.082). No integer count at denominator 46 rounds to 1.1 (0 of 46 gives 0.000 and 1 of 46 gives 2.174). The overall value of 3 (3.2%) matches 3 of 95 (3.158). All three printed values therefore agree with a denominator of 95.

The Table 2 row for no prior thymidine analogue exposure, total fat mass, has the printed estimate of -1.34 inside the printed interval (-3.76, -1.09). That interval is not symmetric about its estimate: the midpoint is -2.43, a gap of 1.085 points. The Results text gives the same comparison as -1.3% with an interval of (-3.7, 1.0), which is consistent with an upper bound near +1.0 rather than -1.09. A sign change on the printed upper bound alone would give (-3.76, +1.09), whose midpoint is -1.335, consistent with the estimate. This is a single-cell pattern and is not counted.

For the statin sentence, the printed Table 2 values would read -4.94 with an interval of (-6.67, -3.21) for statin users, and -1.92 with an interval of (-3.53, -0.31) for non-users. The sentence instead pairs -4.9 with the non-user interval, and pairs +1.9 with the statin-user interval. The sensitivity question is whether any alternative denominator, degrees of freedom or correction changes which row an interval belongs to. None of these alternatives changes that assignment, because the intervals are copied from different rows rather than recomputed.

## Falsification Checks & Alternative Explanations

Every sealed check uses the same methods quote, and each check's verbatim table quote was produced by `desk.py quote`. No check was counted on any row that failed.

Discrepancies recorded but not counted under the brief's rules:

- GLP-1RA row, Table 1: the printed HIIT and CME percentages match a denominator of 95, not the group denominators of 49 and 46. The paper does not disclose a denominator of 95 for this row. Because the mismatch disappears under that alternative denominator, it is recorded here and not counted.
- Baseline CD4, CME column, Table 1: the IQR upper bound prints as "82" where the other cells use three digits. This is a printed-truncation pattern and is not counted.
- Table 2, no prior thymidine analogue, total fat mass: the midpoint and sign pattern described in the counterfactual section. It is a single-cell pattern the text contradicts, and it is not counted.
- Results text, statin body-fat sentence: the stated estimate of -4.9 is not inside the stated interval (-3.5, -0.3). The stated interval equals the Table 2 non-user interval to one decimal, and the stated comparator of +1.9 does not match the Table 2 value of -1.92. The two intervals are exchanged between the groups and the minus sign on 1.9 is missing. Table 2 prints both rows consistently, both table intervals exclude zero, and the direction and significance of the comparison are the same once the sentence is read against the table. It is recorded here as a text transcription error and was not sealed.
- Results text, thymidine subgroup: the text gives -4.9 (-7.0, -2.9) and -1.4 (-3.1, 0.3). Table 2 gives -4.91 (-6.99, -2.82) and -1.43 (-3.18, 0.32). Each bound differs by 0.08 points, inside the 0.2-point band, so not counted.
- Participant flow: the Results text gives 118 enrolled, while the Figure 1 description gives 117 randomized with baseline DXA (61 HIIT plus 56 CME, which sums to 117). The 95 analyzed participants match Table 1. The 118 figure is not reconciled to a printed count, and no kernel check applies to it.

Alternative explanations ruled in or out:

- Unsure thymidine exposure: Table 1 prints 20 participants as unsure, and Table 2 shows 31 plus 44 equals 75 for the thymidine rows. The methods say unsure participants were excluded from that subgroup, so the 75 total is consistent with the methods and is not a finding.
- Count-only sums in Table 2: sex (81 plus 14), age (31 plus 33 plus 31), BMI category (18 plus 36 plus 41), and statin status (44 plus 51) each sum to 95. These are count-only sums with no printed percentages, so they are not substantive checks.
- Registry leads: precheck returned registry timing leads for NCT04550676. They were not analyzed, and no registry_diff check was run, because the registered primary outcome text was not compared with the paper.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict rests on six sealed `contingency` checks, one per multi-row baseline block of Table 1. These checks show that the printed baseline counts and percentages are internally consistent for those blocks, with 69 percentage cells reproducing. They do not test the regression models, the mixed-effects three-way interaction, the between-arm comparisons, the visceral fat analysis, the supplementary Tables S1 to S3, or the Figure 2 estimates. No p-value is printed for the subgroup or between-arm claims, so those claims were not tested. Figure images were not read. The verdict covers only the sealed checks, and it does not resolve the discrepancies listed above, which were recorded and not counted.
