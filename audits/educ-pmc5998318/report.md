# Audit Report: Effects of Discovery, Iteration, and Collaboration in Laboratory Courses on Undergraduates' Research Career Intentions Fully Mediated by Student Ownership

- Work ID: `educ-pmc5998318`
- Track: `education-policy`
- DOI: `10.1187/cbe.17-07-0141`
- PMCID: `PMC5998318`
- Journal: CBE life sciences education (Summer 2018; 17(2):ar20)

## Target Work & Canonical Source Anchors

Corwin et al. (2018) surveyed 836 undergraduate students across the Freshman Research Initiative (FRI) at the University of Texas at Austin (`n = 427`: `147` in FRI inquiry courses and `280` in FRI research courses) and `23` external courses (`n = 409`) to test whether discovery, iteration, and collaboration predict science research career intentions through cognitive and emotional project ownership. The canonical primary record anchored in `source_snapshot.json` is the PubMed Central JATS XML (`pmc_pmc5998318`, `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5998318&retmode=xml`, SHA-256 `e991f6ee5c2b910d668c656390d593d8b703683ac7ac7661da9db84b08c67043`). Editorial metadata in the JATS header records submission on `2017-07-26`, revision on `2017-12-11`, acceptance on `2018-02-08` (197-day turnaround), and PMC release on `2018-06-01`. We also inspected the publisher supplemental PDF (`cbe-17-ar20-s001.pdf`) and Figure 1 (`cbe-17-ar20-g001.jpg`) from PMC Open Access S3 for secondary consistency checks.

## Audited Claims & Verbatim Quotes

All eight checks in `proof.json` are anchored directly to `pmc_pmc5998318` via `desk.py quote`:

1. **Table 1 Demographics (`xpath: .//table-wrap[@id='T1']`)**:
   - Gender and sample totals: `"TABLE 1. Student demographic information Total study sample FRI sample External sample Sample size a 836 427 409 Male 307 168 139 Female 517 251 266 Other 2 0 2 No response 2 8 2 Hispanic/Latino(a)"`
   - Ethnicity: `"Hispanic/Latino(a) 106 74 32 Not Hispanic/Latino(a) 693 333 360 No response 29 20 17"`
   - Race and footnote `a`: `"White 485 192 293 Black 39 15 24 Asian 225 153 72 Multiracial 21 21 0 b Other 32 25 7 Not reported 26 21 13 a Numbers reported represent total numbers of participants after data cleaning and removal of participants who did not fully complete the survey or selected to have their data removed from the data set."`
2. **Table 2 External Courses (`xpath: .//table-wrap[@id='T2']`)**:
   - `"CUREs Non-CURE Unclassified a Sample size b 409 23 6 9 8 Doctoral universities 222 4 0 2 2 Master’s colleges/universities 26 4 1 1 2 Baccalaureate colleges 144 13 4 5 4 Associate’s colleges 17 2 1 1 0"`
3. **Nested SEM Chi-Square Difference Test (`xpath: .//body`)**:
   - `"changes in students’ intentions did not significantly improve the fit of the model (χ 2 (3) = 2.42, p = 0.49)."`
4. **Table 3 Career-Intention Changes (`xpath: .//table-wrap[@id='T3']`)**:
   - `"0.00 (2.91) FRI research 0.29 0.24 (0.57) 0.28 0.24 (1.12) 1 1.05 (2.30) FRI inquiry 0.25 0.18 (0.60) 0.35 0.22 (1.12) 0 0.55 (1.94)"` alongside Methods group sizes (`n = 147`, `n = 280`, `n = 241`) and 0–10 response scale bounds.

## Deterministic Forensic Verification

Deterministic kernel execution confirms three `CONTINGENCY_MARGIN_IMPOSSIBILITY` defects in Table 1 (`chk-1`, `chk-2`, `chk-3`) and five `REPRODUCED_CLEAN` checks across Table 2, NHST, and Table 3 (`chk-4` through `chk-8`):

