# Audit Report: Optimal dietary patterns for healthy aging.

- Work ID: `nutr-pmc12092270`
- Track: `nutrition-epi`
- DOI: `10.1038/s41591-025-03570-5`
- PMCID: `PMC12092270`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc12092270` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12092270&retmode=xml` (SHA-256: `83e7eb86aa04b7cc8e7b31d40075d88ebc0a9f041ef86719874d9616c00799a6`)

The paper is a prospective analysis of the Nurses' Health Study (women) and the Health Professionals Follow-Up Study (men), 1986 to 2016. Dietary patterns were averaged over 1986 to 2010 and healthy aging was assessed in 2016. Of 105,015 participants, 9,771 (9.3%) met the healthy-aging definition (70,091 women and 34,924 men). The main association is a logistic model of healthy aging by quintile of eight dietary patterns, with subgroup interaction P values for sex, BMI, activity, smoking, socioeconomic status (SES) and ancestry. Table 1 is the only printed table in the cached text and gives the lowest and highest quintile for four dietary scores. Figure 2 to Figure 5, the Extended Data tables and the Extended Data Figure are not printed in the cached text. The linked code repository (GitHub, DrTessier/diets_healthyaging) was not downloaded.

Precheck found no retraction, expression of concern or PubPeer scrutiny flags. The leads tool reported two count/percentage pairs (NHS 7,602 of 70,091 and HPFS 2,169 of 34,924, printed as 10.8% and 6.2%) against the pooled denominator; both reproduce on their cohort denominators, so they are not findings.

## Audited Claims & Verbatim Quotes

The audit tested the following printed claims:

1. The pooled and cohort healthy-aging counts and percentages (9,771 of 105,015; 7,602 of 70,091).
2. The subgroup P interaction values for the SES by dietary-score terms, printed in the Results and again in the Figure 5 legend.
3. The upper ends of the P interaction ranges that the Results give for sex, smoking, BMI and physical activity, against the values in the Figure 5 legend.
4. The abstract's description of the population as 66% women.

The verbatim locators for each check are stored in `proof.json`. The enrollment arithmetic (121,700 plus 51,525 recruited, less the four printed exclusions, gives 105,015 with a derived total of 173,225) was computed but not sealed, because 173,225 is not printed in the paper and the flow check needs a printed total. The SES values are quoted from the Results sentence "A significant interaction between SES and rEDIH ( P interaction = 0.013)" and from the Figure 5 legend sentence "For SES, rEDIH P = 0.019". The abstract locator is the sentence with "9,771 (9.3%) of 105,015 participants (66% women".

## Deterministic Forensic Verification

Sealed checks: 9 (counted from the `checks` list after the final seal).

- Cohort share, NHS (`contingency`): REPRODUCED_CLEAN. 7,602 / 70,091 = 10.85%, printed 10.8%.
- Pooled share (`contingency`): REPRODUCED_CLEAN. 9,771 / 105,015 = 9.30%, printed 9.3%.
- SES by rEDIH P interaction, text 0.013 against legend 0.019 (`claim_consistency`, mode `matched`): CLAIM_CONSISTENCY_MISMATCH. The gap is 0.006, against a combined half-unit tolerance of 0.001.
- SES by rEDIP P interaction, text 0.017 against legend 0.023 (`claim_consistency`, mode `matched`): CLAIM_CONSISTENCY_MISMATCH. The gap is 0.006.
- Largest P interaction in the text against the largest in the Figure 5 legend (`claim_consistency`, mode `matched`), four checks, each CLAIM_CONSISTENCY_MISMATCH: sex 0.0226 against 0.022 (AHEI), smoking 0.047 against 0.010 (aMED), BMI 0.042 against 0.024 (MIND), and physical activity 0.038 against 0.023 (rEDIP). The gaps are 0.0006, 0.037, 0.018 and 0.015 (derived). The sex gap is just outside the rounding tolerance of 0.00055 and is classed as tier 3.
- Abstract share of women, 66% against 70,091 of 105,015 (`contingency`): CONTINGENCY_MARGIN_IMPOSSIBILITY. The exact share is 66.74%, which rounds to 67%, not 66%.

