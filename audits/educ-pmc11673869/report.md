# Audit Report: Growth Mindset and Job Crafting: A Trait Activation Perspective with Job Autonomy as Moderator

- Work ID: `educ-pmc11673869`
- Track: `education-policy`
- DOI: `10.3390/bs14121221`
- PMCID: `PMC11673869`
- OpenAlex ID: `W4405527978`
- Journal: Behavioral sciences (Basel, Switzerland)

## Target Work & Canonical Source Anchors

All 18 deterministic checks sealed across the published tables, test statistics, demographic counts, correlation matrix, citations, timeline, and disclosure statements in Yu et al. (2024) return `REPRODUCED_CLEAN`. The study tests whether growth mindset predicts job crafting with job autonomy as a moderator across an online experiment (`N = 180` valid responses out of `200` recruited) and a three-wave longitudinal survey (`N = 236` complete responses across T1, T2, and T3 out of `500` initial consents). Four unmodeled reporting and access issues remain outside automated kernel checks: the public OSF data link (`https://osf.io/fzmjd/`) returns `HTTP 401 Unauthorized`, Section 4 prints `(beta = 0.05, p < 0.001)` for the low-autonomy simple slope despite standard errors near `0.04` to `0.05` in Table 5, Table 5 mixes standardized slopes with unstandardized standard errors, and Table 2 uses `174` residual degrees of freedom rather than `173` for three listed covariates.

JATS front matter lists seven authors at Southwest University (`https://ror.org/01kj4z117`), with ORCID coverage across five authors in JATS XML and OpenAlex: Yu Tao (`0000-0003-2716-653X`), Liu Jie (`0000-0001-9527-8854`), Wu Yuzhen (`0000-0002-2157-6776`), Wang Yun (`0009-0006-0311-0450`), and Pan Xiaofu (`0000-0003-4120-5945`). Two academic editors in `contrib-group[2]` (`Rona Hart` and `Dan Hart`) are verified `contrib-type="editor"` entries, not co-authors. Peer review spanned 39 days from submission (`2024-11-04`) to revision and acceptance (`2024-12-13`), followed five days later by publication (`2024-12-18`). Five canonical sources anchor this audit:

- `pmc_pmc11673869` (`jats_xml`, NCBI E-utilities full text): `ab4d9a592808898fb7892fc35892714fea3caec7f27d3a18b82e6d8c1181ce43`
- `oa_ref4_wrzesniewski2001` (`openalex_canonical_json`, Wrzesniewski and Dutton, 2001, `W2113953571`): `db9de63eaef3178a5a849fbf88a1507d40d50a4828994321fd631ade88cf8c36`
- `oa_ref32_tett2000` (`openalex_canonical_json`, Tett and Guterman, 2000, `W1973736965`): `0ffa55efcb0a47d443bc5ad683d4f782dd83995c50623dc203a17dca034d7294`
- `oa_ref36_bindl2019` (`openalex_canonical_json`, Bindl et al., 2019, `W2890320106`): `c3c7f438cfc7ff6010a71afafb2cef4f90596aac77537dafcecd72167f04822d`
- `oa_pmc9518163` (`jats_xml`, Yu et al., 2022, `PMC9518163` COI comparator): `33360e31e37ae1aa324bb88dfbf463386bf360bc8bb3049b02b338c0640b0033`

## Audited Claims & Verbatim Quotes

Primary statistical and methodological statements were anchored verbatim in `pmc_pmc11673869` before running verification scripts:

- Study 1 scales and manipulation checks (Section 3 and Table 1): Growth mindset used an eight-item, six-point scale ("higher aggregated scores, with fixed-mindset items reversed, indicated a stronger growth mindset of work ability"), job autonomy used a three-item, five-point scale, and job crafting used a four-item, six-point scale. Table 1 compares `83` growth-mindset participants (`M = 5.07, SD = 0.64`) against `97` fixed-mindset participants (`M = 2.75, SD = 0.91`, `t = 19.39 ***`) and `95` high-autonomy participants (`M = 4.48, SD = 0.37`) against `85` low-autonomy participants (`M = 1.73, SD = 0.72`, `t = 32.62 ***`).
- Study 1 ANCOVA and simple effects (Section 3 and Table 2): Section 3 reports that "An analysis of variance (ANOVA) was conducted with the growth mindset as the independent variable; the job autonomy group as the moderating variable; gender, age, and education as covariates; and job crafting as the dependent variable." It gives a main effect of `F (1, 174) = 17.24, p < 0.001`, an interaction of `F (1, 174) = 18.25, p < 0.001`, a low-autonomy simple effect of `F (1, 174) = 0, p = 0.989` (`M = 2.47` in both groups), and a high-autonomy simple effect of `F (1, 174) = 37.85, p < 0.001` (`M = 5.23` vs. `4.15`).
- Study 2 sampling, descriptives, and regression (Section 4, Tables 3 to 5, and Figure 1): Out of `500` T1 consents, `484` passed T1 (`96.80%`), `374` completed T2 (`77.27%`), and `236` completed T3 (`63.10%`; overall `47.20%`). Table 3 reports `77` male (`32.6%`) and `159` female (`67.4%`) respondents. Table 4 gives `N = 236` means, standard deviations, and six-variable Pearson correlations (`r = 0.39` for growth mindset and job autonomy; `r = 0.42` for growth mindset and job crafting; `r = 0.51` for job autonomy and job crafting). Table 5 reports Model 1 (`R^2 = 0.00, F = 0.23`), Model 2 (`R^2 = 0.18, F = 12.25 ***`, growth mindset `0.42 ***`, `SE = 0.04`), and Model 3 (`R^2 = 0.35, F = 20.87 ***`, growth mindset `0.22 ***`, `SE = 0.04`; job autonomy `0.37 ***`, `SE = 0.05`; interaction `0.17 ***`, `SE = 0.05`). Section 4 adds that at "low levels of job autonomy, the effect of growth mindset on job crafting is minimal (beta = 0.05, p < 0.001)" and at high autonomy `beta = 0.39, p < 0.001`.
- Ethics, funding, and data availability (Back matter): Support comes from `Fundamental Research Funds for the Central Universities` (`SWU1709380` and `SWU2009106`), Southwest University ethics approval code is `H24190`, `Data Availability Statement` points to `https://osf.io/fzmjd/`, and authors declare no conflicts of interest.

