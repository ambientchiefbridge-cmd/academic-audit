# Audit Report: Trusting Robocop: Gender-Based Effects on Trust of an Autonomous Robot.

- Work ID: `psyc-pmc6423898`
- Track: `psych-behavior`
- DOI: `10.3389/fpsyg.2019.00482`
- PMCID: `PMC6423898`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc6423898` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6423898&retmode=xml` (SHA-256: `da7aadd1ae33c7c46eee54f03219bb55df3d6a8a741f521429d721d71a939234`)

The target study is a 2019 online experiment. Participants (N = 200 after four were dropped from 204 for attention or effort failures; 63% male; mean age 37, SD 10) watched a video of an autonomous security robot and then rated their reliance intentions, the robot's ability, benevolence and integrity, and their desired use of similar robots in eleven contexts. The only printed table is Table 1, which gives the total, male and female mean (SD) for each context. Trust and trustworthiness are compared with Mann-Whitney U tests whose group sizes are not printed. The paper states that raw data will be made available after public clearance; the data were not retrieved, and no supplement was retrieved. The group counts used in the checks are derived: the paper prints N = 200 and 63% male, which gives 126 men and 74 women. Because 63% is a rounded share, 125 and 75 were also tested. Both splits give the same verdicts.

## Audited Claims & Verbatim Quotes

Claim A, Table 1, Home row. The printed total is 2.00 (1.11), with male 1.90 (0.99) and female 2.16 (1.14). Source quote: "Home 2.00 (1.11) 1.90 (0.99) 2.16 (1.14)".

Claim B, Table 1, Forward operating base row. The printed total is 3.24 (1.28), with male 3.21 (1.22) and female 3.33 (1.32). Source quote: "Forward operating base 3.24 (1.28) 3.21 (1.22) 3.33 (1.32)".

Claim C, sample composition. Source quote: "Participants ( N = 200; 63% male) viewed a video depicting an autonomous guard robot".

Claim D, Mann-Whitney results. Reliance: U = 3752, z = -2.30, p < 0.05, r = 0.16. Ability: U = 3875, z = -1.99, r = 0.14. Benevolence: U = 3834, z = -2.10, r = 0.15. Integrity: no test statistic is printed. These were checked by hand (see the Deterministic section), not with a kernel check.

Claim E, Table 1 significance marks. The Hospital and College campus rows carry significance marks for male and female differences. The Methods name Mann-Whitney U tests for comparing males and females, and no U, z or p value is printed for these rows.

## Deterministic Forensic Verification

Kernel: `table_ratio_and_subgroup`, mode `subgroup_weighted_mean_conservation`, run on every Table 1 row (11 rows) with the male and female means and SDs as subgroups and the printed total mean and SD. Each row was run under both splits (126 and 74, and 125 and 75). Counts from the script after the final edit: 11 rows run; 9 rows pass both the weighted-mean and pooled-SD checks under both splits; 2 rows fail one check under both splits (Home, pooled SD; Forward operating base, weighted mean). The two failing rows are sealed as FINDING_CONFIRMED checks, and the nine passing rows are sealed as REPRODUCED_CLEAN checks so that every row has a recorded result. The sex split is the only split in Table 1, so no sibling split was available for the conservation test. The leads scan returned 0 count or percentage leads and 0 estimate-versus-CI leads.

Sealed check 1 (Home row, pooled SD). Printed total SD 1.11. Pooled SD from the printed subgroup values is 1.0527 (n = 126 and 74) and 1.0535 (n = 125 and 75). The kernel's feasible range is 1.0472 to 1.0582 for the first split and 1.0480 to 1.0591 for the second. The printed value is outside that range and outside the kernel's padded tolerance.

Sealed check 2 (Forward operating base row, weighted mean). Printed total mean 3.24. The weighted mean of the printed male and female means is 3.2544 (n = 126 and 74) and 3.2550 (n = 125 and 75). The gap is 0.0144 and 0.0150, above the two half-unit tolerance of 0.01 for two-decimal means.

Near the threshold, not sealed. Forward operating base SD: printed total 1.28, pooled range 1.2508 to 1.2612 for n = 126 and 74. The printed value is outside the rounding corners by about 0.019, but inside the kernel's padding of 2% of the SD, so the kernel does not flag it. Military mean gap: 0.0059 (inside 0.01). Crowd control mean gap: 0.0071 (inside 0.01). Low-crime SD: printed 1.16, upper feasible bound 1.1563 (inside after rounding).

