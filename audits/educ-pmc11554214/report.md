# Audit Report: A semantic classification of nominal technical terms in secondary school biology textbooks

- Work ID: `educ-pmc11554214`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0312040`
- PMCID: `PMC11554214`
- Journal: PLoS ONE (2024)

## Target Work & Canonical Source Anchors

The target is Le, R., Yu, S. and Zhang, X. (2024), "A semantic classification of nominal technical terms in secondary school biology textbooks," *PLoS ONE*, published 11 November 2024. The canonical source is the JATS XML record `pmc_pmc11554214` (`jats_xml`), retrieved from the NCBI E-utilities efetch endpoint for PMC ID 11554214, with SHA-256 `39e6fba8953baf0585f43c2855b0fdd7567bfadd2bfe4374570592290fd77473`. The record contains ten tables (`pone.0312040.t001` to `t010`) and one figure, and the precheck counted six supplementary files.

The study is a corpus-based classification of nominal technical terms (NTTs) drawn from nine secondary school biology and science textbooks, divided into four topic sub-corpora: Cell, Ecosystem, Life Systems, and Genetics & Evolution. The printed frequencies are in Table 3 (numbers and frequencies of NTTs per topic), Table 5 (distribution across five categories: Activity, Thing, Place, Semiotic and Time), and Table 6 (sub-types of Activity, Thing and Semiotic NTTs). Table 7 lists the most frequent terms, and Tables 8 to 10 give qualitative illustrations. The paper reports no significance tests, confidence intervals, or effect sizes. The only inferential statistic is Cohen's kappa of 0.914 for inter-rater agreement on 120 items.

Each value below is labelled as printed (taken from a table or the text), derived (computed by this audit from printed values), or excluded (noted but not counted).

## Audited Claims & Verbatim Quotes

The audited claims are the NTT totals in Table 3, the category and topic counts in Table 5, the sub-type counts and percentages in Table 6, and the numbers cited in the Results text that refer to Tables 5 to 7. The verbatim locators in `proof.json` are the full flattened text of the three tables, each anchored to its `table-wrap` element by XPath.

- Table 5 (printed): "Cell 1,045* 5,877 1 26 0 6,949 15.04% 84.57% 0.01% 0.38% 0 100%", continuing through the Ecosystem, Life Systems and Genetics & Evolution rows and the Total row (6,313; 43,162; 828; 370; 174; 50,847).
- Table 6 (printed): "enacted 7/0.10%* 34/0.41% 19/0.10% 293/1.84%", "observational 1,038/14.94% 691/8.36% 1,928/9.75% 2,303/14.53%", "instrumental 163/2.31% 14/0.17% 37/0.19% 77/0.49%", "observational 5,714/82.23% 6,612/80.02% 17,718/89.60% 12,827/80.86%", and the Semiotic rows.
- Results text (printed): "Thing NTTs (over 80%) far surpassed those of Activity ones (ranging from 8.77% to 16.37%)".
- Methods (printed, Table 5 note): "the percentages presented in their second rows were calculated based on the total frequencies of NTTs within each topic."

## Deterministic Forensic Verification

Six substantive checks were run. Each is a count-sum or denominator reconciliation with printed percentages, and each reproduces at the printed precision.

1. `chk-1` (contingency): the 4 by 5 Table 5 count matrix has row totals 6,949, 8,263, 19,774 and 15,861 (equal to the Table 3 totals), and column totals 6,313, 43,162, 828, 370 and 174. Derived grand total 50,847 matches the printed total. Derived Table 3 total of NTT types is 427 + 550 + 1,292 + 846 = 3,115, which matches the printed total.
2. `chk-2` (contingency): the Activity sub-types in Table 6 (enacted plus observational) sum to 1,045, 725, 1,947 and 2,596, which match the Table 5 Activity column in each topic.
3. `chk-3` (contingency): the Thing sub-types (instrumental plus observational) sum to 5,877, 6,626, 17,755 and 12,904, which match the Table 5 Thing column.
4. `chk-4` (contingency): the Semiotic sub-types (theory, model, hypothesis, principle) sum to 26, 177, 56 and 111, which match the Table 5 Semiotic column.
5. `chk-5` (contingency): 17 of the 20 Table 5 cell percentages reproduce as count divided by topic total, rounded to two decimals. The three printed zeros in the Time column are included, and the Genetics & Evolution Time value of 1.10 percent reproduces (174 / 15,861 = 1.097). The three non-zero cells left out are listed under Falsification Checks.
6. `chk-6` (contingency): 22 of the 26 non-zero Table 6 sub-type percentages (Activity, Thing and Semiotic sub-types) reproduce as count divided by topic total, rounded to two decimals. The four left out are listed under Falsification Checks. The six printed zero counts carry no percentage and are not in this check.

Derived values that were not used as checks: the Table 5 Total-row Thing percentage is 43,162 / 50,847 = 84.886 percent, printed 84.87. The printed Total-row values for the other categories (12.42, 1.63, 0.73, 0.34) reproduce.

Results text checked against printed values (derived, consistent): observational Thing NTTs exceed 80 percent in every topic (printed 82.23, 80.02, 89.60, 80.86); Thing NTTs exceed 80 percent in every topic in Table 5; the Activity range 8.77 to 16.37 percent matches the printed Table 5 row values; the tenth most frequent observational Thing NTT in Ecosystem (86, "predator") and in Life Systems (185, "brain"), the top observational Activity NTT in Ecosystem (55) and Life Systems (134), and the top Place (235) and Semiotic (80) entries in Ecosystem all match the printed Table 7.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism runs from printed counts to recomputed totals and printed percentages, then to a verdict. Each percentage is recomputed as count divided by the topic total from Table 3 and Table 5, and then rounded to the printed number of decimals. A printed value reproduces when it equals one of the two rounding variants (half-up or half-even) of the exact value.

Sensitivity (derived): the tolerance for a printed two-decimal percentage is 0.005 points. A single count changes the percentage for its cell by 0.0144 points in Cell (100 / 6,949), 0.0121 in Ecosystem (100 / 8,263), 0.0051 in Life Systems (100 / 19,774) and 0.0063 in Genetics & Evolution (100 / 15,861). A one-count change therefore moves each checked percentage above the tolerance in every topic, so these percentages constrain their counts. The sums in checks 1 to 4 are exact integer identities and carry no tolerance.

## Falsification Checks & Alternative Explanations

Printed percentages that miss their rounding bound by less than 0.2 percentage point are recorded here and were not counted as findings. Each was left out of the percentage check where it appears. Derived values are the exact count divided by the topic total.

Table 5 (three cells left out of `chk-5`, and one total-row value not checked):
- Cell, Semiotic: printed 0.38 percent; derived 26 / 6,949 = 0.3742 percent; printed minus derived +0.0058 points.
- Ecosystem, Place: printed 8.89 percent; derived 735 / 8,263 = 8.8951 percent; printed minus derived -0.0051 points.
- Genetics & Evolution, Thing: printed 81.35 percent; derived 12,904 / 15,861 = 81.3568 percent; printed minus derived -0.0068 points.
- Total row, Thing: printed 84.87 percent; derived 84.886 percent; printed minus derived -0.0160 points.

Table 6 (four cells left out of `chk-6`):
- Cell, instrumental: printed 2.31 percent; derived 163 / 6,949 = 2.3457 percent; printed minus derived -0.0357 points. The Results text repeats the printed 2.31 percent. The discrepancy is between that printed percentage and the printed count and topic total. The derived value is not used.
- Genetics & Evolution, enacted: printed 1.84 percent; derived 293 / 15,861 = 1.8473 percent; -0.0073 points.
- Genetics & Evolution, observational Activity: printed 14.53 percent; derived 2,303 / 15,861 = 14.5199 percent; +0.0101 points.
- Genetics & Evolution, observational Thing: printed 80.86 percent; derived 12,827 / 15,861 = 80.8713 percent; -0.0113 points.

Observation (derived, not counted): the printed Cell row (15.04, 84.57, 0.01, 0.38, 0) sums to 100.00. With the exact-rounded value 0.37 in place of 0.38, the row sums to 99.99.

Other discrepancies and observations, not counted:
- Table 5 and Table 6 use an asterisk (`1,045*` and `7/0.10%*`, and `topic*` in Table 7) that has no footnote text in the table notes. The marker is noted without an interpretation.
- The Results text says Genetics & Evolution "employed the most frequent Activity NTTs, followed by Cell". By raw count (2,596; 1,947; 1,045) Life Systems is second. By printed percentage (16.37; 15.04; 9.85; 8.77) Cell is second. The statement holds on the percentage basis only. Not counted.
- The Results text describes the Place share in Ecosystem as "nearly 10%". The printed value is 8.89 percent (derived 8.8951). This is a description of a rounded value, not a computed claim. Not counted.
- Cohen's kappa of 0.914 with "p = .000" cannot be recomputed, because the agreement table for the 120 double-coded items is not printed.
- The number of textbooks (9) and the sub-corpus token counts in Table 2 cannot be checked against each other, because Table 2 prints no grand total.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers six deterministic checks on printed counts and percentages: four exact count-sum reconciliations across Tables 3, 5 and 6, and two percentage checks covering the 36 non-zero cells whose printed values reproduce at two decimals. Seven of the 43 non-zero printed percentages in Tables 5 and 6, and one Table 5 total-row value, were left out of the percentage checks under the rule for misses smaller than 0.2 percentage point. These exclusions are listed above.

The verdict does not assess the classification scheme, the annotation of individual NTTs, the lexicogrammatical analysis of clauses, the textbook selection, or the inter-rater reliability. The paper prints no inferential statistics, so no significance test was recomputed. The cached source is the JATS XML record; the supplementary files and the figure were not used. The statements in this report describe printed values and their recomputation only.
