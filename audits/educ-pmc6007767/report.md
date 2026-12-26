# Audit Report: Moving Evolution Education Forward: A Systematic Analysis of Literature to Identify Gaps in Collective Knowledge for Teaching

- Work ID: `educ-pmc6007767`
- Track: `education-policy`
- DOI: `10.1187/cbe.17-08-0190`
- PMCID: `PMC6007767`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc6007767` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6007767&retmode=xml` (SHA-256: `f748e2d78165a748e0a8286cfe8cd4d3c7044a35ddc4c0bd39db2179ff092d9b`)

The target is a systematic literature analysis of undergraduate evolution education, published in 2018. The authors ran one Boolean search (26 evolution terms, 19 teaching terms and 14 population terms, between July and October 2016), screened the results, added papers found by citation searches in two rounds, and then coded 316 papers by pedagogical content knowledge (PCK) component, type of work and evolution topic. The study sample is therefore the 316-paper collection, and its counts are the quantities the audit can recompute.

The source XML contains Table 1 (type of paper and percent by PCK component, with the denominators printed in the column headers), Table 2 (topic definitions) and a Table 3 footnote. The Table 3 body is an inline image (`cbe-17-ar11-g004.jpg`) and was not retrieved, so its cell counts are not part of this audit. The supplementary PDF and workbook listed in the media manifest were not retrieved either. The search-efficacy samples are two candidate sets: 138 papers in the first round (115 already identified plus 23 added, so 138 is derived from the printed numbers) and 154 papers in the second round (149 already identified plus five added, which the paper prints).

## Audited Claims & Verbatim Quotes

The audited Results sentence reads: "Out of 316 papers about undergraduate evolution education, 75% presented instructional strategies ( n = 239), 21% addressed student thinking ( n = 64), and 8% dealt with assessment ( n = 24). Six papers (2%) concentrated on goals for undergraduate evolution instruction."

The search-efficacy sentence reads: "We reviewed the citations as described above, and identified 154 papers relevant to our study. We again determined which papers were already part of our collection. We had already identified 96.7% ( n = 149) of these papers."

The first-round sentence reads: "We had already identified 83.3% ( n = 115) of these papers. We added 23 new papers to our collection using this approach."

Table 1 prints four columns of percentages with their denominators in the headers: all papers (n = 316), student thinking (n = 64), assessment (n = 24) and instructional strategies (n = 239). The Table 3 footnote reads: "A total of 106 papers were coded for multiple topics: 80 were coded for two topics, 21 were coded for three topics, 1 was coded for four topics, 2 were coded for five topics, and 2 were coded for six topics."

## Deterministic Forensic Verification

Six printed percentages in the text were run through the contingency percentage test with the denominator the paper states. Three fail and are sealed as `FINDING_CONFIRMED` checks in `proof.json`. The computed values are shown below, each as the printed count over the stated denominator.

| Row | Printed | Stated denominator | Computed | Result |
| --- | --- | --- | --- | --- |
| Instructional strategies | 75% (n = 239) | 316 | 239 / 316 = 75.63% | Mismatch, sealed |
| Student thinking | 21% (n = 64) | 316 | 64 / 316 = 20.25% | Mismatch, sealed |
| Search round 2 | 96.7% (n = 149) | 154 | 149 / 154 = 96.753% | Mismatch at one decimal, sealed |
| Assessment | 8% (n = 24) | 316 | 24 / 316 = 7.59% | Consistent |
| Goals | 2% (6 papers) | 316 | 6 / 316 = 1.90% | Consistent |
| Search round 1 | 83.3% (n = 115) | 138 | 115 / 138 = 83.33% | Consistent |

Of the six text rows run, three are sealed and three reproduce. The kernel's percentage test allows the two standard half-up and half-even roundings of the exact value. Each sealed row misses both.

Table 1 has no printed counts, so its cells were tested as a set of integers. For the all-papers column with n = 316, the printed percentages 51, 37, 10 and 2 admit counts of 160 to 162, 116 to 118, 31 to 33 and 5 to 7, and the set 161, 117, 32 and 6 reproduces each percentage and sums to 316. For the student-thinking column with n = 64, the printed 0, 83, 8 and 9 reproduce exactly with counts 0, 53, 5 and 6, which sum to 64. For the assessment column with n = 24, the printed 0, 92, 8 and 0 reproduce with counts 0, 22, 2 and 0, which sum to 24. For the instructional-strategies column with n = 239, the printed 67, 23, 9 and 1 admit counts of 159 to 161, 54 to 56, 21 to 22 and 2 to 3, and the set 160, 55, 22 and 2 reproduces each percentage and sums to 239. Each column's printed percentages sum to 100. These four columns reproduce and are not sealed, because no printed count exists to bind.

