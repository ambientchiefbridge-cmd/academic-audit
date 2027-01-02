# Audit Report: Nivolumab Plus Radiotherapy Versus Temozolomide Plus Radiotherapy in Unmethylated MGMT Glioblastoma

- Work ID: `clin-pmc9825306`
- Track: `clinical-trials`
- Source: PubMed Central full text (JATS XML), PMC9825306; the trial is registered as NCT02617589
- Supplementary tables and supplementary figures: not downloaded

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC9825306, cached with the checksum recorded in the source snapshot. The article reports a randomized, open-label phase III trial of nivolumab with radiotherapy against temozolomide with radiotherapy in 560 adults with newly diagnosed glioblastoma and an unmethylated MGMT promoter, 280 per arm. The article prints three tables: baseline demographics (Table 1), overall and progression-free survival rates (Table 2), and treatment-related adverse events (Table 3). The safety analysis population is 278 patients in the nivolumab arm and 275 in the temozolomide arm (all patients who received at least one dose). The current registry record NCT02617589 was read. Its enrolment (560), primary outcome (overall survival) and stratified log-rank P value (.0037) agree with the article; its history was not retrieved. The sealed checks use only printed values from the article's main text and its three tables.

## Audited Claims & Verbatim Quotes

The audit covered every printed count with a printed denominator in Tables 1 and 3, the counts and percentages stated in the Results text for discontinuation, corticosteroid use and response, and each Results-text estimate that has a matching table value. Four anchors carry the findings. Table 2 prints the 24-month overall survival rate for the nivolumab arm as 10.3 (6.8 to 14.6), while the Results text gives "10.3% (95% CI, 6.8 to 4.6)". Table 3 prints grade 3/4 hypothyroidism in the nivolumab arm as "2 (0.8)", grade 3/4 lymphocyte count decreased in the nivolumab arm as "4 (1.5)", and all-grade lymphocyte count decreased in the temozolomide arm as "51 (18.6)". The Results text gives the nivolumab grade 3/4 treatment-related adverse event rate as "22.0%", while Table 3 prints 61 (21.9) and the abstract 21.9%. The Table 3 footnote states that the safety analysis included all patients who received at least one dose of study drug, which fixes the safety denominators at 278 and 275.

## Deterministic Forensic Verification

The script ran 17 checks on this article: 15 contingency checks covering 116 printed percentages, and 2 matched claim comparisons between the Results text and the tables. Of the 17 checks, 12 reproduced the printed values and 5 failed. Of the 116 printed percentages, 112 reproduce the exact value rounded to the printed decimal and 4 do not. Each failing percentage is sealed as its own check, and each passing block is sealed once.

Passing contingency checks cover the Table 1 blocks for age, sex, histopathology, RPA class, extent of resection, Karnofsky score, PD-L1 status and category, and corticosteroid use; the any-grade and grade 3/4 rows of Table 3 other than the three failing cells; and the discontinuation, corticosteroid and response counts in the Results text. Every Table 1 block sums to the arm size of 280 in each arm, and the PD-L1 categories sum to 275 evaluable patients in the nivolumab arm and 280 in the temozolomide arm. The Table 3 grade 3/4 columns were treated as subsets of the any-grade columns, not as partitions.

Failing contingency checks, each sealed as a finding: grade 3/4 hypothyroidism in the nivolumab arm (printed 0.8; computed 0.72 at the printed safety denominator 278, which rounds to 0.7); grade 3/4 lymphocyte count decreased in the nivolumab arm (printed 1.5; computed 1.44 at 278); and all-grade lymphocyte count decreased in the temozolomide arm (printed 18.6; computed 18.545 at 275, which rounds to 18.5); and the grade 3/4 treatment-related adverse event rate in the Results text for the nivolumab arm (printed 22.0; 61 of 278 is 21.94, which rounds to 21.9).

The matched text-to-table comparison for the 24-month overall survival rate fails on the upper 95% limit: the text gives 4.6 and Table 2 gives 14.6, a difference of 10.0 points. The point estimate and lower limit agree. The other matched comparison passes: the nivolumab median overall survival (13.4 months, 95% CI 12.6 to 14.3, identical in text and table).

Counts recomputed by hand that reproduce but are not in a sealed check: the treatment-receipt counts (278 of 280 at 99.3%; 275 of 280 at 98.2%). The PD-L1 rows that print 275 (99.6%) and 1 (0.4%) reproduce on their own sum of 276, which is 280 less the four patients without tumor samples, and are in the sealed PD-L1 check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each failing percentage the denominator was varied across the values that could plausibly apply. Printed values are taken from the article. Derived values are the exact quotient of the printed count and the printed denominator, rounded to one decimal. No value was read from a figure image.

