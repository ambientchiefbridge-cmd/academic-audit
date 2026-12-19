# Audit Report: Are foreign language learners' enjoyment and anxiety specific to the teacher? An investigation into the dynamics of learners' classroom emotions

- Work ID: `huma-dewaele-2020-cdd88e`
- Track: `humanities`
- DOI: `10.14746/ssllt.2020.10.1.3`
- Journal: Studies in Second Language Learning and Teaching, 10(1), 45-65 (2020)
- Verdict: FINDING_CONFIRMED (headline finding unaffected, Tier 2 table/statistical arithmetic)

## Target Work & Canonical Source Anchors

The canonical source is `pdf_huma-dewaele-2020-cdd88e` (`oa_pdf`), retrieved from `https://eprints.bbk.ac.uk/id/eprint/31513/1/DewaeleDewaele2020.pdf` with SHA-256 `5f6c883c98126032d54bd6d6d51481913efbd5afa08c6f363e001c8b11a2a09c` (21 pages, 8,475 words). Page 1 carries the published journal masthead (`SSLLT 10 (1). 2020. 45-65`, DOI `10.14746/ssllt.2020.10.1.3`). PDF metadata records creation on 2020-03-28 via PDF-XChange Printer, matching Crossref issue date 2020-03-29. Crossref lists both authors with identical ORCIDs: Jean-Marc Dewaele (`0000-0001-8480-0977`, Birkbeck, University of London) and Livia Dewaele (`0000-0001-6795-5299`, University of Chicago). No retraction, erratum, corrigendum, or PubPeer record was found.

