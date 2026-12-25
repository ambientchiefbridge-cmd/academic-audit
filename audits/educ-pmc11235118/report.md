# Audit Report: Development of the Mentoring in Undergraduate Research Survey

- Work ID: `educ-pmc11235118`
- Track: `education-policy`
- DOI: `10.1187/cbe.23-07-0141`
- PMCID: `PMC11235118`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc11235118` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11235118&retmode=xml` (SHA-256: `73037a029d66d39c810686309c1e2166292b5cc1d8ef1dcd684affd03d7f7eca`)

The paper reports the development of a 57-item survey of mentoring experiences in undergraduate research. It has two national samples. The structural phase has a final analytic sample of n = 521. The arithmetic in the Methods checks out: 573 responses, minus 16 that did not consent, minus 36 that failed an attention check, gives 521. The external phase is a presurvey and postsurvey design with a final sample of n = 348, which matches 359 responses to both surveys minus 11 that failed attention checks.

The canonical source is the PMC JATS XML listed above. It was read from the local cache. The embedded figures, the supplementary PDF (`cbe-23-ar26-s001.pdf`) and the image of Table 4 were not retrieved. Table 4 is a correlation matrix supplied only as an image, so its values are not checked in this report. The automated pre-screen of this paper found no test statistics in a form it could scan, so the tables were read directly from the XML.

## Audited Claims & Verbatim Quotes

Three groups of printed values were audited.

1. Table 1 (demographics, structural phase and external phase). Each printed count and percentage was checked against its block denominator as printed in the block header or in the block total. Quotes used include "High research activity 57 (9%) at 6 institutions", "Hispanic or Latinx 53 (11%) 55 (16%)" and "Physics 9 (1.8%) 11 (3.1%)".
2. Table 3 (IRT model-data fit). The seven M2 global-fit values were converted to p-values with their printed degrees of freedom. Quotes used include "Sexual harassment 5.73 2 0.057" and the methods sentence "Global (i.e., scale-level) model-data fit was evaluated using the family of M2-based goodness of fit statistics".
3. Text values checked by hand against the tables: the sample arithmetic in the Methods, the external-phase men and women counts and means, the item counts across Tables 2 and 3 and the Results, and the Table 5 means against the Results text. The Table 1 footnote quote used for the multi-select race rows is "Racial/ethnic identity counts may not add up to 100% because participants could select multiple racial/ethnic identities."

## Deterministic Forensic Verification

Rows run: 81 printed percentages across both phases, including the reported-by headers. Seventy-nine of them are sealed inside 18 contingency checks. The two "Another gender identity" cells (structural 1.0% and external 0.6%) are not sealed; see the falsification section. Each was tested at its printed number of decimals with half-up and half-even rounding. Seven Table 3 p-values were recomputed. Two further checks compare external-phase block counts with their printed totals. Nine of the 18 percentage checks also reconcile printed block counts to the printed block total.

Sealed: 27 checks. Twenty are contingency checks and seven are chi-square checks. Twenty-two reproduce and five do not.

Findings (each sealed as a CONTINGENCY_MARGIN_IMPOSSIBILITY check):

- Structural phase, institution type: "High research activity 57 (9%)". The printed block total is 518. The exact value is 57/518 = 11.00%. The printed 9% does not reproduce on 518 or on the structural n of 521 (10.94%). This finding is tier 2 (table arithmetic).
- Structural phase, race and ethnicity: "Hispanic or Latinx 53 (11%)". The printed row denominator is 507. The exact value is 53/507 = 10.45%, which rounds to 10, not 11. The finding is tier 2.
- External phase, discipline: "Physics 9 (1.8%) 11 (3.1%)". The discipline block sums to the printed 345. The exact value is 11/345 = 3.19%, which rounds to 3.2, not 3.1. The finding is tier 3 (minor rounding).
- External phase, parental education: the counts 75, 91 and 182 sum to 348, against a printed total of 343. The finding is tier 2.
- External phase, gender: the counts 89, 254, 1 and 1 sum to 345, against a printed total of 343. The finding is tier 2.

