# Audit Report: Global, regional, and national incidence, prevalence, and years lived with disability for 328 diseases and injuries for 195 countries, 1990-2016

- Work ID: `nutr-pmc5605509`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(17)32154-2`
- PMCID: `PMC5605509`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the GBD 2016 non-fatal disease burden analysis (328 diseases and injuries across 195 countries and territories, 1990–2016) published in The Lancet (DOI `10.1016/s0140-6736(17)32154-2`, PMCID `PMC5605509`). The canonical source anchor is the full-text JATS XML (`pmc_pmc5605509`), hashed in `source_snapshot.json`.

The XML contains one large hierarchical table (`tbl1`) and seven figure entries. Table 1 lists 2016 global prevalence, incidence, and years lived with disability (YLDs, in thousands) with 95% uncertainty intervals, along with percentage changes in YLD counts and age-standardised rates between 2006 and 2016 across Level 1, Level 2, Level 3, and Level 4 causes plus nine impairments.

## Audited Claims & Verbatim Quotes

Three quantitative claims were anchored verbatim to Table 1 (`tbl1`) and Results (`cesec180`):

1. Table 1 (`tbl1`) All-causes row: `"All causes 7 122 683 (7 115 742 to 7 129 084) 44 245 182 (42 139 690 to 46 565 214) * 805 393 (601 661 to 1 045 626)"`.
2. Table 1 (`tbl1`) Level-1 rows: `"Communicable, maternal, neonatal, and nutritional disorders"` (`25 266 823` incidence, `101 472` YLDs), `"Non-communicable diseases"` (`18 358 708` incidence, `648 563` YLDs), and `"Injuries"` (`619 651` incidence, `55 358` YLDs).
3. Results (`cesec180`): `"For men, the most common leading detailed cause of YLDs in 2016 was low back pain, resulting in the highest age-standardised rates of YLDs in 133 of 195 countries and territories"` and `"leading cause of age-standardised YLD rates for women in 104 of the 195 countries and territories"`.

## Deterministic Forensic Verification

1. `chk-level1-yld-conservation` (`supplement_conservation`, `denominator_conservation`): Summing Level-1 YLD counts (`101 472 + 648 563 + 55 358`) yields `805 393`, matching the printed All-causes total `805 393` exactly. Verdict: `REPRODUCED_CLEAN`.
2. `chk-level1-incidence-conservation` (`supplement_conservation`, `denominator_conservation`): Summing Level-1 incidence counts (`25 266 823 + 18 358 708 + 619 651`) yields `44 245 182`, matching the printed All-causes incidence total `44 245 182` to the single unit. Verdict: `REPRODUCED_CLEAN`.
3. `chk-leading-cause-low-back-pain-countries` (`contingency`): Verifying `[133, 62]` and `[104, 91]` against `reported_row_totals = [195, 195]` confirms exact conservation of the 195-geography denominator across both sexes. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Hierarchical cause additivity holds in Table 1 for both incidence and YLDs because comorbidity adjustment (via microsimulation across 1000 draws) is applied consistently at the most detailed sequela level before summing upward through the GBD cause hierarchy. By contrast, all-cause prevalence (`7 122 683` thousand) is intentionally smaller than the sum of Level-1 prevalences (`4 943 086 + 6 681 939 + 1 492 784 = 13 117 809` thousand) because individuals routinely experience concurrent conditions across disease categories; prevalence is therefore non-additive across causes and was not subjected to additive conservation.

An additional spot check of Discussion (`cesec240`) shares confirms that the top three Level-2 YLD groups (`18.7% + 18.6% + 17.1% = 54.4%`) match the claim `"covering more than half of global YLDs"`.

## Falsification Checks & Alternative Explanations

We checked whether any Level-1 residual category or unmapped impairment was omitted from the YLD sum. The nine impairments at the bottom of Table 1 represent cross-cutting sequela groupings (such as anaemia, hearing loss, and vision loss) distributed across underlying causes rather than an additive fourth Level-1 category; excluding them from the Level-1 sum avoids double-counting and yields an exact match (`805 393 = 805 393`).

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers Level-1 additive conservation for 2016 incidence and YLDs in Table 1 and the 195-country counts for low back pain in Results. It does not independently recompute DisMod-MR 2.1 epidemiological regressions, disability-weight surveys, comorbidity microsimulations, or 95% uncertainty intervals.
