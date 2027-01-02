# Audit Report: Advancing Science while Training Undergraduates: Recommendations from a Collaborative Biology Research Network

- Work ID: `educ-pmc8693944`
- Track: `education-policy`
- DOI: `10.1187/cbe.20-05-0090`
- PMCID: `PMC8693944`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

The target is a 2020 essay in CBE life sciences education describing an undergraduate-focused, multi-institution biology research network that ran from 2011 onward and was described as of 2019. The essay is qualitative. It reports no inferential statistics, no p values, no regression results and no effect sizes. Its only quantitative display is Table 1, titled "Biology research network faculty, institution, and research information". Table 1 has two blocks: faculty demographics by gender with the header n = 17, and institution type with the header n = 15. Each printed cell is a count with a whole-number percentage.

The canonical source is the PubMed Central JATS XML, recorded as `pmc_pmc8693944` with SHA-256 `f111a50a188b92ac29ab5f1d8dbddcefea548c6056234e0c1fbcb21bb49bfd82`. The audit used the article body and Table 1 from that XML. The supplementary interview guide and the code list named in the text were not retrieved, so no statement that depends on them is tested.

The audit covers two statements of the network size. The text says that "As of 2019, the research network had expanded to 17 faculty supervising undergraduate research at 15 institutions". This matches the two header n values in Table 1. The text also says that 13 faculty were interviewed, "93% of the total faculty involved in the BRN at the time". That figure is a recomputation target only and is discussed below.

## Audited Claims & Verbatim Quotes

Claim 1, gender block of Table 1: under the header "Faculty demographics (n = 17)", the printed cells are Female 9 (53%) and Male 8 (47%). The verbatim source locator used for check chk-1 reads "Gender Female 9 (53%) Male 8 (47%)" within table-wrap T1.

Claim 2, institution-type block of Table 1: under the header "Institution type (n = 15)", the printed cells are Research-intensive university 2 (13%), Primarily undergraduate institution 9 (60%), Historically Black college/university 1 (7%) and Two-year institution or community college 3 (20%). The verbatim source locators used for check chk-2 are the text "Institution type ( n = 15) Research-intensive university 2 (13%)" and the text "Two-year institution or community college 3 (20%)", both within table-wrap T1.

Claim 3, text: "As of 2019, the research network had expanded to 17 faculty supervising undergraduate research at 15 institutions". Compared by reading with the two header n values, 17 and 15. Both match. No separate claim check was sealed for this sentence.

Claim 4, text: "which represents a “complete target population” purposive sampling strategy", used as the methods quote for both checks. It describes how the 13 interviewed faculty were selected. It is not a statement about the Table 1 denominators.

## Deterministic Forensic Verification

Two contingency checks were run and sealed. Each block of Table 1 was treated as a one-way table with its printed header n as the row total. Every printed count and every printed percentage was recomputed. The checks used only printed values: counts, header n values and whole-number percentages. No value was read from a figure, and no value was derived except the sums and the percentage recomputations listed below.

Check chk-1, gender block. Counts 9 and 8 sum to 17, the printed header n. Recomputed percentages: 9/17 = 52.94%, printed 53%, which passes; 8/17 = 47.06%, printed 47%, which passes. Both pass at the printed precision of zero decimals.

Check chk-2, institution-type block. Counts 2, 9, 1 and 3 sum to 15, the printed header n. Recomputed percentages: 2/15 = 13.33%, printed 13%, passes; 9/15 = 60.00%, printed 60%, passes; 1/15 = 6.67%, printed 7%, passes; 3/15 = 20.00%, printed 20%, passes. The printed percentages also sum to 100 (13 + 60 + 7 + 20).

Row accounting, counted from the sealed proof.json after the last change: 2 checks sealed, 2 count-sum reconciliations and 6 percentage cells run, and all 8 passed. No row failed.

Near-threshold rows: 1/15 = 6.67% lies 0.17 above the 6.5 lower rounding boundary for the printed 7%, and 2/15 = 13.33% lies 0.17 below the 13.5 upper rounding boundary for the printed 13%. Both round to the printed value, and neither is a discrepancy.

Sibling blocks: the two blocks of Table 1 were each run as their own check. Neither block was tested only where it passed; both are sealed, and both pass.

Text-against-table: the sentence "17 faculty ... at 15 institutions" matches the two header n values (see Claim 3). The 93% figure is discussed under Falsification Checks below; it was not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the two sealed checks and the row accounting. No discrepancy was found, so no counterfactual value is proposed.

Sensitivity of each printed percentage to the denominator, with the printed counts held fixed and half-up rounding at zero decimals: 9 of 53% is reproduced only by a denominator of 17 among 1 to 40. 8 of 47% is reproduced only by 17 among 1 to 40. 9 of 60% is reproduced only by 15 among 1 to 40. 3 of 20% is reproduced only by 15 among 1 to 40. 2 of 13% is reproduced by 15 and by 16, where 2/16 = 12.5% sits exactly on the half-up boundary. 1 of 7% is reproduced by 14 and by 15, where 1/14 = 7.14% and 1/15 = 6.67%. The printed header n values of 17 and 15 are therefore the denominator that reproduces every printed percentage, and the one that matches the sums of the counts.

Sensitivity of the 93% figure: 13 interviewed faculty out of 14 gives 92.86%, which rounds to the printed 93%. Among whole denominators from 1 to 40, 14 is the only one that gives 93% from 13. The paper does not print a total of 14. The text says the 13 were "93% of the total faculty involved in the BRN at the time". Under that reading the implied total is 14. This reading is consistent with the text but is not a check of a printed table value.

## Falsification Checks & Alternative Explanations

Alternative 1: the percentages were computed on a different base, such as faculty who answered a question. The two blocks sum exactly to their printed header n values. An alternative base would need another printed total or a footnote, and neither appears. The check result therefore does not depend on an unstated base.

Alternative 2: the institution categories are not mutually exclusive. The four printed institution counts sum to 15, which equals the printed n. If categories could overlap, the sum would usually exceed n. The paper does not say whether categories are exclusive, and the check result does not depend on that statement, because the printed percentages reproduce from the printed counts over the printed n.

Alternative 3: the header n values of 17 and 15 refer to different populations. The gender block is labelled faculty demographics and the institution block is labelled institution type. The text describes 17 faculty at 15 institutions, which is consistent with both headers. No inconsistency was found.

Alternative 4: the 13 interviewed faculty, the 123 undergraduates and the 23 interviews are different populations from Table 1. These numbers are not tested against Table 1 because the paper prints no table for them.

Items not tested: the "more than 100 institutions" statement about SEA-PHAGES and the "more than 70 peer-reviewed publications" statement. Both describe other programs and have no table or printed denominator in this article. The qualitative interview quotations are not tested, because the interview transcripts and the supplementary material were not retrieved.

Nothing in Table 1 was found to be inconsistent with the text, so no finding is sealed.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers only the two blocks of Table 1 and the network-size sentence in the text, as recorded above. It does not cover the qualitative claims about faculty and student outcomes, the interview-based themes or the recommendations, because those statements print no numbers that can be recomputed from the article.

Only whole-number percentages were tested, at their printed precision. The two checks used the printed header n values as denominators, and those values equal the count sums, which is the strongest denominator evidence the article provides. The supplementary interview guide and code list were not retrieved, so any statement that relies on them is outside the audit scope. Text tests use the cached JATS XML body only.

The reproduction of Table 1 is a consistency check. It shows that the printed counts and percentages agree with one another. It does not test whether the underlying faculty roster or the institution classification is correct.
