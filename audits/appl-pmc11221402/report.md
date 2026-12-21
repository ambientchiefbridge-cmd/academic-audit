# Audit Report: Loneliness and global cognitive functioning in racially and ethnically diverse US midlife and older adults.

- Work ID: `appl-pmc11221402`
- Track: `applied-econ`
- DOI: `10.3389/fpsyg.2024.1344044`
- PMCID: `PMC11221402`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc11221402` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11221402&retmode=xml` (SHA-256: `3c916cccdaf7618fbd73d152071b8713c6becd42775685b9659d19c398ddfb1b`)

The target study is a cross-sectional regression analysis of Wave 3 of the NSHAP survey (stated as n = 4,777, collected 2015 to 2016), restricted to Black, Latino, and White adults aged 50 and older. The stated weighted analytic sample is 2,757 individuals: White 2,371, Black 240, Latino 146. Table 2 reports two adjusted ordinary least squares models of MoCA score, with CES-D loneliness (Model 1) and the NFLM score (Model 2) entered in separate models. The Methods state that person-level NSHAP weights were applied and that SPSS survey procedures were used. Residual degrees of freedom and design-based standard errors are not printed, so the reference distribution used here is stated in the falsification section.

The precheck flagged a Crossref corrigendum dated 2024-10-07 (DOI 10.3389/fpsyg.2024.1501339, with the PMC record PMC11493099). The text of that notice was not retrieved in this run, so this report makes no statement about whether it changes any printed value. The JATS source contains two tables and one figure; no supplement was found. No value in this report was read from the figure image.

## Audited Claims & Verbatim Quotes

The auditable numbers are the printed coefficient, standard error, and p-value triples in Table 1 (bivariate statistics) and Table 2 (adjusted models). The Results text states that CES-D loneliness is inversely associated with MoCA in Model 1, that NFLM loneliness is not associated with MoCA in Model 2, and that widowhood is inversely associated with MoCA in Model 2 only. These statements agree with the printed rows: Model 1 CES-D loneliness is -0.275 (0.128) with p < 0.032, Model 2 NFLM is -0.001 (0.038) with p = 0.989, and widowhood is -0.399 (0.204) with p = 0.051 in Model 1 and -0.472 (0.202) with p < 0.020 in Model 2.

Verbatim table quotes used as source locators, extracted with the desk quote tool:

- Table 2, widowed and divorced rows: "-0.399(0.204), p = 0.051" and "-0.472(0.202), p < 0.020"
- Table 2, Lonely NFLM row: "-0.001(0.038), p = 0.989"
- Table 1, perceived discrimination row: "0.022(0.021), p = 0.304"

The methods anchor used for the regression_consistency checks is the Abstract sentence "We used weighted ordinary least squares regressions to examine the effects of loneliness (CES-D loneliness and NFLM in separate models) on MoCA".

## Deterministic Forensic Verification

Rows run through the regression_consistency kernel: 13. Rows sealed as checks: 13. Each check takes the printed coefficient and standard error, derives t = beta / SE and a two-sided p under a normal reference, and tests whether the printed p falls inside the range implied by half-unit rounding of beta, SE, and p (0.0005 for each three-decimal value). Derived values are computed here; printed values are the paper's.

