# Audit Report: The impact of chronic migraine: The Chronic Migraine Epidemiology and Outcomes (CaMEO) Study methods and baseline results.

- Work ID: `clin-pmc4430584`
- Track: `clinical-trials`
- DOI: `10.1177/0333102414552532`
- PMCID: `PMC4430584`
- Journal: Cephalalgia : an international journal of headache


## Target Work & Canonical Source Anchors

The target is the 2015 Cephalalgia report of the Chronic Migraine Epidemiology and Outcomes (CaMEO) Study: an Internet-panel study of US adults with episodic migraine (EM, fewer than 15 headache days per month) and chronic migraine (CM, 15 or more), with five longitudinal waves and several cross-sectional modules. The paper reports sampling, attrition and baseline characteristics for 16,789 qualified respondents (EM n = 15,313; CM n = 1,476). The canonical source is the PMC JATS XML below; the ClinicalTrials.gov record for NCT01648530 was cached and is listed for completeness.

- `pmc_pmc4430584` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4430584&retmode=xml` (SHA-256: `f32516ba78457d3e1df7538ae1b279b607b2841f507fa6cd94ce48c2b0c35ac2`)
- `ctgov_nct01648530` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01648530` (SHA-256: `51af2be77da8a1febeb3a7322f16f35181b31b02f1d131be9d51257f7373104b`)

The cached full text contains seven tables and the Abstract, Methods, Results and Discussion sections. The Supplementary Appendix (nonrespondent survey tables) was not retrieved and is not part of this audit.

## Audited Claims & Verbatim Quotes

The audited claims are the printed counts and percentages in Tables 2, 4, 5 and 6, the sample-flow figures in Results and Figure 1 text, and the Discussion and Abstract statements that repeat table values. Each sealed check carries its verbatim source locators. The quotes used for the four findings are:

- Table 2, wave 4 outgo: "14,715 (87.7)" with footnote b, "Percentages in these cells denominated by baseline total ( n = 16,789)".
- Table 2, wave 1, final cleaned (b) column: "16,789 (98.8) 16,789 (98.8)" with the same footnote b.
- Results, CM completers: "CM: n = 323 (22.0%)", denominated against the CM baseline of 1,476 printed in the Table 5 column header.
- Limitations paragraph on wave 4: "Our lower bound total sample is 184 subjects, who represent 2.8% of the 6362 wave 4 respondents."

The verbatim quotes for the passing sets are the Table 2, Table 4, Table 5 and Table 6 cell windows, each bound cell by cell. The Methods sentence "Binary and multinomial outcomes were described using the number and percentage endorsing" and the Table 2 footnote b are used as the methods quotes for the percentage checks.

## Deterministic Forensic Verification

Every printed percentage in the tables and in the text sentences named above was recomputed from its printed count and its printed denominator, and rounded to the printed number of decimals.

Run counts, by script, for this bundle: 97 printed percentages were run. 80 were sealed as rows in eight contingency checks (four of them failing rows and 76 passing rows). 92 reproduced at the printed precision and 4 did not (sealed as findings). One text percentage (3,513 of 16,789 stated as 21.0%) was run but not sealed because its denominator is not stated (see the falsification section). The 17 percentages not sealed are 3,513 (21.0%) and the sixteen income-block percentages in Table 6 (see below). One text-against-table comparison (the MIDAS rate ratio) was examined and is explained by its wording, so it is not sealed. Nine binary odds-ratio rows and their confidence intervals were recomputed from the 2 x 2 counts. No kernel check in the audit tooling reproduces an odds-ratio interval directly, so they are reported here, not sealed.

Sealed checks and verdicts in proof.json:

- Table 2 wave 4 outgo, 14,715 printed as 87.7%: 14,715 / 16,789 = 87.647%, printed 87.7. Finding, tier 3.
- Table 2 wave 1, final cleaned (b) column, 16,789 printed as 98.8%: 16,789 / 16,789 = 100.0%. Finding, tier 2.
- Results text, 323 printed as 22.0% of 1,476: 323 / 1,476 = 21.883%, printed 22.0; Table 5 and the Abstract print 21.9. Finding, tier 3.
- Limitations text, 184 printed as 2.8% of 6,362: 184 / 6,362 = 2.892%, printed 2.8. Finding, tier 3.
- Passing sets: Table 2 (25 percentages), Table 4 (18), Table 5 (15) and Table 6 categorical rows (18).

