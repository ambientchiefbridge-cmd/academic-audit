# Audit Report: Race and gender differences in how sense of belonging influences decisions to major in STEM

- Work ID: `educ-pmc6310405`
- Track: `education-policy`
- DOI: `10.1186/s40594-018-0115-6`
- PMCID: `PMC6310405`
- Journal: International journal of STEM education

## Target Work & Canonical Source Anchors

- `pmc_pmc6310405` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6310405&retmode=xml` (SHA-256: `c61d40115958ef142f0f8831b2765e35aeb867c8d37d85eba707307b10fce0f9`)

Rainey et al. (2018) report a mixed-methods interview study from the Roots of STEM Success Project examining how undergraduate sense of belonging relates to persistence in STEM across race and gender. The article was received on 2017-08-14, accepted on 2018-03-21, and published on 2018-04-10 in *International journal of STEM education* (219-day turnaround). The analytic corpus comprises 201 college seniors interviewed in 2013 across the 16 University of North Carolina campuses, categorized into STEM majors and STEM leavers. In Methods, the authors state that 66% of the 201 interviewees identified as women, 34% as men, 48% as white, and 52% as students of color, and that every significance claim relies on an unadjusted two-proportion Z-score test. All forensic checks in `proof.json` anchor directly to the canonical JATS XML (`pmc_pmc6310405`), supplemented by visual inspection of the published figure panels (`Fig1`–`Fig5`) archived with the PMC article.

## Audited Claims & Verbatim Quotes

- **Methods statistical test specification (`Sec6`)**:
  > "in relation to the total number of people being compared and n represents the sample size. In every case where we report significance, we have used this test of proportions and calculated significance as a z -score. This z -score"

- **Majors and leavers by gender (`Sec11`, Fig. 2)**:
  > "2 . Fig. 2 Belonging in STEM by gender and major status We have analyzable responses from 51 men and 80 women who were majors. We found that female majors were significantly less likely than male majors"
  > "were significantly less likely than male majors to report they felt they belonged in STEM ( Z = 2.41, p ≤ 0.01), as can be seen in Fig. 2 . We have responses from 22 men and 40 women who were leavers. We found similar results between male and female leavers. Not surprisingly,"

- **Majors and leavers by race (`Sec11`, Fig. 3)**:
  > "). Fig. 3 Belonging in STEM by race and major status Among majors, we have responses from 70 white students, 11 Asian students, and 50 URMs. As shown in Fig. 3 , we found that students of color who major in STEM are significantly"
  > "major in STEM are significantly less likely to report a sense of belonging than white majors ( Z = 2.23, p ≤ 0.01). We have responses from 24 white students, 5 Asian students, and 35 URMs who were leavers. A large fraction of leavers from all demographic groups reported they did"

- **Intersectional race-by-gender comparisons (`Sec11`, Fig. 4 & Fig. 5)**:
  > "were the least likely to report a sense of belonging when compared to all other students ( Z = 3.62, p ≤ 0.01), while white men were the most likely to report a sense of belonging when compared"
  > "were the most likely to report a sense of belonging when compared to all other students ( Z = 2.37, p ≤ 0.01). Fig. 4 Majors’ belonging in STEM by gender and race These results reflect the"
  > "are highly underrepresented, report belonging significantly less frequently than white men ( Z = 2.17, p ≤ 0.05). Fig. 5 Belonging in STEM field by race and gender status Due to small n , comparisons"

## Deterministic Forensic Verification

All five reported Z-tests and the leaver demographic subgroup totals were verified using the deterministic `nhst` and `contingency` forensic kernels:

1. **`chk-1` (`nhst`, `DECISION_P_MISMATCH`)**: For students of color vs. white STEM majors (`Z = 2.23`, claimed `p <= 0.01`), exact two-tailed `p = 0.025747`, exceeding `alpha = 0.01` (`abs_p_delta = 0.015747`). Pixel-calibrated counts from Fig. 3 (`54/70` white vs. `36/61` students of color: `6/11` Asian + `30/50` URM) yield pooled `Z = 2.23177` (two-tailed `p = 0.025630`), confirming `Z = 2.23` is not a typographical error in the test statistic while contradicting the reported `p <= 0.01` threshold.
2. **`chk-2` (`nhst`, `DECISION_P_MISMATCH`)**: For female vs. male STEM majors (`Z = 2.41`, claimed `p <= 0.01`), exact two-tailed `p = 0.015953`, exceeding `alpha = 0.01`.
3. **`chk-3` (`nhst`, `DECISION_P_MISMATCH`)**: For white men vs. all other STEM majors (`Z = 2.37`, claimed `p <= 0.01`), exact two-tailed `p = 0.017788`, exceeding `alpha = 0.01`.
4. **`chk-4` (`contingency`, `CONTINGENCY_MARGIN_IMPOSSIBILITY`)**: In `Sec11`, leaver counts sum to `22 + 40 = 62` by gender, whereas the race breakdown in the prose immediately following Fig. 3 reports `24 + 5 + 35 = 64` leavers (`row_total_mismatch`: reported 62 vs. actual 64). Meanwhile, the Fig. 3 graphic itself prints `URM (n=33)`, yielding `24 + 5 + 33 = 62`.
5. **`chk-5` (`nhst`, `REPRODUCED_CLEAN`)**: For women of color vs. all other majors (`Z = 3.62`, claimed `p <= 0.01`), exact two-tailed `p = 0.000295 <= 0.01`.
6. **`chk-6` (`nhst`, `REPRODUCED_CLEAN`)**: For women of color in pSTEM vs. white men (`Z = 2.17`, claimed `p <= 0.05`), exact two-tailed `p = 0.030007 <= 0.05` (matching pixel-calibrated Fig. 5 counts `9/16` vs. `24/28`, pooled `Z = 2.17124`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under the standard normal cumulative distribution, two-tailed `p <= 0.01` requires `|Z| >= 2.575829`, and one-tailed `p <= 0.01` requires `|Z| >= 2.326348`. For `Z = 2.23`, across the entire 2-decimal rounding interval `[2.225, 2.235)`, two-tailed `p` lies in `(0.025417, 0.026081]` and one-tailed `p` lies in `(0.012709, 0.013041]`; thus, `Z = 2.23` cannot achieve `p <= 0.01` under either a two-tailed or one-tailed test. For `Z = 2.41` and `Z = 2.37`, two-tailed `p` stays strictly above `0.01` across their 2-decimal rounding intervals (`>= 0.015735` and `>= 0.017549`), whereas an unstated one-tailed threshold (`|Z| >= 2.326348`) would yield `p = 0.007976` and `p = 0.008894`, respectively. For the leaver subgroup sum (`chk-4`), reconciling the race breakdown to `n = 62` requires `33` URM leavers (matching Fig. 3's label `URM (n=33)`) rather than the prose count of `35`.

## Falsification Checks & Alternative Explanations

We tested five benign explanations across the canonical JATS XML and figure assets:
1. **One-tailed hypothesis testing**: Full-text search of `PMC6310405_fullText.xml` finds zero occurrences of `one-tail`, `two-tail`, or `directional`. Methods states that the Z-score tests whether interview responses are "statistically independent of their various demographic characteristics," which is a two-sided null hypothesis. Moreover, even if one-tailed tests had been applied, `Z = 2.23` (`p_1 = 0.012874`) still exceeds `0.01`.
2. **Covariate adjustment or multiplicity correction**: Methods explicitly defines an unadjusted two-proportion Z-test with no covariates, clustering terms, or p-value adjustments; any Bonferroni or FDR adjustment would increase p-values further above `0.01`.
3. **Rounding tolerance**: Tested across `[Z - 0.005, Z + 0.005)`; none of `2.23`, `2.41`, or `2.37` reaches two-tailed `p <= 0.01` within rounding bounds.
4. **Undeclared missingness or non-binary gender in leavers**: Full-text search confirms zero missingness disclosures for leaver gender vs. race; Methods states binary sample percentages (`66%` women, `34%` men), and Fig. 3 itself uses `n = 33` URMs (`24 + 5 + 33 = 62`), showing the prose `"35 URMs"` is a count discrepancy rather than a subset difference.
5. **Cross-figure sample count drift (auxiliary observation)**: Visual inspection of the PMC S3 figures also shows that Fig. 4 sums to `120` majors (`28+3+17 = 48` men; `42+8+22 = 72` women, 11 fewer URM majors than Fig. 3's `50`), Fig. 5 sums to `132` majors (`28+24+19+23+22+16 = 132`, vs. `131` in Figs. 2 and 3), and Fig. 1's racial pie slices (`48% + 31% + 8% + 7% + 2% + 1%`) sum to `97%`.

## Limitations & Scope of Verdict

This audit covers only the canonical JATS XML (`pmc_pmc6310405`) and the published figure graphics referenced therein (`Fig1`–`Fig7`). No underlying interview transcripts, coding spreadsheets, or supplementary data files were available in the article package or public repositories, and `Table 1` contains only qualitative code definitions without numeric cells. Accordingly, these findings establish exact arithmetic and significance-threshold discrepancies in the published summary statistics and subgroup counts without accessing raw participant-level records or implying any conclusion beyond the verifiable numeric record.