| Row | Printed beta, SE, p | Derived t | Derived p (normal) | Rounding-bound p range | Result |
|---|---|---|---|---|---|
| Table 1, perceived discrimination (bivariate) | 0.022, 0.021, 0.304 | 1.048 | 0.2948 | 0.2724 to 0.3173 | inside |
| Table 2 M1, divorced/separated/never | 0.127, 0.135, 0.347 | 0.941 | 0.3468 | 0.3432 to 0.3505 | inside |
| Table 2 M2, divorced/separated/never | 0.073, 0.136, 0.592 | 0.537 | 0.5914 | 0.5875 to 0.5953 | inside |
| Table 2 M1, widowed | -0.399, 0.204, 0.051 | -1.956 | 0.0505 | 0.0496 to 0.0513 | inside, spans 0.05 |
| Table 2 M2, Lonely NFLM score | -0.001, 0.038, 0.989 | -0.026 | 0.9790 | 0.9681 to 0.9896 | inside, upper edge |
| Table 2 M1, inadequate insurance | 0.152, 0.154, 0.324 | 0.987 | 0.3236 | 0.3205 to 0.3268 | inside |
| Table 2 M2, inadequate insurance | 0.159, 0.154, 0.302 | 1.032 | 0.3019 | 0.2988 to 0.3049 | inside |
| Table 2 M1, chronic disease total | 0.019, 0.044, 0.666 | 0.432 | 0.6659 | 0.6540 to 0.6776 | inside |
| Table 2 M2, chronic disease total | 0.016, 0.044, 0.724 | 0.364 | 0.7161 | 0.7045 to 0.7276 | inside |
| Table 2 M1, perceived discrimination | 0.023, 0.021, 0.266 | 1.095 | 0.2734 | 0.2517 to 0.2953 | inside |
| Table 2 M2, perceived discrimination | 0.025, 0.021, 0.234 | 1.190 | 0.2339 | 0.2135 to 0.2545 | inside |
| Table 2 M1, living alone | 0.132, 0.120, 0.274 | 1.100 | 0.2713 | 0.2675 to 0.2751 | inside |
| Table 2 M2, living alone | 0.139, 0.120, 0.247 | 1.158 | 0.2467 | 0.2431 to 0.2504 | inside |

All 13 rows are inside their rounding bounds. The 13 rows are distinct coefficient, SE, and p triples, so no statistic is counted twice. Each check carries the methods anchor above.

Printed inequality p-values were checked by hand, because the kernel accepts only an equality p. Of 39 printed inequality rows, 36 are consistent with their printed bound and 3 are not. The consistent rows are: Table 1 lonely on CES-D (p < 0.001), lonely NFLM (p < 0.001), Black, Latino, age, widowed, vocational certificate, high school, less than high school, perceived economic position, chronic disease, depressive symptoms, and community participation (each p < 0.001); Table 2 Black, Latino, age, female, vocational certificate, high school, less than high school, perceived economic position, and depressive symptoms (each Model 1 and Model 2, p < 0.001); Table 2 Model 1 CES-D loneliness (p < 0.032; derived 0.03168, range 0.03071 to 0.03266), Model 2 widowed (p < 0.020; derived 0.01946), Model 1 community participation (p < 0.013; derived 0.01113), and Model 2 community participation (p < 0.010; derived 0.00710); and Table 1 living alone, read as 0.392 (0.135) with p < 0.004 (derived 0.00369). The three that are not consistent are listed under discrepancies below.

Rows that miss or sit near a threshold: Table 2 Model 1 widowed (printed 0.051; derived range 0.0496 to 0.0513, so rounding alone does not fix the significance decision at 0.05); Table 2 Model 2 NFLM (printed 0.989 against an upper bound of 0.9896); Table 2 Model 1 CES-D loneliness (p < 0.032 against a derived range of 0.03071 to 0.03266, which crosses 0.032).

Discrepancies seen but not counted, because each is a p-threshold mismatch that leaves the significance decision unchanged, a typesetting typo, or a labelling issue:

