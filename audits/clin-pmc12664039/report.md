# Audit Report: The Effect of Quintuply-Fortified Salt on the Gut Microbiome of Young Children 1-5 y of Age in Punjab, India; A Substudy of a Randomized, Community-Based Trial.

- Work ID: `clin-pmc12664039`
- Track: `clinical-trials`
- DOI: `10.1016/j.cdnut.2025.107580`
- PMCID: `PMC12664039`
- Journal: Current developments in nutrition

## Target Work & Canonical Source Anchors

- `pmc_pmc12664039` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12664039&retmode=xml` (SHA-256: `775a6915bca2b9f1df0e20a8aafdfe032e4a2237e552072ec510105d208e8c6c`)
- `ctgov_nct05166980` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05166980` (SHA-256: `75a0e68a2bf5f9901e84f0596db6e803cb4567e8ee6762ffb04a96c90567ca5f`)

The paper is a substudy of a double-blind, randomized, community-based trial in Mohali District, Punjab. Children aged 12-59 months were randomized to quintuply-fortified salt with iron as encapsulated ferrous fumarate (eFF-QFS), quintuply-fortified salt with iron as ferric pyrophosphate plus EDTA (FePP-QFS), or iodized salt. The Results section reports 171 children in the microbiome subgroup, of whom 125 had paired baseline and endline samples with sufficient sequencing depth (eFF-QFS 43, FePP-QFS 45, iodized salt 37). Table 1 is the only printed table with counts and percentages in the cached JATS XML. Supplemental Tables 1-5 and Supplemental Figure 1 are referenced but are not in the cached XML.

## Audited Claims & Verbatim Quotes

The audited table is Table 1, "Baseline characteristics of children randomly selected to the microbiome subgroup with sufficient read depth after sequencing (n = 125)." Its header prints group sizes of 43, 45 and 37. The row groups quoted below are the ones the checks bind to. The verbatim quotes come from the JATS XML through the verified `desk quote` tool.

Table 1 sex and anthropometry row: "Sex (female) 19 (44.2%) 24 (53.3%) 12 (32.4%)". Table 1 maternal education rows: "Maternal educational attainment None 0 (0.0%) 1 (2.3%) 0 (0.0%) Primary 4 (9.5%) 3 (6.8%) 2 (5.6%) Middle/secondary 31 (73.8%) 33 (75.0%) 24 (66.7%) Diploma/post-graduate 7 (16.7%) 7 (15.9%) 10 (27.8%)". Table 1 iron rows: "Iron deficiency (serum ferritin 1 <12 μg/L) 26 (61.9%) 26 (57.8%) 27 (73.0%)". Table 1 inflammation rows: "Inflammation CRP ≥5 mg/L 5 (11.9%) 5 (11.1%) 1 (2.7%) AGP ≥1 g/L 17 (40.5%) 12 (26.7%) 14 (37.8%)".

Text claims tested by hand: "over one-third (42.4%) of children were anemic, 63.7% had iron deficiency, and 34.4% had iron deficiency-anemia on average across all groups." The Results also state "Mean (SD) length-for-age Z-score was −0.80 (1.31) across all 3 groups" and "a subsample of 171 children ... (eFePP-QFS, n = 61; eFF-QFS, n = 56; iodized salt, n = 54)." The Results also state "Seventeen children in the iodized salt subgroup, 16 children in the eFePP-QFS subgroup, and 13 children in the eFF-QFS subgroup were excluded." The Results state "Baseline characteristics were similar across groups (Table 1)." The Methods describe household food security as estimated with the Household Food Insecurity Access Scale.

## Deterministic Forensic Verification

Precheck returned no test statistics for `nhst` (nhst_scanned = 0). The paper's only recomputable tabular content is Table 1, so the audit uses `contingency` checks on its count rows. I ran 23 count rows: sex, ever breastfed, stunted, wasted, underweight, the four education rows, the five income rows, the three religion rows, food security, anemia, iron deficiency anemia, iron deficiency, CRP and AGP. Of these, 16 rows reproduce at the printed group sizes 43, 45 and 37 and are sealed together as one `REPRODUCED_CLEAN` check (chk-1). The other 7 rows miss and are each sealed as a separate finding (chk-2 to chk-8). All 23 rows are sealed. Every printed percentage was recomputed from its count and printed denominator, and I compared it with the printed value after half-up rounding to one decimal. A one-decimal printed value can come only from a ratio within 0.05 percentage points of it.

Rows that miss at the printed group sizes:

- Inflammation CRP, eFF-QFS: printed 11.9%. The count 5 over 43 gives 11.63%. Over 42 it gives 11.90%.
- AGP, eFF-QFS: printed 40.5%. The count 17 over 43 gives 39.53%. Over 42 it gives 40.48%.
- Iron deficiency (serum ferritin), eFF-QFS: printed 61.9%. The count 26 over 43 gives 60.47%. Over 42 it gives 61.90%.
- Maternal education, all four rows, all three groups. Each printed percentage reproduces with a denominator equal to the sum of the printed category counts, which is 42 for eFF-QFS, 44 for FePP-QFS and 36 for iodized salt. For example, Middle/secondary printed 73.8%, 75.0% and 66.7%; over the printed group sizes the same counts give 72.1%, 73.3% and 64.9%. The education column sums are one below the printed group sizes in each group.

Benign alternative denominators were tested for each finding. The rerun with the category-sum or 42-child denominator reproduces every printed cell. The paper does not footnote any missing or excluded values for these rows, so this rerun does not clear the checks under the rule for genuine non-findings. All seven findings are sealed as `FINDING_CONFIRMED` at the proof level, with severity tier 2 (table arithmetic) and `headline_finding_impact` set to `does_not_affect_headline`.

