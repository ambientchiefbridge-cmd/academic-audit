# Audit Report: Changes in body composition over 8 years in a randomized trial of a lifestyle intervention: the look AHEAD study.

- Work ID: `clin-pmc4707962`
- Track: `clinical-trials`
- DOI: `10.1002/oby.21005`
- PMCID: `PMC4707962`
- Journal: Obesity (Silver Spring, Md.)

## Target Work & Canonical Source Anchors

- `pmc_pmc4707962` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4707962&retmode=xml` (SHA-256: `b6827eb6ab7a2609eb6800dcd35eed3c227742b9cbd84a376e252e5ff919508e`)
- `ctgov_nct00017953` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT00017953` (SHA-256: `f1371a87a33e002b7eca80f4db8d1a2f4c78234424b5c4609e3533394fc03b45`)

The paper reports a DXA body-composition substudy of the Look AHEAD randomized trial in adults with type 2 diabetes. A total of 1161 participants were scanned at baseline, and 1019 of them (513 in the comparison group and 506 in the intervention group) had at least one follow-up scan. Results are reported at baseline and at years 1, 4 and 8 for weight, fat mass (FM) and lean mass (LM). Table 1 gives baseline characteristics for the two arms. Figures 1 to 3 are image files; their contents were not read and no figure value is used in any sealed check.

The ClinicalTrials.gov record is listed as a source anchor in the snapshot. No registry comparison was run for this bundle, because the outcomes and time points relevant to the checks are all in the publication itself.

## Audited Claims & Verbatim Quotes

The audited claims are the sample sizes in the analysis paragraph and in Table 1, the baseline race and ethnicity counts and printed percentages in Table 1, the year-1 and year-8 weight and body-composition changes printed in the abstract and repeated in the Results text, and the baseline percent LM and percent FM values in the Results text. Verbatim source passages are stored in each check's `source_locator` and `additional_locators` in `proof.json`, extracted from the cached JATS XML.

The printed values used are these. Table 1 lists 513 comparison and 506 intervention participants. Its race and ethnicity counts for the comparison arm are 72, 4, 9, 373, 40 and 15, and for the intervention arm 62, 1, 12, 378, 38 and 15, with printed percentages that are given to zero or one decimal place. The analysis paragraph prints 1161 scanned and 1019 (88%) analysed. The abstract prints 4.0 ± 0.4 and 2.3 ± 0.4 kg for year-8 weight loss in the intervention and comparison arms, 5.6 ± 0.2 kg for year-1 fat loss and 2.3 ± 0.1 kg for year-1 lean mass loss in the intervention arm. The Results text prints the same weight-loss values, 5.6 ± 0.2 and 2.3 ± 0.2 kg for year-1 fat and lean mass loss, and 2.2 ± 0.2 kg for comparison-arm lean mass loss to year 8.

## Deterministic Forensic Verification

Eight checks were sealed, all with verdict REPRODUCED_CLEAN. Two are contingency checks and are counted as substantive: check chk-1 covers the six race and ethnicity rows in both arms, which is twelve printed cells whose column totals (513 and 506) match exactly and whose printed percentages all reproduce at the printed decimals. Check chk-2 covers the printed 1019 (88%) of 1161, which reproduces. The other six are matched-value checks that compare printed values across locations: chk-3 and chk-4 compare the 513 and 506 group sizes in the analysis paragraph with Table 1, and chk-5 to chk-8 compare the abstract with the Results text for year-8 weight loss in both arms and for year-1 fat and lean mass loss. All eight passed the kernel with no anomalies.

Rows checked by hand and not sealed: the gender row gives 42.9% and 39.7% for the two arms. These reproduce from derived counts of 220 of 513 and 201 of 506, but no counts are printed, and grim-type checks at n of 10 or more with one decimal are not substantive. The Table 1 p values for the seven continuous rows were recomputed under both Welch and pooled t tests. The test is not named in the paper. Every printed p value lies inside the range obtained from the rounding bounds of the printed means and SDs. For example, age has a printed p of 0.48 with a nominal Welch p of 0.485 and a rounding-bound range of 0.35 to 0.64. The gender p of 0.31 matches an uncorrected Pearson chi-square on the derived counts (0.305), but the Yates-corrected value (0.336) does not, and the test is not named, so this is listed rather than sealed.

Discrepancies found and not sealed, with the reason for each:

1. Lean-mass rate. The Results text prints comparison-arm lean mass loss of 2.2 ± 0.2 kg over baseline to year 8 and also 0.23 kg per year. Two point two kilograms over eight years is 0.275 kg per year, and the rounding bounds of 2.15 to 2.25 kg give 0.269 to 0.281 kg per year. A rate of 0.23 would need about 9.6 years. No kernel mode tests a rate against a total over a printed duration, so this is not sealed.
2. Percent pairs. The Results text prints baseline percent LM and percent FM by sex and arm. If percent FM is the complement of percent LM, as the text's word "complementary" indicates, each pair should total 100 within rounding. The printed pairs total 100.1 for intervention males (inside rounding), 99.5 for comparison males (rounding bounds 99.4 to 99.6), 95.6 for intervention females and 94.6 for comparison females. The Methods print "%LM = 100 x LM/(LM + FM)" as an example of the percent scale. If percent FM uses the same denominator, each pair must total 100, so the comparison-male and both female pairs would not hold as printed. The paper does not print the formula for percent FM itself, and no kernel mode tests percent sums, so these are not sealed.
3. Year-1 percent LM statement. The text says percent LM in the comparison arm "did not change" during year 1. The printed values are 64.5 at baseline and 62.5 at year 1 for comparison males, and 49.2 at baseline and 54.1 at year 1 for comparison females. A qualitative statement against printed numbers has no kernel check, so it is listed only.
4. Year-1 lean mass SE. The abstract prints 2.3 ± 0.1 kg and the Results text prints 2.3 ± 0.2 kg for intervention lean mass loss at year 1. The values agree. The matched mode does not compare standard errors, so the SE difference is recorded here only.
5. Comparison-arm lean mass in the abstract. The abstract prints 2.1 ± 0.17 kg and the Results text prints 2.2 ± 0.2 kg. The gap of 0.1 kg equals the sum of the two half-unit rounding tolerances, so the matched check does not flag it. The abstract figure does not state its time point or adjustment, so it is not sealed.
6. Year-1 sex-specific weight loss. The Results text prints 9.4 kg for males and 7.0 kg for females in the intervention arm, and 7.9 kg overall. Weighting by baseline sex counts (201 and 305) gives 7.95, and weighting by the printed female year-1 count of 299 and a derived male count of about 199 gives 7.96. The overall value has no printed n, the models are adjusted with generalized estimating equations, and missing data are disclosed, so the comparison is inconclusive.

