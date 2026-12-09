# Audit Report: appl-pmc8546498

## Target Work & Canonical Source Anchors

This audit examines Veronika Whitesell Skrivankova et al., Strengthening the reporting of observational studies in epidemiology using mendelian randomisation (STROBE-MR): explanation and elaboration, BMJ 2021;375:n2233 (`DOI: 10.1136/bmj.n2233`, `PMCID: PMC8546498`, accepted `2021-09-02`, published `2021-10-26`, cited 1,745 times in OpenAlex). The paper is the primary reporting guideline and exemplar collection for Mendelian randomisation studies.

Two canonical NCBI PMC JATS XML documents are SHA-256-pinned in `source_snapshot.json`:

- Target article (`pmc_pmc8546498`, `PMC8546498`): SHA-256 `4248d364b5d264129b3d108846eb6bfba1dca381e7f922ab33db74015a82eaac`.
- Upstream source of Table 8 (`pmc_pmc6113773`, Trajanoska et al., BMJ 2018;362:k3225, `10.1136/bmj.k3225`, cited as Reference 41): SHA-256 `cd7387a08cf88d253456dfb63f63d6d339279a1c8ff322cc1e36f829009dd6d0`.

Although JATS XML lists co-author Robert M. Golub with his institutional role "deputy editor and professor of medicine" (`contrib[12]`, `contrib-type="author"`), he is an author of the STROBE-MR guideline rather than a BMJ handling editor, so `editors` is recorded as empty to avoid misattribution.

## Audited Claims & Verbatim Quotes

Table 8 (`id="tbl8"`, "Genome wide significant single nucleotide polymorphisms (SNPs) for fracture. Table reproduced with permission from Trajanoska et al, 2018 41") presents 15 genome-wide significant fracture loci across discovery, replication, and combined meta-analysis stages as an exemplar reporting table. Two replication-stage cells in Table 8 print odds ratios that lie strictly outside their own published 95% confidence intervals:

- Check 1 (`c1_tbl8_sptbn1_ci_impossibility`, XPath `//table-wrap[@id='tbl8']//tbody/tr[1]`, locus `2p16.2`, `SPTBN1`, `rs4233949`, replication stage): verbatim quote `"1.04 (1.05 to 1.05)"` with `P = 8.9×10−11`.
- Check 2 (`c2_tbl8_fubp3_ci_impossibility`, XPath `//table-wrap[@id='tbl8']//tbody/tr[9]`, locus `9q34.11`, `FUBP3`, `rs7851693`, replication stage): verbatim quote `"1.05 (1.06 to 1.06)"` with `P = 4.8×10−16`.

## Deterministic Forensic Verification

Running `tools/forensics/regression_consistency.py` (`verify_regression_parameter`) against the SHA-256-verified JATS XML of `PMC8546498` confirms `REGRESSION_CI_STAT_IMPOSSIBILITY` on both anchored cells:

- Check 1 (`c1_tbl8_sptbn1_ci_impossibility`): `beta = 1.04`, `ci_low = 1.05`, `ci_high = 1.05`, anomaly `point_estimate_outside_ci` (`1.04 < 1.05`), `feasible = false`, `verdict_code = REGRESSION_CI_STAT_IMPOSSIBILITY`.
- Check 2 (`c2_tbl8_fubp3_ci_impossibility`): `beta = 1.05`, `ci_low = 1.06`, `ci_high = 1.06`, anomaly `point_estimate_outside_ci` (`1.05 < 1.06`), `feasible = false`, `verdict_code = REGRESSION_CI_STAT_IMPOSSIBILITY`.

Both XPath quote anchors verify verbatim against `PMC8546498_fullText.xml`.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

For any two-sided Wald confidence interval on the odds-ratio scale, the point estimate must lie inside the interval, and the interval width on the log-odds scale must satisfy `2 * 1.96 * SE(log OR)` where `SE(log OR) = |ln(OR)| / |z|` from the reported two-sided `P`-value:

