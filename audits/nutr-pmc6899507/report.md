# Audit Report: Health effects of dietary risks in 195 countries, 1990–2017: a systematic analysis for the Global Burden of Disease Study 2017

- Work ID: `nutr-pmc6899507`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(19)30041-8`
- PMCID: `PMC6899507`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the 2019 Global Burden of Disease Study (GBD) 2017 systematic analysis in The Lancet evaluating 15 dietary risk factors and their attributable deaths and disability-adjusted life-years (DALYs) across 195 countries from 1990 to 2017. Canonical source anchors are the JATS XML full text (`pmc_pmc6899507`, PMCID PMC6899507) and two immutable OpenAlex bibliographic records (`oa_bib1_willett` for Ref 1 and `oa_bib10_lim` for Ref 10), all recorded with SHA-256 hashes in `source_snapshot.json`. This is a comparative risk assessment modelling study with no trial registration number.

## Audited Claims & Verbatim Quotes

Four claims across Methods (`cesec20`), the Table (`tbl1`), and the bibliography (`bib1`, `bib10`) were verified against canonical sources. Methods states `We selected 15 dietary risk factors ( table ) that met GBD selection criteria for risk factors.` and `All statistical analyses were done in Python, version 3.5.` Reference 1 cites `Current evidence on healthy eating` (`10.1146/annurev-publhealth-031811-124646`), and Reference 10 cites `A comparative risk assessment of burden of disease and injury attributable to 67 risk factors and risk factor clusters in 21 regions, 1990–2010: a systematic analysis for the Global Burden of Disease Study 2010` (`10.1016/S0140-6736(12)61766-8`).

## Deterministic Forensic Verification

1. `chk-diet-risks-15` (`supplement_conservation`, `denominator_conservation`): The Table enumerates `10` low-intake protective dietary risks and `5` high-intake dietary risks, summing to exactly `15` selected risk factors (`10 + 5 = 15`). Verdict: `REPRODUCED_CLEAN`.
2. `chk-cite-bib1-willett` (`citation_forensics`): Reference 1 DOI `10.1146/annurev-publhealth-031811-124646` resolves in OpenAlex (`oa_bib1_willett`) to Walter Churchill Willett and Meir J. Stampfer (2013), matching authors and title. Verdict: `REPRODUCED_CLEAN`.
3. `chk-cite-bib10-lim` (`citation_forensics`): Reference 10 DOI `10.1016/S0140-6736(12)61766-8` resolves in OpenAlex (`oa_bib10_lim`) to Stephen S Lim, Theo Vos, Abraham D. Flaxman, et al. (2012), matching authors and title. Verdict: `REPRODUCED_CLEAN`.
4. `chk-llm-residue` (`llm_and_reference_forensics`, `llm_prompt_residue`): Full-text screening across `pmc_pmc6899507` returned zero unedited LLM prompt or refusal artifacts. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Independent manual checks of Table 1 and Results show strong internal consistency. All 15 Table 1 Data Representativeness Index percentages across `195` countries (`94.9%`, `36.9%`, and `26.2%`) correspond to integer country counts `185/195 = 94.87%`, `72/195 = 36.92%`, and `51/195 = 26.15%`. Every non-sodium optimal intake range in Table 1 reflects the stated `±20%` uniform uncertainty rule around the optimal mean (for example, `250 g [200–300]` for fruits, `125 g [100–150]` for whole grains, and `1.25 g [1.00–1.50]` for calcium). In Results, `177 million / 255 million = 69.4%` reconciles with the printed `70%` of diet-related DALYs occurring below age 70 years, and `5 million / 11 million = 45.5%` reconciles with `45%`.

## Falsification Checks & Alternative Explanations

All `95% UI` bounds in this paper are Monte Carlo posterior uncertainty intervals derived from 1000 parameter draws (`exposure`, `relative risk`, `optimal intake`, and `mortality`), so asymmetric bounds are expected and were not tested under frequentist log-Wald symmetry.

## Limitations & Scope of Verdict

This audit verified the 15-factor taxonomy, two key methodological references, full-text integrity, Table 1 optimal-intake ranges, and headline percentage proportions from the JATS XML. Underlying spatiotemporal Gaussian process regression models, 1000-draw Monte Carlo inputs, and appendix country tables were not re-estimated. Minor typographical omissions observed in prose/table labels and not counted as statistical defects: (a) in Results, `184 [172–197] DALYs` for 1990 omits the word `million` (`184 million`, rising to `255 million` in 2017); (b) in Table 1, `per 226·8 serving` for sugar-sweetened beverages omits the mass/volume unit (`g` or `mL`).