The Table 3 footnote sums to 106: 80 + 21 + 1 + 2 + 2 = 106, which matches the printed total of multiply coded papers. The Results text gives a different count for the same description: "One hundred and seven papers addressed more than one topic." The two printed counts differ by one paper. The text count is printed in words, which the source binding cannot anchor as a number, so this difference is reported here and is not one of the sealed checks. The Results text says that 22 distinct topics were identified. Table 2 lists 23 rows, one of which is the catch-all "Evolution broadly", so 22 topics plus that row matches the text. The printed 78% and 22% sum to 100.

Rows that were run but not sealed: the 75 + 21 + 8 + 2 = 106 percentage sum and the 239 + 64 + 24 + 6 = 333 count sum for the PCK components. The paper does not state that each paper has exactly one PCK component, so the components are not a partition of the 316 papers, and a sum above 316 is not a finding here. The 69% figure for natural selection, phylogenetics and evolution broadly, the "more than 140" and "only 50" paper counts, the "Eighty-one papers" count and the Table 3 topic-by-component statements all depend on the Table 3 image or on Figure 3, which were not retrieved. They are unsealed for that reason and are not checked. The printed 22% over 316 papers corresponds to a count of 68 to 71 papers addressing evolution broadly, and the printed 78% to the remaining 245 to 248, but no printed count fixes which, so that is also unsealed.

In total, six text percentage rows and the 16 Table 1 cells were checked (22 rows). Three text rows were sealed as failures. No row whose inputs are in the source XML was left unrun.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the instructional-strategies row, the printed 75% over 316 papers corresponds to a count of 236, 237 or 238, while the printed count is 239. For the student-thinking row, 21% over 316 corresponds to 65, 66 or 67, while the printed count is 64. For the search-round-2 row, no integer count out of 154 gives 96.7% at one decimal: 148 gives 96.10% and 149 gives 96.75%, which rounds to 96.8%.

The largest gap is 0.75 percentage points, in the student-thinking row. The smallest sealed gap is 0.05 percentage points beyond the rounding boundary, in the search-round-2 row. The 96.7% figure is a truncation of 96.753%, and the 75% figure is also a truncation of 75.63%. The 21% figure cannot be a truncation, because 20.25% truncates to 20; it fits a ceiling rounding instead, and the ceiling of 75.63% is 76. No single rounding convention reproduces all three printed percentages.

The corrected values are the exact ones: 75.6% for the instructional-strategies row, 20.3% for the student-thinking row and 96.8% for the search-round-2 row, each at the printed precision. Each sealed discrepancy is tier 3, minor rounding. The headline impact is recorded as does-not-affect-headline. The paper's gap analysis rests on topic and component counts from Table 3, which were not retrieved, and none of the three sealed rows changes a count that the analysis states.

## Falsification Checks & Alternative Explanations

Each sealed check was rerun under the benign alternatives the paper does not rule out. For the 75% row, denominators of 317 to 320 would reproduce 75% from 239, and for the 21% row, denominators of 298 to 312 would reproduce 21% from 64. The Results sentence states the denominator as 316 in both cases, so these alternatives are excluded by the paper itself. For the 96.7% row, no integer denominator between 140 and 169 gives 96.7% from 149, so no alternative denominator explains the printed value.

The table footnotes were checked. Table 1 and Table 2 have no footnotes in the XML. The Table 3 footnote concerns topic coding and says nothing about missing data, unanswered items or excluded papers, and no sentence in the Methods or Results describes a missing-data rule for the PCK counts. The footnote quoted in the falsification fields is therefore the only table note in the source, and it does not provide a missing-data explanation.

A rounding convention is the remaining benign explanation. The 75% and 96.7% values fit truncation, while the 21% value fits ceiling rounding, so no single convention explains all three. The kernel's tolerance is half a unit of the printed precision, and each sealed mismatch exceeds it. These rows are therefore sealed rather than treated as rounding within tolerance.

The paper also says that a random sample of 50 papers was used to estimate search efficacy, and that the candidate sets were 138 and 154. The sampling procedure itself is not testable from the text, so the audit makes no claim about how the sample was drawn.

## Limitations & Scope of Verdict

The verdict covers the printed percentages and counts in the Results text, the search-efficacy paragraphs and Tables 1 and 2 and the Table 3 footnote. It does not cover the Table 3 cell counts, Figure 3, the supplementary worksheet of 93 high-school papers, the supplementary PDF or the Supplemental Table S1 search string, none of which were retrieved. Claims that depend on those sources are unsealed and are stated as such above.

The audit does not test whether the search captured every relevant paper, whether the screening criteria were applied consistently, or whether the PCK coding was correct for any individual paper. These are judgments about the literature rather than computations on printed numbers.

The three sealed rows are rounding-scale findings of 0.05 to 0.75 percentage points. The verdict makes no claim about the paper's conclusions beyond those rows. The audit used the source XML from the PMC open-access record, with the hash recorded in the anchor section above, and did not check the publisher's version of the article.
