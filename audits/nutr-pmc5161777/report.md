# Audit Report: Global, regional, and national causes of under-5 mortality in 2000-15: an updated systematic analysis with implications for the Sustainable Development Goals

- Work ID: `nutr-pmc5161777`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(16)31593-8`
- PMCID: `PMC5161777`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the global systematic analysis of under-5 mortality by cause for 194 WHO member states in 2000-15 by Liu and colleagues, published in The Lancet in December 2016 (DOI 10.1016/s0140-6736(16)31593-8). The canonical source anchor is the PubMed Central JATS XML (`pmc_pmc5161777`), recorded with its SHA-256 hash in `source_snapshot.json`.

All numerical figures cited below come directly from the XML tables and text unless labelled as derived. The Results report 5.941 million global under-5 deaths in 2015, comprising 2.681 million neonatal deaths (0-27 days) and 3.261 million post-neonatal deaths (1-59 months). Table 2 presents estimated deaths (in millions) and cause-specific mortality rates (CSMR, per 1000 livebirths) with 95% uncertainty ranges (2.5th to 97.5th centiles) for children aged 0-59 months, neonates aged 0-27 days, and children aged 1-59 months.

## Audited Claims & Verbatim Quotes

Four checks were conducted on Table 2 (`Children aged 0–59 months`): the point estimate and 95% uncertainty range for `Other conditions` deaths (`0·841 (1·602–2·051)`), the CSMR point estimate and 95% uncertainty range for `Other conditions` (`6·020 (11·467–14·682)`), the conservation of total 0-59-month deaths across the seven listed cause rows (`1·055`, `0·921`, `0·689`, `0·526`, `0·517`, `0·512`, `0·841` vs `5·941 million`), and a clean control check on `Preterm birth complications` (`1·055 (0·935–1·179)`). Exact verbatim quotes and XPaths are recorded in `proof.json`.

## Deterministic Forensic Verification

Four deterministic checks were run via the repository kernel:

1. `chk-t2-other-deaths-outside-ur` (`regression_consistency`). The printed point estimate `0.841` million lies 0.761 million below the lower bound `1.602` of its printed 95% uncertainty range `[1.602, 2.051]`. Kernel verdict: `REGRESSION_CI_STAT_IMPOSSIBILITY` (`point_estimate_outside_ci`).
2. `chk-t2-other-csmr-outside-ur` (`regression_consistency`). The printed CSMR point estimate `6.020` per 1000 livebirths lies 5.447 below the lower bound `11.467` of its printed 95% uncertainty range `[11.467, 14.682]`. Kernel verdict: `REGRESSION_CI_STAT_IMPOSSIBILITY` (`point_estimate_outside_ci`).
3. `chk-t2-u5-cause-sum-deficit` (`supplement_conservation`, `denominator_conservation`). Converted to thousands of deaths, the seven printed 0-59-month rows sum to `5061` (`5.061 million`) instead of the reported `5941` (`5.941 million`), leaving a deficit of `880` thousand deaths (`0.880 million`). Kernel verdict: `SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY`.
4. `chk-t2-preterm-ur-clean` (`regression_consistency`). As a control check, the 0-59-month preterm birth complications estimate `1.055` million lies inside its printed uncertainty range `[0.935, 1.179]`. Kernel verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Cross-checking the three sections of Table 2 reveals the exact algebraic source of the error. The top six rows of the `0–59 months` section equal the sums of the matching causes from the `Neonates` and `1–59 months` sections: preterm (`0.943 + 0.112 = 1.055`), pneumonia (`0.161 + 0.760 = 0.921`), intrapartum-related events (`0.631 + 0.058 = 0.689`), diarrhoea (`0.018 + 0.509 = 0.527`, printed `0.526`), sepsis/meningitis (`0.402 + 0.115 = 0.517`), and congenital abnormalities (`0.305 + 0.207 = 0.512`).

In contrast, the `0–59 months` row labelled `Other conditions` lacks dedicated rows for six specific causes present in the age-stratified sections: neonatal tetanus (`0.034` million, CSMR `0.243`), 1-59-month injuries (`0.326`, CSMR `2.337`), malaria (`0.306`, CSMR `2.193`), AIDS (`0.086`, CSMR `0.614`), measles (`0.074`, CSMR `0.529`), and pertussis (`0.054`, CSMR `0.387`). Those six causes total `0.880 million` deaths and `6.303` per 1000 livebirths. Summing only the two age-specific `Other conditions` rows gives `0.187 + 0.654 = 0.841` million deaths and `1.337 + 4.683 = 6.020` per 1000 livebirths—the exact numbers printed in Table 2. Adding the six omitted causes restores `1.721 million` (`0.841 + 0.880`, inside `1.602–2.051`) and `12.323` per 1000 livebirths (`6.020 + 6.303`, inside `11.467–14.682`), and brings the 0-59-month cause total to `5.941 million`.

## Falsification Checks & Alternative Explanations

We checked Table 2 footnotes to verify whether `Other conditions` for 0-59 months was intended to exclude malaria, injuries, AIDS, measles, pertussis, and tetanus. No footnote states such an exclusion, and the uncertainty range columns (`1.602–2.051` and `11.467–14.682`) include those six causes while only the two point-estimate cells omit them. We also checked whether the discrepancy could stem from a typographical digit error; because `0.187 + 0.654 = 0.841` and `1.337 + 4.683 = 6.020` hold to all three decimal places across both columns simultaneously, an aggregation omission of the six non-listed causes rather than a single-digit typo explains both anomalies. Minor 0.001-0.006 million differences between Results prose (`0.691` for 0-59m intrapartum, `0.637` for neonatal intrapartum, `0.762` for 1-59m pneumonia) and Table 2 (`0.689`, `0.631`, `0.760`) were also noted without counting them as defects.

## Limitations & Scope of Verdict

This `FINDING_CONFIRMED` verdict applies specifically to the point-estimate cells of the `0–59 months` `Other conditions` row in Table 2. As summarized in `what_still_stands`, the global total (`5.941 million`), all neonatal and 1-59-month cause rows in Table 2, the top-6 causes for 0-59 months, the uncertainty ranges themselves (`1.602–2.051` and `11.467–14.682`), and the study's regional and country conclusions are unaffected by this table-aggregation omission.
