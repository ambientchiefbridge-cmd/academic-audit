# Audit Report: MDMA-assisted therapy for severe PTSD: a randomized, double-blind, placebo-controlled phase 3 study.

- Work ID: `psyc-pmc8205851`
- Track: `psych-behavior`
- DOI: `10.1038/s41591-021-01336-3`
- PMCID: `PMC8205851`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

The target is a phase 3, randomized, double-blind, placebo-controlled trial of MDMA-assisted therapy for severe PTSD, published in Nature Medicine in 2021. The canonical sources are the PubMed Central JATS full text and the ClinicalTrials.gov record for NCT03537014, anchored as recorded in the source snapshot:

- `pmc_pmc8205851` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8205851&retmode=xml` (SHA-256: `f9c65127113f394b6580f4e5019a9db34d67e519779e0db22c24ddd0b7b19c7d`)
- `ctgov_nct03537014` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03537014` (SHA-256: `8c04e21ee36c51df3fd150e9d8768e1d33650428fbc4c58b50084797005f9c1d`)

The Results text states that 46 participants were randomized to MDMA and 44 to placebo, and the Methods define the modified intent-to-treat set as 90 participants. Table 1 reports baseline characteristics for these arms with a total column of 90, and Table 2 reports treatment-emergent serious adverse events and adverse events of special interest. The precheck recorded two tables, four figures, two supplement files, one NCT identifier, and no retracted references or retraction notices. The registry record lists the same arm sizes (46, 44, and 90 participants). The audit used the JATS Table 1 for the arithmetic checks and the ClinicalTrials.gov baseline results module as a cross-check for the placebo ethnicity and race discrepancy. The supplementary files were not opened in this pass.

## Audited Claims & Verbatim Quotes

The audited claims are the denominators of Table 1: the arm sizes printed in the column headers, and the sex, ethnicity, and race count-and-percentage rows. The verbatim table block used for the sealed checks, extracted with `desk.py quote`, is:

> Age (years), mean (s.d.) 43.5 (12.9) 38.2 (10.4) 41.0 (11.9) Sex assigned at birth, n (%) Male 19 (41.3) 12 (27.3) 31 (34.4) Female a 27 (58.7) 32 (72.7) 59 (65.6) Ethnicity, n (%) Hispanic or Latino 5 (10.9) 3 (6.8)

> 27 (58.7) 32 (72.7) 59 (65.6) Ethnicity, n (%) Hispanic or Latino 5 (10.9) 3 (6.8) 8 (8.9) Not Hispanic or Latino 41 (89.1) 40 (90.9) 81 (90.0)

The arm sizes are stated in the Methods: "The mITT set consisted of 46 participants randomized to the MDMA group and 44 participants randomized to the placebo group, with identical therapy." The total of 90 is stated in the same section. The Table 1 footnote states that two participants in the MDMA column identified as non-binary within the assigned-female-at-birth row; that footnote does not change the counts.

## Deterministic Forensic Verification

Rows run: nine Table 1 denominator rows (sex, ethnicity, and race, each in three columns). Rows sealed: five substantive checks, all `supplement_conservation` in `denominator_conservation` mode. Four of them set `declared_missing_or_excluded` to 0: sex in the MDMA arm (19 + 27 = 46), sex in the placebo arm (12 + 32 = 44), sex in the total column (31 + 59 = 90), and ethnicity in the MDMA arm (5 + 41 = 46). The fifth, ethnicity in the placebo arm (3 + 40 = 43 against 44), is sealed with `declared_missing_or_excluded` set to 1. That value is the registry's count of one participant in the Unknown or Not Reported ethnicity category, and the assumption is recorded in the check's falsification fields. Without that declared count the check fails by one participant. Each sealed row reproduces its printed percentages from the counts and the arm size: 19/46 = 41.3, 27/46 = 58.7, 12/44 = 27.3, 32/44 = 72.7, 31/90 = 34.4, 59/90 = 65.6, 5/46 = 10.9, 41/46 = 89.1, and the placebo ethnicity percentages 3/44 = 6.8 and 40/44 = 90.9. These percentages are derived by the audit and match the printed values.

Rows that do not reconcile as printed: the ethnicity total column (8 + 81 = 89 against 90), and the race placebo column (0 + 5 + 0 + 2 + 30 + 6 = 43 against 44) and race total column (3 + 7 + 0 + 2 + 69 + 8 = 89 against 90). The ethnicity total follows arithmetically from the placebo assumption (8 + 81 + 1 = 90) and was not sealed separately. Race in the MDMA column sums to 46 and reconciles, but the article does not state that race categories are mutually exclusive, so no race row was sealed as a conservation check. These rows are described in the Counterfactual and Falsification sections.

Weighted-mean rows were computed by hand from the printed arm means and are not sealed kernel checks. For each, the audit derived the midpoint of the arm-weighted mean and the range implied by arm-mean rounding bounds of plus or minus 0.05. The age total (printed 41.0) has a computed midpoint of 40.909 and an implied range of 40.859 to 40.959, so the printed value is reachable only in the sliver 40.950 to 40.959. The PTSD duration total (printed 14.1) has a midpoint of 14.018 and an implied range of 13.968 to 14.068, overlapping the printed interval only from 14.050 to 14.068. The BMI, CAPS-5, SDS, BDI-II, AUDIT, and DUDIT totals reproduce with overlaps wider than the sliver.

