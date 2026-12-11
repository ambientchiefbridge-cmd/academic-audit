# Audit Report: A Randomized Controlled Trial to Evaluate the Effects of Full-Fat and Low-Fat Fermented Dairy Foods on Markers of Cardiometabolic Health in Adults with Overweight or Obesity and Elevated Fasting Triglycerides.

- Work ID: `clin-pmc13571445`
- Track: `clinical-trials`
- DOI: `10.1016/j.cdnut.2026.109516`
- PMCID: `PMC13571445`
- Journal: Current developments in nutrition

## Target Work & Canonical Source Anchors

- `pmc_pmc13571445` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13571445&retmode=xml` (SHA-256: `58a77084f03bd5a7d0b38708333479d5adf6a23ea81d415898b6e7a99976fac2`)
- `ctgov_nct04999462` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04999462` (SHA-256: `50adbc41c0294a1c0a6c19feaf4c3358ab6a889e529acd344df56b25efca86d6`)

The target is a 12-week, three-arm randomized controlled trial (full-fat fermented dairy, low-fat fermented dairy, and control foods) in adults with overweight or obesity and elevated fasting triglycerides. The intention-to-treat population is stated as N = 110 (Table 2 group sizes 37, 37 and 36). The canonical source is the PMC JATS full text, cross-checked against the ClinicalTrials.gov record NCT04999462. The audit scope is limited to the baseline demographics in Table 2 and the statistics printed in the Results text.

## Audited Claims & Verbatim Quotes

The Results text states that the ITT population had a mean (SD) age of 45.7 (13.5) years and BMI of 31.3 (4.28) kg/m 2. Table 2 prints group-level age as 41.4 (14.1), 47.9 (11.3) and 47.9 (14.2) with group sizes 37, 37 and 36. Table 2 prints BMI as 30.6 (4.40), 32.1 (3.99) and 31.2 (4.42). Table 2 prints the sex counts as Male 23 (62.2%), 20 (54.1%) and 16 (44.4%), and Female 14 (37.8%), 17 (45.9%) and 20 (55.6%). Each claim was extracted with `desk.py quote` and the locators are stored in `proof.json`.

## Deterministic Forensic Verification

Four checks were run. Check chk-1 (`table_ratio_and_subgroup`, subgroup weighted-mean conservation) recomputes the pooled age mean and SD from the three group rows. The pooled mean is 45.714 (printed 45.7) and the pooled SD is 13.494 (printed 13.5). Check chk-2 applies the same method to BMI, giving a pooled mean of 31.301 (printed 31.3) and a pooled SD of 4.279 (printed 4.28). Check chk-3 (`grim`) tests whether the full-fat age mean of 41.4 is attainable for n = 37 integer-valued ages. The nearest attainable values are 41.378 and 41.405, and 41.405 rounds to 41.4, so the printed mean is attainable under the stated assumption. Check chk-4 (`contingency`) recomputes the sex-by-group table. Row totals are 37, 37 and 36, summing to 110, and the female percentages recompute to 37.84, 45.95 and 55.56, each rounding to the printed value.

Rounding bounds were computed over the printed-value intervals. The pooled age mean lies between 45.664 and 45.764 and the pooled age SD between 13.436 and 13.553, both consistent with the printed values. The pooled BMI mean lies between 31.251 and 31.351 and the pooled BMI SD between 4.268 and 4.291. No value in this bundle was read off a figure image.

Two reporting items were observed and not counted as defects. The ethnicity rows in Table 2 sum to 109 (18 + 19 for full-fat, 18 + 19 for low-fat, 19 + 16 for control, with control summing to 35 against a printed n of 36), and the percentages are computed on 35 for control. The Results text describes 55 (50.5%) Hispanic/Latino participants, which is consistent with a denominator of 109. This is consistent with one participant without ethnicity data, which the paper does not state explicitly. Separately, the Results text gives P = 0.047 for the full-fat versus control waist circumference effect, while Table 7 prints P = 0.036 for the same comparison. The printed interval (-7.33, -0.81) implies a two-sided p of about 0.013 under a t approximation, which is not the printed value. The decision (significant at 0.05) is the same in all three.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how the pooled mean and SD are rebuilt from the three group rows. Changing one group mean by its rounding half-width moves the pooled mean by at most about 0.05, which is within the printed precision. The sex-by-group check is unaffected by rounding because the counts are integers. The printed values reproduce without adjustment for chk-1, chk-2, chk-3 and chk-4. The waist P-value discrepancy would change only if the Table 7 value were correct and the Results text were a transcription error, or the reverse; neither alternative changes the significance decision.

## Falsification Checks & Alternative Explanations

The methods statement that the overall age and BMI were computed for the ITT population was used as the methods quote for chk-1 through chk-3. The Table 2 sex counts were used for chk-4. Alternative explanations for the ethnicity sum of 109 include one missing ethnicity value and a changed denominator; the paper does not state the cause, so the item is reported without a verdict. The age integer assumption in chk-3 is a stated assumption and was not checked against the protocol. The pooled-SD identity assumes the subgroup SDs are sample SDs, which the check flag `sample_sd` encodes.

## Limitations & Scope of Verdict

The verdict covers only the four deterministic checks listed above, all on baseline demographic values. The outcome tables (Tables 4 to 7) report least-squares geometric means and model-adjusted differences from a mixed model with a baseline covariate. These differences are not recomputable from the printed marginal values, so differences between printed columns were not treated as checks. The primary-outcome registry comparison was not counted as a verified check in this bundle. The results therefore support REPRODUCED_CLEAN for the baseline values only and make no claim about the treatment-effect estimates. Supplementary files were present in the cache but were not used as a source for any check.
