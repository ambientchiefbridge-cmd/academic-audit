# Audit Report: Implementing a Mobile Health System to Integrate the Treatment of Addiction Into Primary Care: A Hybrid Implementation-Effectiveness Study.

- Work ID: `clin-pmc5811649`
- Track: `clinical-trials`
- DOI: `10.2196/jmir.8928`
- PMCID: `PMC5811649`
- Journal: Journal of medical Internet research

## Target Work & Canonical Source Anchors

- `pmc_pmc5811649` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5811649&retmode=xml` (SHA-256: `cfaafc7087df85a6ae6f81f4f3983f1bfc6d4bfb2904d875b890509c2eb9db76`)
- `ctgov_nct01963234` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01963234` (SHA-256: `65bfa23e9af4f63a8ffce1814ac54d0ae09817be0ef4b304a0d53921b15b5c6e`)

The paper reports a hybrid implementation-effectiveness study of the Seva mHealth system in three federally qualified health centers: Madison (Site 1, WI), Missoula (Site 2, MT) and the Bronx (Site 3, NY). The abstract reports 268 enrolled patients out of 3,226 eligible patients (8.31%). Table 2 prints site-level eligible counts of 1,189, 961 and 1,076, which sum to 3,226. Table 4 and the text analyse 207 patients (77.2% of 268). The audited sources are the PubMed Central JATS full text and the registry record for NCT01963234 cached with the snapshot. The registry record was not compared with the outcomes in this bundle; the outcome-level comparison is listed as untested below.

## Audited Claims & Verbatim Quotes

The primary effectiveness claim is that risky drinking days fell by 44% (0.7 to 1.25 days) and that the change carried P = .04. The abstract states the same result as "(44% reduction, (0.7-1.25)/1.25, P =.04)". Table 3 prints the same outcome as "Risky drinking days d 207 1.25 (3.78) 0.70 (2.58) -2.008 (.4) -0.199". The Methods state that Wilcoxon signed-rank tests were used for continuous outcomes and McNemar tests for binary outcomes, with two-tailed P values.

The reach claim (8.31%, 268 of 3,226) is quoted from the Methods as "the intervention reached approximately 8.31% (268/3226) of patients". The Site 3 demographic percentages are quoted from Table 2 as "Drug of choice, n (%) Alcohol 34 (35) 44 (44) 27 (38)" through "Crack cocaine 9 (9) 3 (3) 11 (16)" and as "Race, n (%) d White 68 (70) 90 (90) 24 (33)" through "Other 0 (0) 2 (2) 15 (21)". Footnote d of Table 2 reads "Percentages do not add to 100 because patients could select more than one race."

## Deterministic Forensic Verification

The check set comprises nine sealed checks. Six are contingency checks on Table 2 Site 3 percentages, recomputed as printed count divided by the printed Site 3 n of 71 (drug of choice in chk-1 and chk-2; race in chk-3 to chk-6). One is the reach percentage in the abstract and Methods (chk-8). Two are z-based nhst checks on Table 3 with two-tailed normal p values (chk-7 and chk-9). Of the nine checks, four reproduce and five fail (chk-2, chk-4, chk-5, chk-6 and chk-7). Recomputation used only numbers printed in the paper, and every derived value is marked as derived below.

Printed values: all counts and percentages in Table 2 and Table 3, the z values, the printed p values and the abstract's 8.31%, 268 and 3,226.

Derived values: each percentage as count divided by n, rounded to the printed decimals; the two-tailed normal p for each z value; the Site 3 block sums (71 for drug of choice, 75 for race, which is a multi-select block and not a partition).

Read off a figure image: none. No figure value is used in any check.

Failing rows:

1. Table 3, risky drinking days, z = -2.008 with printed p = .4. The two-tailed p for |z| = 2.008 is 0.0446, which prints as .04. The abstract's P = .04 for the same outcome agrees with the derived value. Check chk-7.
2. Table 2, Site 3, White, 24 (33). 24/71 = 33.80%, which rounds to 34. Check chk-4.
3. Table 2, Site 3, African American/Black, 35 (50). 35/71 = 49.30%, which rounds to 49. Check chk-5.
4. Table 2, Site 3, American Indian or Alaskan Native, 1 (2). 1/71 = 1.41%, which rounds to 1. Check chk-6.
5. Table 2, Site 3, crack cocaine, 11 (16). 11/71 = 15.49%, which rounds to 15 (the gap of 0.51 points is beyond the half-unit). Check chk-2.

Passing rows: the Site 3 drug-of-choice rows for alcohol, opiates, marijuana, methamphetamine and multiple drugs (check chk-1), the Site 3 rows for Asian or Pacific Islander 0 (0) and Other 15 (21) (check chk-3), the abstract reach of 8.31% (check chk-8), and the illicit drug-use z = -2.499 with printed p = .01 (check chk-9, derived two-tailed p 0.0125).

Run counts: the Site 3 drug-of-choice block has six printed percentage rows, all of which were run (five pass, one fails). The Site 3 race block has five printed percentage rows, all of which were run (two pass, three fail). Across the two blocks, 11 rows were run and 4 fail. The abstract's reach percentage and the two Table 3 p values were also run.

Benign alternatives. Before sealing each failing row, the same count was recomputed with (a) the block-sum denominator (71 for drug of choice, 75 for race), (b) the overall site n, and (c) denominators 70, 72 and 73. For the crack cocaine row, denominator 70 reproduces the printed 16%, but the same denominator moves the alcohol row to 38.57%, which prints as 39 and not the printed 38. For the White row, denominator 72 reproduces 33%, but the African American/Black row becomes 48.61% on that denominator. For the African American/Black row, denominator 70 gives 50.00%, but the White row becomes 34.29% and the American Indian row 1.43%. For the American Indian row, no denominator between 40 and 66 would apply, since the Site 3 n is 71 and no integer count out of 71 prints as 2%. None of the alternatives reproduces all of the failing rows at once, so the failures are not explained by a single alternative denominator. The Table 3 p value has no alternative tail convention that gives .4: the one-tailed p is 0.0223.

