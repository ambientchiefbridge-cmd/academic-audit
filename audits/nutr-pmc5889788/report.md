# Audit Report: Comparative efficacy and acceptability of 21 antidepressant drugs for the acute treatment of adults with major depressive disorder: a systematic review and network meta-analysis

- Work ID: `nutr-pmc5889788`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(17)32802-7`
- PMCID: `PMC5889788`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is a systematic review and Bayesian network meta-analysis comparing 21 antidepressant drugs and placebo across 522 double-blind randomised controlled trials comprising 116 477 adults with major depressive disorder, published in The Lancet on April 7, 2018 (DOI 10.1016/s0140-6736(17)32802-7, catalog cited_by_count 0). The canonical source anchor is the full-text JATS XML (`pmc_pmc5889788`, SHA-256 recorded in `source_snapshot.json`).

The XML includes five figures (`fig1` to `fig5`), one Research in Context box, a link to a Mendeley Data deposit (`DOI:10.17632/83rthbp8ys.2`), a PROSPERO registration identifier (`CRD42012002291`), and zero inline `<table-wrap>` elements. Primary outcomes are efficacy (response rate) and acceptability (all-cause discontinuation), estimated as odds ratios (ORs) with 95% credible intervals (CrIs) in OpenBUGS version 3.2.2. Precheck reference lookups returned HTTP 429 from OpenAlex, so external reference checks were omitted.

## Audited Claims & Verbatim Quotes

Seven deterministic checks were anchored to Results (`cesec80`) and Methods (`cesec50`) in the JATS XML:

1. Trial acquisition sum (`cesec80`): "We included 421 trials from the database search, 86 unpublished studies from trial registries and pharmaceutical company websites, and 15 from personal communication or hand-searching other review articles. Overall, 522 double-blind, parallel, RCTs (comprising 116 477 patients) done between 1979 and 2016".
2. Participant allocation sum (`cesec80`): "In total, 87 052 participants were randomly assigned to an active drug and 29 425 were randomly assigned to placebo."
3. Geographical trial distribution (`cesec80`): "252 (48%) of 522 trials recruited patients from North America, 37 (7%) from Asia, and 140 (27%) from Europe (59 [11%] trials were cross-continental and the remaining 34 [7%] were either from other regions or did not specify)."
4. Risk-of-bias distribution (`cesec80`): "Overall, 46 (9%) of 522 trials were rated as high risk of bias, 380 (73%) trials as moderate, and 96 (18%) as low (appendix pp 115–32)."
5. Efficacy OR bounds (`cesec80`): "all antidepressants were more effective than placebo, with ORs ranging between 2·13 (95% credible interval [CrI] 1·89–2·41) for amitriptyline and 1·37 (1·16–1·63) for reboxetine."
6. Full-text assistant-boilerplate screen (`cesec50` anchor).

## Deterministic Forensic Verification

All seven deterministic checks returned `REPRODUCED_CLEAN`:

1. `chk-supp-trial-sources-522` (`supplement_conservation`, `denominator_conservation`): `421 + 86 + 15 = 522` trials. Zero discrepancy.
2. `chk-supp-participants-116477` (`supplement_conservation`, `denominator_conservation`): `87 052 + 29 425 = 116 477` total participants. Zero discrepancy.
3. `chk-cont-regions-522` (`contingency`): Counts `[252, 37, 140, 59, 34]` sum to 522, and exact percentages (48.28%, 7.09%, 26.82%, 11.30%, 6.51%) round to 48%, 7%, 27%, 11%, and 7%.
4. `chk-cont-rob-522` (`contingency`): Counts `[46, 380, 96]` sum to 522, and exact percentages (8.81%, 72.80%, 18.39%) round to 9%, 73%, and 18%.
5. `chk-or-amitriptyline` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`): OR 2.13 matches the geometric midpoint 2.134 of `[1.89, 2.41]`.
6. `chk-or-reboxetine` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`): OR 1.37 matches the geometric midpoint 1.375 of `[1.16, 1.63]`.
7. `chk-llm-residue` (`llm_and_reference_forensics`, `llm_prompt_residue`): Zero assistant prompt or refusal artifacts detected across the XML.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each partition check tests exact integer conservation across mutually exclusive categories without tolerance for missing items. For the odds ratios, the Methods specify a Bayesian random-effects binomial model in OpenBUGS, so posterior 95% CrIs need not enforce exact frequentist Wald symmetry; nevertheless, both headline efficacy extremes (amitriptyline and reboxetine) sit within 0.005 of the log-scale geometric midpoints of their printed credible intervals.

Additional printed fractions in `cesec80` were cross-checked outside the seven counted checks: `38 404 / 61 681 = 62.26%` (printed `62.3%` women), `243 / 522 = 46.55%` (printed `47%` three-or-more-arm studies), `304 / 522 = 58.24%` (printed `58%` placebo-controlled), `391 / 472 = 82.84%` (printed `83%` multi-centre), `335 / 437 = 76.66%` (printed `77%` outpatient), `464 / 522 = 88.89%` (printed `89%` baseline severity reported), `187 / 522 = 35.82%` (printed `36%` rescue medication), and `409 / 522 = 78.35%` (printed `78%` industry-funded).

## Falsification Checks & Alternative Explanations

Discrepancy seen in prose but not counted as a kernel failure: `cesec80` states that "Response rate was imputed in 20 608 (17·7%) of 116 447 cases." The printed denominator `116 447` is 30 lower than the overall sample `116 477` (`87 052 + 29 425`), consistent with a digit typo (`447` for `477`). Both `20 608 / 116 477` (`17.693%`) and `20 608 / 116 447` (`17.697%`) round to `17.7%`, so the reported percentage is unaffected.

Mean study sample size (`224`, SD `186`) and mean age (`44` years, SD `9`) were not subjected to integer GRIM/GRIMMER testing because `116 477 / 522 = 223.14` (rounded up or computed over a subset) and age is a continuous variable.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers only the printed trial-level partitions, percentages, and headline odds ratios in the JATS main text plus full-text prompt-residue screening. The supplementary PDF (`mmc1.pdf`, pp 1–289), individual study-level arms in Figure 4, and the external Mendeley Data repository were not ingested into the verified source snapshot.