- For `SPTBN1` (`rs4233949`), `P = 8.9e-11` corresponds to `|z| = 6.484`. Combined with `OR = 1.04` (`ln(1.04) = 0.03922`), the implied standard error is `SE(log OR) = 0.006049`, producing an expected 95% CI of `exp(0.03922 +/- 1.96 * 0.006049) = [1.028, 1.052]`, which rounds to `1.03 to 1.05`.
- For `FUBP3` (`rs7851693`), `P = 4.8e-16` corresponds to `|z| = 8.118`. Combined with `OR = 1.05` (`ln(1.05) = 0.04879`), the implied standard error is `SE(log OR) = 0.006010`, producing an expected 95% CI of `exp(0.04879 +/- 1.96 * 0.006010) = [1.038, 1.062]`, which rounds to `1.04 to 1.06`.

In both rows, the counterfactual mechanism is upper-bound duplication overwriting the lower bound (`1.03 to 1.05` printed as `1.05 to 1.05`; `1.04 to 1.06` printed as `1.06 to 1.06`). Two additional internal discrepancies appear in Table 8: row 12 (`RPS6KA5`, `rs1286083`) prints `185 085` combined fracture cases, exceeding the footnote's stated combined cohort ceiling of `185 057 cases` by 28, and row 13 (`SOST`, `rs2741856`) prints `1.10 (1.07 to 1.11)` with a 3.06-fold log-scale asymmetry (`ln(1.10/1.07) = 0.0277` versus `ln(1.11/1.10) = 0.0090`).

## Falsification Checks & Alternative Explanations

Rounding cannot produce a point estimate strictly below its lower 95% confidence bound or a zero-width confidence interval (`1.05 to 1.05` and `1.06 to 1.06`) when two-sided `P`-values (`8.9e-11` and `4.8e-16`) require a positive half-width near `0.012`. Neither the Table 8 caption nor its footnote notes any transformation, erratum, or non-standard interval construction.

To determine whether the transcription error occurred when STROBE-MR reproduced Table 8 or originated upstream, we fetched the canonical NCBI PMC XML of Trajanoska et al., BMJ 2018;362:k3225 (`PMC6113773`, SHA-256 `cd7387a08cf88d253456dfb63f63d6d339279a1c8ff322cc1e36f829009dd6d0`). All four Table 8 anomalies (`1.04 (1.05 to 1.05)`, `1.05 (1.06 to 1.06)`, `185 085` combined cases for `RPS6KA5`, and `1.10 (1.07 to 1.11)` for `SOST`) appear identically in `PMC6113773`. Thus the STROBE-MR authors did not invent these figures; instead, unverified upstream typesetting defects in BMJ 2018 were propagated verbatim into BMJ 2021's exemplar table. Companion reproduced tables in `PMC8546498` pass internal margin checks cleanly: Table 6 smoking counts (`203,735 + 131,537 + 37,519 = 372,791`) and sex counts (`200,247 + 172,544 = 372,791`) match the stated total exactly, and Table 7 BMI counts (`816 + 49,017 + 74,439 + 44,784 = 169,056`) and sex counts (`81,091 + 87,965 = 169,056`) also sum exactly.

## Limitations & Scope of Verdict

This audit establishes two deterministic point-estimate CI containment impossibilities in Table 8 of `PMC8546498` and traces their verbatim provenance to `PMC6113773`. Because `PMC8546498` is a methodological reporting guideline whose empirical tables are reproduced from prior studies, this finding documents unverified propagation of upstream tabular reporting errors into a widely cited reporting exemplar rather than an error in original statistical estimation by the STROBE-MR authors. Precheck screening also confirmed zero spinbot tortured phrases and full ICMJE disclosure text in `PMC8546498`.

## License & AI-Assistance Disclosure

Audit narrative, proof JSON, source snapshot, and SVG diagram are dedicated to the public domain under `CC0-1.0`. Verification code in `tools/` is licensed under `Apache-2.0`. This audit bundle was prepared with AI assistance (`antigravity-hourly`) and verified deterministically against SHA-256-pinned NCBI PMC XML records and RFC 3161 cryptographic timestamping.
