# Audit Report: Beyond the digital panopticon: a mixed-methods examination of teacher burnout, psychological capital, and well-being through the lens of work-life balance

- Work ID: `educ-pmc13553738`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2026.1878063`
- PMCID: `PMC13553738`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc13553738` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13553738&retmode=xml` (SHA-256: `1150b366551102609090f2779ab5dcbac154bf9127cc4ea6b1dd609c6938820e`)

The paper is an explanatory sequential mixed-methods study published in 2026. The quantitative phase surveyed 842 primary and secondary school teachers from three Chinese provinces (1,050 distributed, 894 returned) and fitted a structural equation model in which work-life balance mediates the effects of burnout and psychological capital on psychological well-being. The qualitative phase analysed 40 critical incidents from 20 teachers. The audit uses the JATS full text of the article. The article's path diagram (Figure 1) was not retrieved, and no value in this report was read from a figure image. Printed values below come from the tables and text. Derived values were computed from printed values by the author of this report, and each is labelled as derived.

## Audited Claims & Verbatim Quotes

The checks below cover the following printed claims: the three-star levels of the six zero-order correlations in Table 1; Little's missing-completely-at-random test (chi-square 42.15, df 38, p = 0.296) in the Results; the RMSEA values in Table 2 for the four-factor model (0.049) and in the Results for the structural model (0.046); and the analysed sample size of 842, which the Results and Participants text state. Each check's source quotation is stored in `proof.json` as a verbatim JATS passage, and the Table 1 footnote (three stars equal p < 0.001) is quoted as a second locator.

## Deterministic Forensic Verification

Nine substantive checks were run and sealed, and all nine return REPRODUCED_CLEAN:

1. Six Table 1 correlations (r = -0.42, -0.38, -0.45, 0.46, 0.54, 0.49) with the stated N of 842, two-tailed `nhst` test. The recomputed two-tailed p values range from about 3 x 10^-65 to 3 x 10^-30 (derived), so the printed p < 0.001 is reproduced. The one-tailed p values are below 0.001 as well.
2. Little's MCAR test, chi-square 42.15 with 38 df. The recomputed p is 0.2961 (derived), which rounds to the printed 0.296. The printed statistic's rounding bounds give 0.2959 to 0.2963.
3. Table 2, M1 four-factor model: chi-square 312.45, df 104, N = 842. Recomputed RMSEA is 0.0488 (N - 1 form) and 0.0488 (N form), derived; the printed 0.049 reproduces.
4. Structural model: chi-square 398.12, df 142, N = 842. Recomputed RMSEA is 0.0463 (derived), which rounds to the printed 0.046.

Rows run by hand and not sealed, because no kernel mode covers them or the check is outside the kernel's scope: the chi-square/df column of Table 2 (3.004, 7.899 and 15.044 against printed 3.00, 7.90 and 15.04, all reproduced); the Table 3 indirect effects and totals (-0.0896 against printed -0.090, 0.1216 against 0.122, and totals -0.340 and 0.532, all reproduced within the rounding bounds of the inputs); the 90% RMSEA interval of the structural model (derived limits 0.0409 and 0.0518 against printed 0.041 and 0.052, reproduced); and the Table 1 reliability and validity values (all reproduced where computable). Derived sample percentages were also reproduced: 842/1,050 = 80.19% (printed 80.2%) and 602/842 = 71.50% (printed 71.5%). Their printed counts are incomplete for the kernel's contingency mode, so they were not sealed.

Rows that miss or sit near a threshold:

- Table 2, M2 three-factor model: chi-square 845.22, df 107, N = 842. Recomputed RMSEA is 0.0906 (derived) against the printed 0.092. The gap is 0.0014, which is larger than the printed precision of three decimals. The kernel's materiality floor for RMSEA is 0.015, so the kernel returns its clean verdict for this row. This row is not sealed; it is listed as a discrepancy.
- Table 2, M3 one-factor model: chi-square 1,654.89, df 110, N = 842. Recomputed RMSEA is 0.1292 (derived) against the printed 0.134. The gap is 0.0048, again outside printed precision and inside the kernel's 0.015 floor. This row is not sealed; it is listed as a discrepancy.
- Table 3, Burnout to WLB to PWB: the product -0.28 x 0.32 is -0.0896 (derived), and the rounding bounds of the inputs give [-0.0926, -0.0866], which contains the printed -0.090.
- Table 3, PsyCap to WLB to PWB: the product 0.38 x 0.32 is 0.1216 (derived), with rounding bounds [0.1181, 0.1251], which contains the printed 0.122.

Counts: nine kernel checks were run and sealed, and none were released.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from the printed tables to the sealed checks. The sensitivity question for the RMSEA rows is which sample size each printed value requires. Using the standard formula with the chi-square and degrees of freedom printed in Table 2, the printed RMSEA values imply these N ranges (derived): M1 between 819 and 853; M2 between 807 and 825; M3 between 777 and 789. No single N reproduces all three. The paper's stated N of 842 reproduces M1 and falls outside the M2 and M3 ranges.

For the structural model, the printed RMSEA and interval reproduce at N = 842 (derived), so the structural row is consistent with the stated sample.

The Results report that the model explains 52.8% of the variance in well-being. Summing the printed standardized coefficients of the three predictors (burnout -0.25, PsyCap 0.41, WLB 0.32) times their Table 1 correlations with well-being (-0.45, 0.54, 0.49) gives about 0.49 (derived). This is 3.7 percentage points below the printed value. The control-variable paths, the latent-variable estimation and the basis of the correlations are not printed, so this difference cannot be decided deterministically. It is reported, not sealed.

## Falsification Checks & Alternative Explanations

For the M2 and M3 RMSEA rows, the following alternatives were tested. Using N - 1 or N in the denominator changes the recomputed RMSEA by less than 0.0001, so the denominator is not the explanation. Other sample sizes do not reconcile all three values, as the sensitivity section shows. The paper states that robust maximum likelihood (MLR) was used. A scaled chi-square under MLR would normally be the printed chi-square and would give the printed RMSEA, but the unscaled chi-square is not printed, so that alternative cannot be tested. These rows therefore remain discrepancies that the kernel does not flag. They are reported, not sealed as findings.

For the Table 1 stars, the paper names no tail convention. Both tails give p values below 0.001 at N = 842, so the three-star level does not depend on the tail choice.

For the Little test, the paper names the test and its degrees of freedom, so no alternative test applies. The recomputed p matches at printed precision.

The statement that the method factor did not significantly improve fit is supported by a delta CFI of 0.014. No chi-square difference test is printed. This interpretation depends on a criterion the paper does not state, so no deterministic check applies.

The statement that missingness was below 1% of data points and the statement that it was below 1.2% of the dataset use different denominators. Both can be true together, so this is wording, not a conflict.

The tenure coefficient (0.14, p = 0.008) has no printed standard error or test statistic, so it cannot be tested.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers the nine sealed checks: six correlation star levels, Little's test, and two RMSEA values. It does not cover CFI, TLI, SRMR (their baseline and residual inputs are not printed), the bootstrap confidence intervals (draws not printed), the control-variable paths, or the qualitative coding, which has no numerical content to recompute. The derived values use the sample size of 842 stated in the text; if the measurement models were estimated on a different N, the RMSEA results would change. Two measurement-model RMSEA values (0.092 and 0.134) do not reproduce at printed precision and are reported in the falsification section. The verdict does not address whether the conclusions follow from the data.
