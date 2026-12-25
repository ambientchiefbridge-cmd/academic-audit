# Audit Report: Safety and preliminary efficacy of orally administered lyophilized fecal microbiota product compared with frozen product given by enema for recurrent Clostridium difficile infection: A randomized clinical trial.

- Work ID: `clin-pmc6214502`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pone.0205064`
- PMCID: `PMC6214502`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc6214502` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6214502&retmode=xml` (SHA-256: `0e72bf107745612ff0c9bbf01dee70a5e80b69115d3c3c2fdaa3a881e4ef3a25`)
- `ctgov_nct02449174` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02449174` (SHA-256: `053aa109cd7f06c6211ecf99523f86fcca5e09e08ccc89d7c3eab6240b97251d`)

The paper is a single-centre randomized trial. Thirty-one subjects received encapsulated lyophilized product and 34 received frozen product by enema, 65 in total. The principal outcome is stated as safety at three months, and cure is defined as no recurrence of C. difficile infection within 60 days. Table 1 gives baseline characteristics, Table 2 gives adverse experiences (AEs) for the first 7 days and for 3 months, and Table 3 gives cure counts with footnoted p-values. The cached source is the PMC JATS full text and the ClinicalTrials.gov record for NCT02449174. Figure images were not read; no value in this report comes from a figure.

## Audited Claims & Verbatim Quotes

Verbatim source passages are stored in `proof.json` for each check. The claims audited were: every count and percentage in Tables 1 to 3; the cure p-values in the Table 3 footnote and in the Results text; the cure rates by donor and the serious-AE percentages in the Results text; the registered primary outcome against the stated principal outcome; and the printed 95% confidence intervals for the cure comparisons.

Printed values used: Table 1 female and IBD counts and percentages; Table 2 cell counts, percentages and denominators (31 and 34); Table 3 cure counts, percentages, group sizes and footnoted p-values; Results text counts, percentages and p-values for the donor and serious-AE sentences; the 3-month primary outcome statement; and the registry time frame.

Derived values used: the non-cured counts in Table 3 (31 minus 26, 34 minus 30) and in the donor sentence (33 minus 28, 25 minus 22, 7 minus 6), each bound as a difference of two printed numbers.

## Deterministic Forensic Verification

Run summary. The contingency kernel was applied to every Table 2 row (16 rows, two groups each), every Table 1 percentage used (4), every Table 3 percentage (4), the donor cure sentence (3 percentages and one p-value), the serious-AE sentence (2 percentages), and the Table 3 overall p-value. One matched claim check compared the Table 3 and Results p-values for the cure comparison. One registry check compared the registered primary time frame with the stated principal outcome. The sealed set is 14 checks: 6 that reproduce and 8 that do not.

Sealed checks that do not reproduce:

1. Table 2, 7 days, Constipation, frozen cell 3 (8). Recomputed 3/34 = 8.82%, which rounds to 9. Tier 3. Headline impact: does not affect the headline.
2. Table 2, 7 days, Vomiting, lyophilized cell 2 (7). Recomputed 2/31 = 6.45%, which rounds to 6. Tier 3. Headline impact: does not affect the headline.
3. Table 2, 3 months, Vomiting, lyophilized cell 7 (22). Recomputed 7/31 = 22.58%, which rounds to 23. Tier 3. Headline impact: does not affect the headline.
4. Table 2, 3 months, Other AEs, lyophilized cell 15 (44). Recomputed 15/31 = 48.39%, which rounds to 48. Tier 2. Headline impact: does not affect the headline.
5. Table 3 footnote, overall cure p = 0.76 against the stated chi-square test. Recomputed p = 0.611. Tier 2. Headline impact: unclear.
6. Results text, donor cure sentence, p = 0.12. Recomputed chi-square p = 0.942 for the three donor groups. The printed value equals the chi-square statistic (0.1197), not its p-value. Tier 2. Headline impact: does not affect the headline.
7. Matched claim, cure p-value: Table 3 footnote 0.76 against Results text 0.73 for the same comparison. Gap 0.03, against a tolerance of 0.01 at two decimals. Tier 3. Headline impact: does not affect the headline.
8. Registry, primary time frame: ClinicalTrials.gov lists 6 months after the procedure, while the paper states three months. Tier 1. Headline impact: unclear, because the registered primary outcome is not reported at 6 months.

Sealed checks that reproduce: the Table 1 female and IBD percentages, the Table 2 rows whose counts and percentages reproduce (6 rows at 7 days, 6 rows at 3 months), the Table 3 cure percentages, and the serious-AE percentages in the Results text.

Count-row arithmetic was checked by hand. Table 1 group sizes sum to 65. Table 3 lyophilized group sizes sum to 31 (8 and 23), cured counts sum to 26 (5 and 21), and cured totals sum to 56 out of 65, which agrees with the Results text. The nine serious AEs are 4 in the lyophilized group and 5 in the frozen group, matching the events listed in the Results text.

Rows that were not sealed, with the reason:

