# Audit Report: Results of a feasibility randomized controlled trial (RCT) of the Toolkit for Optimal Recovery (TOR): a live video program to prevent chronic pain in at-risk adults with orthopedic injuries.

- Work ID: `clin-pmc6381627`
- Track: `clinical-trials`
- DOI: `10.1186/s40814-019-0416-7`
- PMCID: `PMC6381627`
- Journal: Pilot and feasibility studies

## Target Work & Canonical Source Anchors

The audited work is a feasibility randomized controlled trial of the Toolkit for Optimal Recovery (TOR), a live video program intended to prevent chronic pain in adults with orthopedic injuries. The article appears in Pilot and Feasibility Studies (ISSN 2055-5784), DOI 10.1186/s40814-019-0416-7, PMCID PMC6381627. The article metadata gives a publication date of 2019-02-20, with receipt on 2018-09-20 and acceptance on 2019-02-13 (all printed).

The source anchors for this bundle are the JATS full text and the registry record:

- `pmc_pmc6381627` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6381627&retmode=xml` (SHA-256: `c3c50c6e04b4c8233709e085b804d3418041a55a8b92af5592fc89b96968c31d`)
- `ctgov_nct03405610` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03405610` (SHA-256: `33cbac754045769e32c23ba65343c42859c6672078b1a4845aaa5b7ab700cc13`)

The baseline table header prints arm sizes of 25 for the TOR arm and 29 for the usual-care (UC) arm. The randomized total of 54 is derived as the sum of those two printed values. The methods section states an aim of 50 to 60 enrolled participants (printed). The trial is a pilot with descriptive reporting, and this audit covers only the arithmetic of the baseline characteristics table (Table 2 in the JATS labeling). No supplement files were found in the cached snapshot, and the figure was not used for any value.

## Audited Claims & Verbatim Quotes

The audited claims are the printed counts and percentages in the baseline characteristics table, read arm by arm, together with the printed arm sizes in its header. The full table span, from the header through the race rows, was extracted with `python tools/desk.py quote` and is stored as the source locator of each check. The span includes the printed header N values (25 and 29), the marital-status rows, the work-status rows, and the race rows.

Two labeling details were noted and not audited as claims. The Results text refers to the baseline characteristics as Table 1, while the table in the JATS file is labeled Table 2. The Results text also refers to the outcome means as Table 2, while the outcome means table is labeled Table 3. These cross-references are recorded under discrepancies below.

The falsification field for each check quotes a methods sentence that recommends feasibility trials report primarily descriptive statistics on variables. That sentence is the basis for treating the table as a descriptive table with no inferential test, so no p value or test statistic from the table is recomputed here.

## Deterministic Forensic Verification

Four `supplement_conservation` checks in `denominator_conservation` mode were run, one per arm of each categorical block in the table: marital status and race, for the TOR arm (arm size 25) and the UC arm (arm size 29). In each check, the subgroup counts sum to the printed arm size, with zero declared missing or excluded participants, and the subgroups are mutually exclusive. The check records the printed arm size as `main_text_n` and the subgroup counts as `supplement_subgroup_ns`.

Each printed percentage was recomputed as count divided by arm size and compared with its printed value. The half-unit is derived from the printed decimal places of that cell (0 decimals gives 0.5; 1 decimal gives 0.05). A cell is rounding-consistent when the absolute difference is no larger than the half-unit.

Counts summed to the arm sizes in every check: TOR marital status 7 + 12 + 3 + 1 + 2 = 25; UC marital status 9 + 17 + 2 + 1 + 0 = 29; TOR race 21 + 2 + 2 = 25; UC race 27 + 1 + 1 = 29 (all sums derived). Every printed percentage in these four blocks is rounding-consistent with its count:

