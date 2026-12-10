# Audit Report: The other half of the story: effect size analysis in quantitative research

- Work ID: `educ-pmc3763001`
- Track: `education-policy`
- DOI: `10.1187/cbe.13-04-0082`
- PMCID: `PMC3763001`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc3763001` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3763001&retmode=xml` (SHA-256: `7eb824fb5f0eca5eca405e9ccf25a08892df15ea1dfe58a92eedde392b4d8508`)
- `oa_10_1037_1082_989x_8_4_492` (`openalex_canonical_json`): DOI `10.1037/1082-989X.8.4.492` (SHA-256: `f33dcc10e5d8cdd8e14fb0906cf736d3a8aa4e8d88f5f2dd8cf4389beaa4a289`)
- `oa_ret_10_1037_1082_989x_8_4_492` (`openalex_retraction_json`): DOI `10.1037/1082-989X.8.4.492` (SHA-256: `64927bd5321dcf2c6d85d86e90a160bebfe9f5df107da753033ed8764d733bcd`)
- `oa_10_1371_journal_pone_0056180` (`openalex_canonical_json`): DOI `10.1371/journal.pone.0056180` (SHA-256: `e7b758416489fa681056670e8d7e7c878c11b31dc080ded023191e16f62e5ad1`)
- `oa_ret_10_1371_journal_pone_0056180` (`openalex_retraction_json`): DOI `10.1371/journal.pone.0056180` (SHA-256: `66e30ae624f784aa3cfa8c03b8a60ce50cca32eb697f1be2d8ab48c8b18585b1`)

Maher, Markey, and Ebert-May (2013) is a methodological essay published in *CBE Life Sciences Education* explaining why quantitative biology education research should report effect sizes and confidence intervals alongside null-hypothesis significance tests. Rather than reporting an original empirical dataset or trial cohort, the paper illustrates statistical concepts using published literature examples (faculty teaching time from Williams 2003 and Kotrlik and Williams 2003; rainbow trout predation risk across eight replicate trials from Johnsson 1993 and Thomas and Juanes 1996), hypothetical odds-ratio calculations, qualitative benchmark cutoffs (Table 2), a dichotomous decision key (Figure 1), and a meta-analytic conversion box (Box 1). The JATS XML lists a publication year of 2013 with no embedded handling-editor or submission-date fields, zero ClinicalTrials.gov identifiers, zero linked code repositories, and 38 bibliography entries containing 13 explicit DOIs.

## Audited Claims & Verbatim Quotes

Canonical text and bibliography records extracted from `pmc_pmc3763001` anchor the verified claims:

1. Parametric test example in the main body (`.//body`):
   > "differences between actual and preferred teaching time were statistically significant ( t 154 = 2.20, p = 0.03), the effect size (Cohen's d = 0.09) was extremely small (see Tables 1 and 2 for effect size"
2. Reference `B30` in `.//ref[@id='B30']`:
   > "Rosenthal R Rubin DB r-equivalent: a simple effect size indicator Psychol Methods 2003 8 492 496 14664684 10.1037/1082-989X.8.4.492"
3. Reference `B35` in `.//ref[@id='B35']`:
   > "Tressoldi PE Giofré D Sella F Cumming G High impact = high statistical standards? Not necessarily so PLoS One 2013 8 e56180 23418533 10.1371/journal.pone.0056180 PMC3571951"

Additional inline quantitative statements verified directly against mathematical definitions include the nonparametric example from Johnsson (1993) in `.//body` ("Using eight replicate survivorship trials, Johnsson (1993) found no significant difference in the distribution of risk between the two size classes (Wilcoxon signed-rank test: T + = 29, p = 0.15).") and the odds-ratio comparison ("if odds control = 0.002 and odds treatment = 0.003, the increase is most likely not practically meaningful. On the other hand, if an odds control = 0.5 and the odds treatment = 0.75"). Table 2 presents standard qualitative thresholds from Cohen (1988, 1992) and Rosenthal (1996), and Table 3 lists five recommended reference works.

## Deterministic Forensic Verification

Five deterministic checks in `proof.json` evaluate the paper's numeric and bibliographic claims against canonical sources:

- `check_nhst_williams_2003` (`nhst`): Recomputing the two-tailed Student's t-distribution survival function for `t = 2.20` with `df1 = 154` yields `recomputed_p = 0.02929672`. Compared against `reported_p = 0.03` at two decimal places (half-ULP tolerance `0.005`), the absolute difference is `0.00070328`, with `p_consistent = true`, `decision_flip = false`, and verdict `REPRODUCED_CLEAN`.
- `check_citation_b30_rosenthal_rubin` (`citation_forensics`): Resolving DOI `10.1037/1082-989X.8.4.492` in OpenAlex matches authors Robert J. Rosenthal and Donald B. Rubin (2003) and title "requivalent: A simple effect size indicator." (title Jaccard `0.60`), returning `REPRODUCED_CLEAN`.
- `check_citation_b35_tressoldi` (`citation_forensics`): Resolving DOI `10.1371/journal.pone.0056180` in OpenAlex matches all four cited surnames (`Tressoldi`, `Giofre`, `Sella`, `Cumming`) and exact title (`title_jaccard = 1.0`), returning `REPRODUCED_CLEAN`.
- `check_retraction_b30_rosenthal_rubin` and `check_retraction_b35_tressoldi` (`structural_isomorphism`, mode `retracted_citation_dependency`): OpenAlex retraction snapshots confirm `canonical_is_retracted = false` for both references, returning `REPRODUCED_CLEAN`.