- **`chk-1` (`contingency`, `CONTINGENCY_MARGIN_IMPOSSIBILITY`)**: In the Table 1 Gender block, the FRI cells (`168 + 251 + 0 + 8 = 427`) and External cells (`139 + 266 + 2 + 2 = 409`) sum exactly to `427` and `409` (`N = 836`), and the Male (`307`), Female (`517`), and Other (`2`) totals equal `FRI + External`. However, the Total study sample `No response` row reports `2` instead of `8 + 2 = 10`, yielding a block total of `828` rather than `836`.
- **`chk-2` (`contingency`, `CONTINGENCY_MARGIN_IMPOSSIBILITY`)**: In the Table 1 Ethnicity block, the FRI cells (`74 + 333 + 20 = 427`) and External cells (`32 + 360 + 17 = 409`) sum to `427` and `409`, and Hispanic/Latino(a) (`106`) and Not Hispanic/Latino(a) (`693`) match `FRI + External`. However, the Total study sample `No response` row reports `29` instead of `20 + 17 = 37`, yielding a block total of `828` rather than `836`.
- **`chk-3` (`contingency`, `CONTINGENCY_MARGIN_IMPOSSIBILITY`)**: In the Table 1 Race block, the FRI cells (`192 + 15 + 153 + 21 + 25 + 21 = 427`) and External cells (`293 + 24 + 72 + 0 + 7 + 13 = 409`) sum to `427` and `409`, and all five reported racial categories (`485`, `39`, `225`, `21`, `32`) match `FRI + External`. However, the Total study sample `Not reported` row reports `26` instead of `21 + 13 = 34`, yielding a block total of `828` rather than `836`.
- **`chk-4` (`contingency`, `REPRODUCED_CLEAN`)**: Table 2 course counts across four Carnegie institution tiers (`[0, 2, 2]`, `[1, 1, 2]`, `[4, 5, 4]`, `[1, 1, 0]`) match row totals `[4, 4, 13, 2]`, column totals `[6, 9, 8]`, and grand total `23` courses (`409` students).
- **`chk-5` (`nhst`, `REPRODUCED_CLEAN`)**: Recomputing `chi2(3) = 2.42` yields exact `p = 0.489922`, matching the reported `p = 0.49` for the nested Satorra-Bentler model comparison between Model 1B and Model 1A.
- **`chk-6` to `chk-8` (`grim`, `grimmer`, `sprite_milp`, all `REPRODUCED_CLEAN`)**: For Table 3 `Change in Intention`, `M = 1.05` at `n = 280` corresponds to an exact integer sum of `294` (`chk-6`), `M = 0.55` and `SD = 1.94` at `n = 147` satisfy GRIM/GRIMMER parity and variance bounds (`chk-7`), and `M = 0.00` with `SD = 2.91` at `n = 241` is feasible under MILP on `[-10, 10]` (`chk-8`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across all three demographic blocks in Table 1, every non-missing row in the `Total study sample` column equals `FRI sample + External sample` exactly, whereas every missingness row is `8` participants lower than `FRI + External`: Gender `No response` (`2` vs `10`), Ethnicity `No response` (`29` vs `37`), and Race `Not reported` (`26` vs `34`). This identical `8`-participant deficit reduces every `Total study sample` demographic sum from `836` to `828` (`836 - 8`). Notably, in the Gender block, `Total` reports `2`, which matches the External `No response` count (`2`) alone while omitting the `8` FRI `No response` participants. A likely arithmetic mechanism is that `8` FRI respondents who left all three demographic items blank were included in `Sample size = 836`, `FRI sample = 427`, and all FRI subgroup non-response rows (`8`, `20`, `21`), yet excluded when the `Total study sample` non-response cells were tallied or copied. Restoring those `8` non-response records to the three `Total` missingness cells (`10`, `37`, `34`) restores exact conservation (`836`) across every partition without altering any substantive SEM or cross-course conclusion.

## Falsification Checks & Alternative Explanations

We tested benign methodological explanations across both the confirmed Table 1 discrepancies and secondary analyses:

1. **Data-cleaning exclusions in Table 1**: Footnote `a` states that reported numbers represent totals after removing incomplete or withdrawn surveys. However, those exclusions were already applied before forming `FRI sample = 427` and `External sample = 409`, because every demographic partition within the FRI and External columns already sums to `427` and `409`. Thus, data cleaning cannot explain why `Total study sample` is `836` at the header row while summing to `828` in all three demographic blocks.
2. **Clustered ANOVA and `adjusted R^2` in Table 3**: Recomputing unadjusted one-way ANOVAs from Table 3 group means, SDs, and sizes (`n = 241, 280, 147`) yields `adjusted R^2` values (`0.088`, `0.087`, `0.021`, `0.093`, `0.036`, `0.031`) matching all six reported values within two-decimal input rounding. The larger `p = 0.05` reported for `Change in Intention` (relative to unadjusted `p = 1.0e-5`) reflects the authors' stated adjustment for nesting students within `30` classrooms.
3. **Supplement Table S2 and Table S3 CFA/SEM RMSEA**: In Supplement Table S3, all eight structural models (`Model 1A`–`2D`) reproduce `RMSEA` within `0.01` from `Robust Chi-Square`, `df`, and `N = 836`. In Table S2, single-factor CFA `RMSEA` values exceed the naive unscaled formula evaluated at `Robust Chi-Square`, which is consistent with `lavaan`/`lavaan.survey` MLR robust RMSEA scaling (`rmsea.robust`, scaled by the non-normality factor `c > 1`) and 100-dataset multiple imputation pooling; therefore, Table S2 was not flagged as an algebraic error. Note also that Table S3 lists `R^2 = 0.45` for `Model 2B`, whereas Figure 1 and its caption report `R^2 = 0.48`, and Supplement Table S4 text equates `107` (the `pre=10, post=10` cell, `15.7%` of `680`) with pre-course `10` respondents (`127/680 = 18.7%`).

## Limitations & Scope of Verdict

This audit establishes an exact, deterministic arithmetic conservation discrepancy confined to the `Total study sample` non-response rows of Table 1 (`828` vs `836`) using the canonical JATS XML record. Raw survey microdata, multiple-imputation random seeds, and R analysis scripts were not deposited alongside the article, so exact SEM path estimates (`Figure 1`), factor scores (`Table 3`), and cluster-robust standard errors could not be re-executed from individual-level responses. These findings document an observable arithmetic discrepancy in Table 1 demographic totals without implying any claim regarding author intent or altering the paper's mediation conclusions.
