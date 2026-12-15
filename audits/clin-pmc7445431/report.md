# Audit Report: Safety and immunogenicity of the ChAdOx1 nCoV-19 vaccine against SARS-CoV-2: a preliminary report of a phase 1/2, single-blind, randomised controlled trial

- Work ID: `clin-pmc7445431`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(20)31604-4`
- PMCID: `PMC7445431`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the preliminary phase 1/2 COV001 report for ChAdOx1 nCoV-19 published in The Lancet (DOI `10.1016/s0140-6736(20)31604-4`, cited 2,527 times). The canonical anchors recorded in `source_snapshot.json` are the Europe PMC JATS XML (`pmc_pmc7445431`) and the ClinicalTrials.gov registry record `NCT04324606` (`ctgov_nct04324606`), supplemented by the paper's reference to `ISRCTN15281137`.

Values in this report are printed unless labelled as derived. Between April 23 and May 21, 2020, 1,077 healthy adults aged 18–55 years were enrolled into ChAdOx1 nCoV-19 (n=543) or MenACWY (n=534), comprising 88 in group 1, 412 in group 2, 10 in non-randomised prime-boost group 3, and 567 in group 4 (derived sum `88 + 412 + 10 + 567 = 1,077`). Prophylactic paracetamol was administered to 56 ChAdOx1 nCoV-19 recipients and 57 MenACWY recipients, leaving 487 and 477 participants without paracetamol (derived `543 - 56 = 487`; `534 - 57 = 477`). The JATS XML contains zero `<table-wrap>` elements; tabular reactogenicity and immunogenicity figures appear in graphical figures and appendix pages, while full counts and percentages are printed in Results prose.

## Audited Claims & Verbatim Quotes

We audited five reactogenicity and laboratory adverse-event contingency claims from the Results section and the ClinicalTrials.gov registration claim from Statistical analysis. The pain claim states `"328 (67%) of 487 participants in the ChAdOx1 nCoV-19 group and 180 (38%) of 477 participants in the MenACWY group reported pain"` and `"28 (50%) in the ChAdOx1 nCoV-19 group and 18 (32%) in the MenACWY group"` with paracetamol. Tenderness states `"403 (83%) participants without paracetamol and 43 (77%) with paracetamol"` vs `"276 (58%) participants without paracetamol and 26 (46%) with paracetamol"`. Fatigue states `"340 (70%) participants without paracetamol and 40 (71%) with paracetamol"` vs `"227 (48%) participants without paracetamol and 26 (46%) with paracetamol"`. Neutropenia states `"25 (46%) of 54 participants in the ChAdOx1 nCoV-19 group compared with three (7%) of 44 participants in the MenACWY group"`. Registration states `"registered with ClinicalTrials.gov , NCT04324606 , and with ISRCTN, 15281137."`

## Deterministic Forensic Verification

Six deterministic checks were run:

1. `chk-react-pain-no-para` (contingency): `328/487` (`67.35%` derived -> `67%`) and `180/477` (`37.74%` derived -> `38%`) match printed zero-decimal percentages across `964` participants. Verdict: REPRODUCED_CLEAN.
2. `chk-react-pain-para` (contingency): `28/56` (`50.00%` -> `50%`) and `18/57` (`31.58%` -> `32%`) match across `113` paracetamol-treated participants. Verdict: REPRODUCED_CLEAN.
3. `chk-react-tenderness` (contingency): `403/487` (`82.75%` -> `83%`), `43/56` (`76.79%` -> `77%`), `276/477` (`57.86%` -> `58%`), and `26/57` (`45.61%` -> `46%`) sum to `1,077` participants and match all four percentages. Verdict: REPRODUCED_CLEAN.
4. `chk-react-fatigue` (contingency): `340/487` (`69.82%` -> `70%`), `40/56` (`71.43%` -> `71%`), `227/477` (`47.59%` -> `48%`), and `26/57` (`45.61%` -> `46%`) sum to `1,077` participants and match all four percentages. Verdict: REPRODUCED_CLEAN.
5. `chk-lab-neutropenia` (contingency): `25/54` (`46.30%` -> `46%`) and `3/44` (`6.82%` -> `7%`) sum to `98` evaluated participants (matching group 1 + group 3 size `88 + 10 = 98`). Verdict: REPRODUCED_CLEAN.
6. `chk-reg-nct04324606` (registry_diff): `NCT04324606` was first submitted `2020-03-20` ahead of `2020-04-23` start (-34 days derived, prospective), lists `1,077` actual enrollment matching the `1,077` enrolled participants (`ratio = 1.0000`), and lists symptomatic PCR-confirmed COVID-19 efficacy and SAEs as co-primary outcomes (overlap `0.2667`). Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Beyond the six formal bundle checks, all 27 printed reactogenicity denominators (`487`, `56`, `477`, `57`) and all neutralising-assay counts in Results (`35/35 = 100%`, `32/35 = 91%`, `9/9 = 100%`, `23/37 = 62%`, `10/10 = 100%`) as well as baseline demographics (`536/1077 = 49.8%` female, `541/1077 = 50.2%` male, `979/1077 = 90.9%` white) were verified offline and matched 0-decimal or 1-decimal rounding without discrepancy.

## Falsification Checks & Alternative Explanations

We tested whether reporting reactogenicity and immunogenicity rather than efficacy constituted an undisclosed endpoint switch relative to `NCT04324606`. In Outcomes and Statistical analysis, the authors state the exact registered co-primary outcomes (symptomatic virologically confirmed COVID-19 and SAEs) and explicitly explain that `"Preliminary results for secondary endpoints are reported here"` and `"Efficacy analyses have not yet been done and are not included in this Article"`. We also noted the published post-hoc corrections (Aug 13 and Nov 19, 2020) documented in the JATS text; the cached XML incorporates those corrections and all checked denominators sum consistently.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict is limited to the audited reactogenicity, neutropenia, and demographic proportions printed in JATS text and the `NCT04324606` registry comparison. Because the JATS XML omits `<table-wrap>` tables and numerical appendix tables, figure-level daily reactogenicity breakdowns and adjusted paracetamol logistic regression odds ratios in the online appendix were not extracted or independently re-run.
