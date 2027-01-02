# Audit Report: Continuous Subcutaneous Levodopa Delivery for Parkinson's Disease: A Randomized Study.

- Work ID: `clin-pmc7990424`
- Track: `clinical-trials`
- DOI: `10.3233/jpd-202285`
- PMCID: `PMC7990424`
- Journal: Journal of Parkinson's disease


## Target Work & Canonical Source Anchors

The audited article is a 2021 open-label, 28-day randomized study of a subcutaneous levodopa/carbidopa infusion in Parkinson's disease, published in the Journal of Parkinson's Disease with PMCID PMC7990424. The JATS full text and the two ClinicalTrials.gov records cited in the article (NCT02577523 for this study and NCT04006210 for a later study) are pinned in `source_snapshot.json`. Tables 1, 2 and 3 and the Results, Discussion and Abstract text were read from the cached JATS XML. The supplementary material (Supplementary Table 1) was not downloaded. Figure images were not retrieved, so figure values were compared only with the printed text and table values.

The study randomized 38 patients, 19 to a 24-hour infusion and 19 to a 14-hour waking-day infusion, and 33 (87%) completed it. Table 1 and Table 2 print denominators of 19 per arm and 38 overall. Those denominators are printed values and were used as the base for every percentage test below, unless a test states otherwise.

## Audited Claims & Verbatim Quotes

The table cells and text percentages were tested against the counts and denominators printed next to them. The primary quotations used as source locators are the Table 2 Day 28 and Day 3 rows, the Table 2 column header, and the Table 1 sex row. Each binding literal appears inside the quotation it cites. Quotations are taken verbatim from the cached JATS XML through the desk quote tool.

The seven failing table cells are the following, each sealed as its own check:

- Day 3 PGI-I, overall column: 24 (55.2) over N = 38 (`chk-f1-pgi-day3-overall`).
- Day 28 ON at 8:00 AM, 24-hour arm: 7 (43.8) over N = 19 (`chk-f2-on8-day28-24h`).
- Day 28 ON at 9:00 AM, 24-hour arm: 13 (81.3) over N = 19 (`chk-f3-on9-day28-24h`).
- Day 28 CGI-I, 24-hour arm: 14 (77.8) over N = 19 (`chk-f4-cgi-day28-24h`).
- Day 28 PGI-I, 24-hour arm: 14 (77.8) over N = 19 (`chk-f5-pgi-day28-24h`).
- Day 28 CGI-I, overall: 27 (73.0) over N = 38 (`chk-f6-cgi-day28-overall`).
- Day 28 PGI-I, overall: 29 (80.6) over N = 38 (`chk-f7-pgi-day28-overall`).

The Results text restates two of these values (43.8% and 81.3% at Day 28) and one overall value (73% at Day 28). Those restatements are covered by the checks above and are not sealed separately.

## Deterministic Forensic Verification

Tables 1 to 3 print 93 percentages beside a count. All 93 were recomputed: 86 reproduced at their printed decimals and seven did not. The Results text repeats three of the seven failing values. The script recomputed every percentage as count divided by the printed denominator and accepted a value only when it lies within half a unit of the printed last decimal. The tested cells are all Table 1 count rows, all Table 2 percentage rows and all Table 3 adverse-event rows.

Sealed checks: 7 contingency checks with the verdict CONTINGENCY_MARGIN_IMPOSSIBILITY, each at severity tier 2 with headline impact does_not_affect_headline, and 2 contingency checks with the verdict REPRODUCED_CLEAN. The passing sealed checks cover the Table 1 sex row and the Day 3 PGI-I arm cells. The other passing cells were checked by the script and not sealed separately.

Each failing cell was tested against alternative denominators. The Day 28 percentages reproduce on bases of 16 (both ON rows), 18 (CGI-I and PGI-I, 24-hour arm), 37 (CGI-I overall) and 36 (PGI-I overall). The paper does not print any of these bases. Other values for the 24-hour arm at Day 28 use the full 19: 12 patients (63%) had at least a 50% reduction in OFF time, and 8 patients (42%) had complete OFF resolution. Those are different endpoints, so they show that the full arm was used elsewhere but do not exclude missing assessments in the failing rows. The overall Day 3 PGI-I value, 55.2, has no whole-number denominator up to 43 that gives it from a count of 24, so no alternative base applies there.

