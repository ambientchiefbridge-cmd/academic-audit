# Audit Report: Strengthening human infrastructure for smart farming through competency-based assessment of extension agents in precision agriculture.

- Work ID: `psyc-pmc12992719`
- Track: `psych-behavior`
- DOI: `10.1038/s41598-026-39596-z`
- PMCID: `PMC12992719`
- Journal: Scientific Reports

## Target Work & Canonical Source Anchors

- `pmc_pmc12992719` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12992719&retmode=xml` (SHA-256: `6be25b7c9185a7e2b8d8d85e4d244232980e441bfa93b63e4a040065c5199ba8`)

The paper is a cross-sectional needs assessment of Agriculture and Natural Resources Extension agents at the University of Georgia. Thirteen precision-agriculture competencies were rated for perceived importance to clientele and for organizational support on a 1 to 5 scale. The study compares north and south regions with Mann-Whitney tests, Bonferroni-adjusted p values and Cliff's delta. The Methods state that 87 of 127 agents responded and that the final sample was 82 (north 40, south 42). Table 1 is labelled n = 84. The audit used the JATS full text cached from the source above. The raw response data were not available, and no supplement is present in the cached source.

## Audited Claims & Verbatim Quotes

Sample flow (Methods): "Eighty-seven of the 127 ANR Extension agents participated in the survey, representing a 69% response rate. However, after cleaning the data, three responses were removed due to incompleteness, resulting in a final sample of 82 respondents (n = 82)."

Table 1 caption: "Averages and MWDS of 13 PA-related competencies (n = 84)."

Table 1 rows used: "Sustainability awareness 3.43 0.10 3.66 1.04 -0.79 3.44" and "Strategy execution 3.84 0.97 3.65 0.96 0.74 3.67". Scale note: "The response scale for both factors ranged from 1 (low) to 5 (High)."

Table 4 row used: "Data interpretation 40.19 42.75 787.0 -1.704 0.612 7.96 -0.06" (north mean rank, south mean rank, U, z, p, Bonferroni-adjusted p, Cliff's delta).

The abstract contains no printed statistics. Its statement that equipment operation skill, strategy execution and problem-solving have the largest needs gaps agrees with the three largest MWDS values in Table 1 (1.18, 0.74 and 0.72).

## Deterministic Forensic Verification

Five checks were sealed as findings. Each is listed below with its kernel verdict. The respondent arithmetic in the Methods (87 responded, 3 removed, 82 final) is reported unsealed, as explained after the list.

1. Sample size, Table 1 caption against the Methods (claim consistency, mode matched). Table 1 prints n = 84; the Methods print a final sample of 82. The gap of 2 exceeds the combined half-unit tolerance of 1. Verdict: CLAIM_CONSISTENCY_MISMATCH.
2. Table 4, Data interpretation (nhst, z test, two-sided, reported p = 0.612). The printed z of -1.704 gives p = 0.0884. Verdict: MINOR_NHST_DRIFT.
3. Table 1, sustainability awareness importance SD 0.10 with mean 3.43 at n = 84 (GRIMMER, items per score 1, scale 1 to 5). Verdict: ARITHMETIC_IMPOSSIBILITY.
4. Table 1, strategy execution importance mean 3.84 at n = 84 (GRIM). Verdict: ARITHMETIC_IMPOSSIBILITY.
5. Table 1, sustainability awareness organizational support mean 3.66 at n = 84 (GRIM). Verdict: ARITHMETIC_IMPOSSIBILITY.

Unsealed: respondent arithmetic. The counts 87 and three are printed as words ('Eighty-seven', 'three'). The bindings cannot take a word as a numeric input, and the digit 87 appears in the cached text only in a reference, so this arithmetic is reported as printed as a word, cannot be bound. Its results are 85 (82 plus 3) against 87, a gap of 2, and 84 (87 minus 3), which agrees with the Table 1 caption and not with the text (derived).

Coverage. For Table 1, all 13 competency rows (26 printed values) were run through GRIM for the mean and GRIMMER for the mean and SD pair, at n = 84 and at n = 82. The kernel verdicts were confirmed by an independent enumeration of integer rating distributions. At n = 84, five printed values fail: 3.84, 0.10, 3.66, 1.04 (in the pair with 3.66) and 1.03. Checks 3 to 5 cover 3.84, 0.10 and 3.66; the 1.04 is part of the failing pair with 3.66, which is covered by check 5. The pair for facilitation organizational support (3.49, 1.03) is not sealed, because it becomes feasible with a population SD in place of the sample SD. Under the paper's unstated degrees-of-freedom convention that is a genuine non-finding. At n = 82, which the text gives as the sample, six values fail instead: importance means 3.92 (equipment operation skill), 3.75 (communication), 3.42 (precision agriculture awareness) and 3.19 (digital literacy), the sustainability SD 0.10, and the organizational support pair 3.36 and 1.08 (data collection and analysis). Because the table prints n = 84, these are reported here and not sealed.

Tables 2 to 4 (39 competency rows). I checked three identities without the kernel. First, the mean ranks must satisfy north mean times 40 plus south mean times 42 equal to 3403 (the sum of ranks 1 to 82), within 0.41. Twelve rows fail: Table 2 strategy execution (3362.7) and facilitation (3320.6); Table 3 facilitation (3361.2), strategy execution (3363.1), sustainability awareness (3361.9), equipment operation skill (3357.9) and precision agriculture awareness (3321.1); Table 4 strategy execution (3361.0), equipment operation skill (3363.7), sustainability awareness (3358.4), precision agriculture awareness (3320.7) and facilitation (3320.7). Second, the printed U values match the north-based statistic (R1 minus 820) in some rows and the south-based statistic (R2 minus 903) in others. For example, Table 2 strategy execution prints U = 791.0, which matches the south-based 790.9, not the north-based 848.8. Third, the printed p agrees with the printed z in 38 of 39 rows (the exception is check 2), and Bonferroni equals 13 times p in all 39 rows. Cliff's delta agrees with 2U/(40 x 42) - 1 within 0.01 in every row. These mean-rank failures are not kernel checks, so they are unsealed.

Rows that fail the rank-sum identity are the reason this report does not assert the regional significance results. If the printed U values are right, the significance statements stand. If the mean ranks are right, the U values in those rows do not follow from them.

Other points checked. The text ranges and medians of Cliff's delta agree with Tables 2, 3 and 4 (0.04 to 0.33, median 0.12; 0.02 to 0.28, median 0.07; 0.00 to 0.30, median 0.11). The Table 2 mean ranks quoted in the text match the table. The statement that southern agents ranked higher on 77 percent of competencies (10 of 13) matches the mean-rank direction in Table 2. The Cliff's delta signs in Table 2 are all negative, which in the paper's convention means the south is higher on all 13, so the two measures disagree for strategy execution, collaboration and regional commodity knowledge. The Table 4 rows for digital literacy and data collection and analysis print identical values in every column (mean ranks 37.15 and 45.64, U 666.0, z -1.704, p 0.088). The MWDS column cannot be recomputed from the printed means, because the paper defines MWDS per respondent. Rows run: 26 values in Table 1 and 39 rows in Tables 2 to 4. Rows sealed: 5 checks, from the 26 Table 1 values, the Table 1 caption and text comparison, and the one Table 4 row.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The main sealed counterfactual concerns the sample count. The printed counts cannot all hold: 87 minus 3 is 84, the text gives 82, and the regional tables total 82 (40 plus 42). Table 1 is labelled 84, so the Table 1 means are tested at N = 84. At N = 84 the printed mean 3.84 is not attainable (the nearest attainable values are 3.83 and 3.85), and the printed mean 3.66 is not attainable (nearest 3.65 and 3.67). The SD of 0.10 is not attainable at either N: the smallest sample SD for whole-number ratings with mean 3.43 is about 0.498 (derived).

For the Table 4 row, the printed z gives a two-sided p of 0.088. The printed U (787.0) with a mean U of 840 and SD of 107.80 gives a normal-approximation z of -0.49 and p of 0.62 (derived). The printed p of 0.612 and Bonferroni value 7.96 agree with U. To bring the printed z to p = 0.612 the SD would have to be 31.1, far below the uncorrected 107.8, so ties cannot close the gap.

Sensitivity of the verdicts. The Table 1 failures do not depend on the rounding convention. They are not inside the half-unit rounding window, since the rounding window for 3.84 contains no integer sum (322.14 to 322.98 times 84) and the window for 3.66 contains none (307.02 to 307.86). The one-sided p for the Table 4 z would be 0.044, which still does not match 0.612.

## Falsification Checks & Alternative Explanations

Sample size. The Methods are the only source of the count. No other exclusion, missing-data rule or non-response adjustment is stated in the Methods, the table notes or the Discussion. The early and late respondent comparison examines non-response bias and removes no cases. The result is therefore not explained by the text.

Table 4 z versus p. The table note gives the unadjusted threshold, and the Bonferroni column is printed separately, so the raw p is not an adjusted value. The paper names a Mann-Whitney test, and the z is the normal approximation to it. Two-sided is the reading under which the printed p agrees with U. The mismatch lies between the printed z and the printed p, not in the test choice.

Table 1 importance SD of 0.10. Checked with a population SD in place of the sample SD, and with items per score of 1, which is the single-item scale the table note states. The impossibility holds in each case, and the bound at N = 82 is the same.

Table 1 means at N = 84. Under N = 82 the printed values 3.84, 3.66 and 3.49 are feasible, but six other Table 1 values are not. No single N between 82 and 84 reproduces every Table 1 value. A scan of N from 30 to 120 with the same tests found that only N = 102 and N = 119 are consistent with all 26 values. Neither is stated anywhere in the paper, so this is reported as a derived observation only. The facilitation organizational support pair (3.49, 1.03) is feasible with a population SD, which is a genuine degrees-of-freedom non-finding, and is not sealed.

Alternative explanations for the mean-rank failures. Transcription error, a different analysed sample, or pairing of labels to rows could each explain the rank-sum failures. The rank-sum identity holds regardless of ties, so tie handling does not explain it. The raw data are needed to decide which explanation applies.

## Limitations & Scope of Verdict

The verdict covers the printed content of the cached JATS full text only. The raw response data, the analysis script and the supplement were not available, so no statistic was recomputed from respondent-level data. The z values in Tables 2 to 4 would change with the tie correction, which cannot be applied without the data. The MWDS values cannot be recomputed from the printed means. The Mann-Whitney mean-rank failures are arithmetic facts about printed values, not kernel verdicts, and are unsealed. Sealed findings are provisional where they depend on the printed sample size, since the paper gives both 82 and 84. The findings do not establish which value was intended or how the discrepancies arose. The headline significance results are not assessed as wrong here, and the mean-rank failures leave them unresolved.
