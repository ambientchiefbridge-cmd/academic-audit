# Audit Report: Natural history of NGLY1 deficiency: motor function & clinical features.

- Work ID: `psyc-pmc13160418`
- Track: `psych-behavior`
- DOI: `10.1093/hmg/ddag013`
- PMCID: `PMC13160418`
- Journal: Human molecular genetics

## Target Work & Canonical Source Anchors

- `pmc_pmc13160418` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13160418&retmode=xml` (SHA-256: `4e47078c1355c4a2a51c93437a517ea0b17844bb47e8bcd0cf828b660eb4e29b`)

The paper reports a single-center prospective natural history study of 15 children with NGLY1 deficiency, enrolled at Baylor College of Medicine and assessed at baseline, month 6 and month 12. The Methods state that descriptive statistics were used and that no formal statistical hypothesis tests were conducted. The results are presented as five tables and a set of figures. Table 1 gives demographics, diagnosis and family history, Table 2 neurological and musculoskeletal findings, Table 3 other-system findings, Table 4 developmental, adaptive, clinician and caregiver scores, and Table 5 a concordance comparison with earlier NGLY1 literature.

The data are described as available from the corresponding author on reasonable request. This audit therefore works only from the printed table cells and the Results sentences that restate them. No raw participant data were available.

## Audited Claims & Verbatim Quotes

The audited claims are the count partitions in the Results text and in Tables 1 and 2, meaning that the subgroup counts within each partition sum to the stated denominator and that the printed percentages follow from those counts. The six source locators are:

- Results, demographics: "Of the 15 participants enrolled, 9 (60.0%) participants were female and 6 (40.0%) were male".
- Table 2, neuropathy row: "Neuropathy, n (%) Yes 8 (53.3%) No 3 (20.0%) Unknown 4 (26.7%)".
- Table 2, seizure history row: "Seizure History, n (%) Yes 8 (53.3%) No 6 (40%) Unknown 1 (6.7%)".
- Table 2, movement disorder type row: "Hyperkinetic 7 (63.6%) ... Hypokinetic 2 (18.2%) Unknown 2 (18.2%)", with the printed type n of 11.
- Table 1, enrollment and discontinuation: "Number of participants, n 15 Discontinuation during study, n (%) 3 (20%)".
- Results, EEG follow-up: "2 (22.2%) participants demonstrated mild worsening ... 3 (33.3%) had mild improvement, and 4 (44.4%) remained stable".

Each locator was extracted with `desk.py quote` and matches the cached JATS XML.

## Deterministic Forensic Verification

The kernel check used was `supplement_conservation` in `denominator_conservation` mode, with zero declared missing or excluded records. Each partition was entered with its printed denominator as the main-text total and its printed subgroup counts as the supplement subgroups. Categories were marked as a confirmed partition only where the paper states or tabulates them as mutually exclusive. All six checks returned REPRODUCED_CLEAN:

- chk-1, sex: 9 + 6 = 15 (derived sum equals the enrolled n).
- chk-2, neuropathy: 8 + 3 + 4 = 15.
- chk-3, seizure history: 8 + 6 + 1 = 15.
- chk-4, movement disorder type: 7 + 2 + 2 = 11, the printed typed n.
- chk-5, discontinuation: 12 + 3 = 15, where 12 is the printed month 12 n in the Table 4 header and 3 is the printed discontinuation count.
- chk-6, EEG follow-up: 2 + 3 + 4 = 9, the printed count of participants with two EEG timepoints.

The sixteen printed percentages attached to these partitions were recomputed separately from the counts and denominators. The derived values are 60.00 and 40.00 (chk-1), 53.33, 20.00 and 26.67 (chk-2), 53.33, 40.00 and 6.67 (chk-3), 63.64, 18.18 and 18.18 (chk-4), 20.00 and 80.00 (chk-5), and 22.22, 33.33 and 44.44 (chk-6). Each rounds to the printed value at the printed precision. Other proportions in the text, such as 9/12 (75%), 10/12 (83.3%), 6/12 (50%) and 7/12 (58.3%), reproduce against their stated denominators, but they do not form partitions and were not used as checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The Results describe an ACTH analysis of 8 participants with values at month 12. Two values are printed as high, 94.0 and 359.0 pg/ml, and the other six are printed as having a mean of 23.7 (SD 12.1) with a range of 8.0 to 40.0. The printed overall mean for all eight is 86.9 (SD 125.5).

From the printed values, the two high values have a mean of 226.5 (derived). The pooled mean of all eight, derived as (2 x 226.5 + 6 x 23.7) / 8, is 74.4 (derived). This differs from the printed 86.9 by 12.5 points. A one-decimal rounding bound is 0.05 points, so this gap is far outside rounding. For 86.9 to hold, the six remaining values would need a mean of 40.4 (derived), which is above their printed maximum of 40.0. Equivalently, the eight values would sum to 695.2 (derived), while the printed outliers plus six values capped at 40.0 can sum to at most 693 (derived). No integer count reconciles 86.9 with the printed subgroup means, since 595.2 (derived) divided by 86.9 gives 6.85.

A single-digit transcription reading resolves the conflict. If the first high value is 194.0 rather than the printed 94.0, the pooled mean of the eight values is (194.0 + 359.0 + 6 x 23.7) / 8 = 86.9 (derived), and the pooled SD rebuilt from the printed subgroup SD of 12.1 is 125.47 (derived), which rounds to the printed 125.5. Under the printed 94.0 the pooled SD would be 118.04 (derived). Both printed pooled statistics therefore reproduce exactly under one changed digit in one text value, which is a typo-level transcription explanation.

This conflict is recorded in the discrepancy list and is not counted as a finding, because the printed overall mean and SD are jointly consistent with a mistyped high value. The verdict does not depend on this item. Which of the printed values is wrong (94.0 in the text or the pooled statistics) cannot be settled from the article alone.

## Falsification Checks & Alternative Explanations

Several printed values disagree with other printed values and were not counted. The first group is single-cell discrepancies that the text or other cells contradict. Table 1 lists poor feeding or swallowing as 6 (53.3%), but 6 of 15 is 40.0 percent, and the text repeats 53.3 percent. Table 2 lists absence seizures as 2 (25.5%), but 2 of 8 is 25.0 percent, which the text also states. The text gives disrupted sleep as 80.0 percent, while Table 1 gives 11 (73.3%), and 11 of 15 is 73.3 percent. The text gives the diagnosis SD as 1.99 where Table 1 prints 1.9, and the regression SD as 3.76 where Table 1 prints 3.78.

The second group is undisclosed denominators. The Schirmer test percentages in the text and Table 5 (33.3 and 8.3 percent for hypolacrima and alacrima) reproduce against 12, not the stated 15, since 4/12 is 33.3 percent and 1/12 is 8.3 percent. The liver problems entry 2 (15.4%) reproduces against 13. Neither denominator is stated. Under the rule for mismatches that disappear under another plausible denominator, these are not findings.

The third group is rounding. Table 5 prints movement disorder as 86.6 percent, while Table 2 prints 13 of 15 as 86.7 percent. Derived 13/15 is 86.67 percent, which is 0.05 points below the rounding bound of 86.65 and within the 0.2 point allowance.

The fourth group is label conflicts. Table 2 gives seizure onset as a mean of 22.1 months (SD 40.2), the text gives a median of 8.0 months, and Table 5 labels 8 months as the mean. The GNA entries disagree on units and minimum. Table 5 gives the mean as 150 mg/ml and the range as 47.7 to 214 ng/ml, while the text gives ng/ml and a minimum of 43.7. The text also states that GNA was above the 45 ng/ml upper limit of normal in all participants at each timepoint, which the printed minimum does not support.

The fifth item is a registration lead flagged by the precheck. The cached registry record for NCT06122766 shows a first submission date of 2023-11-02 and a start date of 2023-02-27, which is 248 days after the start (derived from the cached record). The paper describes the study as prospective. The companion record for NCT03834987 shows registration before its start date. This lead was not evaluated further and is not counted.

Finally, the GMFM-88 total at baseline (37.7) cannot be reconciled with the five dimension means, because the lying and sitting dimensions are shown with n = 15 and the others with n = 12. No check was built on it.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers six count partitions and their printed percentages from Tables 1 and 2 and two Results sentences. It does not validate the clinical interpretation, the developmental and motor scores in Table 4 (which cannot be recomputed without per-participant data), the literature comparison in Table 5, or the registration lead. The study reports no inferential tests, so no p values or confidence intervals were available to recompute.

Not examined: Supplementary Table 1 on genetic variants, the supplementary figure, and the figures themselves. No value in this report was read off a figure image. The raw participant data were not available. Printed values are the table and text cells as extracted. Derived values are my recomputations and are labeled as derived where they appear.