## Deterministic Forensic Verification

All 18 checks in `proof.json` reproduce cleanly across four examined layers (`jats_xml`, `statistical_tables`, `citation_and_references`, and `funding_and_coi`):

| Audited Domain | Sealed Checks | Sample / Parameters | Recomputed Result | Verdict |
| --- | --- | --- | --- | --- |
| Study 1 t-tests | `chk_t1_mindset_t`, `chk_t1_autonomy_t` | `t(178) = 19.39` and `32.62`, `p < 0.001` | Exact `p < 1e-44`; summary Student `t = 19.47, 32.72` | `REPRODUCED_CLEAN` |
| Study 1 and 2 F / r | `chk_t2_anova_f_high`, `chk_t5_m3_f`, `chk_t4_corr_gm_jc` | `F(1,174)=37.85`, `F(6,229)=20.87`, `r(234)=0.42` | Exact `p = 1.0e-8`, `< 1e-17`, `1.68e-11` | `REPRODUCED_CLEAN` |
| Likert granularity | `chk_grim_t1_growth`, `chk_grimmer_t1_fixed`, `chk_sprite_t2_growth_high` | `N = 83, 97, 46`; items `8, 8, 4`; scale `1` to `6` | All 13 means and SDs in Tables 1, 2, 4 feasible | `REPRODUCED_CLEAN` |
| Table 3 demographics | `chk_t3_gender`, `chk_t3_age` | `77/159`, `21/176/27/12` (`N = 236`) | Exact percentages (`32.6/67.4`, `8.9/74.6/11.4/5.1`) | `REPRODUCED_CLEAN` |
| Table 4 PSD and Model 2 | `chk_t4_corr_psd`, `chk_reg_t5_m2` | 6x6 `corr_matrix`; Model 2 `F = 12.25`, `R^2 = 0.18` | `min_eig = 0.4795`; `0` infeasible `3x3` triples | `REPRODUCED_CLEAN` |
| Core citations (refs 4, 32, 36) | `chk_citation_wrzesniewski2001`, `chk_citation_tett2000`, `chk_citation_bindl2019` | OpenAlex canonical DOIs and titles | Title Jaccard `1.0`; `71/71` DOIs non-retracted | `REPRODUCED_CLEAN` |
| Funding, COI, timeline, LLM | `chk_coi_intra_xml`, `chk_editorial_timeline`, `chk_llm_residue` | FundRef, 39-day review, JATS text scan | Zero corporate omissions; zero AI boilerplate | `REPRODUCED_CLEAN` |

