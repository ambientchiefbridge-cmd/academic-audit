# Audit Report: Dual anti-CTLA-4 and anti-PD-1 blockade in metastatic basal cell carcinoma.

- Work ID: `clin-pmc11759674`
- Track: `clinical-trials`
- DOI: `10.1038/s41698-024-00798-1`
- PMCID: `PMC11759674`
- Journal: NPJ precision oncology

## Target Work & Canonical Source Anchors

- `pmc_pmc11759674` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11759674&retmode=xml` (SHA-256: `90c5c0343bc43a2164cc52b1e8cb7a27a70a222c42679778d0620ad01a78442a`)
- `ctgov_nct02834013` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02834013` (SHA-256: `eae89d41e67ed9eaed9c873b4a83a95b234fd5da48346ff28518770734ea52c9`)

The target is the basal cell carcinoma cohort of the SWOG/NCI 1609 DART basket trial. It is a single-arm phase II study of ipilimumab 1 mg/kg every six weeks with nivolumab 240 mg every two weeks, and the paper reports 16 evaluable patients. The primary endpoint is objective response rate by RECIST v1.1. The registry record lists the same primary outcome. Its enrollment count of 798 refers to the whole basket trial, not to this cohort. Precheck found two tables, three figures and one supplement reference. Figure images were not read, and the supplement was not retrieved into the cache.

## Audited Claims & Verbatim Quotes

The count claims audited are the Table 1 sex, race and primary-site rows and the Table 2 header total. Quotes were extracted with `desk.py quote`.

- Abstract: "Sixteen patients with advanced/metastatic BCC were evaluable. The ORR was 31% (95% CI, 19-50%), and the 12-month OS, 75% (95% CI, 57-100%)."
- Table 1, sex: "Gender: Female Male 3 (19%) 13 (81%)"
- Table 1, race: "Race: White Unknown race 15 (94%) 1 (6%)"
- Table 1, primary site: "Primary site: Chest wall Left foot Lip Neck Prostate Scalp Scrotal Shoulder Temple Vulva Skin (location not clear) 1 (6%) 1 (6%) 2 (12%) 2 (12%) 1 (6%) 2 (12%) 1 (6%) 3 (19%) 1 (6%) 1 (6%) 1 (6%)"
- Table 2 header (total used as the reported denominator): "Treatment-related adverse events ( n = 16 patients)"
- Table 1, performance status: "Performance Status: 0 1 10 (62%) 6 (30%)"
- Text, grade 3-4 events: "All grade 3-4 adverse events were immune-mediated toxicities."

## Deterministic Forensic Verification

Rows run and sealed. Three count partitions were run through the `claim_consistency` flow mode: C01 sex (3 + 13), C02 race (15 + 1) and C03 primary site (eleven categories summing to 16). The kernel compares each sum with the cohort total of 16 from the Table 2 header. All three return a matching total. Rows run: 3. Rows sealed: 3.

Sibling rows. Every other Table 1 partition was run the same way. The performance-status counts (10 + 6) sum to 16, but the printed 6 (30%) does not reproduce. The ethnicity counts (0 + 16) sum to 16, but its second percentage is unreadable in the source. The failures are listed in the falsification section and are not counted.

Printed percentages. I recomputed each parsable count-and-percentage cell as count / 16 and compared it with the printed value at the printed precision. Table 1 gives 23 parsable cells, Table 2 gives 104. Of these 127 cells, 126 reproduce. The exception is the performance-status cell 6 (30%), where 6 / 16 = 37.5%. These percentages are derived values and are not separate kernel checks.

Design arithmetic (derived, not counted). The Methods describe a two-stage design: six patients in stage 1, continuing if at least one response occurs, a final total of 16, and rejection of the null if two or more responses occur. The null ORR is 5% and the alternative is 30%. Computing from the binomial model gives a rejection probability of 0.126 under 5% (printed one-sided alpha 13%) and 0.874 under 30% (printed power 87%). Both reproduce at printed precision.