Summed counts. The Site 3 drug-of-choice counts sum to 71, which equals the Site 3 n. The Site 3 race counts sum to 75 because patients could select more than one race, so the race block is not a partition and its counts are not used as a conservation check.

Additional sums that reproduce: the printed Table 2 White counts across the three sites sum to 68 + 90 + 24 = 182, and the African American/Black counts sum to 30 + 2 + 35 = 67. These match the Results text's 67.9% (182/268) and 25.0% (67/268). Eligible counts 1,189 + 961 + 1,076 = 3,226 match the abstract's denominator. Enrolled counts 97 + 100 + 71 = 268 match the abstract. Insurance percentages sum to 100.0 at each site. Table 6 site totals equal operating plus implementation costs at each site (123,584; 140,495; 111,298), and cost per patient reproduces as 1,274, 1,405 and 1,568.

Not sealed, with reasons. The Table 4 rows (for example, "Any drink (Yes) 207 64 (30.9) 51 (24.6) 3.2 (.07)") were recomputed for the percentages by hand, and all of them reproduce. The Methods state McNemar tests for these binary outcomes, and a McNemar statistic depends on the discordant pair counts, which the paper does not print, so the printed chi-square values are not tested here. The odds ratios in Table 4 cannot be tested without the discordant counts. The Table 3 mean and standard deviation pairs and the effect sizes d cannot be recomputed from the printed summaries. The text figures 53% to 60% for 12-month use and 94% (90/96) to 99% (69/70) for baseline weekly use use different denominators from the enrolment counts (96 and 70, not 97 and 71), so they were not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism of each failing check is the same. A printed count is divided by a printed n, rounded to the printed decimals, and compared with the printed percentage. In each failing case the difference is one to two percentage points at the Site 3 n of 71, where one patient is worth 1.41 points. The percentage printed for the crack cocaine row (16) would be reproduced by a count of 11 only if the denominator were 70 rather than 71. The percentage printed for the African American/Black row (50) would be reproduced by a count of 35 only if the denominator were 70. The White row (33) would be reproduced only if the denominator were 72 rather than 71. Because the three counts are printed in the same table with a common n, a single alternative denominator cannot reproduce them together.

For the Table 3 p value, the printed .4 would be reproduced only by a z value near 0.84, not by the printed -2.008. The printed z and the abstract's P = .04 agree with each other, so the printed .4 is the value that does not match the rest of the record. The effect on the headline result is nil: the abstract and text report the outcome as significant at P = .04, and the 44% reduction is computed from the printed means, not from the p value.

Sensitivity bounds. Each percentage is printed to whole percent, so the rounding bound is plus or minus 0.5 points. For the drug row, the printed 16 lies 0.51 points above the exact 15.49, which is outside the bound by 0.01 points. For the race rows, the gaps are 0.80 points (White), 0.70 points (African American/Black) and 0.59 points (American Indian or Alaskan Native). The first two are outside the 0.5 bound, and the third is outside it as well because 1.41 rounds to 1, not 2.

## Falsification Checks & Alternative Explanations

Each failing check was tested against the alternatives listed in the previous section. The percentage misses are not explained by a footnote: footnote d explains that race percentages do not sum to 100, but it does not state a different denominator. The drug-of-choice block has no footnote, and its counts sum to 71. The p value miss is not explained by a one-tailed convention, since the Methods state two-tailed P values. The Methods name the Wilcoxon signed-rank test for this outcome, and the Table 3 footnotes do not name a multiplicity correction. The abstract reports the same outcome with P = .04.

Two reproducible checks serve as negative controls. The reach ratio of 8.31% reproduces exactly from 268 and 3,226, and the illicit drug-use z value reproduces its printed p of .01. These confirm that the recomputation method matches the paper's rounding convention for passing rows.

The registry record for NCT01963234 was not compared with the published primary outcome in this bundle, so no statement is made about registered outcomes or timeframes.

## Limitations & Scope of Verdict

The verdict covers the printed JATS full text for PMC5811649, Tables 2 through 6, the abstract, and the Methods statements on statistical tests. No supplementary data were available in the cache, and no individual-level data were retrieved. The McNemar, Wilcoxon and odds ratio results could not be recomputed from summary statistics, so they are not counted. Whether the printed Table 3 p value was intended as .04 cannot be established from the paper alone; the finding states only that the printed value disagrees with the printed z value and with the abstract.

The findings are descriptive table errors: one p value and four percentage rounding misses in a single table block. Three text figures were compared with the Table 6 values and are not sealed. The text states that implementation costs were estimated at US $10,350 per clinic, while Table 6 prints 9,948, 23,345 and 28,121 for the three clinics. The text states an average total cost of approximately US $124,000 per clinic, while the Table 6 total costs average 125,126. The coaching cost of US $8,100 is described as three visits at US $500 per day with US $1,200 travel per visit, which yields 5,100 on the stated terms, so the basis of the figure is not fully stated. These differences are inconsistent with the printed terms, but the paper gives no full cost basis, so each is recorded here as inconclusive rather than sealed.

The verdict does not cover the design, the randomization or the clinical interpretation of the outcomes. Neutral statements of observed numbers are all that this bundle asserts.