Auxiliary checks outside `proof.json` also reconcile demographic rates: Study 2 retention rates (`484/500 = 96.80%`, `374/484 = 77.27%`, `236/374 = 63.10%`, and `236/500 = 47.20%`) are exact to two decimals. Table 4 education (`1*21 + 2*164 + 3*51` divided by `236`) equals `M = 2.13, SD = 0.54`, matching Table 4 (`2.13, 0.54`). All seven significance stars in Table 4 match exact two-tailed p-values at `df = 234` (`r = 0.13` gives `p = 0.046`, and `r = 0.18` gives `p = 0.0056`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Inspecting three statistical nuances explains apparent Table 1 to Table 5 tensions without altering study conclusions:

First, precheck flagged `F(1, 174) = 0, p = 0.989` (`recomputed_p = 1.0`, `abs_p_delta = 0.011`) because `F` was printed as `0`. For `df = (1, 174)`, `p = 0.989` corresponds to `F = 0.000191`, which rounds to `0` at zero or two decimal places and matches identical cell means (`M = 2.47` vs. `2.47`) in Table 2. Second, Table 2 reports `df2 = 174` across four cells (`N = 180`), which leaves `174 = 180 - 6` rather than `173 = 180 - 7` for an ANCOVA with three covariates (gender, age, education). Using `df2 = 173` instead of `174` leaves every significant F-test (`17.24, 18.25, 37.85`) below `p = 0.0001`. Third, comparing OLS covariance reconstruction from Table 4 correlations (`N = 236`) against Table 5 shows that Table 5 mixes standardized `beta` coefficients (`0.42` in Model 2 vs. unstandardized `0.2814`) with unstandardized `SE`s (`0.04` equals `(0.48/0.72) * 0.0596`) computed with categorical `Age` (`1` to `4`, `SD = 0.626`, yielding `SE = 0.05` instead of `0.005` for `SD = 6.35`). Visually reading the Figure 1 jpg points (`Low GM, Low JA = 3.63`, `High GM, Low JA = 3.73`, `Low GM, High JA = 4.03`, `High GM, High JA = 4.81`) recovers exact centered formula values `4.05 +/- 0.22 +/- 0.37 +/- 0.17` at `(x, z) = (+/-1, +/-1)`. However, the low-autonomy simple slope `0.22 - 0.17 = 0.05` reported in Section 4 with `p < 0.001` cannot achieve `|t| >= 3.334` (`df = 229`) from Table 5 standard errors (`SE(GM) = 0.04`, `SE(Int) = 0.05`; orthogonal `SE = 0.064`, `t = 0.781, p = 0.436`), indicating a likely p-value transcription error on the non-significant simple slope (consistent with Study 1's `p = 0.989`). No existing kernel module tests implied simple slopes lacking printed `t` or `SE` values.

## Falsification Checks & Alternative Explanations

Adversarial cross-checks evaluated five prior confirmed findings linked in `priority_profile.json` and external bibliographic records:

- Linked team false-positive check: `priority_profile.json` flags a co-author link (`Liu J & Wang Y`) to `clin-pmc9156739` (`CONTINGENCY_MARGIN_IMPOSSIBILITY`). Author inspection confirms distinct researchers (`Jieqiong Liu` and `Ying Wang` at Sun Yat-sen Memorial Hospital in Guangzhou) rather than `Liu Jie` and `Wang Yun` at Southwest University in Chongqing.
- Venue and funder cross-audit context: Prior `Behavioral sciences` findings (`educ-pmc7602962`, `educ-pmc9855184`, `psyc-pmc13404438`) and one funder-linked finding (`educ-pmc12804192`) involved `DECISION_P_MISMATCH`, `REGRESSION_CI_STAT_IMPOSSIBILITY`, and `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`. Testing all `t`, `F`, and `r` statistics (aside from zero-rounded `F = 0` and unmodeled low-autonomy simple-slope `p < 0.001`) found zero decision reversals in `PMC11673869`, and all Table 3 margins sum cleanly.
- Scale-item falsification for GRIM/GRIMMER/SPRITE: Naive single-item divisor checks fail on multi-item Likert scales, whereas testing exact item counts (`8`, `3`, `4`, `16`) passes all `13` published mean/SD pairs in Tables 1, 2, and 4 cleanly.
- Reference and lab sweep: Batch OpenAlex lookup resolved `71/71` unique cited DOIs with zero retractions, Crossref checks matched the remaining `10` DOI-less books and articles (`B7` through `B69`), and a lab sweep for senior author Pan Xiaofu (`A5007610447`, `22` PMC papers, `68` figures, `309` subpanels) found zero confirmed discrepancies. Checking Yu Tao's `PMC9518163` XML confirmed consistent `no conflict of interest` disclosures and zero text overlap in Study 1/Study 2 methods.

## Limitations & Scope of Verdict

Three material boundaries apply to this `REPRODUCED_CLEAN` verdict. First, the OSF data URL reported in the Data Availability Statement (`https://osf.io/fzmjd/`) returns `HTTP 401 Unauthorized` via OSF API v2 (`https://api.osf.io/v2/nodes/fzmjd/`), preventing independent re-execution of SPSS `PROCESS 2.13` regressions and raw participant screening (`reexecution_sandbox` is excluded from scope). Second, the four unmodeled technical issues documented above (`osf.io/fzmjd` HTTP `401`, the simple slope `beta = 0.05, p < 0.001` vs. orthogonal `SE = 0.064`, Table 5's standardized-beta / unstandardized-SE mixing, and `df2 = 174` vs. `173` for three covariates) sit outside current sealed kernel predicates and are reported transparently rather than suppressed. Third, clinical-trial registry checks (`nct_ids: []`) and blot/gel diagnostics do not apply to behavioral survey and vignette experiments.

## License & AI-Assistance Disclosure

The audit record, verification report, and SVG diagram in this bundle are dedicated to the public domain under `CC0-1.0`. Harness verification scripts are licensed under `Apache-2.0`. An AI auditing agent (`antigravity-hourly`) assisted with JATS XML extraction, OSF API status checking, OpenAlex/Crossref bibliographic verification, statistical checks, and drafting this report, with all anchored quotes and recomputed numbers verified deterministically.