Every numeric cell in the two passing checks was bound to a printed token. The derived values used in the counterfactual summaries, 24/38 = 63.16 and 7/19 = 36.84 among them, are marked as derived in each summary.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism in the diagram runs from the printed counts to the printed percentages. For the Day 3 overall PGI-I value, the count 24 is the sum of the printed arm counts 14 and 10, and 24 over 38 gives 63.2, not the printed 55.2. The printed value 55.2 is not reproduced by any whole-number denominator from a count of 24 (derived: 24/43 = 55.81 and 24/44 = 54.55). The printed value differs from 63.2 in its first digit. The nearest count, 21 over 38, gives 55.3 and not 55.2 (derived), so the count and the printed percentage cannot both be correct as printed, and the mismatch is reported without resolving which value is wrong.

For the Day 28 cells, the printed percentages imply smaller bases than the table header. A base of 16 fits both ON rows, and a base of 18 fits the CGI-I and PGI-I rows of the 24-hour arm. For CGI-I the overall value fits 37, which is 18 + 19 (derived), so one missing 24-hour assessment would explain that whole row. For PGI-I the arm percentages also imply 18 and 19, which gives 29/37 = 78.4 (derived), but the overall cell prints 80.6, which fits 36. The PGI-I overall value therefore disagrees with its own row as well as with the header.

The rounding sensitivity of each failing cell is small relative to its gap. The half-unit tolerance at one decimal is 0.05 percentage points. The gaps between the printed value and the value over the printed denominator are 8.0 (Day 3 PGI-I overall), 7.0 (ON at 8:00 AM), 12.9 (ON at 9:00 AM), 4.1 (CGI-I and PGI-I, 24-hour arm), 2.0 (CGI-I overall) and 4.3 (PGI-I overall) percentage points, all derived. The half-unit tolerance at one decimal is 0.05 points, so none of these gaps can be closed by rounding.

## Falsification Checks & Alternative Explanations

The falsification fields for each sealed finding record that the table has no footnote on the row and that the paper states no missing-data footnote for the row. The Methods state that the primary endpoint was analysed with no imputation, and the Abstract states that 33 of 38 completed. Those statements are the only disclosed attrition. The paper does not print a completer count for each arm or each time point, so a per-outcome completer denominator is the main alternative explanation for the Day 28 rows. It is a plausible explanation for five of the six Day 28 cells. It does not explain the PGI-I overall cell, whose implied base of 36 differs from the 37 that its two arm cells imply. The cells are sealed because the table prints N = 19 and N = 38 and no footnote, header or sentence gives another base.

The Day 3 overall PGI-I value has no competing explanation in the text. Day 3 is described as the last full in-patient day, and the overall column of the same table reproduces for the CGI-I Day 3 row with a base of 38.

One comparison was tested and not sealed. The Table 2 row "Oral levodopa dose (mg), change from baseline to Day 28" prints -648 (24-hour), -592 (14-hour) and -615 (overall). The equal-weight mean of the two arm values is -620. A split of 13 analysed patients in the 24-hour arm and 19 in the 14-hour arm gives -614.75 (derived), which rounds to the printed value. Because the analysed n per arm is not printed, the comparison is inconclusive and is not sealed.

Three further items were not sealed. The text sentence "Two patients discontinued due to adverse events" refers to study discontinuation, while Table 3 prints "Adverse event leading to study drug discontinuation" as 3 (7.9). Those are different quantities, so no comparison is made. The statement that 60.5% of patients had infusion-site reactions cannot be tested, because no count for that category is printed. The subgroup LS mean of -3.5 hours for the 14 patients with at least one hour of moderate to severe dyskinesia is a model estimate, and the raw change of 5.1 to 1.8 hours (3.3 hours) is not the same quantity.

## Limitations & Scope of Verdict

The verdict covers the printed tables, the Abstract, the Results, the Discussion, and the figure legends, as they appear in the cached JATS XML. It does not cover the figure images, which were not retrieved, or Supplementary Table 1, which was not downloaded. Confidence intervals and p values from the mixed-model analysis were checked only for consistency of midpoints, signs and direction with their printed estimates. Their degrees of freedom are not stated, so the p values could not be recomputed with a test statistic. The registry records NCT02577523 and NCT04006210 were cached but were not compared with the paper's outcome list in this bundle.

The failing cells are arithmetic facts about the printed values against the printed group sizes. They do not say which printed value is correct, and the article does not state the per-outcome denominators for the Day 28 rows. The verdict does not extend to the study's clinical conclusions, which the audit does not assess. The two sealed passing checks cover only the sex row and the Day 3 PGI-I arm cells.