| Arm | Cell | Count | Arm size | Printed % | Derived % | Printed decimals | Half-unit | Abs. difference | Within half-unit |
|---|---|---|---|---|---|---|---|---|---|
| TOR | Marital status: Single | 7 | 25 | 28 | 28.00 | 0 | 0.500 | 0.00 | yes |
| TOR | Marital status: Married/civil union | 12 | 25 | 48 | 48.00 | 0 | 0.500 | 0.00 | yes |
| TOR | Marital status: Divorced/separates | 3 | 25 | 12 | 12.00 | 0 | 0.500 | 0.00 | yes |
| TOR | Marital status: Widowed | 1 | 25 | 4 | 4.00 | 0 | 0.500 | 0.00 | yes |
| TOR | Marital status: Other | 2 | 25 | 8 | 8.00 | 0 | 0.500 | 0.00 | yes |
| UC | Marital status: Single | 9 | 29 | 31 | 31.03 | 0 | 0.500 | 0.03 | yes |
| UC | Marital status: Married/civil union | 17 | 29 | 58.6 | 58.62 | 1 | 0.050 | 0.02 | yes |
| UC | Marital status: Divorced/separates | 2 | 29 | 6.9 | 6.90 | 1 | 0.050 | 0.00 | yes |
| UC | Marital status: Widowed | 1 | 29 | 3.4 | 3.45 | 1 | 0.050 | 0.05 | yes |
| UC | Marital status: Other | 0 | 29 | 0 | 0.00 | 0 | 0.500 | 0.00 | yes |
| TOR | Race: White | 21 | 25 | 84 | 84.00 | 0 | 0.500 | 0.00 | yes |
| TOR | Race: Black | 2 | 25 | 8 | 8.00 | 0 | 0.500 | 0.00 | yes |
| TOR | Race: Asian | 2 | 25 | 8 | 8.00 | 0 | 0.500 | 0.00 | yes |
| UC | Race: White | 27 | 29 | 93.1 | 93.10 | 1 | 0.050 | 0.00 | yes |
| UC | Race: Black | 1 | 29 | 3.4 | 3.45 | 1 | 0.050 | 0.05 | yes |
| UC | Race: Asian | 1 | 29 | 3.4 | 3.45 | 1 | 0.050 | 0.05 | yes |

The four checks reproduce, so the overall verdict rests on them. All four are denominator reconciliations of the kind the brief treats as substantive. Two variables are covered, each in both arms, so the checks share one source table, but each arm has its own arm size and its own set of counts.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the path from the printed table through the four denominator checks to the verdict. The diagram does not depend on any value read from a figure image.

The sensitivity threshold comes from the kernel tolerance. A cell is flagged only when the derived and printed values differ by more than 2 x half-unit. For cells printed as integers the threshold is 1.0 percentage point, and for cells printed to one decimal it is 0.1 percentage point (both derived from the printed precision). Under these thresholds, two printed cells outside the four checks exceed the tolerance and would be flagged: the UC retired cell and the UC prior-injury cell. A third cell, the UC part-time cell, is within tolerance but fails rounding and is treated as a truncation pattern. None of the three is counted, for the reasons given below.

| Cell | Count | Arm size | Printed % | Derived % | Abs. difference | Tolerance (2 x half-unit) | Exceeds tolerance |
|---|---|---|---|---|---|---|---|
| Work status: Retired | 6 | 29 | 29.6 | 20.69 | 8.91 | 0.100 | yes |
| Work status: Employed part-time | 2 | 29 | 6.8 | 6.90 | 0.10 | 0.100 | no |
| Prior orthopedic injury: yes | 15 | 29 | 48.3 | 51.72 | 3.42 | 0.100 | yes |

Work-status cell, retired (UC). The UC work-status counts (5, 6, 1, 13, 2, 2) sum to 29 (derived). The printed percentages for that column sum to 108.6 (derived), while the counts give 100.00 (derived). The printed 29.6 is not reproduced by 6 of 29, which gives 20.69. The value 29.6 is matched by 8 of 27 (29.63, derived), but 8 does not appear in the printed count column and the other UC cells use the denominator 29. The cell is therefore treated as a single-cell typo that the other cells contradict, and it is not counted.

