# Audit Report: Mentoring for Inclusion: The Impact of Mentoring on Undergraduate Researchers in the Sciences

- Work ID: `educ-pmc5008883`
- Track: `education-policy`
- DOI: `10.1187/cbe.16-01-0016`
- PMCID: `PMC5008883`
- Journal: CBE life sciences education (2016)
- Authors: Haeger H, Fresquez C

## Target Work & Canonical Source Anchors

- `pmc_pmc5008883` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5008883&retmode=xml` (SHA-256: `0c2f0e5d20d2e36e0b9ae43c8446c4abfbcf2c264155d4474bf519d02630f7ea`)

Haeger and Fresquez (2016) examine undergraduate research (UR) mentoring at California State University, Monterey Bay (CSUMB), a public minority-serving institution, using two separate datasets. First, institutional records from 2008 through 2014 were propensity-score matched on prior academic performance, age, gender, full-time enrollment status, Pell Grant eligibility, and race/ethnicity to form 174 mentored-research students and 174 matched controls (`n = 348`), with Table 3 regression analyses reported on `n = 261` students. Second, post-research experience surveys collected in Fall 2012 and Fall 2013 (`n = 138`: 5 sophomores, 38 juniors, and 95 seniors) were analyzed to construct three student outcome scales (Table 1) and three mentoring scales (Table 2), estimate bivariate Pearson correlations (Table 4), and conduct independent-samples mean comparisons between one-term UR and extended UR participants (Tables 5 and 6).

Editorial metadata recorded in the canonical JATS XML lists Pat Marsteller as handling editor and records a 153-day review period between receipt on 2016-01-16 and acceptance on 2016-06-17. Automated pre-screening also detected zero conversational LLM residue strings and zero anomalous review-timeline inversions.

## Audited Claims & Verbatim Quotes

In the Findings subsection "Duration of Mentored Research Experiences" (`.//body`), the authors compare students with one-term UR versus extended (more than one term) UR across outcome scales and individual Likert items (`1 = low; 5 = high`):

> "develop challenging and rigorous research projects ( t = -2.19, df = 93, p < 0.05, d = 0.47) and facilitated students developing and focusing their research questions ( t = -1.62, df = 93, p < 0.05, d = 0.36)."

In Table 6 (`.//table-wrap[@id='T6']`), the corresponding survey item row reports:

> "Mentors helped you figure out for yourself how to focus your research question. 33 3.21 62 3.77 0.36 -"

Table 6 footnote definitions specify `*p < 0.05` and `**p < 0.01`, with `-` indicating non-significance. Additional verified claims evaluated across the manuscript include:

- Table 5 Research involvement (`.//body` and `.//table-wrap[@id='T5']`): `research involvement; t = -2.41, df = 64, p < 0.05, d = 0.62`, alongside `Research involvement 24 3.99 42 4.43 0.62 *`.
- Table 6 meaningful research time (`.//body` and `.//table-wrap[@id='T6']`): `more satisfied with the amount of time spent doing meaningful research ( t = -2.47, df = 93, p < 0.05, d = 0.53)`, alongside `33 4.00 62 4.50 0.53 *`.
- Table 3 regression models (`.//table-wrap[@id='T3']`): `Participation in mentored research (rf like peers with no participation in research) c 0.09* - 0.83 0.13 (0.04) 0.43 (0.35)` for Graduating GPA and `Chi-square = 181.55 ( 9 )**` for Graduation in 6 years (`**p < 0.001`).
- Table 4 mentoring correlation submatrix (`.//table-wrap[@id='T4']`): `Culturally relevant mentoring 1 0.365 ** 0.620 **`, `Instrumental mentoring 0.365 ** 1 0.506 **`, `Socioemotional mentoring 0.620 ** 0.506 ** 1`.

## Deterministic Forensic Verification

Deterministic re-execution of the reported statistics in `proof.json` identified one confirmed statistical significance decision mismatch (`chk_duration_focus_question_p_mismatch`) alongside six verified clean checks across the paper's NHST, regression, correlation-matrix, and GRIM domains:

