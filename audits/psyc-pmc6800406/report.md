# Audit Report: Physical Frailty: ICFSR International Clinical Practice Guidelines for Identification and Management.

- Work ID: `psyc-pmc6800406`
- Track: `psych-behavior`
- DOI: `10.1007/s12603-019-1273-z`
- PMCID: `PMC6800406`
- Journal: The journal of nutrition, health & aging

## Target Work & Canonical Source Anchors

- `pmc_pmc6800406` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6800406&retmode=xml` (SHA-256: `614f6f0f21520893318b8514148093e66a01e8db678939d3ea02ca6d4c1d48f7`)
- `oa_10_1186_s12877_017_0547_8` (`openalex_canonical_json`): DOI `10.1186/s12877-017-0547-8` (SHA-256: `2641769611afb56a29d1c02e486ae66012e98f3b8418e676f9143609edab1214`)
- `oa_10_11124_jbisrir_2017_003382` (`openalex_canonical_json`): DOI `10.11124/JBISRIR-2017-003382` (SHA-256: `0ebe0e2eefa5d9d834e94a6f5a45c82c25d50b9f5995cde7c0d16273b56af878`)
- `oa_10_1016_j_apmr_2013_11_007` (`openalex_canonical_json`): DOI `10.1016/j.apmr.2013.11.007` (SHA-256: `3eb0b5ed7b8fdc648916ab0a06a122b5dd229da3163b9b94d26f68cfbc0b7daf`)
- `oa_10_1111_jgs_15251` (`openalex_canonical_json`): DOI `10.1111/jgs.15251` (SHA-256: `0ea4549fae2e991a3923801125d03a3f00ba824a5739cfee5084623a414a8684`)

Dent et al. (2019) is an international clinical practice guideline produced by the International Conference of Frailty and Sarcopenia Research (ICFSR) task force across 36 listed authors. Rather than reporting a new clinical trial or primary cohort dataset, the guideline synthesizes prior GRADE systematic reviews, randomized controlled trials, and consensus voting to issue 15 clinical recommendations summarized in Table 1 alongside GRADE definitions in Table 2 and one conceptual diagram in Figure 1. Pre-submission consensus development took place via an emailed survey, an ICFSR workshop in Miami in February 2019, an iterative Delphi process, and review by four external groups in Perry County, USA (provider group n = 7; consumer group n = 12) and Madrid, Spain (provider group n = 15; consumer group n = 10). The JATS XML header records manuscript receipt on 2019-07-31, acceptance on 2019-08-02 (2-day turnaround), and electronic publication on 2019-10-03. The paper lists 176 references (163 with DOIs, 170 with PubMed IDs, 13 without DOIs), zero registered clinical trial NCT identifiers, and zero linked code repositories.

## Audited Claims & Verbatim Quotes

- **Editorial chronology (`pmc_pmc6800406`, `.//front/article-meta/history`):** `"Université Paul Sabatier, CHU Toulouse, Toulouse, France 11 2019 03 10 2019 23 9 493475 771 787 31 7 2019 2 8 2019 03 10 2019 01 11 2019 23 07 2025 6800406 10.1007/s12603-019-1273-z 1 03 10 2019 12280671"`
- **Guideline consensus process (`pmc_pmc6800406`, `.//sec[@id='cesec50']`):** `"iterations of the recommendations and manuscript were then made via email using an iterative Delphi process of expert consensus ( 55 ). The recommendations focus on core practices for the identification and management"`
- **Pre-frailty physical activity meta-analysis (`pmc_pmc6800406`, `.//sec[@id='cesec280']`):** `"older adults with pre-frailty, those who participated in group physical activity programs improved in physical functioning (SMD = 0.37, 95% CI 0.07 to 0.68; 3 studies) ( 56 ); • Physical activity training improved"`
- **Frailty gait speed and SPPB meta-analysis (`pmc_pmc6800406`, `.//sec[@id='cesec280']`):** `"was significant in improving normal gait speed (SMD = 0.07m/s, 95% CI 0.02 to 0.14) and the Short Physical Performance Battery (SPPB) (SMD = 2.18, 95% CI 1.56 to 2.80); there was no significant effect of physical activity on"`
- **Mediterranean diet meta-analysis (`pmc_pmc6800406`, `.//sec[@id='cesec340']`):** `"These findings were supported by a 2018 meta-analysis which reported that good adherence to a Mediterranean diet significantly reduced incident frailty [OR (95% CI) = 0-.47-0.82] ( 135 )."`
- **Recommendation 15 Table 1 vs body heading (`pmc_pmc6800406`, `.//table-wrap[@id='Tab1']` and `.//sec[@id='cesec530']`):** Table 1 prints `"15 Persons with frailty can be referred to home-based training Conditional Low"`, whereas the body heading states `"Recommendation 15: Persons with frailty can be referred to home-based training (Conditional; very low certainty of evidence)"`.
- **Key reference DOIs (`pmc_pmc6800406`, `.//ref-list`):** Verified verbatim entries for `10.1186/s12877-017-0547-8` (Frost et al., 2017, ref 56), `10.11124/JBISRIR-2017-003382` (Apostolo et al., 2018, ref 57), `10.1016/j.apmr.2013.11.007` (Gine-Garriga et al., 2014, ref 60), and `10.1111/jgs.15251` (Kojima et al., 2018, ref 135).