Passing checks: the remaining 76 sealed percentages reproduce at printed precision. The following cells reproduce but sit within 0.02 percentage points of a rounding boundary (derived, in printed units): 362/516 = 70.155% (printed 70.2; 0.005 above the 70.15 boundary); 16/507 = 3.156% (printed 3.2; 0.006 above 3.15); 14/345 = 4.058% (printed 4.1; 0.008 above 4.05); 6/345 = 1.739% (printed 1.7; 0.011 below 1.75); 9/511 = 1.761% (printed 1.8; 0.011 above 1.75); 84/343 = 24.49% (printed 24; 0.010 below 24.5); 4/345 = 1.159% (printed 1.2; 0.009 above 1.15); 325/518 = 62.741% (printed 62.7; 0.009 below 62.75); 3/348 = 0.862% (printed 0.9; 0.012 above 0.85); and 5/516 = 0.969% (printed 1.0; 0.019 above 0.95). The chi-square p-values for the M2 statistics reproduce: the sexual harassment row gives p = 0.0569 (printed 0.057), and the other six rows give p below 0.001 (computed values range from 5.0 x 10^-41 to 5.8 x 10^-6).

Derived results from the text (not sealed): the sample arithmetic (573 − 16 − 36 = 521; 359 − 11 = 348) matches. The IRT item counts agree with Table 2 after the item removals described in the Results: abusive supervision 14 − 5 = 9, technical support 12 − 4 = 8, psychosocial support 7 − 1 = 6, interpersonal mismatch 6 − 1 = 5, unfair treatment 8 − 1 − 3 = 4, and inaccessibility 5. The men and women counts (89 and 254) match Table 1.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Structural phase, high research activity. The printed counts 347, 57, 0, 30, 60 and 24 sum to the printed block total of 518. The exact percentages from these counts sum to 100.0%, and with the printed 9% in place of 11.0% the block would sum to 98.0%. A printed 9% on 518 requires a count between 45 and 49 (derived from the rounding interval of 8.5% to 9.5%). The printed count of 57 is therefore consistent with the block total, and the percentage is the value that does not reproduce. Both printed denominators (518 and 521) fail.

Structural phase, Hispanic or Latinx. The printed row denominator is 507. A printed 11% requires a count between 54 and 58 on 507 (derived from the interval 10.5% to 11.5%). The printed count of 53 gives 10.45%. On the structural n of 521, 53 gives 10.17%. The race rows are multi-select, so no block-sum test applies, and the other seven race rows reproduce on 507 at printed precision.

External phase, physics. The printed count is 11 and the printed percentage is 3.1%. The exact value on 345 is 3.188%. On 348 it is 3.161%, and on 343 it is 3.207%. All three round to 3.2. No integer count gives 3.1% on 345, 348 or 343 within the half-unit interval. A count of 11 gives 3.1% only on a denominator between 350 and 360, and the paper does not print any value in that range. A count of 10 gives 2.90% on 345.

External phase, block totals. In the structural phase the three parental education categories sum exactly to the printed 516 (116 + 146 + 254), and so do the gender rows (149 + 362 + 3 + 2). The same categories in the external phase exceed their printed totals by five and by two. The parental education sum equals the full external sample of 348, and the men and women alone sum to 343. The printed percentages reproduce on 343. The paper does not show whether a count or a total is the value that differs. If the external survey had allowed several answers to these questions, the sums could exceed the totals, but the table note describes multiple answers only for race and ethnicity.

Sensitivity thresholds are the rounding intervals above. They follow from the printed decimals and not from any assumed tolerance.

Weighted-mean sensitivity (Table 5 against the Results text). Using the Table 5 group sizes (99, 97, 146; total 342) and group means, the weighted means are: abusive supervision 1.2273 (text 1.23), inaccessibility 1.3258 (text 1.32), psychosocial support 1.2971 (text 1.30), technical support 1.5526 (text 1.55), interpersonal mismatch 1.2686 (text 1.27), sexual harassment 1.0171 (text 1.02) and unfair treatment 1.0917 (text 1.09). Six of seven agree at printed precision. The inaccessibility value differs from the text by 0.0058, which is more than a half-unit of 0.005. This is not sealed: the overall n behind the text means is not printed, and the group sizes (342) do not match the 345 race-reported respondents in Table 1.