| Check ID | Type | Target Element | Reported Values | Recomputed Output | Verdict |
| --- | --- | --- | --- | --- | --- |
| `chk_duration_focus_question_p_mismatch` | `nhst` | Findings prose & Table 6 | `t = -1.62`, `df = 93`, `p < 0.05` | Two-tailed `p = 0.108618`; one-tailed `p = 0.054309` | `DECISION_P_MISMATCH` |
| `chk_duration_research_involvement_clean` | `nhst` | Findings prose & Table 5 | `t = -2.41`, `df = 64`, `p < 0.05`, `d = 0.62` | Two-tailed `p = 0.018838`; `d = 0.6167` | `REPRODUCED_CLEAN` |
| `chk_duration_meaningful_time_clean` | `nhst` | Findings prose & Table 6 | `t = -2.47`, `df = 93`, `p < 0.05`, `d = 0.53` | Two-tailed `p = 0.015335`; `d = 0.5322` | `REPRODUCED_CLEAN` |
| `chk_table3_logistic_chi2_clean` | `nhst` | Table 3 (Graduation model) | `Chi-square = 181.55`, `df = 9`, `p < 0.001` | `p = 2.40e-34 < 0.001` | `REPRODUCED_CLEAN` |
| `chk_table3_gpa_ur_regression_clean` | `regression_consistency` | Table 3 (GPA model) | `B = 0.13`, `SE = 0.04`, `df_resid = 250`, `*p < 0.01` | `t = 3.25`, `p = 0.001313 < 0.01` | `REPRODUCED_CLEAN` |
| `chk_table4_mentoring_psd_clean` | `correlation_matrix_forensics` | Table 4 (3x3 mentoring scales) | `r = 0.365, 0.620, 0.506` | Eigenvalues `[0.3516, 0.6472, 2.0012]` | `REPRODUCED_CLEAN` |
| `chk_table6_grim_focus_question_clean` | `grim` | Table 6 (`N1 = 33`) | `Mean = 3.21` (1-5 integer Likert) | Integer sum `106`, `106 / 33 = 3.2121` | `REPRODUCED_CLEAN` |

Beyond the seven formal checks in `proof.json`, secondary verification of all remaining Table 6 items (`t = -2.23, -2.14, -2.19` at `df = 93`) confirmed exact two-tailed p-values between `0.02815` and `0.03497` (`p < 0.05`). All 24 item-level means in Table 6 (`N1 = 33` and `N2 = 62`) pass GRIM arithmetic feasibility. In Table 3's linear regression (`F = 16.25`, `df1 = 10`, `n = 261`, `df2 = 250`), the F-statistic implies `R^2 = 0.3939` (matching the prose statement of 39% variance explained) and adjusted `R^2 = 0.3697` (matching Table 3's `0.37 adjusted R2`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under a Student's t-distribution with `df = 93` (matching `N1 + N2 - 2 = 33 + 62 - 2 = 93`), the two-tailed critical value for `alpha = 0.05` is `|t_crit| = 1.985802`, and the one-tailed critical value is `|t_crit,1| = 1.661404`. The reported test statistic `t = -1.62` falls short of both thresholds, yielding a two-tailed p-value of `0.108618` (exceeding `0.05` by `0.058618`, more than twice the significance cutoff) and a one-tailed p-value of `0.054309`.

Holding `N1 = 33` and `N2 = 62` (`df = 93`) fixed, reaching two-tailed `p < 0.05` would have required `|t| >= 1.9858`, corresponding to an implied Cohen's d of at least `1.9858 * sqrt(1/33 + 1/62) = 0.4279` rather than the reported `d = 0.36`. Conversely, no sample size at any finite or infinite degrees of freedom can yield `p < 0.05` from `t = -1.62`, because even the asymptotic normal limit (`z = -1.62`) yields two-tailed `p = 0.105232` and one-tailed `p = 0.052616`. Notably, Table 6 itself lists `-` (non-significant) for this item while the prose reports `p < 0.05`, indicating an internal prose-versus-table reporting discrepancy rather than an issue with the underlying Table 6 means (`3.21` vs. `3.77`).

