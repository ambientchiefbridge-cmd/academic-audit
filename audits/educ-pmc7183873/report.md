# Audit Report: Using DNA From Mothers and Children to Study Parental Investment in Children's Educational Attainment

- Work ID: `educ-pmc7183873`
- Track: `education-policy`
- DOI: `10.1111/cdev.13329`
- PMCID: `PMC7183873`
- Journal: Child development (2020; epub 2019-10-27)

## Target Work & Canonical Source Anchors

This audit evaluates Wertz et al. (2020), published in *Child Development* (Vol. 91, Issue 5, pp. 1745-1761), which uses maternal and child education polygenic scores (derived from Lee et al., 2018) alongside home-visit parenting measures in the British Environmental Risk (E-Risk) Longitudinal Twin Study to test gene-environment correlation, genetic confounding, and genetic nurture in children's age-18 educational attainment. The initial E-Risk sample comprises `N = 1,116` families (`2,232` children, 56% monozygotic and 44% dizygotic twin pairs, 49% male), with `2,066` participants (93%) assessed at age 18 and `n = 860` European-descent families yielding mother-child genotype data. Supplementary Table 2 reports `n = 857` families in the gene-environment correlation models and `n = 821` families in the genetic confounding and genetic nurture models.

Canonical source anchors:

- `pmc_pmc7183873` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7183873&retmode=xml` (SHA-256: `ae02731a90e87bffa17d42fdb8ee822bf943e1f29691c10917fdb6b513e25fb5`)
- Supplemental files listed in the PMC media manifest (`CDEV-91-1745-s001.docx` for Table S1 and `CDEV-91-1745-s002.docx` for Table S2) and the linked bioRxiv preprint (`10.1101/489781`, posted December 9, 2018) were retrieved locally for secondary cross-verification.

## Audited Claims & Verbatim Quotes

All 14 kernel checks in `proof.json` anchor directly to verbatim excerpts in `pmc_pmc7183873`.

1. **Age-18 attrition tests (`chk-1` through `chk-4`)**: In Methods (`cdev13329-sec-0002`), the authors report that age-18 participants (`2,066 / 2,232 = 92.56%`, rounded to `93%`) did not differ from non-participants on baseline socioeconomic status (`χ² = .86, p = .65`), age-5 IQ scores (`t = .98, p = .33`), or age-5 behavioral and emotional problems (`t = .40, p = .69` and `t = .41, p = .68`):
   > "cohort was initially defined (χ 2 = .86, p = .65), age‐5 IQ scores ( t = .98, p = .33), age‐5 behavioral or emotional problems ( t = .40, p = .69 and t = .41, p = .68, respectively). The Joint South London and Maudsley"
2. **Parenting summary intercorrelations (`chk-5`)**: In Methods (`cdev13329-sec-0002`), the four standardized parenting summary measures are reported as positively correlated across `r = .44` to `.72` (mean `r = .60`, all `p < .01`):
   > "Parenting summary measures were positively correlated with each other (Table S1 ; mean correlation r = .60, range .44-.72, all statistically significant"
3. **Polygenic score and attainment associations (`chk-6` through `chk-9`)**: In Results (`cdev13329-sec-0009`), the authors report standardized dyadic SEM coefficients with 95% confidence intervals:
   > "children with higher polygenic scores completed higher levels of education (β = .26 [95% CI .22, .31], p < .01)."
   > "mothers’ and children’s education polygenic scores were correlated (β = .52 [95% CI .47, .57], p < .01)"
   > "mothers’ education polygenic scores were associated with their children’s educational attainment; this was the case (β = .22 [95% CI .16, .28], p < .01)."
   > "mothers’ education polygenic scores predicted their children’s educational attainment over and above children’s own polygenic scores (adjusted β = .11 [95% CI .04, .18], p < .01)."
4. **Table 2 genetic nurture mediation (`chk-10` through `chk-13`)**: Table 2 (`cdev13329-tbl-0002`) reports bootstrap 95% CIs (1,000 replications) for total, direct, and indirect effects across the four parenting domains and joint mediation:
   > "Direct effect .03 (-.03, .09) .09 (.02, .15) .07 (.00, .13) .09 (.02, .15) .03 (-.03, .09) Indirect effect .08 (.04, .12) .02 (-.01, .05) .04 (.01, .08) .02 (.00, .05) .08 (.04, .12) % Mediation 71"
5. **Statistical analysis specification (`chk-14`)**: Methods (`cdev13329-sec-0002`) specifies indistinguishable-dyad structural equation modeling in Mplus 8.2 adjusted for children's sex:
   > "We used structural equation models for dyads with indistinguishable members (Kenny, Kashy, & Cook, 2006 ) to test gene-environment correlation,"

## Deterministic Forensic Verification

Deterministic re-computation across all 14 kernel checks in `proof.json` yielded clean reproduction (`REPRODUCED_CLEAN`) with zero threshold-flipping or arithmetic anomalies:

- **NHST (`chk-1` to `chk-4`)**: Treating the age-5 continuous attrition comparisons on the full `N = 2,232` cohort (`df = 2230`) yields two-tailed `p = 0.3272` for `t = 0.98` (reported `.33`), `p = 0.6892` for `t = 0.40` (reported `.69`), and `p = 0.6818` for `t = 0.41` (reported `.68`). For the baseline socioeconomic status test (`χ² = 0.86`, reported `p = .65`), `df = 2` (the standard three-level E-Risk family SES index) yields `p = 0.6505`, matching the printed `.65` within rounding tolerance.
- **Correlation floor (`chk-5`)**: At `r = 0.44` and `df = 855` (`n = 857`), exact two-tailed `p < 0.0001`, consistent with `p < .01`.
- **Regression and mediation consistency (`chk-6` to `chk-13`)**: All eight standardized `β` and 95% CI tuples lie cleanly within their intervals (`β = 0.26` vs midpoint `0.265`; `0.52` vs `0.520`; `0.22` vs `0.220`; `0.11` vs `0.110`; `0.08` vs `0.080`; `0.09` vs `0.085`; `0.04` vs `0.045`; `0.02` vs `0.025`). Across all five Table 2 columns, `Direct effect + Indirect effect = Total effect` (`0.03 + 0.08 = 0.11`, `0.09 + 0.02 = 0.11`, `0.07 + 0.04 = 0.11`, `0.09 + 0.02 = 0.11`), and the indirect effects match `Path a * Path d` from Supplemental Table 2 (`0.16 * 0.48 = 0.0768`, `0.06 * 0.35 = 0.0210`, `0.10 * 0.42 = 0.0420`, `0.08 * 0.29 = 0.0232`).
- **LLM residue (`chk-14`)**: Full-text JATS XML scanning returned `0` unquoted assistant prompt or refusal hits.

Secondary offline checks outside the 14 `proof.json` kernel entries corroborated internal consistency: the 4x4 correlation matrix in Table S1 (`[1, .58, .72, .63; .58, 1, .60, .44; .72, .60, 1, .63; .63, .44, .63, 1]`) has a strictly positive minimum eigenvalue of `0.2790` (mean off-diagonal `r = 0.60`), all 45 parameter tuples in Table S2 pass CI containment and symmetry checks, and implied unadjusted-to-adjusted confounding reductions (`(.52-.48)/.52 = 7.7%`, `(.39-.36)/.39 = 7.7%`, `(.46-.43)/.46 = 6.5%`, `(.33-.30)/.33 = 9.1%`, mean `7.75%`) match the reported "approximately 8%" attenuation.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under the paper's structural equation model, maternal education-associated polygenic scores (`M_PGS`) affect child attainment (`EA`) through both genetic transmission (`c * f`, where `c = 0.52` and `f = 0.16` to `0.20`) and parenting-mediated environmental pathways (`a * d`, plus residual direct maternal path `e`). Because estimates are reported to two decimal places, the Table 2 percentage mediation entries (`71%`, `20%`, `39%`, `22%`, `70%`) reflect ratios of unrounded indirect and total effects rather than rounded two-decimal ratios (`0.08 / 0.11 = 72.7%`; `0.02 / 0.11 = 18.2%`; `0.04 / 0.11 = 36.4%`). Perturbing unrounded components within `±0.005` easily reproduces the printed integers (`0.078 / 0.110 = 70.9% -> 71%`, `0.022 / 0.110 = 20.0%`, `0.043 / 0.110 = 39.1% -> 39%`, `0.024 / 0.110 = 21.8% -> 22%`, and `0.077 / 0.110 = 70.0%`). Similarly, the child-PGS attainment CI `[.22, .31]` has midpoint `.265`, consistent with unrounded `β = 0.264` and `SE = 0.023` (`[0.219, 0.309]`). For the `R²` figures in Table S2, pure PGS-and-parenting path formulas account for `2.0%` to `30.1%` of variance, within `0.1` to `1.3` percentage points of the reported `R²` values (`1.9%` to `30.8%`), consistent with the inclusion of children's sex as a model covariate.

## Falsification Checks & Alternative Explanations

Before classifying any check as clean or discrepant, alternative specifications and external records were checked:

1. **Attrition degrees of freedom**: Using `df = 4` (from the five-level ACORN neighborhood index) for the `χ² = 0.86` SES test yields `p = 0.9302` rather than `.65`; however, the E-Risk study separately uses a three-level family socioeconomic index (`df = 2`), which reproduces `p = 0.6505` exactly. Because no `df` was printed in the prose, the three-level SES specification reconciles the figure.
2. **Preprint-to-publication drift**: Comparison with the December 9, 2018 bioRxiv preprint (`10.1101/489781v1`) shows identical sample count (`n = 860` genotyped families), identical 13 authors, and identical primary outcomes. Standardized estimates shifted by `0.01` to `0.02` (for example, Table 2 total effect `.12 [.05, .19]` to `.11 [.04, .18]`, cognitive stimulation mediation `75%` to `71%`), with no sample drop or outcome switch.
3. **Reference DOI verification**: Querying all 71 extracted reference DOIs against Crossref returned 69 direct author/title matches with zero retractions. Two DOIs returned HTTP 404: `10.1126/science.1235488.GWAS` (Rietveld et al., 2013, where `.GWAS` was appended as a copyedit suffix to the valid DOI `10.1126/science.1235488`) and `10.2383/28771` (Branigan et al., 2013 in *Social Forces*, indexed in Crossref under `10.1093/sf/sot076`). Both refer to genuine published articles rather than phantom references.
4. **Descriptive arithmetic**: Retention (`2066 / 2232 = 92.56% -> 93%`), ACORN shares (`25.6 + 5.3 + 29.6 + 13.4 + 26.1 = 100.0%`), QCF attainment levels (`3.4 + 18.5 + 29.3 + 48.9 = 100.1%`), and Table 1 reliability averages (`(0.76 + 0.78) / 2 = 0.77` for age-12 chaos) all balance. One minor notation difference appears between Table 1 (which labels speech-sample interrater agreement `κ = .90` and `κ = .84`) and Methods text (which labels the same values `r = .90` and `r = .84`).

## Limitations & Scope of Verdict

This audit is restricted to publicly available canonical XML (`PMC7183873`), supplemental Word tables (`CDEV-91-1745-s001.docx`, `CDEV-91-1745-s002.docx`), embedded figure images, Crossref reference metadata, and the linked bioRxiv preprint (`10.1101/489781v1`). Individual-level genotype, phenotype, and home-visit microdata from the E-Risk Longitudinal Twin Study are access-controlled and were not re-executed; consequently, raw sample-size conservation across ungenotyped subsets, Mplus model-fit chi-square statistics (`df`, RMSEA, CFI), and exact unrounded bootstrap distributions could not be independently recomputed. Within the scope of all reported summary statistics, test statistics, confidence intervals, correlation matrices, and bibliographic metadata, the published quantitative record reproduces cleanly without mathematical or structural contradictions.