## Falsification Checks & Alternative Explanations

Each finding was rerun under the benign alternatives that the paper does not rule out.

- Alternative denominators: the block total, the table n, and the external or structural n were all tried. All fail for the three percentage findings.
- Rounding: half-up and half-even rounding both fail for the three percentage findings.
- Missing data: the institution block reports 518 of 521 respondents, which the printed header states. The physics block sums exactly to its printed total, so it does not depend on an unreported subset.
- Footnotes: the only Table 1 footnotes are the Carnegie classification note and the multi-select note. Neither gives a different denominator.

Rows and items not sealed, with reasons:

- Structural mentor-position block: the counts sum to 503 against the printed 518. The paper does not say the categories are exhaustive, so the sum is not tested. Each printed percentage reproduces on 518.
- Structural race block: the counts sum to 558 against 507. The rows are multi-select, so this is expected.
- Gender rows "Another gender identity": the structural count of 5 (3 nonbinary and 2 gender-fluid, from the printed text) and the external count of 2 (1 nonbinary and 1 gender nonconforming) are sums of printed sub-counts. Their printed percentages are consistent with 5/516 (0.97%) and 2/343 (0.58%), but these two cells are not sealed, because the sealed checks bind single printed cells only.
- Wilcoxon test (men against women, W = 13,392, printed p = 0.003): a normal approximation without tie correction gives z = 2.595 and a two-sided p of 0.0095. The printed value depends on tie handling and any continuity correction, neither of which is stated, so the result is not deterministic from the printed numbers.
- Eight-factor CFA fit (χ²(1511) = 2,868.95, RMSEA 0.044 in the Results): the RMSEA formula with N = 521 gives 0.042. The estimator is diagonally weighted least squares with an unstated scaled statistic and an unstated N, so this is not sealed.
- IRT RMSEA (Table 3): the N for the IRT analyses is not printed. The implied N − 1 derived from the printed RMSEA is about 504 for abusive supervision and about 519 for sexual harassment. These values differ, and the paper does not state the sample used for each dimension.
- Table 6, baseline rows: for single-predictor models, R² equals β², and each pair agrees within rounding (β² bands of 0.148 to 0.156 for R² 0.15, 0.331 to 0.342 for R² 0.33, 0.265 to 0.276 for R² 0.27, and 0.442 to 0.456 for R² 0.45). These are not sealed because a regression check without a standard error or t statistic is not substantive. The MURS and MCA model rows need the predictor correlations, which are not printed.
- Table 2 (loadings) prints no test statistic, so nothing was recomputed.
- Table 4 (image, not retrieved): the means, standard deviations and correlations cited in the Results (for example r = −0.75 and r = −0.76) were not checked.
- Table 5 against Table 1: the White group is 146 in Table 5 and 192 in the external Table 1 race column. The East and South Asian counts total 119 in Table 1, against 99 for Asian in Table 5. The group definitions are not stated, so the counts cannot be reconciled.
- Cross-reference: the Results cite the first-order loadings as Table 3. The loadings are printed in Table 2, and the Results cite Table 2 for the final item set.

Prior scrutiny: the pre-screen flagged no retraction, expression of concern or correction for the target. The reference lookup returned an HTTP 429 response, so the reference-integrity checks were not run.

## Limitations & Scope of Verdict

The verdict is a confirmed finding because three printed percentages do not reproduce and two printed block totals do not match their counts. The checks cover the printed percentages in Table 1, the chi-square p-values in Table 3, and arithmetic in the text. They do not cover the raw survey data, the supplementary material, the image of Table 4, or the regression models in Table 6 beyond the rounding comparison described above.

The discrepancies are recorded as not affecting the headline result. They concern descriptive sample figures, and the text does not describe any tabled model that uses them. This judgment is interpretive: the audit did not re-estimate any model. The four tier-2 findings and the tier-3 finding are arithmetic discrepancies in descriptive cells.
