# Audit Report: Healthcare practitioners' views of social media as an educational resource.

- Work ID: `nutr-pmc7004337`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0228372`
- PMCID: `PMC7004337`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC7004337, cached and pinned in `source_snapshot.json` (SHA-256 `84944859692d6219005e98899e89ec1c6b5dbf1273af7795f50bcf651fe8a177`). The article is a cross-sectional electronic survey of healthcare practitioners and administrators at four health-science colleges in Georgia, Maryland, South Carolina and Wisconsin, published in PloS one in 2020. The Methods describe bivariate analyses and a propensity-weighted multivariable logistic regression. The Results report 1,644 initial responses with 141 excluded, which gives 1,503 retained responses by subtraction (derived).

Every audited number is printed in a JATS table cell of Tables 1 to 5. No figure image was used for any value. Printed values are read from the table cells. Derived values (sums, exact percentages, rounding windows, alternative denominators) are my arithmetic, run through the kernel functions in `tools/forensics`.

Coverage: Table 1 (7 blocks, 33 rows), Table 2 (19 No/Yes blocks, 2 Agree/Disagree blocks and 3 ordinal blocks, each summed by profession), Table 3 (5 items, 25 counts) and Tables 4 and 5 (30 odds-ratio rows). The bundle seals 16 checks: 13 findings and 3 clean checks.

## Audited Claims & Verbatim Quotes

The sealed checks use these verbatim table segments, each with its `source_locator` in `proof.json`:

- Table 1, education block: "≥ 21 Years 275 18.77".
- Table 1, workplace access block: "Unknown 595 39.66".
- Table 3, timeliness item: "(n = 1,497) 92 (6.1%) 354 (23.6%) 517 (34.5%) 414 (27.7%) 210 (8.0%)".
- Table 3, efficiency item: "(n = 1,502) 51 (3.4%) 234 (15.6%) 574 (28.2%) 500 (33.3%) 27 (1.8%)".

- Table 5, Maryland row: "Maryland Schools 1.12 0.25 1.31 0.9766".

One narrative statement was compared with Table 1. The Results say "Among respondents, 53% were under the age of 40". The Table 1 age counts 359 and 458 sum to 817 of 1,501 (54.4%, derived). The sentence cites Table 1, and no n printed in the paper turns 817 into 53%, so it is sealed as chk-16.

## Deterministic Forensic Verification

The kernel rule for a printed percentage is strict: it passes only when it equals the exact count-over-denominator value rounded to the printed decimals (half-up or half-even). Count rows were summed and compared with the printed n through the flow mode of `claim_consistency`.

Sealed findings (FINDING_CONFIRMED):

1. chk-2, Table 1 education, 21 years or more: 275/1,466 = 18.7585%, printed 18.77%. The rounding window for 18.77 is [18.765, 18.775); the exact value lies 0.0065 below it. Tier 3. Denominator 1,465 gives 18.771% for this cell, but then the education column no longer reproduces (557/1,465 = 38.02% against a printed 37.99%).
2. chk-1, Table 1 age, over 80: 2/1,501 = 0.1332%, printed 0.14%. The window for 0.14 is [0.135, 0.145); the exact value lies 0.0018 below it. Tier 3. Denominators from 1,380 to 1,481 reproduce this one cell, but none reproduces the rest of the column. The printed column sums to 100.00 with 0.14; 0.13 would sum to 99.99.
3. chk-3, Table 1 workplace access, unknown: 595/1,500 = 39.6667%, printed 39.66%. The window for 39.66 is [39.655, 39.665); the exact value lies 0.0017 above it. Tier 3. No integer denominator reproduces 39.66 for count 595.
4. chk-4, Table 1 professional affiliation: counts 1,113 + 162 + 98 + 58 + 56 = 1,487, against the printed header n = 1,608 (121 short). The printed percentages reproduce with 1,487 (1,113/1,487 = 74.85%) and not with 1,608 (1,113/1,608 = 69.22%). Tier 2. The Limitations say no survey question was required, which could account for 121 unanswered responses on this item, but no table or footnote says so. The check is sealed as printed.
5. chk-5, Table 3 efficiency row: 51 + 234 + 574 + 500 + 27 = 1,386, against n = 1,502 (116 short). Four printed percentages reproduce with 1,502. The five printed percentages sum to 82.3%. Tier 2.
6. chk-6, Table 3 efficiency, 'Neither' count 574: 574/1,502 = 38.2157%, printed 28.2%. The printed 28.2% fits a count of 424 (424/1,502 = 28.23%), and with 424 the row sums to 1,236 (266 short). No printed n reproduces 28.2% for count 574; the only denominators that do are between 2,032 and 2,039. Tier 2.
7. chk-7, Table 3 timeliness row: 92 + 354 + 517 + 414 + 210 = 1,587, against n = 1,497 (90 over). Tier 2.
8. chk-8, Table 3 timeliness, 'Strongly disagree' count 210: 210/1,497 = 14.0281%, printed 8.0%. The other four printed percentages reproduce with 1,497. Tier 2.
9. chk-9, Table 2 social media access, Admin column: counts 16, 41, 16 and 24 sum to 97. 41/97 = 42.268%, printed 42.71%. Denominator 96 reproduces 42.71% for this cell, but then the other Admin cells (16 gives 16.67%, printed 16.49%) do not reproduce. The printed Admin column sums to 100.43. The check runs through the `grim` kernel: no whole count out of 97 gives 42.71%. Tier 3.
10. chk-10, Table 2 Instagram (social platforms), Pharmacists, Yes: 82/162 = 50.617%, printed 49.38%. The printed 49.38% is the value of the No cell (80/162). Tier 2.
11. chk-11, Table 2 Google+ (platform use for education), Nurses, No: 61/1,113 = 5.481%, printed 61.00%. The count 61 equals 1,113 minus 1,052, so the printed percentage is the discrepant value. Tier 2.

12. chk-15, Table 5 Maryland Schools: OR 1.12 with 95% CI 0.25 to 1.31 and p = 0.9766. The log midpoint of the interval is 0.572. A log-scale Wald interval implies p = 0.7885, not 0.9766. The Methods do not name the interval method, but the other 29 rows of Tables 4 and 5 are symmetric on the log scale. The matching Table 4 row prints 1.02 (0.25 to 4.25), p = 0.9742, which is symmetric. Tier 2.
13. chk-16, Results text: 53% under age 40, against 817 of 1,501 = 54.4% in Table 1. Tier 3.

Clean checks (REPRODUCED_CLEAN): Table 1 geography (chk-12), Table 1 use of social media accounts (chk-13) and Table 1 how respondents access social media at work (chk-14). Their percentages reproduce exactly with the printed n.

Ran and not sealed:

- Table 1 professional-affiliation percentages reproduce with 1,487 (see finding 4).
- Table 2 age, education and social-access ordinal blocks: all cells reproduce except Admin social access (finding 9).
- Table 2 Agree/Disagree blocks (2 blocks, 10 pairs, totals derived as 35, 71, 109, 767 and 36 for Should be accessed; 46, 84, 134, 876 and 42 for Effective tool): all reproduce.
- Table 2 Others block (intended use): counts reproduce. The Admin counts 72 and 26 are printed with decimals (72.00 and 26.00), a formatting difference only.
- Table 3 items Q1, Q2 and Q5: sums equal their n and the percentages reproduce. Q1 and Q5 were kernel-run and Q2 was checked by hand. Not sealed.
- Tables 4 and 5: 30 odds-ratio rows, each run with its printed p-value (with p-values printed as "< .0001" entered with operator "<"). 29 rows are symmetric within rounding. Table 5 Maryland is the one flag (finding 12).

Not sealed, with reasons:

- Table 2 subgroup totals differ from Table 1 for several professions: nurse age counts sum to 1,107 against 1,113 in Table 1, and nurse education counts sum to 1,088 against the same 1,113. No footnote states the subgroup denominators, so these cannot be tested deterministically and are not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the Table 3 timeliness row, a one-digit change closes both the count sum and the printed percentage: replacing 210 with 120 gives counts summing to 1,497 and 120/1,497 = 8.02%, which prints as 8.0%. The paper does not state this change, and the check is sealed as printed.

For the Table 3 efficiency row, no single-digit change closes the row. Replacing 574 with 424 matches the printed 28.2% but leaves the row 266 short of 1,502.

For the Table 1 cells, the sealed differences from the exact values are 0.0017 to 0.0115 percentage points, outside the printed rounding windows. One sealed check concerns a Table 5 state odds ratio (Maryland). None touches the odds ratios for profession, workplace access or age that the abstract reports.

Values used: printed values are the table cells above. Derived values are the sums, exact percentages, window bounds and alternative denominators stated in the findings. No values were read from figure images.

## Falsification Checks & Alternative Explanations

Each sealed contingency check records that the JATS contains no table footnote for Tables 1 to 3. The only footnote-style text in the body is "*Percentage excluded of other platforms with n < 100.", which does not state a different denominator for any printed cell sealed here.

Benign alternatives tested for each finding: (a) alternative integer denominators taken from the paper's printed n values and from the Table 2 column totals; (b) a single-digit transposition or change that would close the printed value. Results are in the findings above. No alternative cleared any sealed finding, because in each case the alternative either reproduced only the flagged cell and broke the rest of its column, or was not one of the non-findings the runbook allows. The transposition in finding 7 and 8 is noted but not accepted as a clearance.

The Table 2 Instagram and Google+ cells are not explained by the footnote about excluded platforms: the footnote refers to other platforms with n below 100 and does not identify which percentages it excludes.

Finding 4 has one alternative that the paper does not rule out: some of the 121 responses are missing for the professional-affiliation item. Under that explanation the printed percentages are correct, but the printed header n = 1,608 would still not match the printed counts. This explanation is recorded and was not verified.

## Limitations & Scope of Verdict

The audit used the cached JATS XML tables and the body text. The survey instrument (S1 File) and any supplement were not read. Table 4 and 5 odds ratios were tested only for internal log-scale consistency and the printed p-values; the propensity-weighted model was not refitted, because the weights are not published in the text.

Table 2 subgroup denominators are not footnoted, and the sealed Table 2 findings rely only on the printed subgroup counts within each block.

Precheck reported no retraction, expression of concern, or prior-scrutiny flag for this article.

The verdict covers only the cells listed above and does not assess the conclusions of the paper.