Hand checks, not sealed. For Mann-Whitney z: with n = 126 and 74 and no tie correction, the expected U is 4662 and the SD of U is 395.2. This gives z = -2.303 (reliance), -1.991 (ability) and -2.095 (benevolence), which round to the printed -2.30, -1.99 and -2.10. r = z divided by the square root of 200 gives 0.163, 0.141 and 0.148, matching the printed 0.16, 0.14 and 0.15. The printed p is only an inequality, and the tie handling and group counts are not printed, so these matches are not a kernel check.

Unsealed, starred Table 1 rows. The Methods say Mann-Whitney U tests were used because the variables were non-normal. A rank test cannot be recomputed from means and SDs, so neither mark can be tested. For reference only, unpaired t tests on the printed values give: Hospital, Welch t = -2.30, p = 0.023, and Student t = -2.27, p = 0.024; College campus, Welch t = -1.91, p = 0.058, and Student t = -1.92, p = 0.056. A Mann-Whitney p for College campus could fall on either side of 0.05.

Unsealed, ad hoc analysis. The paper reports t(199) = 12.66, p < 0.001; the "1" printed after the p value is a footnote marker. The two-sided p from t(199) is about 2.5E-27, which agrees, and 199 is 200 minus 1. The means behind the comparison are not printed, so the t value cannot be recomputed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Sealed check 1 (Home SD). Under the rounding bounds of the four printed inputs, the pooled SD lies between 1.0472 and 1.0591. The printed 1.11 needs a pooled SD of at least 1.105, which is at least 0.045 above the largest reachable value. The population SD (divisor N instead of N - 1) gives 1.0500 to 1.0610 and does not close the gap. The unweighted average of the male and female means, 2.03, also does not reproduce the printed total of 2.00, so the printed total is a weighted value that does not match its inputs.

Sealed check 2 (Forward operating base mean). Keeping the printed female mean of 3.33 and the 126/74 split, the printed total of 3.24 would need a male mean of 3.195. The printed male mean is 3.21, with a rounding bound of 3.205 to 3.215, so the printed total is outside what the printed male mean allows. With the female mean varied instead, the male mean of 3.21 would need a female mean of 3.305, outside its bound of 3.325 to 3.335. The unweighted average of the two means is 3.27, which also does not give 3.24. The weighted mean lies between 3.2494 and 3.2594 under the rounding bounds for the 126/74 split.

Both findings are derived arithmetic on printed values. The subgroup counts 126 and 74 are derived from 63% of 200, and the values were read from the table text, not from a figure image. No claim in the trust results depends on these two cells.

## Falsification Checks & Alternative Explanations

Alternative 1, group counts. Both 126/74 and 125/75 reproduce the same verdicts for both rows.

Alternative 2, SD definition. The population SD divisor gives the same verdict for the Home row, with a feasible range of 1.0500 to 1.0610.

Alternative 3, rounding. The full rounding bounds of the four printed inputs were used. The Home SD and Forward operating base mean remain outside the tolerance.

Alternative 4, unweighted total. The unweighted average of male and female means gives 2.03 (Home) and 3.27 (Forward operating base). Neither matches the printed totals.

Alternative 5, item nonresponse. The paper prints no per-row n and does not disclose item-level missing data for Table 1. It states that four participants were dropped before the sample of 200 was formed. The weighted mean depends only on the male share among the respondents in each row. For the printed 3.24 to hold, that share would have to be at least 0.667, against the printed 63% for the full sample. The check was therefore not turned off by a missing-data flag.

Alternative 6, other splits. Table 1 has only a sex split, so no sibling split exists to test.

Alternative 7, the starred rows. The significance marks on the Hospital and College campus rows come from Mann-Whitney tests whose statistics are not printed, so these rows are not sealed.

## Limitations & Scope of Verdict

The verdict covers the arithmetic of the two Table 1 subgroup findings and the hand checks above. It does not cover the reliance, trustworthiness or integrity means and SDs, which are printed only as male and female values without totals, so no conservation check applies to them. The scale means for military and public use, the alpha values, the age SD against the printed age range, and the ad hoc t test are not printed in enough detail to recompute. The Mann-Whitney z values were checked by hand only, because the tie handling and group counts are not printed. The raw data were not retrieved and no supplement was retrieved, so the derived group counts cannot be confirmed against the data. The verdict is FINDING_CONFIRMED with both findings rated as not affecting the headline trust result.