1. Table 1, female (beta 0.369, SE 0.118, printed p < 0.001): derived t = 3.127, p = 0.00177 (range 0.00166 to 0.00187). Significant under either value.
2. Table 1, divorced, separated, or never married (beta -0.477, SE 0.146, printed p < 0.001): derived t = -3.267, p = 0.00109 (range 0.00103 to 0.00114). Significant under either value.
3. Table 1, inadequate health insurance (beta -0.478, SE 0.167, printed p < 0.004): derived p = 0.00421 (range 0.00406 to 0.00436). Significant under either value.
4. Table 2 Model 1, Black row: the printed coefficient "-0.2.703" carries a stray period. Read as -2.703, derived t = -14.69, consistent with p < 0.001.
5. Table 1, living alone: the printed "392 (0.135)" is missing its decimal point. Read as 0.392, derived t = 2.904, consistent with p < 0.004.
6. Table 1, race and ethnicity proportions (White 0.85, Black 0.09, Latino 0.06) against the stated counts 2,371, 240, and 146. The counts sum exactly to 2,757. Unweighted proportions from these counts are 0.860, 0.087, and 0.053. Table 1 is labelled weighted and the paper does not state whether the counts are weighted, so the proportions are not recomputed as a conservation check.
7. Table 2 Model 1 prints N/A for the NFLM score, while the Methods list the NFLM score among the covariates of the adjusted models.
8. The perceived discrimination score range is given as 0 to 14 in the Methods covariate list and as 0 to 12 in the Measurements section (two items, each 0 to 6).
9. The Results text labels 0.128 as "SD" for the Latino NFLM coefficient (beta = 0.445). Read as a standard error, derived t = 3.48 and p is about 0.0005, consistent with the printed p < 0.001.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is the chain from printed beta and SE to t and two-sided p. For the 13 sealed rows no counterfactual value is needed, because each printed p lies inside its rounding range. For the three threshold mismatches, the values that would reproduce the printed threshold under a normal reference are derived as follows. For the female row, p < 0.001 needs a coefficient of at least 0.388 at SE 0.118, or an SE of at most 0.112 at beta 0.369. For the divorced row, p < 0.001 needs a coefficient of at least 0.480 at SE 0.146, or an SE of at most 0.145 at beta 0.477. For the insurance row, p < 0.004 needs a coefficient of at least 0.481 at SE 0.167, or an SE of at most 0.166 at beta 0.478. None of these values is produced by three-decimal rounding of the printed numbers, so the mismatches are reported only and are not counted.

Sensitivity to the reference distribution: the residual degrees of freedom are not printed. Under a t reference with df = 2,700, the largest change in any derived p across the 13 rows is 0.0001, so the verdict does not depend on the normal approximation at that df. Under a much smaller design-based df, derived p values would be larger; the widowed Model 1 row, which spans 0.05, is the one most affected. This report does not evaluate that case, because the df is not printed.

## Falsification Checks & Alternative Explanations

The benign alternatives considered are: (a) a design-based df smaller than the sample would widen the p values, which is not testable from the printed table; (b) the printed signs or decimal positions could differ from the typeset values, addressed by reading the typos as stated above and not counting them; (c) Table 1 and Table 2 rows could re-express the same statistic, which they do not, since Table 1 is bivariate and Table 2 is adjusted and the two sets of triples are different numbers; and (d) the checks could pass trivially. They do not: the 13 checks require a printed standard error and p, and each tests a nonzero ratio. Each check carries the methods anchor, and the reference distribution is stated as normal. The inequality rows were checked by hand, not sealed, because the kernel accepts only an equality p.

The published corrigendum flagged by precheck was not read in this run, so any correction it describes is not evaluated here. The text references nested analyses and a simplified Latino model (beta = 0.584, p < 0.001) that are not printed in the tables; these were not checked, and the report makes no statement about them. Figure 1 is not used.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN here means that 13 printed coefficient, standard error, and p triples from Tables 1 and 2 are internally consistent within half-unit rounding under a normal reference, and that 36 further printed inequality rows are consistent with their bounds. It does not verify the data, the NSHAP weights, the model specification, the design-based standard errors, the residual degrees of freedom, or the nested and simplified analyses described in the text. It also does not establish whether the corrigendum changes any value. The three threshold mismatches in Table 1 and the typographical issues listed above are reported as discrepancies and are not counted toward the verdict.

Counts for this bundle: 13 rows run through the kernel, 13 sealed; 39 inequality rows checked by hand, 36 consistent and 3 reported as discrepancies; 9 further discrepancies or labelling issues listed and not counted. No value was read from a figure image. Derived values were computed from printed numbers only.