Table 2 was not sealed. Hand arithmetic: placebo serious adverse events 1 + 1 = 2, matching the printed total of 2 (4.5 percent of 44); placebo suicidality subrows 3 + 0 + 1 + 1 = 5, matching the printed total of 5 (11.4 percent); MDMA suicidality subrows 2 + 1 = 3, matching the printed total of 3 (6.5 percent of 46).

Sealed count: five of nine denominator rows. Released: none. Table 2 was checked by hand only.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The discrepancy is confined to the placebo column of the ethnicity and race blocks, and to the total column that inherits it. Printed placebo ethnicity percentages are 6.8 and 90.9. With denominator 44 they reproduce as 3/44 = 6.82 and 40/44 = 90.91. With denominator 43 they would be 3/43 = 6.98 and 40/43 = 93.02, which do not reproduce. The printed percentages therefore use 44. The counts 3 and 40 sum to 43, so one participant is not allocated to either ethnicity category.

A single-cell test was run before any finding was considered. Changing the Hispanic count from 3 to 4 would give 9.1 percent rather than 6.8 percent. Changing the non-Hispanic count from 40 to 41 would give 93.2 percent rather than 90.9 percent. No single-cell change both closes the gap to 44 and reproduces the printed percentages, so the gap is not a single-cell typo.

The ClinicalTrials.gov baseline module lists an "Unknown or Not Reported" category with one placebo participant for ethnicity and for race. With that category included, placebo ethnicity sums to 3 + 40 + 1 = 44, placebo race sums to 0 + 5 + 0 + 2 + 30 + 6 + 1 = 44, and total race sums to 3 + 7 + 0 + 2 + 69 + 8 + 1 = 90. The journal table prints no unknown row, so its printed rows account for 43 of the 44 placebo participants. A one-participant shift in either ethnicity category would move the printed percentages by about 2.3 points (1/44 = 2.27 percent), far outside the 0.05-point rounding bound, so the printed percentages identify the denominator as 44 and do not identify the category of the unknown participant.

For the weighted means, the counterfactual is the arm-mean combination. The printed age total of 41.0 would be reproduced only if both arm means sit near the upper ends of their rounding intervals (near 43.55 and 38.25). The registry shows arm means of 43.55 and 38.19 and a total of 40.93, which round to 40.9 rather than 41.0. These are recorded as edge cases.

## Falsification Checks & Alternative Explanations

Alternatives considered for the 43-against-44 gap. First, a single-cell transcription error: ruled out by the single-cell test above. Second, a different denominator for the percentages: ruled out, because 43 does not reproduce the printed percentages. Third, one participant with unknown ethnicity and race, omitted from the journal table and listed as Unknown or Not Reported in the registry. This explanation closes the gap exactly in both blocks, and check chk-5 is sealed with it declared. Because the journal does not print the category, the check depends on the registry count. The check is therefore a pass under a stated assumption, and the assumption is recorded in its falsification fields. Without the assumption the check fails by one participant, and the report states both results.

The race rows are excluded from conservation checks because the article does not state that the race categories are mutually exclusive. The sibling-variable rule was applied to the Table 1 denominators. The sex rows reconcile in all three columns. The ethnicity MDMA row reconciles. The ethnicity placebo row reconciles only with the registry unknown count. The ethnicity total and the race placebo and total rows are short by one participant in the same way. The race MDMA row reconciles. Each short row is listed in the Deterministic section.

The Methods statement that missing data were not imputed refers to outcome measurements of one placebo participant who discontinued treatment. No statement in the article addresses missing demographic data. The registry and journal differ by 0.1 point in the placebo PTSD duration mean (13.3 in the registry, 13.2 in the journal) and in the total (14.0 against 14.1). Both differences are below the 0.2-point tolerance and are reported here without a sealed check.

The precheck retrospective-registration test was negative. The registry first submission date (2018-05-14) and study start date (2018-11-21) precede the completion date, and the registry shows a post-completion update about 1760 days after primary completion. That update timing is a registry fact and is not a numerical check, so it is reported without a sealed check.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers the arithmetic of Table 1 denominators: five sealed substantive checks. Four reconcile with the printed counts alone. The fifth, placebo ethnicity, reconciles only with the registry's unknown count of one participant, which the journal does not print; that assumption is recorded in its params and falsification fields. The verdict does not verify the efficacy analyses, including the MMRM estimates, P values, effect sizes, and confidence intervals for CAPS-5, SDS, and BDI-II, because those are not recomputable from the printed summaries available in this pass. The figure-read values in Figures 2 and 3 were not read. The two supplement files were listed by the precheck but were not opened. The placebo ethnicity and race rows are short by one participant in the printed journal table, and the report states both results. No individual-level data were available, and the weighted-mean and Table 2 rows are hand arithmetic only.
