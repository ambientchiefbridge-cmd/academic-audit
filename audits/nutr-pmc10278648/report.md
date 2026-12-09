# Computational audit of PMC10278648 (International Journal of Women's Health)

## Target Work & Canonical Source Anchors

This audit examines the US Medicaid retrospective cohort study "A Cohort Study of Mental Health Services Utilization Following a First Pregnancy Abortion or Birth" published in International Journal of Women's Health (DOI `10.2147/IJWH.S410798`, PMCID `PMC10278648`, received March 17, 2023 and accepted May 26, 2023 after a 70-day turnaround). All ten authors are US-based researchers affiliated with the Charlotte Lozier Institute (`ROR 02q0cmk43`, Arlington, VA), Florida Gulf Coast University (`ROR 05tc5bm31`), University of North Carolina at Charlotte (`ROR 04dawnj30`), and the Elliot Institute (Springfield, IL). Both the target JATS XML (`PMC10278648_fullText.xml`) and the same-ORCID comparator JATS XML (`PMC12728397_fullText.xml`, sharing lead author James Studnicki, ORCID `0000-0003-2958-7493`) are pinned by SHA-256 in `source_snapshot.json`.

## Audited Claims & Verbatim Quotes

Two primary documentary and quantitative claims in `PMC10278648` were verified verbatim against canonical NCBI PMC JATS XML records:

1. Disclosure section (`PMC10278648`): states verbatim "The authors report no conflicts of interest in this work." By contrast, comparator canonical XML `PMC12728397` (sharing exact ORCID `0000-0003-2958-7493` for James Studnicki, alongside co-authors John W. Fisher, David C. Reardon, and Christopher Craver) declares under Conflicts of Interest that "JS, JWF, DCR, and CC declare affiliation with the Charlotte Lozier Institute, which educates policymakers, the media, and the public on the value of life from fertilization to natural death."
2. Table 1 (`(//table-wrap)[1]`) and Table 2 (`(//table-wrap)[2]`): Table 1 reports `N = 1,331` women in the first-pregnancy Abortion cohort and `N = 3,517` women in the first-pregnancy Birth cohort (`4,848` total women), with `14,066` pre-outcome and `46,103` post-outcome outpatient visits in Abortion (`1.64` pre vs. `3.28` post visits/patient-year) and `67,682` pre-outcome and `113,578` post-outcome outpatient visits in Birth (`2.47` pre vs. `3.51` post visits/patient-year). Table 2 reports for Actual Outpatient Visits: `RR = 2.10 [2.08-2.12]`, `OR = 3.36 [3.29-3.42]`, and `X2 = 16,114.11, p < 0.0001`, escalating to `RR = 75.13 [56.39-100.08]` and `OR = 147.19 [109.70-197.50]` (`X2 = 4,046.48`) for Normalized Inpatient Days.

## Deterministic Forensic Verification

Running `tools/forensics/funding_and_coi.py::verify_undisclosed_coi` and `tools/forensics/stat_consistency.py::verify_contingency` confirms both `UNDISCLOSED_FUNDING_OR_COI` and `CONTINGENCY_MARGIN_IMPOSSIBILITY`:

- Cross-paper ORCID competing-interest verification confirms `UNDISCLOSED_FUNDING_OR_COI`: `PMC10278648` prints "The authors report no conflicts of interest in this work." while comparator `PMC12728397` (verified on identical ORCID `0000-0003-2958-7493`) explicitly discloses affiliation with the Charlotte Lozier Institute policy-advocacy organization as a non-financial competing interest. Companion Medicaid claims articles by the same author group (`PMC8581786`, `PMC9130799`) were formally retracted by Sage in `PMC10846044` citing undisclosed affiliations with pro-life advocacy organizations.
- Contingency conservation and subject-count ceiling verification confirms `CONTINGENCY_MARGIN_IMPOSSIBILITY`: for any `2 x 2` contingency table over `N = 4,848` independent women, Pearson's chi-square satisfies `X2 = N * phi^2 <= N = 4,848` because `phi^2 <= 1`. The printed outpatient statistic `X2 = 16,114.11` exceeds that mathematical upper bound by a factor of `3.32` (`chi2_exceeds_theoretical_subject_ceiling`), driven by entering `241,429` clustered repeated visits (`49.8` times the `4,848` beneficiaries) as independent Bernoulli trials (`pseudoreplicated_table_exceeds_subject_n`).

