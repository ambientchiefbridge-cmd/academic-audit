# Audit Report: Effects of Robotics Education on Young Children's Cognitive Development: a Pilot Study with Eye-Tracking

- Work ID: `educ-pmc9988604`
- Track: `education-policy`
- DOI: `10.1007/s10956-023-10028-1`
- PMCID: `PMC9988604`
- Journal: Journal of Science Education and Technology (ISSN 1573-1839)
- OpenAlex ID: `https://openalex.org/W4323305057`

## Target Work & Canonical Source Anchors

- `pmc_pmc9988604` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9988604&retmode=xml` (SHA-256: `8a4d06cb0716a524f9233dbe242c47b16953da163f63a0d8c260b94a465a4dc2`)

This pilot study by Liu et al. (2023) examined 31 children aged 6 to 8 years enrolled in an afterschool robotics education program across two British Columbia locations over 6 months (three measurement waves, with 8 children missing Time-2 and Time-3 assessments). Outcomes covered four computerized cognitive tests (Mental Rotation, Corsi Frog Matrices, Panamath, and Raven Progressive Matrices), mobile eye-tracking for a 15-child subsample, and interviews with 9 children and 7 parents. Because COVID-19 interrupted recruitment of a matched lab control group, quantitative longitudinal analysis relied on unconditional HLM 7.03 linear growth models across the single cohort.

Metadata verification across all 10 JATS `<contrib>` records confirms `contrib-type="author"` for every contributor (`Liu Y` with ORCID `0000-0003-3778-1325` plus nine co-authors) and zero handling editors in the XML header (`accepted_date: 2023-01-11`, `published_date: 2023-03-07`). The adaptive priority profile linked `educ-pmc9988604` via shared funder Social Sciences and Humanities Research Council (SSHRC) to previously audited `educ-pmc11914343`, which confirmed an undeclared subset dependence in deposited raw files. Cross-audit review establishes that the author teams, institutions, journals, and study instruments do not overlap, and `educ-pmc9988604` deposits no raw data or analysis scripts for subset re-execution.

## Audited Claims & Verbatim Quotes

- Sample demographics (`/pmc-articleset/article/body/sec[5]/sec[1]/p`): "A total of 31 children aged 6–8 (age: mean = 7.06, SD = 0.93; 19.3% girls) were recruited from a robotics learning school... One participant did not report their parents’ education levels; 25 out 30 (83.6%) parents had bachelor’s degree or above; two parents had 2-year college education; and three parents held vocational or technical certificates."
- Assessment trial counts (`/pmc-articleset/article/body/sec[5]/sec[3]/sec[1]/p` and `sec[2]/p[1]`): "A total of 24 images were presented to children in an increasing order of difficulty." (Raven) and "Hence, there were a total of 10 trials." (Corsi Frog Matrices).
- Table 1 descriptive statistics (`/pmc-articleset/article/body/sec[6]/sec[1]/p[1]/table-wrap/table/tbody`): Corsi Time-1 prints Mean `0.58`, Median `0.60`, SD `0.13`; Raven Time-1 prints Mean `0.76`, Median `0.83`, SD `0.17`.
- Table 2 Linear growth model row 2 Intercept (`gamma_00`) (`/pmc-articleset/article/body/sec[6]/sec[2]/p/table-wrap/table/tbody/tr[2]`): Corsi prints `0.56(p < .001)` and s.e. `0.19`; Mental Rotation prints `0.33(p < .001)` and s.e. `0.05`; Pana prints `0.78(p < .001)` and s.e. `0.02`; Raven prints `0.69(p < .001)` and s.e. `0.03`.
- Table 2 TIME slope (`gamma_10`) (`/pmc-articleset/article/body/sec[6]/sec[2]/p/table-wrap/table/tbody/tr[4]`): Mental Rotation prints `0.03(p = .11)` and s.e. `0.02`; Corsi prints `0.04(p < .01)` and s.e. `0.02`; Pana prints `0.01(p = .19)` and s.e. `0.01`; Raven prints `0.05(p < .001)` and s.e. `0.01`.
- Competing interests and funding (`/pmc-articleset/article/back/notes[1]` and `notes[3]/notes[3]`): "This project was funded by Social Sciences and Humanities Research Council (SSHRC) of Canada." and "The authors declare no competing interests."

## Deterministic Forensic Verification

Eight deterministic checks were executed against the canonical JATS XML snapshot in `proof.json`:

1. `c1_table2_corsi_intercept_p` (`regression_consistency`): Tested Corsi Intercept `beta = 0.56`, `se = 0.19`, `reported_p = 0.001` at 2-decimal coefficient/SE rounding bounds (`[0.555, 0.565] / [0.185, 0.195]`). Even under the asymptotic normal reference (`df = infinity`), which minimizes two-sided tail probabilities across all positive degrees of freedom, the ratio lies in `[2.8462, 3.0541]` (point `t = 2.9474`), yielding `p in [0.002258, 0.004425]`. Because every rounding-compatible p-value exceeds `0.001`, the reported `p < .001` is mathematically impossible under any sample size (`REGRESSION_CI_STAT_IMPOSSIBILITY`).
2. `c2_p17_parent_education_pct` (`contingency`): Tested `"25 out 30 (83.6%)"` with `count = 25`, `denominator = 30`, and `reported_pct = 83.6` (`decimals = 1`). The exact ratio is `25 / 30 = 83.3333%` (rounding to `83.3%`, a `-0.2667` percentage-point difference), and exhaustive search across all integer denominators confirms zero integer denominators yield `83.6%` for numerator `25` (`CONTINGENCY_MARGIN_IMPOSSIBILITY`).
3. Clean growth slopes (`c3_table2_rotation_slope_clean`, `c4_table2_pana_slope_clean`): Both Mental Rotation (`0.03 / 0.02`, `p = .11`, rounding p-interval `[0.0196, 0.3173]` under normal) and Pana (`0.01 / 0.01`, `p = .19`, rounding p-interval `[0.0027, 0.7389]`) reproduce cleanly (`REPRODUCED_CLEAN`).
4. Clean Time-1 Table 1 GRIMMER checks (`c5_table1_corsi_t1_grimmer`, `c6_table1_raven_t1_grimmer`): At baseline (`N = 31`), Corsi (`Mean = 0.58`, `SD = 0.13`, `10` trials) and Raven (`Mean = 0.76`, `SD = 0.17`, `24` trials) both return feasible integer sums and parity-valid sums of squares (`REPRODUCED_CLEAN`).
5. Textual and funding integrity (`c7_llm_prompt_residue`, `c8_funding_coi_clean`): Full-text screening found zero unquoted LLM prompt or refusal artifacts, and `funding_coi` confirmed SSHRC public funding with no undisclosed industry parent (`REPRODUCED_CLEAN`). Additional DOI screening across all 34 reference DOIs resolved 33 in OpenAlex with 0 retractions, and `CR27` (`10.18260/1-2-4794`) resolved under publisher double-hyphen handle `10.18260/1-2--4794` in Crossref and OpenAlex.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For `c1_table2_corsi_intercept_p`, achieving two-sided `p < 0.001` at `beta <= 0.565` requires `|z| > 3.2905` (`s.e. <= 0.1717`) under normality or `|t| > 3.6460` (`s.e. <= 0.1550`) under the HLM Level-2 reference `t(30)`. Table 1 shows baseline Corsi `SD = 0.13` across `N = 31` participants, implying a cross-sectional mean standard error around `0.13 / sqrt(31) = 0.023` (or `0.019` under longitudinal pooling), closely matching the printed intercept SEs for Pana (`0.02`) and Raven (`0.03`). Printing `0.19` rather than `0.019` shifts the decimal point right by one digit; `0.56 / 0.019` yields `t = 29.47` (`p = 1.05e-23 < 0.001`), restoring consistency with the printed significance label.

For `c2_p17_parent_education_pct`, the subgroup counts explicitly printed in prose sum to `25 + 2 + 3 = 30` complete-case parents, and `30 + 1` unreported parent equals `31` total enrolled children. At denominator `30`, `25 / 30` equals `83.3333%` (`83.3%`), whereas `83.6%` implies a non-integer count of `25.08` out of `30`, consistent with a single-digit transcription slip from `83.3%` to `83.6%`.

## Falsification Checks & Alternative Explanations

- Could alternate HLM degrees of freedom reconcile Corsi Intercept `p < .001`? No. Using the asymptotic normal limit (`df = infinity`) bounds `p` strictly from below for every finite `df > 0`, yet still yields `p >= 0.002258` (`t_max = 3.0541`); finite HLM Level-2 `df = 30` yields `p in [0.004702, 0.007905]`.
- Could a `df = 1` or robust-SE adjustment explain `s.e. = 0.19`? Smaller `df` or larger SE increases the p-value further away from `.001`, while Corsi Time-1 SD (`0.13`) makes an empirical intercept SE near `0.19` structurally incompatible with bounded `[0, 1]` scores (`max possible SD <= 0.50`).
- Could an alternate denominator explain `83.6%` in `[p17]`? Testing nearby integer denominators `29` (`25/29 = 86.2%`), `30` (`25/30 = 83.3%`), and `31` (`25/31 = 80.6%`, `26/31 = 83.9%`), as well as all integers up to `5000` with numerator `25`, produces zero exact 1-decimal matches to `83.6%`.
- Do all 12 rows of Table 1 (`Rotation T1-T3`, `Corsi T1-T3`, `Pana T1-T3`, `Raven T1-T3`) pass GRIM and GRIMMER under trial counts `(15, 10, 64, 24)` and `(N_T1 = 31, N_T2_T3 = 23)`? Yes; all 12 rows reproduced cleanly. Note that in `[p17]`, `6 / 31 = 19.3548%` girls truncates rather than rounds to the printed `19.3%`, so it is documented as truncation rather than flagged as an error. Similarly, in `Table 1`, Time-3 medians of `0.38` (Rotation) and `0.71` (Corsi) cannot be refuted without trial-level missingness data, and text in `[p34]`-`[p35]` swaps `RQ2` and `RQ3` labels relative to `[p13]`-`[p16]` and `[p58]`-`[p66]`.
- Impact on headline conclusions: Neither confirmed finding (`Corsi Intercept s.e. = 0.19` vs `p < .001`; parent bachelor percentage `83.6%` vs `83.3%`) alters the significant Corsi slope (`0.04, s.e. = 0.02, p < .01`) or Raven slope (`0.05, s.e. = 0.01, p < .001`). Accordingly, `headline_finding_impact` is classified as `does_not_affect_headline` (`tier2_table_arithmetic`).

## Limitations & Scope of Verdict

This audit verified the JATS XML text, demographic proportions, Table 1 summary moments (`N = 31` baseline), Table 2 linear growth parameters, 34 cited DOIs, LLM residue screening, and funding/COI declarations. Primary trial-level datasets, HLM output logs, and eye-tracking recordings are not publicly archived and were not re-executed.

Visual inspection of Figure 5 (`10956_2023_10028_Fig5_HTML.jpg`), captioned as the distribution of Raven Progressive Matrices scores across waves, revealed binned counts at `Time-1` (`n = 26`, mean `0.577`, median `0.60`, SD `0.131`), `Time-2` (`n = 23`, mean `0.665`, median `0.70`, SD `0.134`), and `Time-3` (`n = 23`, mode `0.6` with `12` children, mean `0.639`). Those distributions align closely with Table 1 `Corsi` at Time-1 (`0.58`, median `0.60`) and Time-2 (`0.67`, median `0.70`) rather than Table 1 `Raven` (`0.76 to 0.87`, median `0.83 to 0.88`, skewness `-1.86` at Time-3), indicating a likely figure-dataset mismatch beyond the scope of automated vector plot kernels. No personal intent or misconduct is inferred or implied for any confirmed numeric discrepancy.

## License & AI-Assistance Disclosure

This audit report, structured proof bundle (`proof.json`, `source_snapshot.json`, `manifest.json`), and SVG diagram (`diagrams/mechanism.svg`) are dedicated to the public domain under `CC0-1.0`. Verification and rendering software in this repository is licensed under `Apache-2.0`. Forensic verification, script authoring, and report composition were assisted by `antigravity-hourly` (AI model) and verified deterministically against immutable canonical XML hashes and RFC 3161 timestamps.