## Deterministic Forensic Verification

All nine deterministic kernel checks in `proof.json` evaluate cleanly with verdict `REPRODUCED_CLEAN`:

1. `chk_editorial_timeline` (`editorial_and_cartel_forensics`, `mode="review_timeline_impossibility"`): Evaluates `received_date = 2019-07-31`, `accepted_date = 2019-08-02`, and `published_date = 2019-10-03` under `article_kind = "guideline"`, confirming no chronology inversion and clean classification.
2. `chk_llm_residue` (`llm_and_reference_forensics`, `mode="llm_prompt_residue"`): Scans the full JATS XML text of `pmc_pmc6800406` and detects zero conversational LLM prompt or refusal boilerplate patterns.
3. `chk_reg_frost_prefrailty_smd` (`regression_consistency`): Confirms that `beta = 0.37` lies inside 95% CI `[0.07, 0.68]` (symmetric midpoint `0.375`, implied SE `0.1556`).
4. `chk_reg_gine_sppb` (`regression_consistency`): Confirms that `beta = 2.18` matches the exact midpoint of 95% CI `[1.56, 2.80]` (implied SE `0.3163`).
5. `chk_reg_gine_normal_gait` (`regression_consistency`): Confirms CI containment for `beta = 0.07` within `[0.02, 0.14]`, while noting the symmetric midpoint discrepancy (`0.08` vs `0.07`) examined against the primary source below.
6. `chk_cite_bib56_frost`, `chk_cite_bib57_apostolo`, `chk_cite_bib60_gine_garriga`, and `chk_cite_bib135_kojima` (`citation_forensics`): All four DOIs resolve in canonical OpenAlex snapshots to the exact cited works with title Jaccard similarity `1.0` and matching author lists.