- Grade 3/4 hypothyroidism, nivolumab arm: count 2. Exact value at 278 is 0.72, which rounds to 0.7. Denominators from 236 to 266 would round to 0.8, and none of them is printed for this arm. No whole count at 278 rounds to 0.8, since a count would have to lie between 2.2 and 2.5.
- Grade 3/4 lymphocyte count decreased, nivolumab arm: count 4. Exact value at 278 is 1.44, which rounds to 1.4. Denominators from 259 to 275 would round to 1.5. The value 275 is the temozolomide arm's safety denominator, and pyrexia in the same nivolumab grade 3/4 column (4 events, printed 1.4) would round to 1.5 at 275 (exact 1.45). The any-grade lymphocyte cell in the same arm (12 events, printed 4.3) fits 278 and not 275.
- All-grade lymphocyte count decreased, temozolomide arm: count 51. Exact value at 275 is 18.55, which rounds to 18.5, and no whole count at 275 rounds to 18.6. The value 18.6 arises only at 274 (51/274 = 18.61). The temozolomide safety denominator is 275, and fatigue in the same column (77 events, printed 28.0) gives 28.00 at 275 but 28.10 at 274. The gap from the printed value is 0.055 points, just beyond the 0.05 half unit.
- Grade 3/4 treatment-related adverse events in the text, nivolumab arm: count 61. Exact value at 278 is 21.94. Only a denominator of 277 gives 22.0, and it is not printed for this arm.
- Twenty-four-month overall survival upper limit: no sensitivity analysis reconciles 4.6 with a point estimate of 10.3, so the gap is not a rounding effect. The registry record gives 10.6 (7.3 to 14.6) for this rate, with the same upper limit as Table 2.

Effect on conclusions: none of the sealed findings alters the primary overall survival comparison, the hazard ratio, or the treatment-related conclusion. Each affects a single safety cell or a single 24-month rate.

## Falsification Checks & Alternative Explanations

Each sealed finding was rerun under the benign alternatives the article does not rule out. For the three safety cells, the article's own footnote fixes the safety denominators at 278 for the nivolumab arm and 275 for the temozolomide arm, and the other cells in the same columns reject the alternative denominators listed above. The Table 1 footnote says PD-L1 percentages are based on patients with evaluable expression. The below and above 1% rows fit that base (275), while the 275 (99.6) and 1 (0.4) rows fit 276, the patients with a tumor sample; all four reproduce.

The text value 22.0 and the table value 21.9 for nivolumab grade 3/4 events differ by 0.1, which two independently rounded percentages could do. That does not clear the text value, because the count and denominator are printed: 61 of 278 is 21.94, so 22.0 is one unit off in the last place. It is sealed as a minor rounding finding.

Unsealed rows, with the reason for each. The hazard ratio P value (P = .0037 for overall survival) comes from a stratified log-rank test, and the confidence interval from a stratified Cox model; the article does not state that both are tested on the same basis, so the P value was not tested against the interval. The statement that about 41% of patients expressed PD-L1 at or above 1% is approximate; the exact value from the printed counts is 229 of 555, or 41.3%, and it is listed with both values because approximate wording is not sealed. Three worded counts ("Three patients" in the text, "four patients" and "one patient" in the discontinuation and treatment paragraphs) cannot be bound to a printed digit, and are not sealed. The objective response rate percentages were sealed as counts (9 of 116 = 7.8%, 8 of 111 = 7.2%), and both reproduce; their exact binomial confidence intervals are not a kernel mode and were not tested. Neurological, serious and subsequent-therapy percentages are printed without counts. Each fits a whole number of patients on the printed arm size (280, 278 or 275), so none is impossible, and there is no printed count to compare. Progression-free survival rates are Kaplan-Meier estimates and were not recomputed.

## Limitations & Scope of Verdict

This verdict covers the main text and the three printed tables of the article, as retrieved. It does not cover the supplementary tables, the figures (no value was read from a figure image), the history of the registry record, or the individual-level records, none of which were retrieved. The verdict is FINDING_CONFIRMED on 5 checks, and each is assessed as not affecting the headline claim. The primary endpoint comparison and the hazard ratio were not reproduced from counts, because the article prints them as model outputs. Of the 17 checks, 12 reproduced and 5 failed.

The verdict should be read together with these limits. Percentages were checked only against their printed denominators. Where the article states a different denominator in the text or a footnote, that denominator was used. The article's statement that the safety population is all patients with at least one dose fixes the safety denominators, which is the reason the three safety cells are treated as findings rather than rounding.