- Table 2 printed p-values (16 cells). The JATS source prints each p-value with italic markup, so the verified quote reads "0 . 28", and the gate cannot bind "0.28". Four of these do not match any stated test: 7 days diarrhea (printed 0.28; chi-square 0.43, Yates 0.60, Fisher 0.45); 7 days nausea (printed 0.12; chi-square 0.06, Yates 0.11, Fisher 0.11); 7 days constipation (printed 0.62; Fisher 0.61); 3 months cramps (printed 0.78; chi-square 0.43, Yates 0.61, Fisher 0.58). These are listed as unsealed, cannot bind.
- Table 3 high-dose versus frozen, p = 0.54. The two-sided chi-square is 0.71 and two-sided Fisher is 1.00, but one-sided Fisher (greater) gives 0.537, which rounds to 0.54. The paper does not state tails, so the result depends on an unstated choice and is not a finding.
- Results text, toxin comparison, p = 0.6069. One-sided Fisher (greater) gives 0.60691, matching exactly. Two-sided tests give 0.83 and 1.00. Tails are not stated, so this is not a finding.
- Low-dose versus frozen p = 0.11 and low-dose versus high-dose p = 0.09 match two-sided Fisher only (chi-square 0.08 and 0.06). Test not stated, not sealed.
- Serious-AE p = 1.00 matches Fisher and Yates but not chi-square (0.83). Not sealed.
- Results text, 21 of 23 (91%) with p = 0.61. The comparator is not stated in the text, so the value cannot be tested.
- Results text, toxin denominators. "6 of the 56 subjects (11%)" uses 56, which equals the non-CDI group, while 6 of 65 would be 9.2%. The denominator for the toxin test is unclear and no check was sealed on it.
- Printed 95% confidence intervals for the cure comparisons (overall -2.86 to 0.78; high-dose versus frozen -4.26 to 0.12; low-dose versus frozen -2.86 to 0.78, the same interval as the overall comparison; low-dose versus high-dose -1.22 to 0.02). None of these contains its own point difference: overall 26/31 minus 30/34 is -4.4 points; high-dose 21/23 minus 30/34 is +3.1 points; low-dose 5/8 minus 30/34 is -25.7 points; low-dose minus high-dose is -28.8 points. The interval method is not stated and the kernel has no risk-difference mode. Unsealed; reported here as observed.
- Mean and median ages, and the median time since last CDI episode in Table 1, have no recomputable counts and were not checked.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each percentage miss the mechanism is a single printed count or percentage that does not match its own printed denominator. Rounding was checked at the printed precision (whole percent). Exact values: 7/31 = 22.58, which lies in [22.5, 23.5) only for rounding to 23; 15/31 = 48.39; 3/34 = 8.82; 2/31 = 6.45. For each miss, the count that the printed percentage implies over the stated denominator is: 44% over 31 implies 13.6, which no integer meets (13 gives 41.9%, 14 gives 45.2%); 22% over 31 implies 6.8, which no integer meets; 7% over 31 implies 2.2, which no integer meets; 8% over 34 implies 2.7, which no integer meets. For the two Table 3 and donor p-values, the sensitivity is the test choice. The cure p-value would be 0.76 under no tested variant (chi-square 0.61, Yates 0.88, Fisher 0.73, one-sided Fisher 0.81 and 0.44).

The derived counts (non-cured 5 and 4 in Table 3; 5, 3 and 1 in the donor sentence) are printed totals minus printed cured counts, and each is bound to its two printed source numbers in `proof.json`.

## Falsification Checks & Alternative Explanations

Each finding was rerun under benign alternatives before sealing. Denominator alternatives: the 3-month Other AEs lyophilized 44% is reproduced by 15/34 (44.1%), and the 3-month Vomiting lyophilized 22% by 7/32 (21.9%); the Table 2 header states n = 31 for that column, so these readings were not accepted. The 7-day vomiting 7% would be reproduced with denominators 28 or 29, also not stated. Truncation rather than rounding would give 8% for 3/34; other cells in the same table round, so truncation was not accepted.

Test alternatives for the cure p-value (Table 3): chi-square with and without continuity correction, Fisher exact two-sided, and Fisher one-sided in both directions were all run. None gives 0.76. The Results text value 0.73 equals two-sided Fisher, which is consistent with the paper using a different test in the text from the one in the table.

Test alternatives for the donor p-value: a chi-square test on the 3 by 2 table gives 0.942, and the printed 0.12 equals its statistic 0.1197. The kernel has no exact variant for this table size.

Tail alternatives for the high-dose (0.54) and toxin (0.6069) p-values match one-sided Fisher exact tests. These are the cleared results listed above; they are not findings.

Registry alternatives: the paper gives the principal outcome in words (three months). Recomputation with a 6-month time frame would match the registry, but the paper reports AE counts only at 7 days and 3 months. The registry enrollment is 69 against 65 analyzed (ratio 0.94, within the kernel's 25 percent band, not flagged).

Matched-claim alternatives: Fisher two-sided gives 0.726, which rounds to 0.73, the Results value. The table and abstract both give 0.76. The paper does not state a reason for the difference, so the matched mismatch is reported.

## Limitations & Scope of Verdict

The verdict covers only the printed tables, the Results and Abstract text quoted above, and the registry record in the cache. The supplementary CONSORT checklist, the microbiome figures and the donor-level data were not examined. No figure value is used. Table 2 p-values could not be bound and are reported as unsealed rather than as findings. The printed confidence intervals were not tested for lack of a kernel mode. Statistical tests were reproduced with the kernel's chi-square and Fisher implementations; the paper states only "chi-square test", so the Fisher variants are alternatives and not the stated method. The findings describe arithmetic and reporting consistency only; they do not evaluate the clinical conclusions or trial conduct.
