# Audit Report: The 2022 report of the Lancet Countdown on health and climate change: health at the mercy of fossil fuels

- Work ID: `nutr-pmc7616806`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(22)01540-9`
- PMCID: `PMC7616806`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the 2022 Lancet Countdown report on health and climate change (DOI 10.1016/s0140-6736(22)01540-9, PMCID PMC7616806, 1807 citations in the catalog). The sole canonical source anchor in `source_snapshot.json` is the JATS XML full text (`pmc_pmc7616806`), verified by SHA-256 hash. No trial registration exists because the work is a multi-indicator observational report rather than a clinical trial. The JATS XML contains 83 sections, 8 boxed panels, 19 figure captions, and 0 XML `<table-wrap>` elements.

## Audited Claims & Verbatim Quotes

Four indicator proportion claims spanning WHO national surveys, CDP city disclosures, IHR core capacity reporting, and fossil fuel subsidy accounting were audited:

1. Indicator 2.1.2 (`.//sec[@id='S24']`): "Although 48 (51%) of 95 countries reported completing an assessment, only nine reported that its findings strongly influenced the allocation of human and financial resources to address health risks of climate change, and only 18 reported that assessments strongly informed the development of health policies and programmes (appendix 5 p 68)."
2. Indicator 2.1.3 (`.//sec[@id='S26']`): "With data reported to CDP,168 this indicator shows that, in the past 5 years, the number of cities that declared having undertaken climate assessments increased from 205 (46%) of 449 respondents in 2016, to 725 (78%) of 930 respondents in 2021, reflecting an increased recognition of the city-level impacts of climate change."
3. Indicator 2.2.5 (`.//sec[@id='S32']`): "In 2021, 112 (63%) of 177 countries reported high to very high implementation (capacity score of 61–100) of health emergency management."
4. Executive Summary and Indicator 4.2.4 (`.//sec[@id='S2']`): "69 (80%) of 86 countries reviewed had net-negative carbon prices (ie, provided a net subsidy to fossil fuels) for a net total of US$400 billion in 2019, allocating amounts often comparable with or even exceeding their total health budgets (indicator 4.2.4)."

## Deterministic Forensic Verification

Four deterministic `contingency` checks verified every printed proportion at zero decimal places:

1. `chk-ind212-assessments-48-of-95`: `48 / 95 = 50.526%`, rounding to `51%` (`REPRODUCED_CLEAN`).
2. `chk-ind213-cdp-cities-2016-vs-2021`: `205 / 449 = 45.657%` rounds to `46%`, and `725 / 930 = 77.957%` rounds to `78%` (`REPRODUCED_CLEAN`).
3. `chk-ind225-ihr-112-of-177`: `112 / 177 = 63.277%`, rounding to `63%` (`REPRODUCED_CLEAN`).
4. `chk-ind424-subsidies-69-of-86`: `69 / 86 = 80.233%`, rounding to `80%`, while Indicator 4.2.4 notes `17` net-positive countries (`69 + 17 = 86`) (`REPRODUCED_CLEAN`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each checked proportion is anchored to an explicit integer numerator and respondent denominator in the text. In Indicator 2.1.3, the 2021 survey response (`725 / 930`) and 2016 survey response (`205 / 449`) show exact zero-decimal rounding, and the companion counts in `.//sec[@id='S26']` (`849 / 930 = 91.29% -> 91%`, `24 / 471 = 5.10% -> 5%`, `41 / 522 = 7.85% -> 8%`, `530 / 822 = 64.48% -> 64%`, `310 / 805 = 38.51% -> 39%`, `242 / 798 = 30.33% -> 30%`) are likewise arithmetically consistent.

## Falsification Checks & Alternative Explanations

Three minor discrepancies were observed in the text and are recorded as observations rather than counted defects:

First, in Indicator 2.2.1 (`.//sec[@id='S28']`), the text prints `30 (39%) of 78 countries` for vector-borne climate-informed health surveillance alongside `25 (32%)` for waterborne diseases. Exactly `30 / 78 = 38.4615%`, which rounds to `38%` directly, though rounding first to one decimal (`38.5%`) and then half-up to zero decimals yields `39%`; alternatively, if `77` countries answered the vector-borne item (`30 / 77 = 38.96% -> 39%`) while `78` answered waterborne (`25 / 78 = 32.05% -> 32%`), omitting the `77` denominator produces the printed phrasing.

Second, for Indicator 2.1.3, the Executive Summary (`S1`) and Section 5 refer to `239 (30%) of 798 cities` reporting reduced climate financing under COVID-19, whereas Indicator 2.1.3 (`S26`) reports `242 (30%) of 798 cities`; both `239 / 798 = 29.95%` and `242 / 798 = 30.33%` round to `30%`. Third, for Indicator 2.2.3, the Executive Summary (`S2`) prints `277 (27%) of 1038` urban centres while Indicator 2.2.3 (`S30`) prints `27% (278 out of 1038)`; both `277 / 1038 = 26.69%` and `278 / 1038 = 26.78%` round to `27%`.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers the four audited indicator proportions in the JATS XML text. Appendix 5 datasets, figure-only estimates, and the single unparameterised `p < 0.031` disaster-lethality trend in Indicator 1.2.3 (for which no test statistic or degrees of freedom are printed) were not recomputed.
