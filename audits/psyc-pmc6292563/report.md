# Audit Report: The demographics of vaccine hesitancy in Shanghai, China.

- Work ID: `psyc-pmc6292563`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0209117`
- PMCID: `PMC6292563`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc6292563` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6292563&retmode=xml` (SHA-256: `b8291e9a434eab954db33024e18c9cb5f2af910730f500cccf1ffb5a06d8d8c7`)

The target is a cross-sectional study of parents and grandparents of infants under three months of age, recruited at township immunization clinics in Shanghai between May and September 2017. The paper reports 1,285 individuals approached and 1,188 (92.5%) consented and enrolled. Table 1 gives demographic counts and percentages for the full sample and for three residency groups: local, urban non-local and rural non-local. Table 2 gives negative binomial (GEE) coefficients with 95% confidence intervals for four components of the Vaccine Hesitancy Scale. The Methods state that "Analyses used weighting and survey procedures when possible," and the sampling weights are not printed. The supplementary factor-loading file (S1 File) was not retrieved, and Figure 1 was not used for numerical checks.

## Audited Claims & Verbatim Quotes

Two claims were sealed as kernel checks, one failing and one reproduced. Each is quoted from the cached JATS XML.

1. Prior experience with vaccine-preventable diseases among locals. The Results text reads: "non-locals reported less personal experience with vaccine-preventable diseases (22.8%) compared to locals (24.8%) and urban non-locals (32.9%)." Table 1, Experience with VPDs, Yes row, reads "389 (30.2%) 206 (34.8%) 78 (32.9%) 105 (22.8%)", with the columns in the order Overall, Local, Urban non-local, Rural non-local. The text's 22.8% and 32.9% match the table, and the locals value does not (24.8% against 34.8%).

2. Enrolment share. The Results text reads: "In total, 1,285 individuals were approached to participate and 1,188 (92.5%) consented and were enrolled in the study."

Other audited statements, all matching the tables: the 1,188 enrolment total in the abstract, the Results and Table 1; and five Table 2 estimates quoted in the Results text (rural non-local confidence, β 0.10, 95% CI 0.02 to 0.18; fathers' confidence, β -0.06, 95% CI -0.12 to -0.01; fathers' side-effect concern, β -0.13, 95% CI -0.25 to -0.01; fathers' new-vaccine risk, β 0.21, 95% CI 0.07 to 0.36; high-school new-vaccine risk, β 0.53, 95% CI 0.22 to 0.83).

## Deterministic Forensic Verification

Two checks were run. C01 uses the `claim_consistency` kernel and is sealed as a failure with a Tier 2 severity. C02 uses the `contingency` kernel and reproduces.

Check C01 (matched mode) compares the Results text value 24.8 with the Table 1 Local-column value 34.8. Both printed values have one decimal, so each carries a half-unit of 0.05, and the matched tolerance is 0.10. The printed gap is 10.0 percentage points. The kernel reports a mismatch. A value within 34.7 to 34.9 would pass against the table.

Check C02 (contingency) divides the 1,188 enrolled by the 1,285 approached. The result is 92.45%, which rounds to the printed 92.5%.

The three residency counts were summed by hand: 552 + 216 + 411 = 1,179, which is 9 below the Overall count of 1,188. This was not sealed, for the reason given under Falsification Checks.

Each block of Table 1 was also summed for each column. Printed values in the Urbanicity and Experience with VPDs blocks sum exactly to the printed count of each residency column (552, 216 and 411). In the Overall column the same two blocks sum to 1,179. The other blocks sum to less than the column count: Relation to child (Overall 1,151, a shortfall of 37; Local 538, shortfall 14; Urban non-local 212, shortfall 4; Rural non-local 401, shortfall 10); Sex of child (1,142, shortfall 46; 532, shortfall 20; 209, shortfall 7; 401, shortfall 10); Education (1,173, shortfall 15; 551, shortfall 1; 216, shortfall 0; 406, shortfall 5); Monthly family income (1,153, shortfall 35; 543, shortfall 9; 211, shortfall 5; 399, shortfall 12).

The Table 1 percentages do not reproduce from the printed counts with any single denominator. For example, Overall Mother 784 (67.5%) needs a denominator between 1,160.6 and 1,162.3, while Overall Father 355 (31.6%) needs one between 1,121.6 and 1,125.2. Local Experience-Yes 206 (34.8%) needs one between 591.1 and 592.8, while the printed Local column is 552. This is consistent with the stated use of survey weights, which the paper does not quantify.

Table 2 p values were compared with the printed CIs by hand. Across the 64 model cells (16 coefficient rows in four models), a CI that excludes zero agrees with p below 0.05 in every cell. This is a sign-and-significance agreement only, not a kernel check, because no standard error or t statistic is printed, so `regression_consistency` would test only CI containment.

Summary of rows: two kernel checks were run, one failing and one reproduced. Hand recomputation covered 72 Table 1 percentage cells, 24 block sums, 64 Table 2 model cells and 10 text statements. Nine of the ten text statements match the tables; the failing one is C01.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For C01, the text value would have to be 34.7, 34.8 or 34.9 to pass against Table 1. The text's own comparison, "urban non-locals (32.9%) who had similar proportions," is closer to 34.8 than to 24.8, which suggests the table value is the one the sentence was written from. The paper does not state this, so the reading is an inference from the text and is not sealed as a fact about which number is correct. Either value, if corrected, leaves the rural-versus-local direction unchanged: rural non-locals report less prior experience than locals under either figure.

C02 does not depend on any choice: only one count and one denominator are printed. The Table 2 coefficients and their CIs do not depend on either check.

Printed values: 24.8 and 34.8 for C01, and 1,188, 1,285 and 92.5 for C02, all read from the article's text and tables. Derived values: the 10.0-point gap, the 9-person residency shortfall, the 1,179 total, the denominator intervals and the percentages of the residency groups given above. No value was read from a figure image, and no figure value was used in any check.

## Falsification Checks & Alternative Explanations

For C01, the matched-context requirement holds: both values describe the share of local residents reporting prior personal experience with vaccine-preventable diseases, from the same enrolled sample, with the same unstated adjustment. The alternative explanation checked is weighting. The Methods do not say which weights the text used, so a weighting difference between the text and the table is recorded as not cleared. The two other values in the same sentence match the table exactly, which points to a transcription difference in the locals value rather than a systematic weighting difference. The table's own counts (206 of 552) also do not reproduce 34.8%, so the Table 1 percentages are reported above as unsealed.

For the residency counts, the alternative explanation is item nonresponse, and the table supports it. The Urbanicity and Experience with VPDs blocks also sum to 1,179 in the Overall column, and every other block falls short of 1,188 by between 15 and 46. Those shortfalls are what unanswered items leave behind. The paper prints no missing counts, so a residency shortfall of 9 is treated the same way as the other blocks and is not a finding.

Rows not sealed, with reasons. The Table 1 percentage cells (72) do not reproduce from any printed denominator, so they are unsealed as likely weighted values, and the weights are not printed. The Table 1 block shortfalls listed above are unsealed. Relation to child, sex of child, education and monthly family income are items a respondent can leave unanswered, and the paper prints no missing count or block total for them. The Rao-Scott p values in Table 1 are unsealed because the design information needed to recompute them is not printed. The Table 2 p values are unsealed because no standard error or t statistic is printed. The text statement "Locals were 48.3% of the population; 15.8% urban and 35.9% rural" is unsealed, because it is a weighted share and cannot be compared with the unweighted counts (552, 216 and 411 of 1,179, which give 46.8%, 18.3% and 34.9%). The Figure 1 item percentages and S1 File were not retrieved.

## Limitations & Scope of Verdict

The verdict covers the one sealed discrepancy, the one reproduced share and the hand-recomputed statements listed above, based on the cached JATS XML of the article. It is not a judgement of the study's design, its sampling, or its conclusions. The study's own description of convenience sampling at clinics is not assessed here. The Table 1 percentages and P values, the Table 2 P values, the figure values and the supplement were not kernel-checked, for the reasons given above. The verdict is FINDING_CONFIRMED. The discrepancy is classified as not affecting the headline, because the main conclusions rest on the Table 2 regression results, which it does not touch. The finding is provisional and remains open to a counter-proof from the authors or the published record.