Work-status cell, part-time (UC). The printed 6.8 corresponds to 2 of 29 = 6.90 (derived). The difference of 0.10 is within the 0.1 tolerance but outside rounding, and the pattern is consistent with truncation of 6.90 to one decimal place. A printed-truncation pattern is not counted.

Prior orthopedic injury, yes (UC). The printed count 15 of 29 gives 51.72 (derived), against a printed 48.3, a difference of 3.42. The printed 48.3 equals 14 of 29 (48.28, derived). The "no" row for this variable is not printed, so the count and the percentage cannot be separated from the table alone. This cell is recorded as unresolved and not counted.

Registration timing. The ClinicalTrials.gov record lists a study start of 2015-07-01 and a first submission of 2017-12-03, which is 886 days later (derived). The article body does not state a registration date or a prospective-registration claim, so no claim is available to audit. This is recorded as an observation only.

Other typographic items, recorded and not counted: the UC physical-function 3-month standard deviation is printed as "30.4.0"; the UC pain-catastrophizing baseline cell has no range; and one UC pain-anxiety cell has an extra closing parenthesis. None of these is a count or percentage that a check reconciles.

Consistent arithmetic in the text: the Results text states that 15 of 25 TOR participants returned logs, 6 reported practice without recording it, and 4 made no report. These sum to 25 (derived), which matches the TOR arm size.

## Falsification Checks & Alternative Explanations

The first alternative explanation is that the percentages use a denominator other than the printed arm size. For the four checked blocks, the printed arm sizes 25 and 29 reproduce every printed percentage to its printed precision, and no other denominator is needed. Under a denominator of 27 for the UC work-status column, the counts 5 and 1 would give 18.52 and 3.70 (derived), which do not reproduce the printed 17.2 and 3.4. That is why the work-status column is treated as a single-cell mismatch rather than a denominator change.

The second alternative is that the checked subgroup counts are not a partition of the arm. The categories within each block are mutually exclusive, and each block's counts sum to the arm size with zero declared missing or excluded, so no exclusion rule is needed to explain the sums.

The third check is whole-row duplication, which would make a cloned tuple a table copy-paste error rather than a finding. The count tuples for the TOR and UC arms in the two checked blocks differ from one another (for example TOR race 21, 2, 2 against UC race 27, 1, 1), so no whole row is duplicated between arms.

The fourth alternative concerns the methods statement. The methods sentence recommends descriptive reporting for feasibility trials, so an absence of inferential statistics in Table 2 is consistent with the stated design and is not counted as a finding. Cross-references that point to the wrong table number are a labeling issue and do not change any count.

The fifth alternative for the unresolved prior-injury cell is that the printed count 15 is correct and the printed percentage is in error, or that the printed count is 14 and the percentage is correct. The table does not contain the "no" row needed to decide between these, so both remain open and the cell is not counted.

## Limitations & Scope of Verdict

The verdict covers four checks: the arithmetic of the marital-status and race blocks in the baseline table, for each arm. It does not cover the outcome tables, the means and standard deviations in the outcome table, the figure, the TOR work-status and gender rows (which were not part of the four checks), or the age row, which gives means and standard deviations without counts that could reconcile.

The verdict does not assess the trial design, its registration, its recruitment outcomes, or its conclusions. The registry comparison is an observation only, because the article does not make a registration claim that could be tested. No supplement was found in the cached snapshot, and the cited citation-integrity lookup returned an HTTP 429 response, so no reference check was made.

The REPRODUCED_CLEAN label means only that the four checked blocks reproduce arithmetically from their printed counts. It does not mean that every cell in the paper is free of error, because three cells were recorded as discrepancies and not counted, and the labeling cross-references were not resolved. The unresolved prior-injury cell is the one a reader with the full trial dataset would be best placed to settle.
