# Audit Report: Perceptions of the adult US population regarding the novel coronavirus outbreak.

- Work ID: `psyc-pmc7164638`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0231808`
- PMCID: `PMC7164638`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc7164638` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7164638&retmode=xml` (SHA-256: `7ba589e97f20f13ad8358bee1a263755cf2ce3dc8ff3fbedba0db8d0101087f1`)

The paper reports a single cross-sectional online survey of N = 718 adults, fielded in early February 2020 through an online panel. Its printed statistics are two tables (Table 1, demographic counts and percentages against the US population; Table 2, mean risk and trust scores, leader choice and weighted comparisons) and a small set of counts and percentages in the Abstract and Results text. Figures 1 to 4 are images in the cached source and were not used as numeric inputs. The Supporting Information files (S1 Survey, S1 Data, S2 Data) were not retrieved. Every number below is either printed in the JATS XML or derived from printed numbers by the author of this report, as marked.

## Audited Claims & Verbatim Quotes

The audited claims are the leader-choice figures in the Abstract and Results, the policy-endorsement counts in the Results, and the sample composition in Table 1. The Abstract states that 69% wanted the CDC or NIH Director to lead and 14% wanted political leadership to lead. The Results state that "quarantine (n = 571, 83%)" and "travel restriction (n = 519, 75%)" were endorsed, and that "temporary discrimination" was supported by "(n = 244, 35%)". Table 1 prints "Total (N = 718)" with counts and whole-number percentages for gender, age, race, ethnicity and education.

Each figure was matched to a verbatim locator returned by the quote step of the desk tool and bound to a literal token inside that locator. The binding identifies the printed cell, the operands for any sum, and the printed decimals. Sums are printed-count sums: the 499 in the CDC/NIH claim is 382 + 117, and the 96 in the political-leadership claim is 91 + 5. Neither sum is printed in the paper.

## Deterministic Forensic Verification

Rows run: 12. Rows that passed: 8. Rows that failed and are sealed as FINDING_CONFIRMED: 4. The counts are taken from the bundle after the final build.

The passing rows are: Table 1 gender, age, race, ethnicity and education (each a partition on N = 718 with every printed percentage reproducing at zero decimals); the Results counts 522, 382, 117, 91 and 5 with percentages 73, 53, 16, 13 and 1 (all reproduce); the Table 2 sample percentages 53.2, 16.3, 12.7 and 0.7 for the four categories that have printed counts in the text (this row re-expresses the same counts at one decimal and adds no separate statistic); and the Abstract's 69% from 382 + 117 = 499 (499/718 = 69.499, which rounds to 69).

The four sealed discrepancies are the following, each checked with the contingency kernel on N = 718:

1. Results, quarantine: printed 83%, derived 571/718 = 79.53%, which rounds to 80%. Gap 3.47 points against a half-unit tolerance of 0.5.
2. Results, travel restriction: printed 75%, derived 519/718 = 72.28%, which rounds to 72%. Gap 2.72 points.
3. Results, temporary discrimination: printed 35%, derived 244/718 = 33.98%, which rounds to 34%. Gap 1.02 points.
4. Abstract, political leadership: printed 14%, derived (91 + 5)/718 = 96/718 = 13.37%, which rounds to 13%. Gap 0.63 points.

Every Table 1 percentage was run. Table 2 rows that have no printed count (DHHS 9.3%, State Departments 3.5%, Local Health Departments 2.8%) were not sealed: each is consistent with a whole count on N = 718 (67, 25 and 20, derived), so no kernel failure exists for them.

Rows not sealed, with reasons: the Table 2 'Who should lead' sample categories sum to 98.5% (derived), leaving 1.5% (about 11 respondents, derived) with no printed category, count or total; the paper does not state whether unanswered items were possible, so the shortfall is listed as unsealed, with this reason. The Table 2 weighted column is not tested because it is weighted. The Table 2 means and standard deviations (for example 4.3, 4.2 and 2.8 on a one-decimal scale at N = 718) are not substantive at this n and precision, so GRIM was not applied to them. The Table 1 US population column is listed as unsealed: race sums to 92% across the five printed rows, and the table prints no other or two-or-more-races row and no total, so the gap cannot be assigned. Age (99%) and education (99%) differ from 100% by rounding only.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each sealed discrepancy, the printed percentage was tested against the printed count on N = 718 (derived values). The count that each printed percentage implies on N = 718 is: 596 for quarantine (printed count 571; 596/718 = 83.01), 538 or 539 for travel restriction (printed count 519; 74.93 and 75.07), 251 for temporary discrimination (printed count 244; 34.96), and 100 or 101 for political leadership (printed count 96; 13.93 and 14.07).

The sensitivity question is whether a smaller denominator, which the paper does not state, reproduces the printed percentages. For the three 0-decimal results figures, the range that reproduces all three percentages is d from 688 to 692 (derived). The same paragraph's counts rule that range out. The news-source count 522 gives 75.4 to 75.9 percent on that range, against the printed 73. The lead-choice count 382 gives 55.2 to 55.5 percent, against the printed 53. The Abstract's 69% on 499 requires d of at least 718 (derived, 717.99 and above). The Abstract's 14% on 96 requires d of 711 or less (derived, 711.1 and below). No single denominator reproduces the Abstract's two figures, so the Abstract cannot be reproduced under one N. The denominators that reproduce the 522 and 382 counts (715 to 719, derived) do not reproduce 83%, 75% or 35%, and no denominator reproduces all of 522, 382, 571 and the Abstract's 69% together.

Which values are printed, which are derived and which are read off images: every percentage and count named above is printed in the XML. Every ratio, rounding interval and implied count is derived by the author of this report. No value was read from a figure image.

## Falsification Checks & Alternative Explanations

The first alternative explanation is a different denominator. The paper prints N = 718 in the Table 1 header and in the Results sentence "The sample consisted of 718 adults", and states no exclusions or missing-data rule. The smaller-denominator analysis above shows that the three policy figures could come from d of 688 to 692, but the other printed counts in the same paragraph (522 and 382) reproduce only on d from 715 to 719. No single denominator fits both.

The second alternative is rounding or a different rounding rule. None of the values checked lies on a rounding tie (for example 79.53, 72.28, 33.98 and 13.37), so the rounding rule does not change any result, and the smallest gap among the four discrepancies is 0.63 points, which is outside the half-unit tolerance of 0.5 at zero decimals.

The third alternative is a text-to-table mismatch between the Abstract and the Results. The Abstract's 14% is the only printed combined political-leadership figure, and no Results sentence prints a combined figure. The two printed components (president 12.7% and Congress 0.7% in Table 2, 13.4% combined) do not round to 14%.

The fourth alternative is that the 83%, 75% and 35% figures refer to a different question, such as the share among those who answered the policy item. No such question or count is printed. Between 26 and 30 unanswered policy items would be enough to explain these three figures, but the paper does not mention any. The paper says only that the policies were "endorsed by most participants", which holds at both 80% and 72%.

The fifth alternative concerns the Table 2 shortfall. The 'Who should lead' categories sum to 98.5%. Without an other or no-answer row, the missing 1.5% (about 11 respondents, derived) cannot be assigned to an unanswered option. It is listed as unsealed.

The sixth point concerns the Abstract's "median" against the Results' "mean" for the risk score. Both are printed as 5, with an SD of 1.9 in the Results. Neither statistic can be recomputed from printed values, so the wording difference is noted and not sealed.

## Limitations & Scope of Verdict

This verdict covers the arithmetic of the printed tables and the Results and Abstract numbers only. No individual-level data were retrieved, so the sample composition and the policy counts are tested against the printed totals and not against the underlying responses. The Supporting Information files were not retrieved. Figures 1 to 4 were not read. Weighted values in Table 2 were not tested because weights are not printed. The verdict does not depend on any of the four discrepancies being an error in the data collection. It states only that the printed percentages do not follow from the printed counts on the printed N, and that no denominator stated in the paper reproduces them.

The four sealed discrepancies do not change the comparative conclusions that the paper draws. Corrected values of 80% and 72% still describe a majority, and the CDC/NIH figure of 69% reproduces. The headline impact is recorded as does_not_affect_headline, severity tier tier2_table_arithmetic for the two larger gaps and tier3_minor_rounding for the two smaller ones.