Within Table 1 the two ferritin-based rows use different denominators. The iron deficiency row reproduces only with 42 eFF-QFS children, while the iron deficiency anemia row (which also requires a ferritin value) reproduces only with 43: 16 over 43 gives 37.2%, and 16 over 42 gives 38.1%. This difference has a possible benign reading: a child with hemoglobin of 11 g/dL or more does not have iron deficiency anemia whatever the ferritin value, so that row can be complete when one ferritin value is missing. It is recorded here and is not a separate finding.

Text checks by hand. The flow arithmetic reproduces: 61 + 56 + 54 = 171; 16 + 13 + 17 = 46; 171 − 46 = 125; the group sizes 45, 43 and 37 match the Table 1 headers. The anemia figure of 42.4% reproduces as 53 over 125. The iron deficiency figure of 63.7% reproduces only as 79 over 124, while 79 over 125 gives 63.2%. The iron deficiency anemia figure of 34.4% reproduces as 43 over 125, and 43 over 124 gives 34.7%. The two pooled text figures therefore use different denominators. The pooled counts 79 and 43 are sums of three table cells and are not printed, so they could not be bound to a quoted number. The one-child gap behind the 63.7% figure is the one sealed in chk-4. The length-for-age mean pooled from the three group means is −0.805, which fits the printed −0.80 only at the edge of the rounding bounds. The pooled SD from the group means and SDs falls between about 1.23 and 1.33, which includes the printed 1.31. Neither value is a kernel check. The salt utilization figure of about 3.5 g reproduces as a group-size weighted mean of 3.49 g. The iron figure of nearly 4.6 mg follows from 3.5 g times 1.3 mg per gram.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Printed values, derived values and figure-read values are kept separate here. Every number in the checks is printed in Table 1 or in the text. Every percentage, implied denominator, pooled mean and pooled percentage in this report is derived by the audit's own arithmetic. No figure image was read to obtain a value.

The counterfactual for each finding is the denominator that reproduces the printed value. For the eFF-QFS iron deficiency, CRP and AGP rows, that denominator is 42. For the education rows it is 42, 44 and 36. Under the printed group sizes of 43, 45 and 37, every one of these cells misses except the two that print 0 (0.0%). Under those alternative denominators, all seven rows reproduce. The data therefore support one specific mechanism: one eFF-QFS child lacked ferritin, CRP and AGP values, and one child per group lacked an education response. The paper does not state either mechanism. The discrepancy is a reporting inconsistency in Table 1, and the checks cannot tell it apart from a transcription error. The iron deficiency anemia row reproduces at 43, not 42. A single denominator for the eFF-QFS column therefore cannot reproduce all the printed values.

The sensitivity bounds come from rounding alone. A printed 11.9% requires a ratio between 11.85% and 11.95%. The 5/43 value of 11.63% sits outside that window by 0.22 points, so rounding does not account for the CRP miss. The same test gives gaps of 0.9 to 1.4 points for the AGP and iron deficiency misses and 0.03 to 1.8 points for the education cells. Half-unit rounding cannot account for any finding.

The microbiome results in the paper print P values with no test statistics, so they are reported as untested and do not enter the sensitivity analysis. The headline finding of the paper, which concerns gut bacterial diversity and taxa, is therefore not recomputed here.

## Falsification Checks & Alternative Explanations

The main alternative explanation is a benign missing-data denominator. It is plausible because the Results describe exclusions for stool sampling and sequencing, but the Table 1 footnotes and Methods do not describe a missing-data step for these baseline variables. A reader cannot confirm the explanation from the paper alone. This is why each affected row is sealed rather than cleared.

A second alternative is a rounding or transcription slip in a single cell. The affected cells cover all three groups in the education rows and one group in the ferritin, CRP and AGP rows, so the pattern is not a single cell. Transcription slips would not produce exact agreement with the category sums in every education column.

A third alternative is that the eFF-QFS column reflects a different analysis population from the other columns. The header prints n = 43 for eFF-QFS. The sex, breastfeeding, stunting, wasting, underweight, food security and anemia rows all reproduce at 43, so the population difference, if any, applies only to the ferritin, inflammation and education variables.

The distinction between a documented and an undocumented denominator is the one the falsification rule relies on. A footnote stating the missing count would clear these findings as genuine non-findings. The footnotes in Table 1 do not state one. The checks are sealed on that basis.

Pooled text claims were compared with the table in both directions. The 63.7% iron deficiency figure is consistent with the table only when the table's own group denominators are summed, which is the same 42 for eFF-QFS. The 34.4% iron deficiency anemia figure is consistent only with 43 for eFF-QFS. The two pooled figures therefore rest on different denominators, 124 and 125, which one missing ferritin value would explain.

Coverage counts: 23 count rows run, 23 sealed (16 in chk-1 as clean, 7 as findings). Text values checked by hand: six (the iron deficiency, iron deficiency anemia and anemia percentages, the length-for-age mean and SD, the sample flow, and the salt utilization figure). Text values not checked: P values with no test statistic, and supplemental material.

## Limitations & Scope of Verdict

The verdict covers Table 1 only and what the cached JATS XML prints. It does not test the microbiome P values in the text, because they carry no test statistic, degrees of freedom or model n. It does not use Supplemental Tables 1-5 or Supplemental Figure 1, which are not in the cached XML. It does not compare the registered outcomes of NCT05166980 with the paper, because registry_diff was not run in this bundle. The 16 passing rows support the statement that most of Table 1 reproduces at the printed group sizes. The seven missing rows are reported as findings of a denominator inconsistency in the baseline table. Nothing here addresses the intent of the authors, and the findings are limited to what the printed numbers allow a reader to recompute.
