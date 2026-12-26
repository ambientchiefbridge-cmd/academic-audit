# Audit Report: Abdominal visceral and subcutaneous adipose tissue associations with postmenopausal breast cancer incidence.

- Work ID: `nutr-pmc11879126`
- Track: `nutrition-epi`
- DOI: `10.1093/jncics/pkaf007`
- PMCID: `PMC11879126`
- Journal: JNCI cancer spectrum

## Target Work & Canonical Source Anchors

- `pmc_pmc11879126` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11879126&retmode=xml` (SHA-256 recorded in `source_snapshot.json`). The article body, Table 1 and Table 2 were parsed from this cached JATS file. Figure 1 and Figure 2 are image files and were not read numerically. The supplementary tables (Tables S1 to S3) were not retrieved, so every number that appears only there is not tested.
- `ctgov_nct00000611` (`clinicaltrials_json`): the record for the parent Women's Health Initiative study. It was not compared as a registry entry, because it describes the parent trial and not a pre-specified analysis of this cohort.

The study is a prospective cohort of 9,950 postmenopausal women with DXA-measured visceral (VAT) and subcutaneous (SAT) abdominal adipose tissue, followed for breast cancer incidence with competing-risks sub-hazard ratios (SHR). The paper reports 738 breast cancer case patients (593 invasive, 145 in situ). Baseline descriptive statistics are given by VAT quartile in Table 1, and time-dependent stratified SHRs are given in Table 2.

## Audited Claims & Verbatim Quotes

The audited claims are (1) every printed count with a printed percentage in Table 1, (2) the overall mean age and BMI stated in the abstract against the Table 1 quartile means, (3) the participant counts in the abstract, Methods and Results, (4) every printed SHR and 95% CI in Table 2, and (5) the quartile 4 VAT SHR stated in the Results text.

Three printed values fail a deterministic check. The first is the African American/Black row of Table 1, which reads "African American/Black 224 (9.01%) 362 (14.55%) 429 (17.24%) 429 (17.24%)". The second is the tumor-subtype ER+ column of Table 2, which reads "SAT, 100 cm 2 1.17 (1.02 to 1.13)". The Results text reads "quartile 4 of VAT was associated with the greatest increase in BCa risk overall (SHR = 2.21, 95% CI = 1.69 to 2.65)". This interval is not centered on its estimate and is the third failing check.

Participant counts reconcile across the paper. The Methods state 11,405 women with DXA scans, minus 579 without valid baseline scans, 145 with prevalent cancer data missing and 731 with a prestudy cancer, which gives 9,950 (derived by subtraction). The Table 1 quartile sizes are 2,487, 2,488, 2,488 and 2,487, which sum to 9,950 (derived). The outcome counts in the Results (738 + 1,280 + 3,384 + 4,548) sum to 9,950 (derived), and 593 + 145 = 738 (derived).

## Deterministic Forensic Verification

Fifty-eight checks were sealed, and the verification step reports 55 that reproduced cleanly and 3 that failed. The failing checks are the Table 1 African American/Black row (contingency, `CONTINGENCY_MARGIN_IMPOSSIBILITY`), the Table 2 ER+ SAT cell (`table_ratio_and_subgroup` log-ratio midpoint, `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`), and the quartile 4 VAT SHR in the Results text (the same mode and verdict).

Table 1 was tested by block. Every printed count with a printed percentage was run through the contingency kernel as a percentage check against the printed column size (N = 2,487, 2,488, 2,488, 2,487). The breast cancer case row used its printed total of 738 as denominator. Sixty-two printed rows with 246 percentage cells were run. Sixty-one rows reproduce to the printed two decimals, and one row (African American/Black) has one cell that does not. The three rows with redacted cells (Asian or Pacific Islander, underweight, and menopause age unknown with hysterectomy at age 50 or older) carry no printed percentage and were not tested. Continuous rows (means with SDs) were not tested because the paper prints no overall value for them, except for age and BMI in the text.

Table 2 was tested cell by cell. Each of the 36 printed SHRs with 95% CIs was run through the log-ratio midpoint kernel and sealed as its own check. Thirty-five reproduce, meaning the point estimate lies inside its interval and sits at the log-scale midpoint of the bounds to the printed precision. One cell fails (ER+ SAT). Rows run and sealed: 62 Table 1 rows (246 percentage cells) in 19 checks, all 62 rows sealed; 36 Table 2 intervals, all 36 sealed; 3 text claims sealed (mean age 63.3, the quartile 4 VAT/SAT SHR 1.49, and the quartile 4 VAT SHR 2.21); 1 text claim left unsealed (mean BMI 28.20).

The weighted mean of age, using the four quartile means and sizes, gives 63.248 (derived), against the abstract value of 63.3. The gap of 0.052 lies inside the allowed 2 x half-unit band of 0.10, and the pooled SD range of 7.322 to 7.426 contains the printed 7.4 (derived). This check is sealed as reproduced. The BMI check gives 28.205 (derived) against the printed 28.20, which is inside tolerance, but it is not sealed; see the falsification section.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The African American/Black Q4 cell is printed as 17.24%. With the printed Q4 column size of 2,487, the count 429 gives 17.2497% (derived), which rounds to 17.25%. No integer count gives 17.24% at that denominator: 428 gives 17.21% and 429 gives 17.25%. The printed percentage reproduces exactly from 429 / 2,488 = 17.2428% (derived), which is the Q3 column size. The Q4 count and percentage are identical to the Q3 cell. The miss is 0.0097 percentage points, about 1.9 times the 0.005 half-unit rounding bound. The Q1 to Q3 cells of the same row reproduce, and the block has no printed row total because race is multi-select, so no block-sum denominator applies. The effect on any analysis is not shown in the paper, because the race strata of Table 2 use different counts.

The ER+ SAT cell is printed as SHR 1.17 with a 95% CI of 1.02 to 1.13. The printed point estimate lies outside its own interval. The kernel's log-scale midpoint of the bounds is 1.074 (derived), and the asymmetry test gives z = 3.29 (derived). The printed bounds are identical to the printed VAT/SAT row for the same ER+ stratum (1.07, 1.02 to 1.13). The cell therefore appears to carry a transcription or copying error, but the paper does not show which of the two values is correct. When the kernel is rerun with asymmetric intervals allowed, containment still fails, so no interval method resolves the cell.

## Falsification Checks & Alternative Explanations

The quartile 4 VAT SHR of 2.21 (95% CI 1.69 to 2.65) in the Results is sealed as a finding: the log-scale midpoint of the bounds is 2.116 (derived), and the asymmetry z is 0.378 (derived). With the printed lower bound, an estimate of 2.21 would need an upper bound near 2.89 (derived). The check would clear only if an asymmetric interval method were used, and the paper names none. The other 35 printed ratio intervals in Table 2 are symmetric on the log scale within rounding, which suggests a Wald-type interval was used throughout, but that is an inference and not a statement in the paper. The headline statement that quartile 4 is more than twice the reference (">2 fold") holds for either value, 2.21 or 2.12 (derived). The statistical significance of the estimate is also unchanged.

The BMI weighted mean (28.20, printed) reproduces inside tolerance, but the BMI categories do not close against N. Table 1 leaves 103 counts unassigned across the quartiles (derived). The footnote prints 75 women in the underweight group, which leaves 28 counts unassigned to any printed category (derived). Table 2 prints 3,184 women in the obese stratum, which fits only if two of those 28 sit in the redacted quartile 1 obese cells and 26 have no printed BMI category. The paper does not state the number of women with missing BMI, and the quartile sizes used in the mean may not be the BMI-observed counts. The comparison is therefore inconclusive and is not sealed.

Several Table 1 blocks leave a shortfall against column size. Where the paper prints a missing count for the same variable, the shortfall matches it exactly: education 64 (printed 64), income 734 (printed 734), smoking 132 (printed 132), alcohol 82 (printed 82), age at menarche 38 (printed 38), hormone therapy 5 (printed 5), months of breastfeeding 134 (printed 134), and the menopause block, where the redacted row would have to total one woman, in quartile 2, to close the 991 printed missing count (derived: 548 + 442 + 1 = 991). These shortfalls are explained and are not findings.

Other shortfalls are not explained by the printed text and are not sealed. Age at first birth has a shortfall of 2,032 (derived). The printed missing count is 960, and the two no-birth rows (never pregnant, 849; no live births, 245) sum to 1,094 (derived). The sum 960 + 1,094 = 2,054 exceeds 2,032 by 22. Whether women with no births are counted in the missing count is not stated, so the 22-count discrepancy depends on an unstated coding rule. The number of live births block is short by 60 (derived), and the paper prints no missing count for it. The breastfed-any-children block is short by 119 (derived), with no printed missing count. The categories "never breastfed" (1,138, 1,137, 1,059, 1,051) and "No" (1,137, 1,133, 1,053, 1,046) differ by 1, 4, 6 and 5 in quartiles 1 to 4 (derived), and the months categories differ from the Yes rows. Whether these variables describe the same women with the same missingness is not stated, so they are not compared as a deterministic check.

The text states that the hormone-therapy never users in the Table S3 sensitivity analysis number 3,173, while the Never row of Table 1 sums to 4,721 (derived). The supplement may define never use over follow-up or by another rule, so the two counts are not compared as one quantity and are not sealed.

The race rows and the family-history rows are multi-select, so they are not partitions and were tested for percentages only. The Asian or Pacific Islander, underweight and hysterectomy rows are redacted, so they were not tested.

The model-based results were not tested. The sub-hazard ratios given in the text (for example VAT 1.36 and 1.31 after BMI adjustment, and the 36% and 19% increases) are not printed in Table 1 or Table 2 and rest on Figure 2 or on supplementary tables that were not retrieved. The abstract's Q4 VAT/SAT SHR of 1.49 (1.18 to 1.87) is symmetric on the log scale (derived midpoint 1.486), passes, and is sealed.

## Limitations & Scope of Verdict

The verdict covers only what is printed in the cached JATS text of Tables 1 and 2 and the text statements listed above. Figure 1 and Figure 2 were not read numerically, and the supplementary tables were not retrieved. The continuous descriptive rows were not tested beyond the age and BMI overall values. The three sealed findings are small arithmetic misses. The African American/Black percentage is off by 0.01 points, the ER+ SAT cell has a point estimate outside its interval, and the quartile 4 VAT estimate is off-center for its interval. None changes the main results, which are the overall VAT, SAT and VAT/SAT estimates and the quartile associations. The unsealed items (the BMI missing-data count, and the first-birth, live-birth and breastfeeding shortfalls) need the authors' coding rules or the supplement before any deterministic verdict is possible.
