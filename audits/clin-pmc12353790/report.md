# Audit Report: Anti-sporozoite monoclonal antibody for malaria prevention: secondary efficacy outcome of a phase 2 randomized trial.

- Work ID: `clin-pmc12353790`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-025-03739-y`
- PMCID: `PMC12353790`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc12353790` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12353790&retmode=xml` (SHA-256: `654ffcc596809e81fe9d8f3fa4e2aa036852e68370a90b655128909c55b24684`)
- `ctgov_nct04329104` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04329104` (SHA-256: `2f546ba4f94f82213516b9513ba5d0dd2d509270fc193af94a2655f7b75977c8`)
- `ctgov_nct05400655` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05400655` (SHA-256: `3123dde35f6c3cd2f5cba3723d05e76a889e9f7174c75636a52aaf92c9c47f7b`)
- `ctgov_nct06461026` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT06461026` (SHA-256: `eba31ac624d8f8b352910a3613bbe93eaa307494e9180d9cc556fd1775c211ef`)
- `ctgov_nct06578572` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT06578572` (SHA-256: `d618a629b846502b5ab5167568df2e968f513da482d8e53ace15989500c1affb`)

The paper reports a randomized, placebo-controlled phase 2 trial in Mali. Adults received a standard artemisinin-based treatment, then a single intravenous infusion of the monoclonal antibody CIS43LS at 10 mg/kg or 40 mg/kg, or placebo, with 110 participants per arm. The primary source for this audit is the PMC JATS XML. The four ClinicalTrials.gov records were cached for reference and were not used as a source for any sealed check.

The JATS contains one printed table (Table 1, baseline characteristics). The efficacy results (87.4% at 40 mg/kg and 77.0% at 10 mg/kg at six months) come from an adjusted time-to-event analysis. Individual-level data are not printed, so those percentages and their intervals were not recomputed.

## Audited Claims & Verbatim Quotes

Six checks were sealed. Each quote below was extracted with `desk.py quote` or read from the cached JATS and is verbatim, with the minus sign rendered as an ASCII hyphen by the source text.

1. Table 1, sex: `Sex Male 59 (53.6) 63 (57.3) 66 (60) Female 51 (46.4) 47 (42.7) 44 (40)`, with column headers `( N = 110)` for each arm (chk-1).
2. Table 1, ethnicity: `Ethnicity Bambara 107 (97.3) 103 (93.6) 107 (97.3) Peuth 1 (0.9) 5 (4.5) 0 Sarakole 2 (1.8) 2 (1.8) 3 (2.7)` (chk-2).
3. Table 1, site: `Site Kalifabougou 67 (60.9) 67 (60.9) 66 (60) Torodo 43 (39.1) 43 (39.1) 44 (40)` (chk-3).
4. Table 1, hemoglobin genotype: `Hemoglobin genotype AA 98 (89.1) 93 (84.5) 92 (83.6) AS 7 (6.4) 7 (6.4) 10 (9.1) AC 3 (2.7) 9 (8.2) 8 (7.3) CC 0 1 (0.9) 0 SC 2 (1.8) 0 0` (chk-4).
5. Exclusions: `Of these, 373 were excluded because they did not meet eligibility criteria ( n = 338) or for other reasons ( n = 35).` (chk-5).
6. Enrollment: `742 adults aged 18-55 years were assessed for eligibility` and `The remaining 369 participants were enrolled in the initial safety study or the efficacy trial.` (chk-6).

The methods anchor for the Table 1 checks is the caption `Table 1 Baseline characteristics of study participants`. For the flow checks it is the sentence `Of these, 373 were excluded because they did not meet eligibility criteria`.

## Deterministic Forensic Verification

Rows run: 4 contingency checks on Table 1 and 2 flow checks on the participant flow, all sealed, all REPRODUCED_CLEAN. Two further reconciliations were computed by hand and not sealed (see below), and the Plasmodium sibling block was run without being sealed.

The contingency checks compare each printed count with its column total of 110 and with its printed percentage, using the kernel's percentage-to-integer test. The sex, ethnicity, site and hemoglobin genotype rows each have column sums of 110 in all three arms. Every printed percentage reproduces at its printed precision. No anomalies were returned for any of the four variables.

Sibling rule. Before counting the four Table 1 conservation checks, the same kernel check was run on every other categorical block of Table 1 that contains counts. The Plasmodium block was run as a sibling: the sub-species counts (P. falciparum, P. malariae, P. ovale) sum to the printed any-species count in each arm (15, 9 and 8), and every printed percentage reproduces. No sibling variable failed. The Plasmodium block was not sealed because its any-species row is a union rather than a partition. Age, weight and the interval after AL are reported as mean, SD, median and range and carry no counts, so no count check applies to them.

Flow checks. The exclusion reasons sum to the printed exclusion total: 338 plus 35 equals 373. The enrollment split sums to the printed total: 369 plus 373 equals 742. Both reconcile exactly.

Printed, derived, and figure values. Counts, percentages, column totals of 110, and the flow numbers are printed in the text or in Table 1. The arm sum of 330 and the sex totals (188 male and 142 female, so 57.0% and 43.0% of 330) were computed from Table 1 and match the text's statement that the population is 57% men and 43% women. No value was read off a figure image.

Not sealed, computed by hand: the randomized arms sum to 330 (110 plus 110 plus 110), and 330 plus 18 equals 348 enrolled in the efficacy trial. Both reproduce. They were not sealed because the printed number of non-randomized participants appears as the word "Eighteen" in the text, which cannot bind to a numeric token. The 18 is also consistent with 11 withdrawn plus 7 for other reasons, which sums to 18.

Counts not counted: the 369 enrolled in the safety study or the efficacy trial, less the 348 in the efficacy trial, implies 21 safety-study participants. The paper does not print that number, so it was not checked.

Discrepancies not counted. Table 1 reports Plasmodium detection by microscopy (TBS) at enrollment, with 15 detected in the 10 mg/kg arm, 9 in the 40 mg/kg arm and 8 in placebo. The post hoc analysis excludes participants with 18S qRT-PCR-detected infection at study day 0, with 15, 19 and 25 excluded in the same arms. These two assays give different counts, so the two sets of numbers are not comparable and no conflict was found.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism for each sealed check is a direct recount. A printed count is compared with its arm total, and the printed percentage is compared with the exact percentage that the count and denominator would produce. A printed value reproduces when the exact value rounds to the printed value at the printed precision.

For the percentages, the sensitivity is the rounding interval. A count of 59 over 110 gives 53.6%, and the printed one-decimal value is reproduced for any exact value from 53.55% to 53.65%. Every printed percentage in the four Table 1 checks lies inside its interval, so no alternative count is required to explain the printed percentages.

For the flow checks, the sensitivity is zero, because the sums are exact integers with no rounding. A change of one participant in any printed exclusion or enrollment count would produce a visible mismatch, and none is present.

The efficacy percentages would require the individual-level time-to-event data, which are not printed. The sensitivity of those percentages to the reporting choices cannot be assessed from the text.

## Falsification Checks & Alternative Explanations

The first benign alternative is a different denominator. The printed percentages use 110 per arm, and the kernel's percentage test returned no anomalies at that denominator for any of the four variables. Other denominators were not run as separate tests, so this result shows only that 110 reproduces the printed values.

The second alternative is missing data. The table has no footnote, and the column sums are exactly 110 in every arm, so no missing or excluded participants are implied for these four variables. The text separately discloses that DBS samples at enrollment were unavailable for seven participants (two placebo, three at 10 mg/kg, two at 40 mg/kg) for the 18S qRT-PCR analysis. Table 1 reports microscopy (TBS) results, so that disclosure does not bear on the Table 1 denominators. The qRT-PCR analysis itself was not recomputed.

The third alternative is that the categories are not mutually exclusive. The sex, ethnicity, site and hemoglobin genotype rows each sum exactly to 110 per arm, which is consistent with mutually exclusive categories. The Plasmodium block is not treated as a partition because of its union row.

The fourth alternative concerns the flow totals. The enrollment figure of 369 and the exclusion figure of 373 reconcile with 742 only under the reading that the 373 exclusions are all of the 742 assessed. The sentence states that reading directly ("Of these, 373 were excluded"), so no alternative denominator is needed.

## Limitations & Scope of Verdict

The verdict covers the internal arithmetic of the printed baseline table and the participant flow. It does not assess the trial design, the randomization procedure, the efficacy analysis, the safety results, or the choice of comparator. It does not verify that the trial was registered or conducted as described.

Not audited: the time-to-event efficacy percentages and intervals (individual-level data not printed), the adjusted analysis models, the extended data and the six supplementary files (not used as sources), the four ClinicalTrials.gov records (cached only), and the sex-stratified and post hoc analyses, which report percentages and p-values that cannot be recomputed from printed counts.

The verdict REPRODUCED_CLEAN rests on six sealed checks, which meets the minimum of two substantive verified checks. No printed count or percentage in the sealed rows failed to reproduce. The Plasmodium sibling block and two further hand-computed reconciliations were not sealed, and the reasons are stated above. Those rows were not counted and do not change the verdict.
