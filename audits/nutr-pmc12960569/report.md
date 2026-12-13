# Audit Report: Subtypes and onset of hypertensive disorders of pregnancy and cardiovascular disease within 5 years after delivery.

- Work ID: `nutr-pmc12960569`
- Track: `nutrition-epi`
- DOI: `10.3389/fcvm.2026.1701507`
- PMCID: `PMC12960569`
- Journal: Frontiers in cardiovascular medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc12960569` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12960569&retmode=xml` (SHA-256: `c66edeb002cadfec931c8fdeec983a5347f35b10532da5e6a30f563cb615c1c1`)

The target is a retrospective cohort of 755,606 singleton pregnancies conceived in Florida between 2012 and 2017, drawn from linked EHR and vital-statistics records. The paper reports Table 1 (maternal characteristics, HDP onset and CVD onset by HDP subtype), Table 2 (crude and adjusted hazard ratios for seven CVD outcomes by HDP subtype) and Table 3 (adjusted hazard ratios by subtype and onset). The source is the JATS XML of the published article. The paper has three tables and no figures in the cached source. Its supplement (Supplementary Tables S1 to S4 and Supplementary Figure S1) was not available in the cache and was not audited.

Numbers quoted from the Methods and Results text (779,591; 23,654; 331; 13,411; 74,333; 146,534; 38,806; 11,480; 10,857) are printed values and are not recomputed. The Methods state that a total of 779,591 pregnancies were included in the linked data, that 23,654 multiple pregnancies and 331 pregnancies with erroneously coded gestational ages were excluded, and that the analysis population is 755,606 pregnancies. The header of Table 1 reports the same N and the same subgroup sizes that are used in this audit.

## Audited Claims & Verbatim Quotes

Claim 1 concerns the arithmetic of Table 1. The stroke block reports, for each onset category, a Total count and eight subgroup counts. Quoted from the source: "conception 2,030 (0.3) 416 (0.1) 282 (0.5) 38 (0.1) 10 (0.1) 6 (0.1) 5 (0.3) 69 (0.4) 5 (0.1) Onset during pregnancy 1,820 (0.1) 2,343 (0.4) 765 (1.3) 386 (1.0) 65 (0.6) 154 (1.4) 65 (3.7) 313 (1.6) 41 (0.9)". The row Onset after delivery reads "Onset after delivery 3,763 (0.5) 1,627 (0.3) 460 (0.8) 146 (0.4) 44 (0.4) 66 (0.6) 19 (1.1) 251 (1.3) 21 (0.4)".

Claim 2 concerns one row of the peripheral vascular disease block. Quoted from the source: "Onset after delivery 2,638 (0.3) 1,529 (0.3) 576 (1.0) 133 (0.3) 49 (0.4) 46 (0.4) 16 (0.9) 267 (1.4) 26 (0.5)".

Claim 3 concerns the maternal-age rows. Quoted from the source: "Maternal age at delivery <20 60,081 (8.0) 49,638 (8.1) 2,594 (4.3) 3,575 (9.2) 1,373 (12.0) 1,303 (12.0) 254 (14.6)".

Claim 4 concerns the adjusted hazard ratio for eclampsia and heart failure. Quoted from Table 2: "Adjusted Ref 2.68 (2.45, 2.94) 1.86 (1.62, 2.13) 2.04 (1.63, 2.56) 3.35 (2.78, 4.04) 5.23 (3.70, 7.39) 5.05 (4.53, 5.63)". The Results text reports the same value: "Eclampsia was most strongly associated with heart failure (aHR: 5.23, 95% CI: 3.70, 7.39)".

Claim 5 concerns the adjusted hazard ratio for stroke in superimposed preeclampsia. The Results text reads "women with superimposed preeclampsia on chronic hypertension exhibited the highest HRs for cerebrovascular disease or stroke [adjusted HR (aHR): 3.39, 95% CI: 2.93, 3.92]", and the corresponding Table 2 cell is printed as 3.39 (2.93, 3.92).

## Deterministic Forensic Verification

Three checks were counted, and all three are clean: one contingency check on the maternal-age block of Table 1 and two log-scale midpoint checks on Table 2 hazard ratios. Two further contingency recomputations, on the stroke and peripheral vascular disease blocks of Table 1, are reported as uncounted observations.

Observation, not counted (stroke block). The four rows (No, onset before conception, onset during pregnancy and onset after delivery) were summed across the eight subgroup columns. The printed onset-row totals are 2,030, 1,820 and 3,763, while the subgroup cells sum to 831, 4,132 and 2,634. The printed values are identical to the heart failure Total column onset values, which reconcile exactly, and the derived cell sums plus the printed No row of 748,009 give the header N of 755,606. The pattern is consistent with totals copied from the adjacent block, so the item is not counted as a defect.

Observation, not counted (peripheral vascular disease block). Its No row (751,442), its before-conception row and its during-pregnancy row reconcile exactly. The onset-after-delivery row has subgroup cells summing to 2,642 against a printed total of 2,638, a difference of 4 that is consistent with a transcription slip.

Check chk-3 (contingency, maternal age) takes six age rows across eight subgroup columns with the printed age-row totals. The six row sums are 60,081, 212,602, 223,523, 162,287, 77,838 and 19,275, all of which equal the printed totals. The columns sum to the header subgroup sizes and the grand total is 755,606. The verdict is REPRODUCED_CLEAN.