Response interval (not counted). The primary ORR is 5 of 16 = 31.25%, which reproduces the printed 31%. The printed 95% CI is 19-50%. The intervals I computed are: Clopper-Pearson 11.0-58.7%; Wilson 14.2-55.6%; Jeffreys 13.1-55.6%; Agresti-Coull 13.9-55.9%; Wald 8.5-54.0%; and log-log 11.4-53.7%. None of these 95% intervals reproduces 19-50%. One interval does reproduce it: a log-transformed interval, p x exp(+/- z x sqrt((1 - p)/(n p))), computed at the 80% level (z = 1.2816) gives 19.43-50.26%, which prints as 19-50%. The same formula at the 95% level gives 15.1-64.6%. The printed range is therefore consistent with an 80% interval labelled as 95%, but the paper does not name the method or the level, so this remains an unconfirmed reading. The Methods name the log-log transformation for point estimates such as 6-month OS but do not name a method for the ORR interval. No kernel check type covers proportion intervals, so this row is reported here and not sealed.

Survival estimates (not recomputable). The median PFS of 9.3 months, the median OS of 36.2 months, and the 6-month and 12-month landmark estimates depend on the individual follow-up times of all 16 patients. Only ten PFS values are printed in the text, so these rows cannot be recomputed.

Registry comparison (not counted). The registry primary outcome, overall response rate by RECIST 1.1, matches the paper's stated primary endpoint.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the three sealed partitions the total is fixed at 16, so the only sensitivity is printing tolerance. A row flags only when the derived and printed values differ by more than 2 x half-unit. For integer percentages the half-unit is 0.5, so the flag threshold is 1.0 percentage point. The largest difference among the 126 reproducing cells is 0.5, for 12.5 printed as 12 and 62.5 printed as 62. Both lie within the half-unit.

Performance status: the printed count of 6 gives 37.5%, a gap of 7.5 points. No count out of 16 gives 30%, since 4 / 16 = 25.0% and 5 / 16 = 31.25%. A printed 30% for 6 patients would need a denominator of 20 (6 / 20). The printed 10 (62%) implies a denominator of 16, and the text gives the remainder as the complement of 62%, which is 38%. The other cells and the text therefore point to 6 of 16 and 37.5%, so the printed 30% is treated as a single-cell discrepancy and is not counted.

Immune-mediated grade 3-4 row: the table prints 3 (18.8%). The text states that four patients had grade 3-4 events and that all of them were immune-mediated. That statement implies 4 (25.0%), which matches the table's own Any-grade grade 3-4 column. The single-row discrepancy is recorded here and not counted.

Interval sensitivity. The ORR interval gap is not moved by a plausible alternative denominator. Using the 15 patients evaluable for clinical benefit gives 5 / 15 = 33.3%, with a Clopper-Pearson interval of 11.8-61.6%, which still does not reproduce 19-50%.

## Falsification Checks & Alternative Explanations

Alternative denominators for the performance-status cell were tested. A denominator of 16 gives 37.5%. A denominator of 15 gives 40.0%. A denominator of 20 gives 30.0%, but it conflicts with the printed 10 (62%) and with the total of 16. No alternative consistent with the rest of Table 1 reproduces the printed 30%.

Sibling variables of Table 1: sex, race and primary site pass and are sealed. Performance status passes on counts and fails on its printed percentage, as listed above. Ethnicity passes on counts and is unavailable on its percentage. The prior-immunotherapy row (1, 6%) and the prior-hedgehog-inhibitor row (14, 88%) are single counts whose percentages reproduce. They are not partitions and are not counted.

Table 1 prior-therapy range. The table prints the median number of prior therapies as 1 (0-6). The Results text gives the median line of prior therapy as one, with a range of 0 to 5. These may describe different variables, namely number of prior therapies and line of therapy, so this is recorded without a finding.

Table 2 structure. The Table 2 counts are nested (any grade, grade 3-4 and grade 5) and rows overlap, so they are not partitions. Their 104 printed cells reproduce and are not counted as conservation checks.

## Limitations & Scope of Verdict

REPRODUCED_CLEAN is limited to the three sealed Table 1 count partitions (sex, race and primary site), each checked against the cohort total of 16. The verdict does not cover the primary-endpoint interval, the survival estimates, the figures, or Supplementary Table 1, which was not retrieved. The performance-status percentage and the immune-mediated grade 3-4 count are recorded as discrepancies that no sealed check covers. The study is a single-arm, unblinded cohort of 16 patients, and this audit makes no statement about efficacy or clinical meaning.