Table 1 arithmetic: the four printed ancestry categories sum to between 99.9 and 100.1 in all sixteen score-and-quintile columns (derived), which is within the rounding of one decimal, so these rows reproduce and were not sealed as checks. Each quintile column has 21,003 participants, and five of them sum to 105,015 (derived).

Precheck reported `nhst_scanned=0` and `spinbot_tells=0`. The cached tables carry no p-value, F or t statistic, so no `nhst` or `regression_consistency` check was possible.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No other printed quantity in the paper gives 0.013 or 0.017 for these interactions. The gap is 0.006 in each case (derived). All six interaction comparisons differ between text and legend, and every value is below 0.05 in both places, so the significance statements in the Results hold under either set of values. One set may come from an earlier run of the models; the paper does not say so.

For the abstract share, a printed 66 requires a count between 68,785 and 69,834 over 105,015 (derived), while the printed Results count is 70,091. The paper gives no other women count, so no printed quantity explains the one-unit gap.

The NHS and pooled percentages reproduce, so the cohort denominators used in the text are consistent with the printed counts.

## Falsification Checks & Alternative Explanations

- Subgroup model. The Results and the Figure 5 legend both refer to the same Figure 5 subgroup models in the pooled cohorts, with the same adjustment set and the same two-sided test. No other model is identified in the text, so a different model cannot be assigned to one of the two values.
- Rounding. The SES gap is six times the combined half-unit tolerance at three decimals, so rounding does not account for it.
- Range maximum. A significant pattern left out of the legend could carry the larger text value. The published Figure 5 image was viewed for its significance markers only. Every pattern with a single asterisk for sex, BMI, physical activity or smoking has its P value in the legend, and the remaining significant patterns are marked <0.0001. The legend maximum is therefore the figure's maximum.
- Denominator. The 66% share uses the full pooled population; no subset or missing-data denominator is printed for it. The methods say that missing covariates were replaced with the cohort median, so covariate missingness does not reduce the analysed population.
- Abstract rounding. The one-unit difference is the only percentage discrepancy found. It is a descriptive figure and does not enter any result.

Not sealed, with the reason for each:

- The Discussion gives 84% greater odds for AHEI, while the Results and the first Discussion paragraph give 86% (odds ratio 1.86). Both describe the same highest-versus-lowest comparison, but the 84% sentence does not name a model or adjustment, so it cannot be set against 86% as the same quantity. The same sentence gives 62% for aMED, while Figure 2 prints 1.70 for aMED, which suggests that the sentence refers to a different model.
- Viewed on the publisher page, Figure 2 prints rEDIP odds ratios of 1.14 (1.09 to 1.21) for cognitive health, 1.34 (1.27 to 1.42) for mental health and 1.29 (1.22 to 1.37) for reaching 70, below the lower ends of 1.22, 1.37 and 1.33 that the Results text gives for hPDI as the weakest pattern. These figure values are image-only and absent from the cached text, so no source locator can bind them and no check is sealed.
- The odds ratios from 1.45 to 1.86 (Figure 2 and Extended Data Table 3), the per-unit odds ratios, the absolute risks of 8.4% to 12.4%, the UPF odds ratio (32%, 95% CI 27 to 37%) and the 75-year odds ratio of 2.24 all depend on Extended Data tables or figures that are not in the cached text. They are listed as untested or inconclusive.
- The Table 1 quintile means and percentages give only the lowest and highest quintile for each score, so no pooled average exists against which a conservation test could run.
- Other figure values are image-only and were not tested.

## Limitations & Scope of Verdict

This verdict covers the printed text, Table 1 and the Figure 5 legend of the cached JATS XML. The figure images, the Extended Data tables and the Extended Data Figure are not in the cached text, and no sealed value comes from them. The code and data repository linked from the paper was not downloaded, so no model was refitted. Figures 2 and 5 were viewed on the publisher page only for the two purposes stated above. The six interaction P values are text-against-legend discrepancies; the audit cannot say which printed value is correct. The 66% share is a one-unit rounding discrepancy. The two healthy-aging percentage checks are passes that confirm internal arithmetic but do not test the estimates. The overall verdict is limited to the sealed checks and does not extend to the odds ratios, which were not tested.
