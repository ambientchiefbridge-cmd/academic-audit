# Audit Report: A familial cluster of pneumonia associated with the 2019 novel coronavirus indicating person-to-person transmission: a study of a family cluster

- Work ID: `nutr-pmc7159286`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)30154-9`
- PMCID: `PMC7159286`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the January 2020 Lancet report by Chan and colleagues describing a Shenzhen family cluster of 2019 novel coronavirus infection (DOI 10.1016/s0140-6736(20)30154-9, PMCID PMC7159286). The canonical anchor is the Europe PMC JATS XML full text (`pmc_pmc7159286`), whose SHA-256 hash is recorded in `source_snapshot.json`.

The report evaluates seven members of a family: six who travelled from Shenzhen to Wuhan between Dec 29, 2019, and Jan 4, 2020 (patients 1 to 6), and one Shenzhen household contact who did not travel to Wuhan (patient 7). Six patients (patients 1 to 5 and patient 7) had multifocal patchy ground-glass opacities on thoracic CT and are tabulated individually in Table 1 and Table 2. Patient 6, a 7-year-old child who did not have virological or radiological evidence of infection, is described in the Results narrative. No hypothesis tests, regression models, or confidence intervals appear in the paper.

## Audited Claims & Verbatim Quotes

Three quantitative claims in the Results and Discussion were anchored verbatim against the JATS XML and verified deterministically:

1. Wuhan travel attack rate: "The attack rate is rather high, up to 83% if we included the five patients (patients 1, 2, 3, 4, and 5) with unexplained ground-glass radiological changes of the lungs on CT scan as the case definition in this family outbreak after visiting Wuhan." (`.//sec[@id='cesec110']`).
2. Sex and RT-PCR distribution across the six CT-positive patients: "Of the six patients with pulmonary infiltrates (patients 1-5 and patient 7) on CT scans, three were male and three were female, with ages ranging 10-66 years ( table 1 )." (`.//sec[@id='cesec100']`) and "Six of seven family members had radiological changes of viral pneumonia, among whom five (patients 1, 2, 4, 5, and 7) tested positive for 2019-nCoV by RT-PCR." (`.//sec[@id='cesec110']`).
3. Historical SARS diarrhoea comparison: "diarrhoea, which was also reported in 10·6% (15 of 142) of our SARS patients at presentation; 18" (`.//sec[@id='cesec110']`).

## Deterministic Forensic Verification

Three contingency checks were executed using the repository's `contingency` kernel:

1. `chk-wuhan-attack-rate-83pct`: Five infected travellers plus one uninfected child traveller sum to the six Wuhan travellers stated in the Findings ("a family of six patients who travelled to Wuhan"). The exact fraction 5/6 equals 83.3333%, which rounds to the printed 83% at zero decimal places. Verdict: REPRODUCED_CLEAN.
2. `chk-ct-cluster-sex-and-pcr`: Table 1 enumerates three female patients (patients 1, 3, and 7) and three male patients (patients 2, 4, and 5), summing to 6. Table 2 records positive RdRp and/or Spike RT-PCR results for five patients (patients 1, 2, 4, 5, and 7) and not detected (`ND`) across tested swabs for patient 3, summing to 6 (50% female and 83% RT-PCR positive). Verdict: REPRODUCED_CLEAN.
3. `chk-sars-diarrhoea-10-6pct`: For the historical SARS comparison cited in the Discussion, 15 of 142 equals 10.5634%, which rounds cleanly to the printed 10.6% at one decimal place. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All checked proportions depend directly on whole-number patient counts and single rounding rules. For `5/6`, any integer numerator other than 5 (such as 4/6 = 66.7% or 6/6 = 100%) fails to match 83%. Similarly, `15/142` gives 10.56%, whereas 14/142 (9.86%) and 16/142 (11.27%) lie outside the `[10.55%, 10.65%]` rounding interval. Cross-checking narrative counts in Results against Table 1 and Table 2 also confirms internal consistency for comorbidities (4 of 6: patients 1, 2, 4, and 7), fever (5 of 6: all except patient 5), and sputum-versus-throat cycle threshold differences (patient 5: 40 minus 27 = 13 cycles; patient 7: 33 minus 25 = 8 cycles, matching "8-13 cycles earlier").

## Falsification Checks & Alternative Explanations

Alternative denominators were tested for the attack rate. Including patient 7 in the denominator (5/7 = 71.4% or 6/7 = 85.7%) does not yield 83%; only the 6 Wuhan travellers (5/6 = 83.3%) reproduce the printed 83%, matching the explicit text qualification ("after visiting Wuhan"). One minor typographical detail in Table 1 (`Fibrinogen (g/dL)` with normal range `2.0-4.0`, where standard units are g/L) was noted as a unit label typo rather than an arithmetic discrepancy.

## Limitations & Scope of Verdict

This REPRODUCED_CLEAN verdict applies strictly to the printed patient counts, percentages, and internal Table 1/Table 2 cross-tabulations in the JATS XML. Because the study is a descriptive six-patient clinical and genomic case cluster with no inferential hypothesis tests, regression models, or clinical trial registration, statistical inference checks were not applicable. Supplementary figures, sequencing alignments in GenBank (`MN938384`, `MN975262`), and external source data for reference 18 were outside the snapshot scope.
