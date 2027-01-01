# Audit Report: Firearm Violence and Health in Policymaker Discourse: Mixed Methods Social Media Analysis

- Work ID: `psyc-pmc12707438`
- Track: `psych-behavior`
- DOI: `10.2196/80397`
- PMCID: `PMC12707438`
- Journal: JMIR Formative Research

## Target Work & Canonical Source Anchors

- `pmc_pmc12707438` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12707438&retmode=xml` (SHA-256: `01558e965c67b18f805e9ca8ec056f67f9fdeee80005cfcd6b57566d9884c9f5`)

The article reports a mixed-methods content analysis of 1,491 social media posts by Pennsylvania state legislators, collected in three time periods (n=210, n=415 and n=866 posts). Posts were coded for problem-stream content, symbolic responses, calls to action, rhetorical frames, causal blame, consequences and policy mentions. Results are given in Table 2 (problem stream, calls to action, frames) and Table 3 (causal blame, consequences, policy mentions), with a Results subgroup analysis of health-framed posts. The canonical source is the PMC JATS record above. Table 2 and Table 3 were audited as printed; the figure images and the Multimedia Appendix 1 codebook were not retrieved.

## Audited Claims & Verbatim Quotes

The audit compared the printed counts, percentages and p values in Tables 2 and 3 with the counts they are built from, and compared several sentences in the Results and Methods with the tables. Each failing row is sealed as a separate check, and the verbatim quote for each check is the printed table row or sentence.

1. Locations row, Table 2: the period counts 48, 107 and 204 sum to 359, but the printed total is 358, and 358 of 1,491 is 24.0%, not the printed 24.1%.
2. Vigil row, Table 2: 14 (7.6%), 47 (12.6%) and 77 (10.1%) of 210, 415 and 866 posts reproduce as 6.7%, 11.3% and 8.9%. The Totals percentage of 138 of 1,491 (9.3%) is consistent.
3. Specific calls row, Table 2: the printed percentages 51.7, 44.5 and 44.8 do not match the printed parent counts 61, 293 and 457 (50.8%, 44.4% and 44.6%). The period 2 value reproduces.
4. Table 2 P values for issue framing, religiosity and other relationship do not follow from the printed counts by Pearson chi-square. Each is a separate check.
5. Table 3 sociopolitical row: the printed P value .20 does not follow from the printed counts (Pearson P=.18).
6. Results, calls-to-action paragraph: "specific ones (204/457, 14.2%)". The printed count and base give 44.6%.
7. Results, subgroup analysis: "mentioned suicide (120/133, 9% vs 20/1358, 1.5%; P< .001)". The printed count and base give 90.2%. A count of 12 would give 9.0%, and 12 + 20 = 32 is the Table 2 suicide total.
8. Results, subgroup analysis: "Of the 1491 posts analyzed, 133 (9.4%)". 133 of 1,491 is 8.9%; 9.4% is the share of the 1,422 posts with an issue frame, the base the Abstract uses.
9. Results, subgroup analysis: political-party blame in 5/133 against 141/1358 posts, "P< .001". The chi-square test gives P=.014.
10. Methods, coding process: "10.6% (159/1491)". The printed count and base give 10.66%, which prints as 10.7%.

## Deterministic Forensic Verification

Percentages were checked against their own block denominators first: the parent row, then the column n. Table 3 percentages reproduce on their block denominators, apart from the sociopolitical row noted above. Most Table 2 percentages reproduce on their parent rows; the failing rows are those listed in the audit section.

For each contingency P value, the Pearson chi-square was recomputed on the block counts. Where the Pearson value did not match, the likelihood-ratio statistic and an exact enumeration were also computed, and a row was sealed only when none matched the printed value at its printed precision. Three Table 2 rows, one Table 3 row and one text comparison meet that standard.

Three items are unsealed because the printed percentages themselves point to a base the paper does not state. Calls to vote (9, 5, 14; 29%, 12.2%, 10.9%, 13.9%) is a share of specific calls, not of all calls: 9/31 is 29.0%, and bases of 31, 41 and 129 (201 in all, against 31, 43, 130 and 204 printed) give every percentage and P=.030, the printed .03 (the printed 31, 43 and 130 also give .03). The vigil P value .17 follows from the bases that give its period percentages (184, 373 and 762), and the specific-calls P value .46 from bases of 60, 103 and 292. On the printed bases those two P values would be .14 and .52. All these bases are derived; the mismatch is sealed once per row, on the percentages. The Intimate partner P value (below .001) is consistent with Pearson chi-square, and no discrepancy was found in that row.

There are 12 sealed checks. The seven sealed percentage checks use the kernel's percentage test. The five P value checks use the kernel's contingency test with the Pearson statistic named in the Methods. All the numbers above are derived from the printed values in the cached JATS record.

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism diagram shows how the failing checks connect. Each sealed table check starts from the printed counts in a table row, takes the block denominator from the header or parent row, and compares the recomputed value with the printed one. A mismatch at the level of a single printed number does not, on its own, change the paper's conclusions. Where a check concerns a sentence that makes a comparison, the sealed impact tier records whether the comparison is affected.

If the printed Table 2 period counts are correct, the locations total should be 359, and the printed 24.1% would follow from 359 of 1,491. If the total of 358 is correct, one period count is one too high. Either reading means the row does not add to its own total. For the vigil row, the printed percentages would need denominators of about 184, 373 and 762 posts, which are not the period n values; the Totals column is consistent with 138 of 1,491. The specific-calls text percentage, 14.2%, corresponds to 65 of 457, and no count of 65 is printed in the paper.

The sensitivity check on the P values shows that none of the three sealed Table 2 P values reaches the printed value under Pearson, likelihood-ratio or exact testing at the printed precision. The Pearson values differ from the printed values by between 0.01 and 0.16 (.39 against .40, .58 against .55, .19 against .35). The Table 3 sociopolitical P value is .18 under Pearson and does not reach .20 under the other tests either.

## Falsification Checks & Alternative Explanations

Each sealed check names the table footnotes that were read. Table 2 footnotes mark post hoc pairwise comparisons and a value not available. No footnote states missing data, a different base, or a different test for the failing rows. The Methods state that codes "were nonmutually exclusive and could be used in combination with each other", so a row's base is its parent block rather than the column n. The audit therefore tested each row against its parent block, not only against the column n. Rows such as the frame and symptom rows reproduce on their own blocks.

An alternative explanation is that the printed values were computed from a different version of the coding. This cannot be excluded from the article alone, and the paper does not print the underlying coded data. Another is rounding of intermediate values. Neither explains the size of the gaps listed above, since the counts themselves are internally consistent in those rows.

Uncoded items are a second alternative. For the vigil percentages they do not explain the row, because its Totals percentage uses all 1,491 posts. For the specific-calls percentages the text prints the base as 457. For the religiosity P value, bases such as 199, 381 and 832 would give .55, but the other frame rows reproduce on 199, 390 and 833.

One further point is outside any kernel check. The Methods call the three study periods "15-month periods", while the dates printed for them (May 27, 2017 to October 26, 2018; October 27, 2018 to February 26, 2020; February 27, 2020 to July 26, 2022) span 17, 16 and 29 months (derived). No check type tests calendar spans, so this is recorded here only.

## Limitations & Scope of Verdict

The audit covers the article text, Tables 2 and 3, and the Abstract and Results as retrieved from the PMC JATS record. The figure images (Figures 1 to 5) and the Multimedia Appendix 1 codebook were not retrieved. The coded post-level data are not printed, so no row could be recomputed from raw posts. The odds-ratio confidence intervals were checked only for internal consistency (the geometric midpoint against the estimate), not refit. The Substance use row in Table 3 and the Parent or guardian row in Table 2 have zero counts and no printed P value, so there is nothing to test. The verdict FINDING_CONFIRMED rests on the sealed table and text checks above, each with its own severity tier; it is not a judgement about the authors' intent or about the study's overall validity.

![Mechanism diagram](diagrams/mechanism.svg)