Check chk-4 (log-scale CI midpoint, heart failure in eclampsia) uses the printed ratio 5.23 and bounds 3.70 and 7.39. The geometric mean of the bounds is 5.2291. Allowing each printed value its half-unit rounding interval, the geometric mean ranges from 5.2238 to 5.2344, and this range overlaps the interval 5.225 to 5.235 implied by the printed ratio. The verdict is REPRODUCED_CLEAN.

Check chk-5 (log-scale CI midpoint, stroke in superimposed preeclampsia) uses the printed ratio 3.39 and bounds 2.93 and 3.92. The geometric mean is 3.3890, the rounding-allowed range is 3.3840 to 3.3941, and this overlaps the printed-ratio interval 3.385 to 3.395. The verdict is REPRODUCED_CLEAN.

The overall verdict is REPRODUCED_CLEAN, resting on the maternal-age margins and the two hazard-ratio midpoints. The two Total-column discrepancies are reported as uncounted observations.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the stroke block: the printed onset-row totals on one side, the summed subgroup cells in the middle, and the header N with the reconciling No row on the other side. The mechanism can be stated in terms of the printed values. If each onset total were replaced by its subgroup-cell sum, the stroke Total column would sum to 748,009 + 831 + 4,132 + 2,634 = 755,606, which equals the header N. Under that substitution the printed Total column would reconcile exactly with the header. This is a derived observation about the arithmetic and does not establish which value, the printed total or the cells, was intended by the authors.

Rounding bounds were computed for the printed percentages that accompany the discrepant Total-column counts. Each printed count was given a half-unit interval, and the implied percentage was computed over the header N of 755,606. For the onset-during-pregnancy total of 1,820 the implied percentage is 0.2409, with bounds 0.2408 to 0.2409. This rounds to 0.2, while the printed value is 0.1, so the printed percentage is not explained by rounding of the count. For the onset-before-conception total of 2,030 the implied percentage is 0.2687 (bounds 0.2686 to 0.2687), which rounds to the printed 0.3. For the onset-after-delivery total of 3,763 the implied percentage is 0.4980 (bounds 0.4979 to 0.4981), which rounds to 0.5. Of the three stroke-block onset percentages checked, only the during-pregnancy one is inconsistent with its own count.

The rounding bounds for the two Table 2 checks show that the printed intervals reconcile with the printed ratios within a half-unit rounding interval. These bounds were computed, not asserted. A count-level rounding argument cannot account for the stroke-block differences, because the counts are integers and the differences are in the hundreds to thousands.

Values in this section are classified as follows. Printed values are the counts, percentages and hazard ratios as they appear in the source tables. Derived values are the subgroup-cell sums, the differences, the implied percentages and the geometric means, all computed by the audit. No value was read from a figure image, because the cached source contains no figures in the audited tables.

## Falsification Checks & Alternative Explanations

The counted clean checks were run with the methods quote required for a clean verdict. For the uncounted Total-column observations, Table 1 carries no footnote beyond its caption, and its only missing-data rows are for covariates. No footnote in the source explains the onset-row totals of the CVD blocks.

Alternative explanations were considered. First, the onset-row totals in the stroke block could describe a different population, such as a subset with complete follow-up. The Methods describe a single cohort with censoring at loss of EHR coverage, at a next pregnancy or at five years, and the table does not describe a subset. The subgroup cells, however, reconcile to the header column sizes, so the differences lie in the Total column and not in the subgroup columns. Second, the differences could arise from the exclusion of women with prior CVD (n = 13,411) or with hypertension within 42 days (n = 74,333). These exclusions are described in the Methods as applied to the time-to-event analysis, not to the Table 1 counts, and the printed Table 1 totals are described as the full analysis population. Third, a typesetting error could place the wrong totals in the Total column. The stroke Total column onset values (2,030; 1,820; 3,763) are identical to the heart failure Total column onset values, which reconcile exactly. This is noted as a possible source of the discrepancy but is not established by the audit.

Other discrepancies were seen and are not counted as checks. The Results text gives 38,806 gestational hypertension cases, 11,480 mild preeclampsia cases and 10,857 severe preeclampsia cases, quoted as "a total of 146,534 HDP cases were identified". The Table 1 headers give 38,808, 11,479 and 10,856 for the same groups, and both sets sum to 755,606 with No HDP included. The printed Hypertension (>42 days after delivery) row gives a Total of 32,205, while its six non-dash subgroup cells sum to 32,254, a difference of 49. Its Total percentage of 4.8 does not equal 32,205 divided by 755,606, which is 4.26 percent; the percentage may use a different denominator after the stated exclusions, and the audit did not determine one.

## Limitations & Scope of Verdict

The verdict covers only the printed tables of the cached JATS XML. The supplement, including Supplementary Tables S1 to S4 and Supplementary Figure S1, was not available in the cache, so the ICD code lists, the crude hazard ratios in Table S4 and the cumulative hazard curves could not be checked. The underlying Florida linked data are not public, so the cohort itself could not be re-analysed. The Cox models could not be re-fitted, and only arithmetic identities printed in the tables were recomputed.

The clean verdict covers only the maternal-age block and two hazard-ratio intervals. The stroke and peripheral vascular disease Total-column discrepancies are uncounted observations; the audit does not establish how they arose, whether a corrected table or an erratum exists, or whether any reported hazard ratio is affected. The remaining blocks of Table 1, the crude and adjusted estimates of Table 2 other than the two checked intervals, and all of Table 3 were not recomputed by a checked identity.
