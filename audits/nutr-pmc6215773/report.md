# Audit Report: Changes in health in the countries of the UK and 150 English Local Authority areas 1990-2016: a systematic analysis for the Global Burden of Disease Study 2016

- Work ID: `nutr-pmc6215773`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(18)32207-4`
- PMCID: `PMC6215773`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the Global Burden of Disease (GBD) Study 2016 subnational analysis for the UK, its constituent countries, and 150 English Upper-Tier Local Authorities (UTLAs) from 1990 to 2016, published in *The Lancet* (Steel et al., 2018; DOI `10.1016/s0140-6736(18)32207-4`). The canonical source anchors recorded in `source_snapshot.json` are the PMC JATS XML (`pmc_pmc6215773`) and the Supplementary Appendix PDF (`supp_pmc6215773_mmc1`), both pinned by SHA-256 hash.

The JATS XML contains eight figure captions and zero `<table-wrap>` elements; tabular outputs in the main article are rendered as figure graphics, whereas Appendix Tables 1 through 6 appear in the supplementary PDF. Notice in the JATS XML states that an online correction appeared on October 26, 2018 (linked in Crossref metadata to erratum `10.1016/s0140-6736(18)32774-0`, concerning Figure 1). No ClinicalTrials.gov registration applies because this is a secondary observational burden-of-disease modelling study. The automated precheck reference lookup returned HTTP 429, so reference-level OpenAlex resolution was not included as a live check.

## Audited Claims & Verbatim Quotes

Five deterministic checks were anchored to verbatim passages in the canonical JATS XML and Supplementary Appendix PDF:

1. English UTLA denominator conservation (`cesec20`): "There are 152 Upper-Tier Local Authorities in England, including county councils, London boroughs, unitary authorities, and metropolitan districts." paired with the Methods exclusion clause: "We excluded the City of London and Isles of Scilly from this analysis because of their small populations".
2. Deprivation decile count and percentage (`cesec80`): "Age-standardised YLL rates for the 15 (10%) most deprived and 15 least deprived Upper-Tier Local Authorities in England ( figure 4 ) were consistently increased in the deprived areas for most conditions."
3. Index of Multiple Deprivation (IMD-2015) correlation for all-cause years of life lost (`supp_pmc6215773_mmc1`, Appendix Table 6, page 22): "All causes 0.82 <0.001".
4. IMD-2015 correlation for prostate cancer YLLs (`supp_pmc6215773_mmc1`, Appendix Table 6, page 22): "Prostate cancer 0.33 <0.001".
5. Full-text language and prompt-residue screen (`cesec20`): anchored to "DisMod-MR 2.1, a Bayesian meta-regression tool, was used to estimate YLDs whilst ensuring consistency".

## Deterministic Forensic Verification

All five deterministic checks returned `REPRODUCED_CLEAN`:

1. `chk-utla-exclusions` (`supplement_conservation`): Subtracting the two explicitly excluded authorities (City of London and Isles of Scilly) from England's 152 Upper-Tier Local Authorities conserves the 150 analyzed authorities (`152 - 2 = 150`, unexplained gap = 0).
2. `chk-utla-decile-pct` (`contingency`): Treating the top and bottom deprivation deciles as subsets of the 150 analyzed English authorities, `15 / 150 = 10.00%`, matching the printed `10%` at zero decimals with row total `15 + 135 = 150`.
3. `chk-nhst-imd-allcauses` (`nhst`): For Pearson `r = 0.82` across 150 English UTLAs (`df = 148`), converting `r` to `t = 17.43` yields a two-sided `p < 1e-36`, consistent with the printed `p < 0.001`.
4. `chk-nhst-imd-prostate` (`nhst`): For Pearson `r = 0.33` across 150 English UTLAs (`df = 148`), converting `r` to `t = 4.25` yields a two-sided `p = 0.0000372`, consistent with the printed `p < 0.001`.
5. `chk-llm-residue` (`llm_and_reference_forensics`): Full-text screening of the JATS XML confirmed zero unquoted conversational AI assistant prompt or refusal patterns.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Every audited quantity follows directly from explicit counts, exclusions, and correlation sample size (`N = 150`, `df = 148`). Changing the denominator from 150 back to 152 would alter the decile percentage from `10.00%` (`15/150`) to `9.87%` (`15/152`), which still rounds to `10%` at zero decimals, while the exclusion sentence in Methods unambiguously specifies 150 analyzed authorities. In Appendix Table 6, 16 of 20 causes report Pearson correlation coefficients with `p < 0.001` or an exact `p` value; for `Brain and nervous system cancer (r = 0.06, p = 0.457)`, `r = 0.06` rounded to two decimals spans `[0.055, 0.065)`, and `r = 0.0612` at `df = 148` yields `p = 0.457` exactly, so no numerical drift is inferred.

## Falsification Checks & Alternative Explanations

Before finalizing the clean verdict, we checked three potential false-positive sources: (a) Lancet formatting uses middle dots (`0·53`, `-0·50`) and space-separated thousands (`14 274 per 100 000 population`), which were never misparsed; (b) reported 95% intervals across all YLL, YLD, and DALY estimates are GBD Bayesian uncertainty intervals (`95% UI`) rather than symmetric normal confidence intervals; and (c) the five causes marked `NA` in Appendix Table 6 (dementia, breast cancer, self-harm, congenital birth defects, and neonatal preterm birth complications) are explicitly footnoted as violating Pearson linearity assumptions and match the five non-associated causes named in Results (`para250`).

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers the five deterministic checks above and the verified Appendix Table 6 correlation entries. Because the main article's eight figures contain rasterized plots and summary tables without machine-readable JATS `<table-wrap>` XML, individual subnational YLL, YLD, DALY, and PAF values inside Figures 1-8 and Appendix Figures 1-13 were not extracted via OCR or re-estimated from GBD 2016 microdata. The Crossref reference check encountered HTTP 429 during precheck, leaving bibliography DOI metadata unqueried in this bundle.