## Falsification Checks & Alternative Explanations

Before classifying `chk_duration_focus_question_p_mismatch` as a decision mismatch, five benign explanations were tested and ruled out:

1. **Rounding bounds on the test statistic**: Across the full two-decimal rounding interval `[-1.625, -1.615]` at `df = 93`, the minimum achievable two-tailed p-value occurs at `t = -1.625` (`p = 0.107547`), and the minimum one-tailed p-value is `0.053773`. Both remain strictly above `alpha = 0.05`.
2. **One-tailed vs. two-tailed testing**: Table 4 explicitly declares two-tailed testing, and Methods describes standard mean comparisons without specifying directional one-tailed tests. Even under a one-tailed test, `p = 0.054309` does not satisfy `p < 0.05`.
3. **Unequal-variance (Welch) adjustment or covariate adjustment**: Methods specifies unadjusted group mean comparisons, and `df = 93` equals `33 + 62 - 2` exactly, confirming an unadjusted pooled-variance Student's t-test. A Welch correction would reduce effective degrees of freedom below 93 and strictly increase `p`. Similarly, any multiple-testing adjustment across the 12 items in Table 6 would only raise `p` above `0.1086`.
4. **Prose reporting of Table 5 `research-specific gains` (`t = -1.66, df = 90, p < 0.10`)**: This marginally significant prose claim yields exact two-tailed `p = 0.100395` at `t = -1.66`, which falls within rounding tolerance because `t = -1.664` (which rounds to `-1.66`) yields `p = 0.099591 < 0.10`. Accordingly, this item was not flagged as a defect.
5. **Table 4 correlations (`r = 0.219*` for `Research-specific gains` and `Socioemotional mentoring`)**: At `N = 138` (`df = 136`), `r = 0.219` gives `p = 0.00986 < 0.01`, whereas Table 4 assigns `*` (`p < 0.05`). Because Table 5 shows lower respondent counts for `Research-specific gains` (`31 + 61 = 92`) than for `Professional and academic gains` (`33 + 62 = 95`), minor item missingness (`N <= 136`, where `p >= 0.0104`) provides a plausible benign explanation, so no correlation defect is claimed.

## Limitations & Scope of Verdict

This audit was conducted strictly against the canonical PMC JATS XML full text (`PMC5008883`) without access to individual-level student institutional records, raw survey response matrices, or external supplemental files (`supp_15.3.ar36_CombinedSupMats.pdf`, referenced in the XML media manifest but not part of `source_snapshot.json`). Without raw data, the audit cannot recompute the propensity-score matching balance or independent-samples t-statistics directly from participant-level scores.

Three additional descriptive anomalies observed in the XML text and tables lie outside deterministic NHST decision flips and are recorded for completeness without separate formal defect classifications: (a) for the item "felt more competent as researchers in their fields" (`t = -2.14, df = 93, p < 0.05`), the prose reports `d = 0.54` whereas Table 6 reports `d = 0.46` (matching `2.14 * sqrt(1/33 + 1/62) = 0.4611`); (b) in Table 3's logistic regression column (`Graduation in 6 years`), the italic row presents log-odds `b` and the roman row presents odds ratios `exp(b)` (for example, `21.63` vs. `2,484,211,248` for STEM majors, indicating quasi-complete separation with `SE = 2857.24`), except for `First generation in college`, which lists `0.51` alongside `-0.60 (0.36)` (a sign-inconsistent value given `exp(0.51) = 1.67` and `exp(-0.51) = 0.60`); and (c) Table 3 reports an odd sample size (`n = 261`) despite Limitations stating that only whole matched pairs were retained from the 348-student matched sample. The scope of the confirmed finding is confined to the prose-reported significance threshold mismatch for `t = -1.62, df = 93, p < 0.05` in the Duration of Mentored Research Experiences subsection.