Checked and not sealed, with reasons:

- Discussion MIDAS sentence. The text says the rate of disability days "was 3.63 times greater for those with CM than for those with EM", and Table 6 prints "Rate ratio 4.63 (4.31-4.98)". "3.63 times greater" can be read literally as an excess of 3.63 over the episodic rate, which is a rate ratio of 1 + 3.63 = 4.63, exactly the value in Table 6. The wording does not say "3.63 times the rate", so the two statements are not shown to conflict.
- Results text, 3,513 completers of all modules stated as 21.0%. On the 16,789 baseline the value is 20.92%. The figure reproduces (20.96%, rounds to 21.0) only if the base is 16,763, the number invited to the Comorbidities module. The paper does not state a base for this sentence, so the result depends on an unstated denominator and is not sealed as a finding.
- Table 6 income blocks. The percentages in the four blocks (individual and household income, EM and CM) reproduce exactly on the sums of their own printed categories: 15,249 (EM individual), 1,471 (CM individual), 15,202 (EM household) and 1,462 (CM household). These sums fall short of the column N by 64, 5, 111 and 14 respondents. The paper does not print a missing-income count or a block total, so the shortfall is listed here as unsealed, and the percentages are reported as reproducing on the block sums.
- Table 6 adjusted odds ratios. The 2 x 2 crude odds ratios and Wald intervals recomputed from the printed counts agree with the printed values to two decimals for female sex (1.52, 1.33 to 1.75), White race (1.41, 1.20 to 1.66), Hispanic ethnicity (0.97, 0.83 to 1.13), obesity (1.34, 1.21 to 1.50), marital status (0.93, 0.84 to 1.04), education (0.63, 0.56 to 0.71), employment (0.66, 0.60 to 0.74), PHQ-9 depression (3.05, 2.74 to 3.40) and generalized anxiety (2.40, 2.16 to 2.67). The printed P values (below 0.001 for most rows, 0.20, 0.69) are consistent with the Wald tests. The covariates of the logistic models are not printed, so these are crude reproductions only.
- Table 6 age row. Using the printed means and SDs with pooled-variance ANOVA gives a mean difference of 0.40 (printed 0.39) and a 95% interval of -0.37 to 1.17 (printed -0.38 to 1.16). The gap is within the rounding of the one-decimal means, so the row is consistent but not discriminating, and it is not sealed.
- Table 6 rate ratios and cumulative odds ratios (household size, MIDAS, headache frequency, income categories). These come from negative binomial and cumulative logistic models whose covariates are not printed, so they cannot be recomputed from the paper.
- Table 4, Month 4 row. The printed total of 2,140 is the number of child responses; the EM plus CM sum is 1,733 unique probands, as footnote d states. The row percentages reproduce on 1,733 and are sealed on that base.
- Sample flow. 80,783 total returns less 10,044 over-quota and 12,110 abandoned gives 58,629 returns; removing the 211 cases counted in Table 2 footnote a gives 58,418 usable returns. The 22,365 non-usable responses in Figure 1 equal 10,044 + 12,110 + 211. The total of 80,783 returns reconciles with 22,365 non-usable responses in Figure 1, and 408,754 (489,537 minus 80,783) is the nonrespondent base used in the Limitations text, which is 2.0% analysed (8,225 of 408,754, which is 2.01%).
- Other text percentages that were run and reproduced at the printed precision: 16.5% (80,783 of 489,537), 11.9% (58,418 of 489,537), 3.4% (16,789 of 489,537), 28.7% (16,789 of 58,418), 21.6% (3,626 of 16,789), 31.4% (5,275 of 16,789), 47.0% (7,888 of 16,789), 91.2% and 8.8% of 16,789, 16.5%, 99.8% (16,763 of 16,789), 83.8% and 16.2% of 19,891, 91.2% and 8.8% of 19,891, and 9.4% (380 of 4,022).
- Leads from the lead script, checked by hand: the Table 2 lead (14,715 at 87.7) is sealed as a finding; the Table 4 subgroup-sum lead (1,536 + 197 = 1,733 against 2,140) is explained by footnote d; the lead on 211 (1.2%) is on the 17,000 base that footnote a states; the Results-text CM lead is sealed as a finding; the remaining leads reproduce on their stated bases.
- Table 2 and the Abstract completers figure (3,513 of 16,789 reproduces only on 16,763) is unsealed for the reason above.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each finding, the printed value was compared with the value that the printed count gives on its stated base, and with the counts that would reproduce the printed value.