Consistency checks that passed by hand: the year-1 and year-8 female retention figures (96% and 98%) reproduce from derived denominators of 293 and 305 with counts of 282 and 299 (96.2% and 98.0%). Year-8 retention derived from the printed sex-specific percentages is about 83%, which supports the Discussion statement of more than 80% follow-up. The 805 completers equal 79.0% of 1019, which is consistent because completers are a subset of year-8 participants.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the race block, each printed percentage fixes its count to a narrow window. At the printed decimal, the printed 12.3% for a group of 506 permits only the count 62 (a window of 61.98 to 62.49), so a count of 61 or 63 would have printed 12.1% or 12.5%. The printed 72.7% for a group of 513 permits only the count 373 (a window of 372.69 to 373.21). The comparison of 1019 with 1161 is sensitive in a similar way: 88% holds for any denominator from 1152 to 1164, and the printed 1161 sits inside that window, so the check is not sensitive to a small change in the denominator.

For the matched checks, the kernel tolerance is the sum of the two half-units of the printed decimals. Integer sample sizes therefore have zero tolerance, and the abstract and Results values for year-8 and year-1 changes have a tolerance of 0.1 kg. Under this tolerance the comparison-arm lean mass pair (2.1 and 2.2) is consistent, but only through the tolerance rule, because no single exact value prints as both 2.1 and 2.2 at one decimal.

For the unsealed items, the values that would reconcile them are stated as counterfactuals only. A lean-mass rate of 0.23 kg per year would require a period of about 9.6 years instead of 8. The comparison-arm female pair (49.2 and 45.4) would total 100 if percent FM were 50.8. None of these changes is in the paper, so none is treated as a finding.

## Falsification Checks & Alternative Explanations

The methods quote used for every sealed check is the printed statement that analyses used SAS version 9.2 with a significance level of P < 0.05. The sealed checks are arithmetic and comparison checks that do not depend on the model. No check depends on the adjusted models, which cannot be recomputed here because no data were retrieved.

For the race block, the alternative that categories are multi-select was considered. The printed counts sum exactly to the group sizes for both arms, which supports a single-select partition, so the alternative was not used to explain any shortfall, and none was found. For the 1019 of 1161 check, the alternative that the denominator is a different scan count was considered. The printed 1161 is the scan count stated in the same paragraph, so no other denominator is needed.

For the unsealed percent pairs, the main alternative is that percent FM is computed as 100 times FM divided by body weight rather than as a complement of percent LM. That alternative would explain totals below 100, but the paper does not print the percent FM formula. The Methods give the percent LM formula with LM + FM as its denominator, and the text describes the changes as complementary, both of which point to a shared denominator. The percent pairs are therefore recorded as unresolved rather than explained. For the lean-mass rate, the alternative that the rate uses a different follow-up period is not supported by any printed period other than eight years.

For the abstract and Results values, the alternative that the abstract uses a model-based estimate and the Results text uses raw means was considered. Neither is labelled in the paper, so the matched checks compare printed values only and do not establish the same adjustment. For the Table 1 p values, the Welch, pooled t and rounding-bound alternatives all fall inside the printed values' range, so no alternative test is needed to explain them.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN applies to the eight sealed checks only. Two contingency checks are counted as substantive, and the six matched checks confirm that printed sample sizes and abstract values agree with the Results text. Several arithmetic discrepancies were found by hand and are listed above as unsealed, because no verifier mode can test a rate against a total over a duration, a set of percent sums, or a qualitative statement against printed numbers. The reader should weigh these items directly.

The figures were not read. Figure 1 is a flow chart, and Figures 2 and 3 show change values by arm and sex. Any value that appears only in a figure is outside the scope of this bundle. The registry record was not compared with the publication. No supplementary material was present in the cached source. The adjusted generalized estimating equation models cannot be reproduced without the participant data, and no data were retrieved.

Rows run: the race block (6 rows by 2 arms, 12 cells and both column totals), the 1019 of 1161 analysis count, the two analysis sample sizes, the four abstract and Results value pairs, the gender row, the seven continuous p values, the gender chi-square, and the four baseline percent pairs. Rows sealed: 8 (chk-1 to chk-8). Rows listed as unsealed: the lean-mass rate, the percent pairs, the year-1 percent LM statement, the year-1 lean mass SE, the comparison-arm lean mass abstract value, the sex-specific year-1 weight loss, and the gender row. All numbers in this report were computed from the printed values in the source.
