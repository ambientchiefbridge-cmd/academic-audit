# Audit Report: Continued attendance in a PrEP program despite low adherence and non-protective drug levels among adolescent girls and young women in Kenya.

- Work ID: `psyc-pmc9521917`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pmed.1004097`
- PMCID: `PMC9521917`
- Journal: PLOS Medicine (2022)

## Target Work & Canonical Source Anchors

- `pmc_pmc9521917` (`jats_xml`): the cached full-text JATS for PMC9521917, covering the abstract, results, discussion, Tables 1 and 2, and the supplementary file list.
- No trial registration number is listed in the record. The source is an observational cohort nested in the DREAMS PrEP program in Kisumu and Homa Bay counties, Kenya, with enrolment from June 2019 to January 2020.

The target is a prospective observational study of adolescent girls and young women on oral PrEP. Of 359 recruited, 336 were taking PrEP at the first interview and gave a dried blood spot. At the second interview, 302 attended, 105 reported discontinuing and 197 reported continuing. The main outcome is persistence, defined as attending both interviews, at least one interim refill, and reporting PrEP use at both. The objective adherence measure is tenofovir-diphosphate (TFV-DP) in dried blood spots. Table 1 gives baseline characteristics, Table 2 the factors associated with persistence among discontinuers and persisters without PrEP, and the supplementary tables were not retrieved.

## Audited Claims & Verbatim Quotes

The audited claims are the persistence figure and its confidence interval in the abstract and results, the count of persisters with detectable drug, the Interview 2 discontinuation and continuation split, the refill-based persistence flow, the split of persisters by drug level, the Table 1 education rows, the Table 2 odds ratios for three factors, and the share of continuing users who rated their HIV chance as moderate to high. Each quoted passage was taken with the desk quote tool from the cached JATS text. Where the source prints a hyphen for an en dash or a decimal comma, the printed character is kept. Bindings point to the main quote (locator 0) or to an additional locator (1 onward).

## Deterministic Forensic Verification

Checks run: 12. Checks that fail the kernel and are sealed as discrepancies: 3. Checks that reproduce and are sealed as clean: 9. These counts were taken by script from the bundle after the final seal.

Three discrepancies were sealed. First, the abstract gives a 95% confidence interval of 52.3 to 63.8 for persistence (176 of 302, 58.3%), whereas the results give 52.7 to 63.8. A Wald interval on 176 of 302 gives a lower limit of 52.72, so the results value is the one consistent with the counts. Second, the results state that 28 of 176 persisters had detectable drug levels at Interview 2, and later that 32 persisters had levels above 10 fmol/punch. The Methods give 10 fmol/punch as the lower limit of detection, and the Fig 2 legend labels detectable levels as 10+ fmol/punch, so the two counts describe the same group. Table 2 prints 144 persisters below 10 fmol/punch, which agrees with 32 and not with 28. Third, the results state that 11 of 197 continuing users (5%) answered moderate-to-high to the HIV-chance question. Eleven of 197 is 5.58%, which rounds to 6%, and the Discussion reports the same group as 6%. The discontinuer figure of 38 of 105 (36%) reproduces.

Nine checks reproduced. Five exhaustive splits reproduced exactly: 302 = 105 + 197 at Interview 2; 336 = 302 + 18 + 16 for attendance, loss and censoring; 197 = 176 + 21 for continuers with and without refill; 176 = 144 + 32 for persisters by the 10 fmol/punch cut-off; and 336 = 258 + 78 for drug levels at the first interview. Table 1 education counts (110 + 186 + 40) sum to 336. Three Table 2 odds ratios (active in DREAMS, multivariable injectable contraception, multivariable age) have midpoints and CI-implied p values that agree with the printed values. The interval kernel was also run on every other row of Table 2: all 48 printed odds ratios in the 34 rows are consistent with their intervals and p values, allowing for rounding of the ratio and limits.

Several values were not sealed. The abstract says 336 were enrolled, while the Methods and Results say 359 were selected and recruited. The Results explain that 336 of the 359 were taking PrEP, gave a blood spot and form the analysed group, so these are two different groups and the difference is explained. Table 1 duration bands sum to 330 of 336. Discussion percentages for continuers (7% versus 15% multiple partners; 29% versus 44% at-risk belief) cannot be checked, because the continuer count is not printed and the persister denominator (144) gives 16% and 47%. The 85% figure for continuing DREAMS support does not match a clear denominator. The abstract's list of model variables includes a band with univariable p = 0.725 and omits a variable with p = 0.022 that the model does include. Two confidence-interval lower limits differ by 0.1 (77.4 versus 77.5; 79.1 versus 79.2), within the kernel's tolerance and rounding, so they were not sealed.

Precheck recorded one count lead, the token `11/197 (5%`. It was verified and is sealed as the moderate-to-high discrepancy above. No terminal-digit, fabrication, correlation, retraction or registry lead was raised.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram separates three evidence streams: printed counts and denominators, printed intervals and p values checked against their own midpoint or Wald limits, and the flow of participants from enrolment to persistence. For each sealed discrepancy, the counterfactual summary states what the counts imply. The confidence-interval discrepancy would disappear if the abstract used the results limit of 52.7, and the detectable-drug discrepancy would disappear if the 28 were 32 (18% of 176). The 5% figure would be 6% under the correct rounding of 11 of 197. None of these alternatives changes a reported significance decision at alpha 0.05. The Table 2 odds ratios are generalized estimating equations with ward clustering; the counts alone cannot reproduce them, so their agreement with the printed intervals is the only deterministic test available. Sensitivity to the 10 fmol/punch cut-off was assessed by checking that the 144 and 32 split is exact at that threshold.

## Falsification Checks & Alternative Explanations

The persistence discrepancy was tested against a Wald interval and against a rounding of the abstract figure. The Wald lower limit is 52.72, so 52.3 cannot be produced by rounding the same interval, while 52.7 is. The detectable-drug discrepancy was tested against two alternatives. Interview 1 levels do not explain the 32, because 52 persisters had detectable drug at that visit. The 200 fmol/punch limit of quantification might explain the 28, but the sentence says detectable, and the paper ties that word to 10 fmol/punch. The 5% discrepancy was tested against a truncation convention; truncation would give 5%, but the Discussion's 6% for the same group shows the paper applies standard rounding elsewhere. The three sealed odds ratios were tested for asymmetry; none was flagged. The methods quote on the generalized estimating equation model, and the methods quote on excluding participants lost or censored before Interview 2, were checked before the flow checks were sealed as clean. Claimed discrepancies in Table 2 would depend on the ward clustering structure, which the paper does not print.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on the basis of 3 sealed discrepancies, each a deterministic mismatch between two printed values or between a printed value and its own counts. None of the three changes a headline result or a significance decision at alpha 0.05. The persistence figure itself (58.3%) reproduces, and the adjusted odds ratio of 10.17 for perceived HIV risk, which the abstract reports, matches Table 2. The supplementary tables were not retrieved, so statements that rely on them are untested. Table 2 odds ratios are clustered GEE estimates that the counts cannot reproduce; the checks cover only their midpoints and CI-implied p values. The sample-size claim and the confidence-interval method for percentages are untested. The verdict covers printed numbers, tables and the cached text only. It does not assess the study's conclusions about programme design or the validity of the adherence measure.