- Table 2 wave 4 outgo. On 16,789 the printed 87.7 needs a count between 14,716 and 14,732. The printed count is 14,715, one below that range. On the other bases the paper prints (16,763 invitations) the count gives 87.8. A one-unit change in the count would close the mismatch, and the paper does not say which of the two numbers is correct.
- Table 2 wave 1 final cleaned (b). On the footnote-b base of 16,789, the printed 98.8 needs a count between 16,580 and 16,595, and no such count is printed. The printed value is 16,789 over 17,000 (98.76%), which matches the adjacent wave-specific cell. Footnote b excludes that base for this column, so the mismatch stands.
- Results, CM completers. On 1,476 the printed 22.0 needs 324 or 325. The printed count is 323. Over the CM group of 1,474 the count gives 21.9; over the Table 6 CM income block of 1,471 it gives 22.0, but that block sum is not a stated base for this sentence. The Abstract and Table 5 print 21.9.
- Limitations, lower-bound sample. On 6,362 the printed 2.8% needs a count from 175 to 181. The printed count is 184, and the components given in the same paragraph (173 EM and 11 CM) add to 184, so the count is internally consistent and the percentage is the value that differs. 184 over 6,362 is 2.9%.

None of the four values changes the comparison that the paper highlights, which is that the CM group has more depression, anxiety, disability and lower education and employment than the EM group. The direction of the contrast is the same under either value, and the magnitude in Table 6 is the one that the paper's own means support.

## Falsification Checks & Alternative Explanations

Alternatives considered for each finding, and why each does not clear it:

- Wave 4 outgo (87.7). The printed base (footnote b) is the baseline total, which the paper states explicitly. The alternative base of 16,763 gives 87.8, so it does not reproduce the printed value. A one-unit transcription difference in the count would explain the printed value.
- Wave 1 final cleaned (b) (98.8). Footnote b states the base for this column. Footnote a describes the wave 1 flow from 17,000 returns to 16,789 respondents and explains where 98.8 comes from, but it does not restate the base of this column. Two readings remain: the column was meant to be denominated by 17,000 in wave 1, or the cell repeats the adjacent wave-specific cell. Neither reading is a stated part of this column, so the finding is kept. The finding does not change the wave-1 count of 16,789, which the text and Table 4 repeat.
- CM completers (22.0). Table 5 (21.9) and the Abstract (21.9) agree with the count over 1,476. The 1,474 and 1,471 denominators were tested and are not the stated base for this sentence.
- Lower-bound sample (2.8). The base of 6,362 is stated in the sentence. The components 173 and 11 and their percentages (2.9% and 2.7%) agree with their own bases, so the error is in the combined percentage, not in the components.
- MIDAS sentence (3.63 against 4.63). This one is cleared. "3.63 times greater" can be read literally as an excess of 3.63 over the episodic rate, which is a rate ratio of 1 + 3.63 = 4.63, exactly the value in Table 6, and the printed means (60.5 / 13.1 = 4.62) agree with that ratio.

Alternatives considered for the passing sets: an unstated denominator would have made the percentages non-reproducible, and every passing percentage reproduces on a printed base or on the footnote-d base. The passing checks do not rule out an error in a base that the paper does not print, such as a missing-data denominator for an item that the Methods do not describe.

## Limitations & Scope of Verdict

The verdict covers the printed tables and the sentences in the text that restate them. It does not cover the Supplementary Appendix, which was not retrieved, or the underlying respondent data, which are not public. It does not test the regression-based estimates (negative binomial rate ratios, cumulative logistic odds ratios), the adjusted logistic models, or the nonresponse analysis, because the covariates and the nonrespondent tables are not printed in the paper.

The finding count is four, one at tier 2 and three at tier 3, and none described as affecting the headline comparison. The verdict is a statement about arithmetic conservation of printed values against their printed bases. It is not a judgement on the study's design, sampling, or conclusions. The sample was recruited from a quota-sampled Internet panel with a low response rate, as the paper itself states, and the findings here do not bear on that generalisability question.

The dependent checks on income blocks and the unsealed Abstract count (3,513 of 16,789) rest on denominators the paper does not print. Those results are reported above and would change only if the paper states a base for them.