Outside the five JSON kernel entries, exact enumeration of the Wilcoxon signed-rank distribution for `n = 8` matched pairs (`2^8 = 256` symmetric sign assignments) yields 19 outcomes with `T+ >= 29` and 19 outcomes with `T+ <= 7`, giving a two-tailed probability of `38 / 256 = 0.1484375`, which rounds to the reported `p = 0.15`. Both odds-ratio examples in the body (`0.003 / 0.002 = 1.5` and `0.75 / 0.5 = 1.5`) also hold exactly. Screening all 13 explicit DOIs in the reference list against OpenAlex returned zero retracted entries and matching author/title metadata.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For `check_nhst_williams_2003`, a two-tailed p-value reported to two decimal places as `0.03` spans the rounding interval `[0.025, 0.035)`. At `df = 154`, two-tailed `t` values across `[2.126, 2.263]` map into `[0.025, 0.035)`, so `t = 2.20` sits comfortably near the center of the feasible interval. For a paired design with `N = 155` (`df = 154`), `d_z = t / sqrt(N) = 0.1767`, whereas Cohen's `d = 0.09` reported from Williams (2003) reflects standardizing by the raw pooled score standard deviation when pre/post or actual/preferred ratings are positively correlated (`r` near `0.87`), rather than by the difference-score standard deviation.

Visual inspection of the four PMC Open Data S3 raster images referenced by the XML (`345tbl1.jpg`, `345fig1.jpg`, `345eqn1.jpg`, and `345eqn2.jpg`) highlights one noteworthy typographical discrepancy outside the automated text and table kernels. In Box 1, the raster equation image `345eqn2.jpg` prints `r_equivalent = sqrt(t^2 / (t^2 - df))` with a minus sign in the denominator instead of the standard Rosenthal and Rubin (2003) identity `r_equivalent = sqrt(t^2 / (t^2 + df))`. Counterfactually, for any test with `t^2 < df` (such as the paper's own `t = 2.20, df = 154`, where `t^2 = 4.84`), the printed minus sign produces a negative denominator (`-149.16`) and an imaginary square root, whereas for `t^2 > df` it produces `r_equivalent > 1`. In addition, the Pearson's `r` formula inside raster image `345tbl1.jpg` writes `sum((X_i - X_bar)(Y_i - Y_bar)) / (SD_X SD_Y)`, omitting the `(N - 1)` or `N` sample-size factor in the denominator when `SD_X` and `SD_Y` denote standard deviations.

## Falsification Checks & Alternative Explanations

Before finalizing the `REPRODUCED_CLEAN` verdict for `check_nhst_williams_2003`, we checked tailedness (`tails = 2` vs `1`; one-tailed `p = 0.0146` would not round to `0.03`), rounded precision (`p_decimals = 2`), and degrees-of-freedom structure (`df = 154` consistent with `N = 155` paired observations in Williams 2003). For `check_citation_b30_rosenthal_rubin` and `check_citation_b35_tressoldi`, we confirmed exact DOI correspondence (`10.1037/1082-989X.8.4.492` and `10.1371/journal.pone.0056180`) in the JATS `<ref-list>` and verified that all 13 reference DOIs resolve to non-retracted works.

Regarding the raster equation typography in `345eqn2.jpg` and `345tbl1.jpg`, we checked whether Box 1's surrounding prose defines a modified variant of `r_equivalent`; the prose explicitly cites Rosenthal and Rubin (2003), confirming the standard definition applies and that the minus sign in `345eqn2.jpg` is a typesetting sign error in the graphic rather than an alternative estimator. Because `345eqn2.jpg` and `345tbl1.jpg` are raster JPEG images (`<inline-graphic>`) rather than inline JATS XML tables or statistical test tuples, they are excluded from the deterministic kernel check schema and documented here as visual scope notes.

## Limitations & Scope of Verdict

This audit covers the canonical JATS XML full text (`PMC3763001`), OpenAlex bibliographic and retraction records for the cited DOIs, exact arithmetic verification of inline test statistics and examples, and visual inspection of the four PMC Open Data S3 raster media files. Because the paper is a pedagogical essay without primary raw datasets, supplementary spreadsheets, contingency count tables (`Table 1` is an equation image, `Table 2` lists qualitative cutoffs, and `Table 3` lists recommended books and articles), or linked code repositories, dataset re-execution, GRIM/GRIMMER discrete-sample checks, and baseline-randomization tests are not applicable. The `REPRODUCED_CLEAN` verdict applies strictly to the audited NHST statistic and bibliographic/retraction checks recorded in `proof.json`, qualified by the out-of-kernel typographic observations in `345eqn2.jpg` and `345tbl1.jpg`.
