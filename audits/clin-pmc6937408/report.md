# Audit Report: A head-to-head comparison of the efficacy and safety of ixekizumab and adalimumab in biological-naïve patients with active psoriatic arthritis: 24-week results of a randomised, open-label, blinded-assessor trial.

- Work ID: `clin-pmc6937408`
- Track: `clinical-trials`
- DOI: `10.1136/annrheumdis-2019-215386`
- PMCID: `PMC6937408`
- Journal: Annals of the rheumatic diseases

## Target Work & Canonical Source Anchors

The target is the 24-week report of SPIRIT-H2H (ClinicalTrials.gov NCT03151551). In this open-label, blinded-assessor trial, 566 patients were randomised 1:1, with 283 in each arm, to ixekizumab or adalimumab. The canonical source is the PMC JATS XML for PMC6937408, the cached copy listed in the source snapshot. Two ClinicalTrials.gov records were also read from cached copies: NCT03151551, the target trial, and NCT02745080 (EXCEED 1), which the Discussion cites. The online supplementary tables were not retrieved. The figures were not read for values; only their captions were used.

## Audited Claims & Verbatim Quotes

The audit covered three printed tables and the text statements that restate them. Table 1 holds 15 count rows with percentages on N = 283 in each arm, giving 30 printed cells. Table 2 holds 19 endpoint rows with counts, denominators and percentages, giving 38 cells, together with the treatment differences and 95% confidence intervals. Table 3 holds 20 safety rows; 18 of them carry printed percentages, giving 32 cells.

Two Table 1 cells are sealed as discrepancies. The first is the ixekizumab cell of the NAPSI fingernails row, printed as 191 (68). The second is the adalimumab cell of the LDI-B row, printed as 58 (21). Both rows sit in the baseline table, and the source quotes are stored in the check records in proof.json. The text statements checked were the flow of 566 randomised patients into 70 completed, 52 discontinued and 444 ongoing; the statement that approximately 82% did not meet the moderate-to-severe criteria; and the abstract percentages for the primary endpoint, ACR50, PASI100 and serious adverse events.

## Deterministic Forensic Verification

Percentages were recomputed from the printed counts and denominators with half-up and half-even rounding. Of the 30 Table 1 cells, 28 reproduce at the printed precision and 2 do not. Of the 38 Table 2 cells, all reproduce. Of the 32 Table 3 cells, all reproduce. The 19 treatment differences in Table 2 reproduce at the printed precision, and the 19 unpooled Wald intervals reproduce to within 0.05. Four least-squares mean differences were checked: DAPSA and PASDAS reproduce exactly, and mCPDAI and NAPSI fingernails lie inside the two-decimal rounding of their means.

Six checks were sealed. The two failing cells are `chk-t1-napsi-ixe-pct` and `chk-t1-ldib-ada-pct`, both of type `contingency` with verdict CONTINGENCY_MARGIN_IMPOSSIBILITY. Four passing checks were also sealed: `chk-t1-pass-cells` (28 cells), `chk-t2-pass-cells` (38 cells), `chk-t3-pass-cells` (32 cells) and `chk-flow-randomised-566`, a `claim_consistency` flow check that sums 70, 52 and 444 to the printed total of 566. The two failing checks are rated tier 3 minor rounding, and neither touches the headline primary endpoint. Of the six checks, two are confirmed discrepancies and four reproduce.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the ixekizumab NAPSI cell, 191 over 283 is 67.49%. That lies 0.01 points below the lower rounding bound of 67.5% for a printed 68, so the printed value does not follow from the count. The count that the printed 68% implies on N = 283 is 192, which gives 67.84%. Table 2 prints 191 as the denominator of the NAPSI fingernails=0 row (111/191), and the adalimumab count of 177 reproduces on 283. Denominators of 279, 280, 281 and 282 also print 68% for the count 191. On each of them, between 7 and 17 of the other ixekizumab cells in Tables 1 and 3 stop reproducing (17, 14, 13 and 7 cells respectively), while those cells reproduce on 283. The paper states no missing baseline nail data, so these alternatives are not supported.