Supplementary verification outside the proof kernel also checked all 170 cited PubMed IDs via NCBI `esummary` (finding zero retracted publications) and checked all 14 task force voting agreement percentages (`78.9%`, `89.5%`, `94.7%`, `100%`), which match exact integer fractions over a 19-member voting panel (`15/19 = 78.95%`, `17/19 = 89.47%`, `18/19 = 94.74%`, `19/19 = 100.0%`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Although all nine kernel checks pass, primary-source and internal consistency checks identified four non-kernel reporting slips. First, for Gine-Garriga et al. (2014, ref 60, PMID `24291597`), the guideline reports normal gait speed as `SMD = 0.07m/s, 95% CI 0.02 to 0.14`, whose midpoint is `0.08` rather than `0.07`. Under a symmetric inverse-variance random-effects Wald interval with 2-decimal rounding, a point estimate below `0.075` and lower bound at least `0.015` yields an upper bound of at most `2 * 0.0749 - 0.015 = 0.1348`, which cannot round to `0.14`. Comparing directly against PubMed PMID `24291597` resolves the discrepancy: the original meta-analysis reported mean differences (`MD`), not `SMD`, with normal gait speed `MD = 0.07 m/s (95% CI, 0.04 to 0.09)`, fast gait speed `MD = 0.08 m/s (95% CI, 0.02 to 0.14)`, and SPPB `MD = 2.18 (95% CI, 1.56 to 2.80)`. The guideline text thus combined the normal gait speed point estimate (`0.07`) with the fast gait speed confidence interval (`0.02 to 0.14`) and substituted `SMD` for `MD`.

Second, when citing Kojima et al. (2018, ref 135, PMID `29322507`), the printed text `[OR (95% CI) = 0-.47-0.82]` omits the pooled odds ratio `0.62` (for medium adherence MDS 4-5 vs low adherence MDS 0-3; 95% CI `0.47 to 0.82`) and leaves a stray `0-` prefix. Third, Recommendation 15 states `Low` certainty of evidence in Table 1 but `very low certainty of evidence` in the body heading, and Recommendation 5 states `Moderate` certainty in Table 1 and the heading while the immediately following paragraph refers to `very low certainty evidence` for multicomponent programs before Recommendation 6 clarifies moderate certainty for progressive resistance-training programs. Fourth, the Conflict of Interest section names 34 of the 36 listed authors (28 declaring no conflicts and 6 declaring industry fees, grants, or employment), omitting F. Landi and B. Dong.

## Falsification Checks & Alternative Explanations

Every checked signal was tested against benign structural and methodological explanations before assigning the final verdict:

- **Two-day editorial turnaround:** In an empirical randomized trial or observational cohort study, a 2-day receipt-to-acceptance interval would trigger `editorial_and_cartel_forensics`. However, `PMC6800406` is an international consensus clinical practice guideline developed by an ICFSR task force at the February 2019 workshop, revised via Delphi rounds, and reviewed externally by four provider and consumer panels prior to formal journal submission to the society-affiliated journal (`The journal of nutrition, health & aging`). Setting `article_kind = "guideline"` accounts for this pre-submission review pathway and reproduces cleanly.
- **Asymmetric gait speed CI:** Rather than indicating anomalous primary data, cross-checking PMID `24291597` demonstrates a benign secondary-citation transcription splice between two adjacent gait-speed outcomes in the same abstract (`0.07 m/s [0.04, 0.09]` vs `0.08 m/s [0.02, 0.14]`), both statistically significant in the same direction.
- **Task force agreement percentages:** The four distinct percentages (`78.9%`, `89.5%`, `94.7%`, `100%`) could initially appear inconsistent with 36 co-authors, but all four convert to exact single-decimal rounded integer fractions with denominator `N = 19` (`15/19`, `17/19`, `18/19`, `19/19`), consistent with a 19-member voting panel within the larger authorship group.

## Limitations & Scope of Verdict

This audit covers the canonical JATS XML text of `PMC6800406`, the four canonical OpenAlex snapshots for key cited systematic reviews (`refs 56, 57, 60, 135`), PubMed retraction screening across all 170 cited PMIDs, and PubMed abstract verification for 13 key cited reviews and trials. Electronic supplementary material (`mmc1.docx`, Appendix 1 containing external provider and consumer review details) and full texts of non-open-access cited studies were not included in the local bundle, and the 13 bibliography entries lacking DOIs were not exhaustively audited against external databases beyond PubMed ID checks where available. Because the guideline contains no original empirical dataset, NHST test statistics, or trial registry outcomes, and all verified kernel checks reproduce cleanly, the minor secondary-citation, typographic, and table-vs-prose certainty-label slips documented above do not overturn the `REPRODUCED_CLEAN` kernel verdict.