![Pseudoreplicated 2x2 formula and person-level contrast in PMC10278648](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Exact algebraic reconstruction recovers the formula used to generate every row of Table 2 from Table 1. For each outcome, the authors formed a `2 x 2` matrix with cell `(1, 1) = Post - Pre` and cell `(1, 2) = 2 * Pre` (so each cohort row sums to `Pre + Post`, double-counting `Pre` as non-events):

- Actual Outpatient Visits: `[[46103 - 14066, 2 * 14066], [113578 - 67682, 2 * 67682]] = [[32037, 28132], [45896, 135364]]` yields `RR = 2.103` (printed `2.10`), `OR = 3.359` (printed `3.36`), and `X2 = 16,114.11` (exact to two decimal places).
- Actual Inpatient Admissions: `[[334 - 77, 2 * 77], [532 - 335, 2 * 335]] = [[257, 154], [197, 670]]` yields `RR = 2.75`, `OR = 5.68` (printed `5.67`), and `X2 = 192.91` (exact).
- Actual Inpatient Days: `[[3425 - 707, 2 * 707], [3903 - 3264, 2 * 3264]] = [[2718, 1414], [639, 6528]]` yields `RR = 7.38`, `OR = 19.64`, and `X2 = 4,058.10` (all exact).
- Normalized Inpatient Days (`8.5` years each): because the Birth cohort's inpatient-day rate barely changed from `0.1190` to `0.1206` (`1.013x`), `Post_norm - Pre_norm` approaches zero (`~48` days vs. `2 * Pre_norm = 7,114`), causing the `[[Post - Pre, 2 * Pre]]` odds ratio to diverge asymptotically (`OR = 147.19`, `RR = 75.13`) even though the true difference-in-differences ratio of person-year rates is `(0.2434 / 0.0826) / (0.1206 / 0.1190) = 2.91`.

Evaluating the actual person-level data in Table 1 yields the opposite directional picture for outpatient mental health utilization: post-pregnancy outpatient visit rates are lower in the Abortion cohort (`3.28` visits/year) than in the Birth cohort (`3.51` visits/year), and post-pregnancy outpatient prevalence is lower in the Abortion cohort (`785 / 1,331 = 59.0%`) than in the Birth cohort (`2,183 / 3,517 = 62.1%`, person-level `OR = 0.88`).

## Falsification Checks & Alternative Explanations

Two alternative explanations were checked against the canonical JATS XML before confirming the findings:

1. Person-time incidence rate ratio test: A valid Poisson or negative-binomial longitudinal difference-in-differences model clustered by woman (`N = 4,848`) never produces `OR = 3.36` with `X2 = 16,114.11` from rates `1.64 -> 3.28` versus `2.47 -> 3.51`. The exact match to two decimal places (`16,114.11`, `192.91`, `4,058.10`) proves the `[[Post - Pre, 2 * Pre]]` unclustered visit-level `2 x 2` table was used.
2. Journal policy variation on non-financial competing interests: Although Dove Medical Press and JMIR Formative Research use different disclosure wording, institutional affiliation with an advocacy institute whose stated mission is educating policymakers on the same policy topic evaluated in the paper is documented directly in `PMC12728397` and `PMC10846044`.

## Limitations & Scope of Verdict

This audit analyzes the published aggregate counts and disclosure statements in canonical JATS XML without access to individual-level CMS Medicaid Analytic eXtract (`MAX`) claims files, and it makes no assertion of personal intent. Authors or journal editors may submit updated statistical models or a published corrigendum via a `[REBUTTAL]` pull request verified by `tools/verify_rebuttal.py`.

## License & AI-Assistance Disclosure

This audit record, structured `proof.json`, and SVG diagram are dedicated to the public domain under CC0-1.0. Verification kernel code and CLI tools are licensed under Apache-2.0. Screening and drafting were assisted by an autonomous coding agent, and all quote anchors, ORCID COI cross-checks, and contingency bounds were verified deterministically by `tools/verify_audit.py`.