For the adalimumab LDI-B cell, 58 over 283 is 20.49%, which lies 0.01 points below the lower bound of 20.5% for a printed 21. The count that the printed 21% implies on N = 283 is 59, which gives 20.85%. Table 2 prints 58 as the denominator of the LDI-B=0 row (54/58). Denominators from 270 to 282 also print 21% for the count 58, but on each of them 6 to 26 adalimumab cells in Tables 1 and 3 stop reproducing. Half-up and half-even rounding both give 67 and 20 for the two cells, so the rounding convention does not account for either gap. The two discrepancies are one printed digit each, and they do not change any count or total.

Two further values were derived but not sealed. In Table 3, 228.9 mean days over 283 patients is 64,788.7 patient-days, which is 177.3 to 177.4 patient-years on a 365.25-day year. The printed adalimumab total is 117.3. The ixekizumab total reproduces at 183.5. No kernel checks a days-to-years conversion, so this gap is listed here and in proof.json without sealing. It would close if the printed value were 177.3.

## Falsification Checks & Alternative Explanations

The two sealed percentage discrepancies were tested against the alternatives the paper does not rule out. A denominator explained by a footnote does not apply, because the only subgroup footnotes (§ for NAPSI, ‡ for LDI-B) attach to the mean rows and not to the count rows. The alternative denominators above were rejected for the reason given. A different rounding rule does not account for either gap. Therefore the most direct explanation is that the printed percentage does not match its count.

For Table 2, the paper states that categorical outcomes were analysed by logistic regression with concomitant csDMARD use and moderate-to-severe plaque psoriasis as factors, and that continuous outcomes were analysed by a mixed model with covariates. The covariate-level counts are not printed, so the printed p-values cannot be reproduced. Unadjusted 2x2 p-values from the printed counts differ from the printed ones. For the primary endpoint the Pearson value is 0.038 against the printed 0.036, and the Yates or Fisher value is 0.047. For DLQI the Pearson value is 0.022 against the printed 0.020. For SPARCC enthesitis the Pearson value is 0.028 against the printed 0.019. These values are listed without sealing.

The Table 1 race rows sum to 251 and 244 of 283, and no other-race row or total is printed. The paper does not say the categories are complete or that the remainder is missing, so this shortfall is listed without sealing. The severity rows in Table 3 sum exactly to the adverse-event totals (197 and 173), but the paper does not state that each participant appears in one severity category only, so no sum check was sealed.

Registry checks were read by hand. The primary outcome and time frame of NCT03151551 match the paper, and enrollment of 566 matches. The paper states that the rule counting a baseline PASI of 0 with BSA of at least 3% as a PASI100 response was 'not anticipated or described in the protocol or statistical analysis plan'. The cached current record already describes that rule, and it was last updated on 2020-11-03. Earlier registry versions, the protocol and the statistical analysis plan were not retrieved, so the date on which the rule entered the record cannot be established. The Discussion describes EXCEED 1 as ongoing. The cached record, verified in January 2021, lists it as completed with primary completion on 2019-12-30, so the statement is time dependent and was not sealed.

## Limitations & Scope of Verdict

The verdict covers the three printed tables, the figures' captions and the text statements restating them. It does not cover the figure images, the online supplementary tables 1 to 3, or the covariate-adjusted analyses, none of which were available in usable form. The sensitivity analysis for the nine patients with baseline PASI of 0 and BSA of at least 3% is reported in the paper's supplement, which was not retrieved, so its effect on the primary endpoint cannot be assessed here. The two sealed discrepancies concern baseline percentages. They do not involve the primary endpoint, the treatment differences, or the safety conclusions. The verdict is FINDING_CONFIRMED on that basis and is limited to those two printed digits.
