# Audit Report: Trends in US home food preparation and consumption: analysis of national nutrition surveys and time use studies from 1965–1966 to 2007–2008

- Work ID: `appl-pmc3639863`
- Track: `applied-econ`
- DOI: `10.1186/1475-2891-12-45`
- PMCID: `PMC3639863`
- Journal: Nutrition Journal

## Target Work & Canonical Source Anchors

- `pmc_pmc3639863` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3639863&retmode=xml` (SHA-256: `187d87fd6e14a019509ed7b358a0dd4e891266f5ab97436e59b78adc63c943fc`)

This audit examines Smith et al. / Taillie, Ng, and Popkin (2013), "Trends in US home food preparation and consumption: analysis of national nutrition surveys and time use studies from 1965–1966 to 2007–2008," published in Nutrition Journal (2013; 12:45; DOI: `10.1186/1475-2891-12-45`; PMCID: `PMC3639863`; OpenAlex: `W2142408683`). The study analyzes repeated cross-sectional data for US adults aged 19 to 60 years across six national dietary surveys (`n = 38,565`: HFCS 1965–1966 `n = 4,114`, NFCS 1977–1978 `n = 12,935`, CSFII 1989–1991 `n = 7,750`, CSFII 1994–1996 `n = 6,894`, NHANES 2003–2004 `n = 3,138`, NHANES 2007–2008 `n = 3,734`) and six harmonized national time-use studies (`n = 55,424`: MCTRP 1965–1966 `n = 1,888`, AUTP 1975–1976 `n = 3,190`, AUTP 1985–1986 `n = 2,391`, NHAPS/NTDS 1992–1995 `n = 6,291`, ATUS 2003–2004 `n = 24,382`, ATUS 2007–2008 `n = 17,282`). JATS XML front matter records manuscript receipt on `2012-11-19`, acceptance on `2013-04-04` (`136` days turnaround), and electronic publication on `2013-04-11`, with `is_retracted: false` in OpenAlex. Canonical verification relies on the SHA-256-verified JATS XML (`pmc_pmc3639863`), supplemented by inspection of the PMC S3 Figure 1 image (`1475-2891-12-45-1.jpg`, SHA-256 `c2f0bd1b34cdea5a8da8404fdfc7f8bf8c3ef15d4c814578b2e5e1c1c0ff44ff`) and Online Supplement Word document (`1475-2891-12-45-S1.doc`, SHA-256 `8ae1bb048fdaf83eae4a81a78eca815d4190fce9182edc52ea0b2388af37eb7b`).

## Audited Claims & Verbatim Quotes

Six checks in `proof.json` anchor directly to JATS XML XPaths in `pmc_pmc3639863`:

1. Statistical analysis methods (`/pmc-articleset/article/body/sec[2]/sec[5]`): `"Using survey commands to account for survey design and adjust results to be nationally representative, t -tests were conducted to test differences between ratios of the means for each survey year with a two-sided significance level of ≤0.01."`
2. Table 2 mean time spent cooking among female cooks (`/pmc-articleset/article/body/sec[3]/sec[2]/table-wrap/table/tbody/tr[11]`): `"Female 112.8 2.2 100.6 ab 2.0 82.8 ab 2.1 64.7 ab 1.3 67.1 ab 0.6 65.6 ab 0.8"` (with `1965–2007` change `−47.2`), paired with Table 2 footnote (`/pmc-articleset/article/body/sec[3]/sec[2]/table-wrap/table-wrap-foot`): `"b Mean differed significantly from previous survey, p ≤ 0.01 ( t -test)."` Both `2003–2004` (`67.1`, SE `0.6`) and `2007–2008` (`65.6`, SE `0.8`) carry superscript `b`.
3. Control NHST checks in Table 2: female proportion cooking (`/table/tbody/tr[3]`): `"Female 92.3 0.8 88.4 ab 0.8 84.7 ab 1.1 67.3 ab 0.8 69.0 a 0.4 67.7 a 0.6"`, and 2007–2008 low- versus high-income cooking time (`/table`): `"Low 98.7 5.1 ... 64.0 ac 1.7 −34.7 Middle 98.0 2.8 ... 55.5 a 0.9 −34.5 High 92.6 3.8 ... 56.5 ac 1.0"`.
4. Additional verbatim prose and table values examined outside the kernel schema: Results text (`"time spent cooking increased from 37.4 min/day to 45.0 min/day"` vs `36.7` in Table 2; `"with low, middle and high income groups showing a decline of 35-36 min/day"` vs `98.0` to `55.5 = -42.5` for middle income in Table 2), Table 2 male proportion cooking (`28.6` to `41.7`, reported change `+13.7` vs `41.7 - 28.6 = +13.1`), Table 1 NFCS 1977–1978 income shares (`13.7%`, `26.7%`, `49.6%`, sum `90.0%`), and Supplemental Table S1 male home-energy share (`2003–2004`: `65.9`, SE `1.0`, marked `ab` vs `1994–1996`: `66.1`, SE `0.9`).

## Deterministic Forensic Verification

Two independent-sample t-test checks confirm `DECISION_P_MISMATCH` under the base-branch `nhst` kernel (`stat_consistency.py`), while four control checks reproduce cleanly:

```
check_id                                      kernel                         verdict              computed_result
chk-table2-female-time-2003-vs-1992-nhst      nhst                           DECISION_P_MISMATCH  |t|=1.6762, df=3335, p=0.09379 vs p<=0.01 (b)
chk-table2-female-time-2007-vs-2003-nhst      nhst                           DECISION_P_MISMATCH  |t|=1.5000, df=11848, p=0.13364 vs p<=0.01 (b)
chk-table2-female-prop-1992-vs-1985-nhst-clean nhst                          REPRODUCED_CLEAN     |t|=12.7927, df=3500, p<0.0001 (matches b)
chk-table2-low-vs-high-time-2007-nhst-clean   nhst                           REPRODUCED_CLEAN     |t|=3.8027, df=4500, p=0.000145 (matches c)
chk-llm-prompt-residue-clean                  llm_and_reference_forensics    REPRODUCED_CLEAN     0 prompt/refusal boilerplate hits
chk-review-timeline-clean                     editorial_and_cartel_forensics REPRODUCED_CLEAN     136-day turnaround, chronological order valid
```

Because the 1992–1995 NHAPS/NTDS (`n = 6,291`), 2003–2004 ATUS (`n = 24,382`), and 2007–2008 ATUS (`n = 17,282`) are independent cross-sectional probability samples, the standard error of a period-to-period difference equals `sqrt(SE_2^2 + SE_1^2)`. For `chk-table2-female-time-2003-vs-1992-nhst`, `(67.1 - 64.7) / sqrt(0.6^2 + 1.3^2) = 2.4 / 1.4318 = 1.6762`, giving two-sided `p = 0.09379` at Welch-Satterthwaite `df = 3,335`, contradicting superscript `b` (`p <= 0.01`) and also exceeding `alpha = 0.05`. For `chk-table2-female-time-2007-vs-2003-nhst`, `(65.6 - 67.1) / sqrt(0.8^2 + 0.6^2) = -1.5 / 1.0000 = -1.5000`, giving two-sided `p = 0.13364` at `df = 11,848`, likewise failing both `p <= 0.01` and `alpha = 0.05`.

In addition, direct arithmetic inspection documents six non-kernel discrepancies: (a) Table 2 middle-income cooking time declines from `98.0` to `55.5` min/day (`-42.5` min/day), yet the `Change 1965-2007` column prints `-34.5` (`8.0` min/day gap), and Results text reports `"35-36 min/day"`; (b) Table 2 male cooking proportion rises from `28.6%` to `41.7%` (`+13.1` percentage points), yet prints `+13.7`; (c) Results text states male cooking time rose from `37.4` min/day whereas Table 2 prints `36.7` min/day (`45.0 - 36.7 = +8.3`); (d) Table 2 male cooking time in `2003–2004` (`43.0`, SE `0.7`) versus `1992–1995` (`39.8`, SE `1.2`) gives `|t| = 2.3034, p = 0.0213 > 0.01` despite carrying `b`, whereas male cooking proportion in `1992–1995` (`38.3`, SE `0.9`) versus `1985–1986` (`46.8`, SE `1.6`) gives `|t| = 4.6302, p = 3.7e-6` yet omits `b`; (e) Table 1 NFCS 1977–1978 income shares sum to `90.0%` (`13.7% + 26.7% + 49.6%`) with no missing-income footnote; and (f) Supplemental Table S1 marks male home-energy share in `2003–2004` (`65.9%`, SE `1.0`) versus `1994–1996` (`66.1%`, SE `0.9`) with `b` despite `|t| = 0.1487, p = 0.8818`, and prints male `kJ Change 1965-2007` as `-67` instead of `+66` (`11,078 - 11,012`). Pixel measurement of Figure 1 confirms all 18 bars scale proportionally to printed kJ totals (`0.0188–0.0201 px/kJ`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under the published standard errors, reaching two-sided `p <= 0.01` (`|t| >= 2.576`) requires a mean difference of at least `2.576 * 1.4318 = 3.69` min/day for 2003–2004 versus 1992–1995 (published `+2.4` min/day) and at least `2.576 * 1.0000 = 2.58` min/day for 2007–2008 versus 2003–2004 (published `-1.5` min/day). Conversely, holding the reported means fixed (`+2.4` and `-1.5`), reaching `p <= 0.01` would require `SE_diff <= 0.9317` and `SE_diff <= 0.5823`, respectively. Sensitivity over one-decimal rounding bounds shows that even in the most extreme rounding direction (increasing `|diff|` by `0.1` and reducing each `SE` by `0.05`), `|t|` reaches at most `1.8306` (`p_min = 0.0672`) for 2003–2004 versus 1992–1995 and `1.7203` (`p_min = 0.0854`) for 2007–2008 versus 2003–2004. Evaluating `df` from `100` to infinity shifts `p` only between `0.0937` and `0.0968` for 2003–2004 and between `0.1336` and `0.1368` for 2007–2008. By contrast, high-income cooking proportion in `2007–2008` (`56.4 ± 0.8`, `b`) versus `2003–2004` (`53.9 ± 0.7`, nominal `p = 0.0187`) reaches `p_min = 0.0088` under worst-case rounding and is therefore excluded from confirmed defects.

## Falsification Checks & Alternative Explanations

All taxonomy-required falsification predicates for `DECISION_P_MISMATCH` (`model_adjustment_checked`, `methods_quote`, `tailedness_verified`) were evaluated:

1. Survey weighting and design adjustment: Published standard errors in Table 2 already incorporate Stata survey design adjustments (`"Using survey commands to account for survey design and adjust results to be nationally representative"`). Survey design effects cannot induce positive covariance across independent cross-sectional surveys fielded in different decades (`NHAPS/NTDS 1992–1995` vs `ATUS 2003–2004` vs `ATUS 2007–2008`), so `Var(mean_2 - mean_1) = SE_2^2 + SE_1^2` holds exactly.
2. One-sided versus two-sided testing: Methods explicitly specify `"a two-sided significance level of ≤0.01"`. Even if one-sided tests were substituted, `p = 0.0469` (`2003–2004` vs `1992–1995`) and `p = 0.0668` (`2007–2008` vs `2003–2004`) both remain above `0.01` (`p_min = 0.0336` and `0.0427` under worst-case rounding).
3. Unconditional versus conditional mean comparison: Recomputing unconditional female cooking time (`proportion * conditional mean`: `43.54`, `46.30`, and `44.41` min/day) with delta-method standard errors yields `|t| = 2.44` (`p = 0.015`) and `|t| = 2.28` (`p = 0.023`), both still exceeding `p <= 0.01`.
4. Transcription carryover: Because the narrative conclusion emphasizes that cooking time plateaued after 1992–1995 (`"no substantial decrease occurring after the mid-1990's"`), superscript `b` on `67.1^{ab}` and `65.6^{ab}` aligns with unremoved formatting carried over from earlier columns, alongside the `-34.5` vs `-42.5` change-column entry and `37.4` vs `36.7` text discrepancy.

## Limitations & Scope of Verdict

This audit evaluates internal mathematical and statistical consistency across the published JATS XML manuscript, Figure 1 raster image, and Online Supplement Word table without re-analyzing the underlying restricted or public survey microdata (`HFCS`, `NFCS`, `CSFII`, `NHANES`, `MCTRP`, `AUTP`, `NHAPS/NTDS`, `ATUS`), as no Stata `.do` scripts or derived analytical extracts were deposited. OpenAlex reference-retraction screening (`49` extracted DOIs) could not complete remotely due to rate limiting (`HTTP 429`), so reference retraction status was not adjudicated in this bundle. The confirmed `DECISION_P_MISMATCH` findings establish objective contradictions between two period-to-period `p <= 0.01` superscript markers in Table 2 and the paper's own published means and standard errors, while the accompanying Table 2 change-column (`-34.5` vs `-42.5`, `+13.7` vs `+13.1`), Table 1 income-sum (`90.0%`), and Supplemental Table S1 discrepancies document further reporting errors without implying intent.
