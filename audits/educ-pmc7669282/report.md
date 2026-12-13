# Audit Report: Students Who Analyze Their Own Data in a Course-Based Undergraduate Research Experience (CURE) Show Gains in Scientific Identity and Emotional Ownership of Research

- Work ID: `educ-pmc7669282`
- Track: `education-policy`
- DOI: `10.1128/jmbe.v21i3.2157`
- PMCID: `PMC7669282`
- Journal: Journal of microbiology & biology education

## Target Work & Canonical Source Anchors

- `pmc_pmc7669282` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7669282&retmode=xml` (SHA-256: `cb0b0b684449d38767ce991977b02288787758a1434068654651e89ad8dfde8f`)

Cooper et al. (2020) report a randomized comparison within an upper-level evolution course-based undergraduate research experience (CURE) taught in fall 2018 and fall 2019. Students collected ecological trait data on terrestrial mammals and birds from wildlife encyclopedias and were then randomly assigned to analyze either the class-collected dataset (N = 31) or an identically structured dataset previously collected by professional scientists (N = 34). Across both semesters, 65 students were included in the analytical dataset. Pre- and post-CURE instruments assessed scientific self-efficacy, scientific identity, scientific community values, and research career intentions, while post-CURE surveys measured Laboratory Course Assessment Survey (LCAS) subscales, perception of conducting real research, and cognitive and emotional project ownership. Canonical JATS XML metadata record manuscript receipt on 2020-05-11, acceptance on 2020-09-09, and electronic publication on 2020-11-12 (121-day review turnaround).

## Audited Claims & Verbatim Quotes

In the Methods section (`Participants`), the paper states:

> "Twenty-six of the 29 students (92.9%) enrolled in the 2018 CURE and all 39 students enrolled in the 2019 CURE consented to participate in this study and were included in the data set. In total, 65 students in the CURE agreed to participate in the study."

In Table 1 (`Demographics of students in the CURE`), students are split into those who analyzed scientists' data (`N = 34`) and those who analyzed their own data (`N = 31`), with prior research experience reported as:

> "Prior research experience No 47.1 (16) 58.1 (18) Yes 52.9 (18) 41.9 (13)"

In Table 2 (`Collaboration subscale` and related LCAS outcomes), independent-samples comparisons between groups report `Collaboration subscale` as `18.5 ± 2.2` vs. `19.2 ± 1.8`, `t = -1.5`, `p = 0.14`, `Cohen’s d = -0.4` (range `5–20`). In Table 3 (pre- vs. post-CURE paired comparisons across all 65 students), the authors report:

> "Scientific self-efficacy 21.1 ± 3.7 24.5 ± 4.1 -8.1 <0.0001 -0.9 6-30 Scientific identity 18.2 ± 3.9 20.1 ± 3.8 -4.8 <0.0001 -0.5 5-25 Scientific community values 20.6 ± 3.0 21.0 ± 3.2 -1.3 0.20 -0.1 4-24"

In Table 6, post-CURE `Emotional ownership` among students who analyzed their own data (`N = 31`) is reported as `24.3 ± 3.9` on a possible score range of `6–30`. In Table 4 (Model B: `Science Identity`), the predictor `Prior research (yes)` is reported with `B = 0.2`, `SE B = 0.8`, `β = 0.3`, `p = 0.80`.

## Deterministic Forensic Verification

Deterministic verification against the canonical JATS XML yielded one confirmed arithmetic defect (`CONTINGENCY_MARGIN_IMPOSSIBILITY`) alongside clean reproductions across demographic margins, t-tests, bounded scale distributions, and editorial chronology:

1. **Methods 2018 cohort participation percentage (`chk_01_participants_2018_pct`)**: Constructing the 2x2 enrollment-by-consent table `[[26, 3], [39, 0]]` with stated row totals `[29, 39]` yields `26 + 39 = 65` consenting participants, matching the stated analytical total `N = 65`. However, `26 / 29 = 89.655%` (rounds to `89.7%`), which contradicts the reported `92.9%` by `3.24` percentage points (`CONTINGENCY_MARGIN_IMPOSSIBILITY`).
2. **Table 1 demographic conservation (`chk_02_table1_prior_research_counts`)**: Every subgroup count across gender (`21+12+1+0 = 34`; `18+12+0+1 = 31`), race/ethnicity, major, college year, and prior research experience (`16+18 = 34`, `47.1%` / `52.9%`; `18+13 = 31`, `58.1%` / `41.9%`) sums to the exact column totals (`34` and `31`) and matches all printed 1-decimal percentages (`REPRODUCED_CLEAN`).
3. **Table 2 and Table 3 NHST recalculation (`chk_03`, `chk_04`, `chk_05`)**: With `df = 64` (`N = 65` paired), `t = -8.1` yields two-tailed `p = 2.15e-11` (`< 0.0001`), `t = -4.8` yields `p = 9.90e-6` (`< 0.0001`), and `t = -1.3` yields `p = 0.1983` (reported `0.20`). In Table 2 (`df = 63`), `t = -1.5` yields `p = 0.1386` (reported `0.14`) and `t = -0.5` yields `p = 0.6188` (reported `0.61`), both `REPRODUCED_CLEAN`.
4. **GRIM, GRIMMER, and SPRITE feasibility (`chk_06`, `chk_07`)**: All 22 reported `(mean, SD)` pairs across Tables 2, 3, and 6 (sample sizes `34`, `31`, and `65`) satisfy integer-sum GRIM, variance-parity GRIMMER, and bounded-scale MILP feasibility. For post-CURE emotional ownership (`N = 31`, scale `[6, 30]`, `24.3 ± 3.9`), both `grimmer` and `sprite_milp` return `REPRODUCED_CLEAN`.
5. **Editorial timeline (`chk_08_review_timeline`)**: JATS dates (`2020-05-11` received, `2020-09-09` accepted, `2020-11-12` published) represent a chronological 121-day review interval (`REPRODUCED_CLEAN`).
6. **Secondary regression bounds (outside kernel defect trigger)**: In Table 4 Model B (`Science Identity`), `Prior research (yes)` reports `B = 0.2` and standardized `β = 0.3` (`p = 0.80`). Because `Prior research` is a binary indicator (`SD(X) <= 0.504`) and post-CURE `Science Identity` has `SD(Y) = 3.8`, `|β| = |B| * SD(X) / SD(Y) <= 0.25 * 0.504 / 3.8 = 0.033` (rounding to `0.0`, not `0.3`). Additionally, in the linked supplemental PDF (`JMBE-21-69-S001.pdf`, Table S4 Model B), `Prior research (yes)` reports `B = 0.2`, `SE B = 1.6`, `p = 0.76`, whereas `|t| <= 0.25 / 1.55 = 0.1613` implies `p >= 0.872` at `df = 56`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the 2018 enrollment discrepancy, testing candidate integer denominators shows that `26 / 28 = 92.857%`, which rounds to `92.9%` at one decimal place. By contrast, `26 / 29 = 89.655%` (`89.7%`), and `27 / 29 = 93.103%` (`93.1%`). Thus, the reported `92.9%` would be reproduced exactly if the 2018 course denominator were `28` instead of `29` (for example, if one enrolled student withdrew prior to consent), or conversely if `29` is accurate and the percentage should read `89.7%`.

For the Table 2 independent-samples `t` tests where point-statistic recalculations show small numerical offsets (`Discovery/relevance`: `t = -0.8`, `p = 0.46` vs. `0.427` at `t = -0.80`; `Conducting real research`: `t = -0.9`, `p = 0.40` vs. `0.372` at `t = -0.90`), sensitivity analysis over 1-decimal rounding intervals demonstrates full consistency: `t = -0.75` (which rounds to `-0.8`) yields `p = 0.456` (`0.46`), and `t = -0.85` (which rounds to `-0.9`) yields `p = 0.399` (`0.40`). Similarly, in Table 4 Model B, `Type of data analyzed (own)` (`B = 1.6`, `SE B = 0.8`, `p < 0.05`) gives `p = 0.0504` at exact rounded inputs (`1.6 / 0.8 = 2.00`, `df = 55`), but `B = 1.64` and `SE B = 0.76` yield `t = 2.158` and `p = 0.035 < 0.05`.

## Falsification Checks & Alternative Explanations

Before classifying `chk_01_participants_2018_pct` as a discrepancy, we searched the full JATS XML text and Table 1 footnotes for mentions of withdrawals, exclusions, attrition, or an alternative denominator of `28`. Zero occurrences of `drop`, `withdraw`, `exclude`, `attrition`, or `28` appear in the main manuscript or in the supplemental PDF (`JMBE-21-69-S001.pdf`). Because `26 + 39 = 65` matches the stated total sample size (`65`) and Table 1 (`34 + 31 = 65`), the numerator `26` is internally anchored, leaving either a typographical error in the denominator (`29` vs. `28`) or an arithmetic/denominator mismatch in `92.9%` (`89.7%` vs. `92.9%`).

For Table 2, Table 3, Table 4, Table 5, and Table 7, we evaluated one- vs. two-tailed tests, Welch vs. Student's `t`, and 1-decimal rounding intervals for `B`, `SE B`, means, SDs, and `t` values. All main-text `p`-values across Tables 2–7 lie within 1-decimal rounding tolerances of the reported estimates; only the standardized `β = 0.3` for `Prior research (yes)` in Table 4 Model B (`B = 0.2`) and the supplemental `p = 0.76` for `Prior research (yes)` in Table S4 Model B (`B = 0.2`, `SE B = 1.6`) fall outside rounding bounds.

## Limitations & Scope of Verdict

This audit verifies published aggregate statistics, enrollment counts, demographic margins, regression tables, and JATS metadata from the canonical PMC JATS XML (`PMC7669282`) and inspects the linked supplemental PDF (`JMBE-21-69-S001.pdf`) for secondary context. Individual-level student survey responses and analysis scripts are not publicly archived in the manuscript or supplement, so raw OLS model matrices, exact covariate-adjusted standard errors, and primary-data item correlations cannot be re-executed. Consistent with neutral evidentiary reporting, the confirmed `92.9%` vs. `26/29` mismatch and the secondary `β = 0.3` anomaly are documented strictly as arithmetic and reporting discrepancies without inferring cause or intent. Moreover, because the `26/29` vs. `92.9%` discrepancy affects only the 2018 cohort consent-rate description (`N = 26` remains consistent with `N = 65`), it does not alter the downstream statistical comparisons between the randomized groups (`N = 34` vs. `N = 31`).
