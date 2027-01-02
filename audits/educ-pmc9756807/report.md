# Audit Report: The influence of social support on the physical exercise behavior of college students: The mediating role of self-efficacy

- Work ID: `educ-pmc9756807`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2022.1037518`
- PMCID: `PMC9756807`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc9756807` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9756807&retmode=xml` (SHA-256: `9833f8232d7ae8e689ccf09412b569d801e517e09eb6f08856cc1bc5ddbb5eb2`)

The study is a cross-sectional survey of college students at six universities in Hohhot, Inner Mongolia, with a published date of 2022-01-01 in the source record. The analysis is a structural equation model fitted in Amos 26.0 to 1,440 valid questionnaires. The text reports 46% male and 54% female respondents. The model contains three exogenous support factors (peer, school and family support), one mediator (self-efficacy) and one outcome (physical exercise behavior). The audited source is the PMC full-text XML. The Figure 1 image was not retrieved, and no supplementary file is listed in the source record.

Sample flow as printed: 1,500 questionnaires were distributed (six schools, 250 each), and 1,440 valid questionnaires were collected. In stage one, 145 students were surveyed, 10 questionnaires were excluded, and 135 valid questionnaires were used for reliability and validity tests. The text does not state how the 60 questionnaires between 1,500 and 1,440 were handled.

## Audited Claims & Verbatim Quotes

The ranked total effects in the results and in the abstract are the central numeric claims. The results paragraph reads:

> school support (0.214 × 0.252 + 0.39 = 0.444) > peer support (0.312) > family support (0.576 × 0.252 = 0.145)

The same paragraph states the method and the peer-support route:

> (3) Peer support has a direct impact on physical exercise behavior ( H1 is supported). The total effect is calculated by summing up the direct and indirect effects

Table 5 prints the standardized path coefficients, with S.E., C.R. (critical ratio) and p. The five supported paths are, in the printed order: U1 ← U4 at 0.476, U5 ← U2 at 0.430, U5 ← U3 at 0.501, U5 ← U1 at 0.371 and U1 ← U3 at 0.186. The text says family support acts only through self-efficacy, and says five of the seven hypotheses are valid. The table label "UI ← U4" is read as U1 ← U4.

Table 4 prints CMIN/DF 2.876 and RMSEA 0.079 for the modified model, with GFI 0.910, AGFI 0.903, NFI 0.901, CFI 0.908 and IFI 0.909. The text states N = 1,440 for the model estimation.

## Deterministic Forensic Verification

Eleven checks were sealed. Five are signed-statistic checks on the Table 5 rows, and all five pass. Six are failures: five compare a total or path value in the results text with the Table 5 path it corresponds to, and one compares the Table 4 RMSEA with the printed CMIN/DF and sample size.

Table 5 rows (5 run, 5 passed, 5 sealed). For each row, the printed estimate divided by its S.E. falls inside the range allowed by half a unit of each printed value, and that range contains the printed C.R. Derived ratios are 7.104, 4.135, 5.964, 4.033 and 3.382. The two-sided p implied by C.R. 3.376 is 0.00074 (derived), just below the printed threshold of 0.001 and the row closest to it.

Text against Table 5 (5 run, 5 failed, 5 sealed). The check compares each text value with the Table 5 path it matches, using the two values' printed decimals. Gaps: peer total 0.312 vs path 0.430 (0.118); school direct term 0.39 vs path 0.501 (0.111); family factor 0.576 vs path 0.476 (0.100); self-efficacy factor 0.252 vs path 0.371 (0.119); school factor 0.214 vs path 0.186 (0.028). Each gap is far above the tolerance of one half unit on each side (0.001, or 0.0055 for the two-decimal 0.39).

Derived totals from Table 5 (derived): school support 0.501 + 0.186 × 0.371 = 0.570, family support 0.476 × 0.371 = 0.177, and peer support 0.430, because no indirect route is named for peer support. The printed totals are 0.444, 0.145 and 0.312. The ranking school, peer, family is the same under both sets of values.

RMSEA (1 run, failed, 1 sealed). With N = 1,440 and CMIN/DF 2.876, the recomputed RMSEA is 0.0361 with N - 1 and 0.0361 with N (derived), against the printed 0.079. The kernel was run with chi-square set to 2.876 and df set to 1; runs with df 50 and df 100 return the same value, because RMSEA depends only on the ratio and N.

Not sealed, with reasons. Table 2: squared loadings for all 16 items reproduce to three decimals. AVE and composite reliability for five constructs reproduce within the rounding bounds of the printed loadings (U2 AVE 0.613 against a point value of 0.6125, range 0.6117 to 0.6133; U2 composite reliability 0.825 against 0.8245, range 0.8240 to 0.8250). No kernel mode tests these. Table 3: the five diagonal values reproduce from the printed AVE within rounding, and all ten correlations sit below both diagonal values. No kernel mode tests this matrix. Table 4: chi-square and df are not printed, so GFI, AGFI, NFI, CFI and IFI cannot be recomputed. Each meets its stated standard as printed. NFI 0.901 sits 0.001 above its 0.9 standard. Results text: the statement that every loading other than U42 exceeds 0.6 holds for Table 2, but the Figure 1 paragraph says the other observed variables are all above 0.6, while Table 2 prints U42 at 0.544. That is a threshold statement with no kernel mode. The sample percentages reproduce: 662 of 1,440 is 45.97% and 778 of 1,440 is 54.03%.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the three support routes with the printed Table 5 values and the text totals.

Values read from the printed tables are marked printed. Values computed from them are marked derived. No value was read from the Figure 1 image.

To reproduce the text total for school support, 0.444, with the Table 5 indirect term of 0.069 (derived), the direct term would need to be 0.375 (derived), against the printed 0.501 and the text's 0.39. To reproduce the family total of 0.145 with the Table 5 self-efficacy-to-exercise path of 0.371, the family-to-self-efficacy path would need to be 0.389 to 0.393 (derived), against the printed 0.476. The peer total would need to be 0.312, against the printed 0.430. The RMSEA of 0.079 would need CMIN/DF of about 9.98 (derived, range 9.87 to 10.10 across the rounding of 0.079) at N = 1,440, or N of about 302 (derived, range 298 to 305) at CMIN/DF 2.876.

## Falsification Checks & Alternative Explanations

Rounding was tested for every matched comparison. The smallest gap, 0.028 for the school factor, is far above the 0.001 tolerance, so rounding does not explain any of the five text-table mismatches.

A scale difference is the most likely source of the five mismatches, which would then share one cause. In Amos output the critical ratio is the unstandardized estimate divided by its standard error. All five Table 5 estimates reproduce the printed C.R. that way, so the Estimate column behaves like unstandardized values, while the text may use the standardized values shown in Figure 1. The paper does not say this. Table 5 is titled "Standardized path coefficients and hypothesis testing results", and its note gives no other scale. Under this reading the text totals would stand and the table title would be wrong. As printed, the two sets of values for the same paths conflict, so the checks stay sealed.

Denominator and degrees of freedom were tested for RMSEA. Both the N - 1 and N forms give 0.0361 at every df tested, so the result does not depend on the unstated chi-square and df. No other denominator is stated in the paper. A sample size near 302 would be needed for the printed RMSEA, but the paper reports 1,440 valid questionnaires for the same model.

A different model stage was considered as a benign explanation for the text values. The text says insignificant paths were removed and modification indices were used, so the estimates of earlier stages could differ from Table 5. The paper prints estimates for one final model only, and it presents the text totals as results of that model. The stage explanation therefore cannot be tested from the paper, and it would still leave the text and Table 5 unreconciled. It is not accepted here as a non-finding.

The Figure 1 image is the other possible source of the text values. It was not examined. If it prints the text values, the text and Table 5 still disagree with each other, so the mismatch does not depend on which is correct.

The mediation mapping used in the matched checks follows the product form the text writes: the first factor of each indirect term is the support-to-self-efficacy path, and the second is the self-efficacy-to-exercise path. Under a different mapping the mismatches would change in size but not in kind, because the printed text values do not appear in Table 5 in any position.

## Limitations & Scope of Verdict

The verdict covers the printed numbers in the source text and tables only. The survey data, the Figure 1 image and any supplementary material were not available to this audit. The verdict does not address whether the model is correct, whether the sample is representative, or whether the measurement instruments are valid beyond the printed loadings.

The text states that insignificant paths were removed and modification indices were used, so the reported model is a post hoc modification. That is a limit on interpretation of the fit statistics and of the path significance, not a numeric discrepancy, and it is not sealed.

Six of the eleven sealed checks are failures: five involve values in the results text and Table 5, and one involves Table 4. The five Table 5 signed-statistic checks are consistent with the printed estimates, S.E. and C.R. values. The headline hypothesis pattern (which paths are supported) is not changed by the mismatches, because each supported path is significant at p below 0.001 and the ranking of the three support types is the same under the table values.
