# Audit Report: Linguistic analysis of project ownership for undergraduate research experiences

- Work ID: `educ-pmc3516793`
- Track: `education-policy`
- DOI: `10.1187/cbe.12-04-0043`
- PMCID: `PMC3516793`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc3516793` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3516793&retmode=xml` (SHA-256: `1e38666271c6091fd0cad3dd743ec91b768e9907c1a31106053867ae8ca25f52`)

Hanauer, Frederick, Fotinakes, and Strobel (2012) analyzed transcribed interviews from 49 Yale University undergraduates enrolled across three laboratory settings: an inquiry-based field course (`Group A`, n = 17), independent faculty-laboratory research (`Group B`, n = 16), and standard organic chemistry or biochemistry laboratory courses (`Group C`, n = 16). Interviews conducted in 2008 were coded into 14 content categories (inter-rater Cohen's kappa = 0.61, p < 0.01) and scored with Linguistic Inquiry and Word Count (LIWC2007) across four linguistic variables: Personal Pronouns, Emotional Words, Cognitive Lexicon, and Insight Words. Canonical JATS XML metadata lists receipt on 2012-04-11, acceptance on 2012-09-10 (152-day turnaround), cover publication on 2012-12-03, handling editor Hannah Sevian, and Howard Hughes Medical Institute funding. A three-page descriptive Supplemental Material PDF (`supp_11.4.378_CombinedSupMats.pdf`) accompanies the article on PMC S3 without raw transcript microdata.

## Audited Claims & Verbatim Quotes

Primary statistical claims and descriptive summary statistics anchor directly to `.//body` and `.//table-wrap[@id='T2']` in `pmc_pmc3516793`:

- Sample allocation: `"female students and two or fewer African-American or Hispanic participants in each group. A total of 49 students participated in this study: 17 in group A, 16 in group B, and 16 in group C."`
- Multivariate and univariate F-tests: `"a one-way multivariate analysis of variance (MANOVA) was calculated using the student group as the independent variable and First-person Pronouns, Emotional Words, Cognitive Lexicon, and Insight Words as four dependent variables. Hotellings’ T 2 multivariate generalization of the univariate t value was used."` and `"Significant differences were found for First-person Pronoun usage ( F (2, 46) = 10.33, p < 0.01) and Emotional Words ( F (2, 46) = 3.62, p < 0.035)."`
- Table 2 group means and SDs (`.//table-wrap[@id='T2']`): `"Personal Pronouns 5.03 (1.33) 3.91 (1.12) 2.96 (1.53) Emotional Words 4.3 (0.97) 3.88 (1.1) 3.37 (1.06) Cognitive Lexicon 21.42 (1.5) 21.54 (2.2) 22.93 (2.82) Insight Words 3.4 (1.14) 3.23 (0.94) 3.32 (1.58)"`
- Table 1 content category percentages (`.//table-wrap[@id='T1']`) and Discussion career-tracking percentages for Groups A (`88%`, `18%`, `53%`, `18%`, `12%`, `76%`) and B (`63%`, `25%`, `38%`, `6%`, `31%`).

## Deterministic Forensic Verification

All five deterministic forensic checks in `proof.json` executed cleanly with `REPRODUCED_CLEAN` verdicts:

1. **NHST consistency (`chk_nhst_pronouns`)**: For `F(2, 46) = 10.33`, exact analytical `p = 0.00019703`, matching reported `p < 0.01`. Degrees of freedom conserve `df1 = k - 1 = 2` and `df2 = N - k = 49 - 3 = 46`.
2. **NHST consistency (`chk_nhst_emotion`)**: For `F(2, 46) = 3.62`, exact analytical `p = 0.0346701`, satisfying reported `p < 0.035` with exact degrees-of-freedom conservation.
3. **Variance dispersion (`chk_synth_table2_variance`)**: Testing Table 2 Personal Pronouns SDs (`1.33`, `1.12`, `1.53`; `n = 17, 16, 16`) for variance hyper-uniformity yields Bartlett `B = 1.3973` (`p_left = 0.5027`; rounding-guarded `p_left = 0.5200`), well above the hyper-uniformity threshold (`p < 0.0005`).
4. **Editorial timeline (`chk_editorial_timeline`)**: Receipt (`2012-04-11`), acceptance (`2012-09-10`, 152 days), and cover date (`2012-12-03`) are strictly chronological. Zero of the 30 references cite handling editor Hannah Sevian.
5. **Text integrity (`chk_llm_residue`)**: Full-text screening of the 2012 JATS XML returned zero conversational AI prompt-residue hits.

Secondary manual arithmetic checks confirmed that all three columns of Table 1 sum exactly to `100.0%` (`100.0`, `100.0`, `100.0`), and all Discussion persistence percentages map exactly to integer student counts out of `n = 17` (`15/17`, `3/17`, `9/17`, `3/17`, `2/17`, `13/17`) and `n = 16` (`10/16`, `4/16`, `6/16`, `1/16`, `5/16`). Both bibliography entries carrying DOIs (`10.1126/science.1123580` and `10.1187/cbe.08-04-0018`) resolved cleanly via Crossref to their exact cited authors and titles with no retraction or correction notices.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Recomputing one-way ANOVA F-ratios directly from Table 2 summary means and SDs reveals a modest numerical gap relative to the reported MANOVA univariate F-statistics without altering any statistical inference. For Personal Pronouns (`5.03 ± 1.33`, `3.91 ± 1.12`, `2.96 ± 1.53`), Table 2 yields `F(2, 46) = 9.9191` (`MS_between = 17.7319`, `MS_within = 1.7877`, `p = 0.000262 < 0.01`), and perturbing every cell across its full two-decimal rounding interval (`±0.005`) bounds `F` to `[9.7479, 10.0933]`, slightly below reported `10.33` (implied `MS_within = 1.7165`). For Emotional Words (`4.3 ± 0.97`, `3.88 ± 1.1`, `3.37 ± 1.06`), point-estimate ANOVA yields `F(2, 46) = 3.2802` (`p = 0.046589 < 0.05`); if `4.3` and `1.1` reflect one-decimal rounding (`±0.05`), the feasible interval `[2.7995, 3.8222]` spans reported `3.62`, whereas under two-decimal bounds (`±0.005`), the interval `[3.1783, 3.3849]` falls below `3.62`. Importantly, Scheffe and LSD post-hoc comparisons recomputed from Table 2 `MS_within` preserve the exact reported significance pattern: `A vs C` remains significant under Scheffe for both Personal Pronouns (`p = 0.0003`) and Emotional Words (`p = 0.0468`), `A vs B` remains non-significant under Scheffe (`p = 0.0656` and `p = 0.5176`), and `A vs B` is significant under LSD for Personal Pronouns (`p = 0.0203`).

## Falsification Checks & Alternative Explanations

Before finalizing the `REPRODUCED_CLEAN` verdict, benign explanations for every potential discrepancy were tested. First, the Table 2 vs. reported F-ratio gap (`9.92` vs. `10.33`; `3.28` vs. `3.62`) cannot be explained by population (`1/n`) rather than sample (`1/(n-1)`) SD reporting in Table 2, because population SDs underestimate sample SDs, meaning `SS_within = n * SD_pop^2` is larger than `(n-1) * SD^2` and produces a smaller `F` (`9.31`), not a larger one. Conversely, a modest scale transformation prior to MANOVA (common for percentage outcomes), unreported rounding of intermediate statistics, or a single-digit transcription difference in one Table 2 SD could account for a 4%–10% variance difference without affecting `p < 0.05`. Second, Hotelling's `T^2 = 0.80` aligns closely with the sum of univariate `H/E` ratios (`0.710`) and converts via Pillai's F-approximation for four dependent variables and three groups to `F(8, 84) = 4.20` (`p = 0.000288 < 0.01`). Third, the JATS `pub-date` fallback `2012-01-01` arises solely from `<season>Winter</season><year>2012</year>` lacking a day/month tag; the explicit `cover-date` (`December 3, 2012`) and `pmc-release` (`2012-12-01`) confirm normal chronological publication.

## Limitations & Scope of Verdict

This audit verified the published JATS XML text, summary tables, reported NHST statistics, editorial metadata, and two DOI-bearing references against deterministic algebraic and statistical bounds. Raw LIWC2007 participant-level scores and interview transcripts were not deposited publicly, preventing direct microdata re-execution of Box's M, Levene's test, MANOVA, Cohen's kappa (`0.61`), or resolution of the non-decision-flipping Table 2 vs. MANOVA F-ratio difference (`9.92` vs. `10.33`; `3.28` vs. `3.62`). One minor prose-to-table discrepancy was also observed: the Results text states that Group A was the only group to make Category 8 statements, whereas Table 1 lists `6.2%` for Group A, `0.9%` for Group B, and `0%` for Group C. Because none of the verified checks reveal a mathematical impossibility or significance reversal, the bundle is sealed as `REPRODUCED_CLEAN`.