The paper analyzes a subsample of 40 secondary school students (17 female and 23 male, with 17 from Dame Alice Owen's School and 23 from Westminster School) drawn from the 189-student sample in Dewaele, Witney, Saito, and Dewaele (2018). Each student had two teachers for the same foreign language (Main Teacher and Second Teacher) and completed one anonymous online questionnaire covering 10 Foreign Language Enjoyment (FLE) items, 8 Foreign Language Classroom Anxiety (FLCA) items, and 4 teacher-related predictor items. No raw data, open repository link (OSF, Zenodo, or IRIS), guest editor name, funding source, or peer-review dates are printed.

## Audited Claims & Verbatim Quotes

Seventeen printed inferential tests cover every t-statistic and correlation in the article. All quotes below are anchored verbatim to PDF pages 8, 9, 11, and 12 (journal pages 52, 53, 55, and 56):

- Sample size (PDF p. 8, p. 52): "The present sample is a subsample of 40 high school students (17 females, 23 males) extracted from the full sample of 189 participants in Dewaele et al. (2018)."
- Pearson correlation (PDF p. 9, p. 53): "These ratings were non-significantly positively correlated with self-reported results on their last major FL test (r (39) = .31, p = .053)."
- Overall FLE paired t-test (PDF p. 11, p. 55): "FLE was significantly higher with the Main Teacher than with the Second Teacher (t(39) = 3.01, p < .005), with Cohen's d = .360"
- Overall FLCA paired t-test (PDF p. 11, p. 55): "No differences emerged in FLCA in the classes of the Main Teacher and the Second Teacher (t(39) = .61, p = .55, Cohen's d = .04)"
- Table 1 rows (PDF p. 11, p. 55): "Teacher's frequency of FL use in class 3.21 .003 .575", "Attitude towards teacher 3.37 .003 .568", "Teacher's predictability -2.21 .033 .464", and "Learner proportion of time speaking 1.01 .323 .208".
- Table 2 rows (PDF p. 12, p. 56): "I'm not bored 3.00 .005 .516", "I enjoy it 2.90 .006 .492", "It's fun 2.52 .016 .430", "It's a positive environment 2.43 .020 .313", "We laugh a lot 2.08 .044 .293", "I'm proud of my accomplishments 1.60 .118 .211", "It's cool to know FL 1.36 .183 .105", "I'm a worthy member of group 0.96 .342 .131", "There is a good atmosphere 0.72 .474 .080", and "Peers are nice 0.00 1.000 0".
- Statistical method statement (PDF p. 10, p. 54): "We opted for the more powerful parametric statistics, taking into account that t-tests tolerate moderate violations to their normality assumption (Rosenkrantz, 2008, p. 478)."

## Deterministic Forensic Verification

Seventeen `nhst` kernel checks were executed using two-sided Student t distributions and rounding intervals of half a unit in the last printed digit (`t +/- 0.005`, `r +/- 0.005`, `p +/- 0.0005` or `+/- 0.005`). Fourteen checks return `REPRODUCED_CLEAN`, two return `MINOR_NHST_DRIFT`, and one returns `DF_SAMPLE_SIZE_MISMATCH`.

Main paired tests (df = 39) reproduce cleanly: FLE (`t = 3.01`, exact `p = 0.004563`, interval `[0.004503, 0.004625]`, printed `p < .005`) and FLCA (`t = 0.61`, exact `p = 0.545400`, interval `[0.542127, 0.548683]`, printed `p = .55`). All ten Table 2 item-level paired t-tests also reproduce at df = 39 within rounding. For three non-significant or higher-p Table 2 rows, exact p at the rounded t differs slightly from printed p (`1.36` gives `0.1816` vs `.183`, `0.96` gives `0.3430` vs `.342`, and `0.72` gives `0.4758` vs `.474`), but each printed value lies inside the `t +/- 0.005` interval.

Table 1 omits both a degrees-of-freedom column and item means or standard deviations. Under df = 39 (`N = 40`), rows 1 (`t = 3.21`, exact `p = 0.002657`, printed `.003`) and 3 (`t = -2.21`, exact `p = 0.033042`, printed `.033`) reproduce cleanly. Rows 2 and 4 do not:

- `chk_t1_attitude`: `t = 3.37` at df = 39 yields exact `p = 0.001705` (interval `[0.001681, 0.001729]`), versus printed `p = .003` (delta `0.001295`). Neither `alpha = 0.05`, `0.01`, nor `0.005` changes.
- `chk_t1_speaking`: `t = 1.01` at df = 39 yields exact `p = 0.318721` (interval `[0.316362, 0.321092]`), versus printed `p = .323` (delta `0.004279`). The non-significant decision is unchanged.
- `chk_r_test_score_df`: For `N = 40`, Pearson correlation has `df = N - 2 = 38`, not `39`. Evaluated literally at `df = 39` (`N = 41`), `r = 0.31` yields exact `p = 0.048555` (interval `[0.044856, 0.052497]`), which lies outside the rounding window of printed `.053`.

Additional non-kernel findings verified directly from the PDF and Crossref metadata:

1. Vector geometry of Figures 1, 2, and 3 (PDF pp. 11-13) shows series-constant error bars despite captions reading "Mean scores (and SD)". Measuring PDF drawing coordinates directly against gridlines gives Figure 1 Main Teacher bars both `20.88 pt` (`0.711` units) and Second Teacher bars both `24.00 pt` (`0.818` units). Figure 2 plots all six bars across both series at `20.64-20.88 pt` (`1.013-1.025` units). Figure 3 plots all five Main Teacher bars at `22.56-22.80 pt` (`0.914-0.924` units) and all five Second Teacher bars at `27.36-27.60 pt` (`1.108-1.118` units). The `0.24 pt` steps match 300-DPI raster grid quantization (`72 / 300`). By contrast, pooled SDs implied by `(M1 - M2) / d_reported` span `0.750` (FLE) to `1.227` (FLCA) in Figure 1 and `0.879` ("Positive environment") to `1.308` ("Not bored") in Figure 3, confirming that the plotted bars cannot represent each individual variable's SD.
2. Reference-list DOI verification across all 21 cited DOIs returned 19 valid records, 1 truncated DOI (`Horwitz, Horwitz, & Cope, 1986` omits `.1986.tb05256.x` from `10.1111/j.1540-4781`), and 1 title/DOI splice. The `Jiang, Y., & Dewaele, J.-M. (2020)` entry pairs the title of `10.1016/j.system.2019.02.017` (System, vol. 82, pp. 13-25, 2019) with the year, volume, and DOI of `10.1016/j.system.2020.102207` (System, vol. 89, article 102207, 2020, "The predictive power of sociobiographical and language variables on foreign language anxiety of Chinese university students"). The body text cites `(Jiang & Dewaele, 2019)` on p. 50 and `(Jiang & Dewaele, 2020)` on p. 57. Minor bibliographic notes include reversed author order on `Mercer & MacIntyre (2014)` (`10.14746/ssllt.2014.4.2.2`), a shortened subtitle on `Li, Jiang, & Dewaele (2018)` (`10.1016/j.system.2018.06.004`), and three distinct 2019 Dewaele multi-author entries cited without letter suffixes.
3. On p. 53 (PDF p. 9), the demographics sentence states participants were studying French (`N = 24`), Spanish (`N = 8`), and German (`N = 8`), which already sums to `40`, followed by "with smaller numbers studying Hindi, Italian, Japanese, Mandarin, Polish, Portuguese, and Russian." All other discrete demographic partitions (school, sex, multilingual count, peer rating, FL level) sum exactly to `40` (`100.0%`).
4. All four Kolmogorov-Smirnov normality tests on p. 54 (PDF p. 10) match SPSS's Lilliefors-corrected K-S test at `N = 40` (100,000 Monte Carlo draws: `D = 0.18 -> p = 0.0022`, `0.12 -> 0.1492`, `0.14 -> 0.0459`, `0.15 -> 0.0227`), although paired-difference normality is never tested directly.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Panel A of the mechanism diagram maps the degrees of freedom required for each Table 1 row to reproduce its printed three-decimal p-value given `t +/- 0.005`. Rows 1 (`df = 26-44`) and 3 (`df = 35-45`) span `df = 39`. Row 2 (`Attitude`, `t = 3.37`, printed `p = .003`) spans only `df = 18-24` (`n = 19-25`), while row 4 (`Speaking`, `t = 1.01`, printed `p = .323`) spans `df = 19-31` (`n = 20-32`). At `df = 39`, `p = .003` requires `t = 3.1656` (off by `0.2044` from `3.37`), whereas `p = .323` requires `t = 1.0010` (off by `0.0090` from `1.01`).

Panel B evaluates unadjusted multiple testing across the 10 paired item tests in Table 2 (and the 4 tests in Table 1). The manuscript applies no correction. Under Holm-Bonferroni at `alpha = 0.05` (`m = 10`), only 1 of 5 reported significant items survives ("I'm not bored", adjusted `p = 0.0469`). "I enjoy it" rises to `0.0549`, "It's fun" to `0.1275`, "It's a positive environment" to `0.1386`, and "We laugh a lot" to `0.2649`. Under Benjamini-Hochberg FDR (`m = 10`), 4 of 5 survive at `q < 0.05`, and "We laugh a lot" yields `q = 0.0883`. In Table 1 (`m = 4`), "FL use" (Holm `0.0080`, BH `0.0053`) and "Attitude" (Holm `0.0068`, BH `0.0053`) remain significant, and "Predictability" shifts from `0.0330` to Holm `0.0661` and BH `0.0441`.

## Falsification Checks & Alternative Explanations

We tested five alternative explanations for each confirmed discrepancy:

1. Undeclared missing data: Full-text searches found zero occurrences of `missing`, `exclud`, `omit`, `skip`, `blank`, `dropout`, `incomplete`, `pairwise`, or `listwise`. In the authors' earlier audit-verified paper on the parent `N = 189` dataset (`huma-dewaele-2017-bd27eb`), item counts for teacher attitude (`181/189`, 4.2% missing) and predictability (`182/189`, 3.7% missing) were slightly below 189. For Table 1 `Attitude` to match `p = .003` via missing data alone, 15 to 21 of 40 students (38% to 53%) would have had to skip the item. While Figure 2's calibrated Attitude means (`4.452`, `3.851`) fit `k/20` (`89/20`, `77/20`) as well as `k/40` (`178/40`, `154/40`), a 50% omission rate on a core predictor contradicts a reported `N = 40` study without missing-data disclosure. A copy-paste of `.003` from row 1 (`FL use`) or a `t` transcription error (`3.37` vs `3.17`) is a simpler alternative, though raw data would be needed to distinguish these causes.
2. One-tailed versus two-tailed tests: Every other paired t-test in Tables 1 and 2 matches two-tailed Student t distributions. One-tailed values for `t(39) = 3.37` (`0.000852`) and `t(39) = 1.01` (`0.159360`) diverge further from printed values.
3. Non-APA correlation notation: In `huma-dewaele-2017-bd27eb`, the same authors printed `r(188)` for `N = 189` (`N - 1` rather than `N - 2 = 187`). Printing `r(39)` for `N = 40` matches that exact habit. At `df = 38` (`N = 40`), `r = 0.31` yields `p = 0.051571` (interval `[0.047728, 0.055659]`), and at `df = 37` (`N = 39`, one missing score), `p = 0.054785` (interval `[0.050788, 0.059017]`). Both intervals contain `.053`.
4. Independent versus paired t-test: An independent-samples `t(78) = 3.37` gives `p = 0.001171`, which is further from `.003` than the paired test.
5. Multiple foreign languages in the `N = 40` cohort: The p. 53 sentence naming seven additional languages beyond French (24), Spanish (8), and German (8) could reflect students studying a second foreign language concurrently or wording carried over from `Dewaele et al. (2018)`. Without raw data, neither explanation can be ruled out.

## Limitations & Scope of Verdict

The `FINDING_CONFIRMED` verdict covers three deterministic checks: two Table 1 p-values drifting from `df = 39` (`chk_t1_attitude`, `chk_t1_speaking`) and one degrees-of-freedom mismatch (`chk_r_test_score_df`). Because the primary FLE (`t(39) = 3.01, p < .005`) and FLCA (`t(39) = 0.61, p = .55`) comparisons and all ten Table 2 rows reproduce at `df = 39` and no significance threshold flips, the headline finding is unaffected (`does_not_affect_headline`, `tier2_table_arithmetic`). Without raw questionnaire responses, this audit cannot recompute paired t-tests, Cronbach's alpha, non-parametric sensitivity tests, or exact variable-level SDs, nor can it resolve why the Table 1 rows drift or whether `r(39)` denotes `N - 1`. Series-constant error bars in Figures 1-3, the `Jiang & Dewaele (2020)` title/DOI splice, the truncated `Horwitz et al. (1986)` DOI, and the unadjusted Table 2 multiplicity results are recorded for reader review and fall outside the sealed NHST verdict codes. No allegation of intent is made. This audit bundle was produced by `antigravity-hourly` using deterministic verification scripts (`Apache-2.0` tooling, with report and structured proof released under `CC0-1.0`).
