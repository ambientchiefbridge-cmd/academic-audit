# Audit Report: Entinostat in combination with nivolumab in metastatic pancreatic ductal adenocarcinoma: a phase 2 clinical trial

- Work ID: `clin-pmc11557583`
- Track: `clinical-trials`
- DOI: `10.1038/s41467-024-52528-7`
- PMCID: `PMC11557583`
- Journal: Nature Communications (2024)
- Trial registration: NCT03250273

## Target Work & Canonical Source Anchors

- `pmc_pmc11557583` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11557583&retmode=xml` (SHA-256 is recorded in the source snapshot for this bundle)

The article reports a single-arm, non-randomized phase 2 study of entinostat (5 mg orally once weekly after a 14-day lead-in) combined with nivolumab in previously treated patients with unresectable or metastatic pancreatic ductal adenocarcinoma. The text states that 30 patients were enrolled and treated between November 2017 and November 2020, and that 27 were evaluable for response. The primary endpoint was the objective response rate by RECIST 1.1.

The printed numeric content audited here consists of two tables. Table 1 gives patient characteristics for the 30 treated patients, with a header that reads "N = 30" and count-and-percentage blocks. Table 2 gives treatment-related adverse events in 38 printed event rows with a header reading "Total N = 30". The Results text and abstract restate several of these figures. The cached ClinicalTrials.gov record for NCT03250273 was checked by hand. Supplementary Data 1 to 25 were not retrieved, so no supplement was checked.

## Audited Claims & Verbatim Quotes

Table 1 is quoted from the source with its header: "Patient Characteristic, N = 30". The Table 1 blocks checked are gender ("Female 13 (43) Male 17 (57)"), race ("Black, 2 (7) White 28 (93)"), ethnicity, location of primary tumor ("Head 15 (50) Body/tail 1 (3) Body 5 (16) Tail 8 (27) Uncinated 1 (3)"), differentiation, stage, surgical resection, lines of chemotherapy, ECOG 0 ("8 (27)"), metastatic site at enrollment ("Liver 26 (87) Lung 15 (50) Peritoneum 13 (40) Lymph nodes 11 (37) Other (adrenal gland, bone) 3 (10)") and CA 19-9 secretors ("27 (90)").

The Results text checked includes the sentence "a total of 30 patients with unresectable or metastatic, previously treated PDA were enrolled", the objective response rate ("ORR) was 11.1% (3 of 27"), the grade 3 or higher statement ("occurred in 19 patients (63%)"), the attribution sentence ("more commonly attributed to entinostat (n = 18, 95%) than to nivolumab (n = 4, 21%)"), the statement about two or more prior lines ("63% of patients (n = 19) having received"), and the safety sentence ("27 (90%) patients experienced entinostat-related AEs, and 14 (47%) patients experienced nivolumab-related AEs").

## Deterministic Forensic Verification

Precheck reported two tables, no printed p values or test statistics (nhst_scanned = 0), and no leads from the count and percentage scan beyond four candidates: the Body row, the peritoneum row, and two text attributions. The two table candidates fail and are sealed as findings. The two text candidates reproduce on a denominator of 19, the number of patients with grade 3 or higher treatment-related events, which the text implies.

Rows run: 31 percentage cells in Table 1 and 38 event rows in Table 2 were each recomputed as count divided by N, rounded to the printed decimals. Plus seven text percentages. Rows sealed: 29 Table 1 cells that pass and 2 that fail (both sealed as separate findings), all 38 Table 2 rows in one check, and the 7 text percentages in five checks. Two text numbers are printed as words and could not be bound, so they are listed as unsealed.

Table 1, sibling blocks: every block except the two failing rows reproduces on its header N of 30, so both failing rows are isolated and not a whole-table denominator problem. The gender, race, ethnicity, differentiation, stage, surgical resection and lines of chemotherapy blocks each sum to 30. The ECOG 0 and CA 19-9 rows are single counts, tested only as percentages on N = 30. The printed Table 1 totals reconcile.

Table 1, failing rows (sealed as CONTINGENCY_MARGIN_IMPOSSIBILITY):

- Body (location of primary tumor): count 5 on N = 30 gives 16.667 percent, which rounds to 17. The printed value is 16. The gap is 0.667 percentage points. The printed 16 is reproduced only with denominators of 31 or 32, and neither appears in the paper.
- Peritoneum (metastatic site): count 13 on N = 30 gives 43.333 percent, which rounds to 43. The printed value is 40. No integer denominator gives 40 percent from 13. Changing the count from 13 to 12 gives exactly 40.0 percent on N = 30, so the printed count or percentage is the likely discrepancy. Both failures are single-cell arithmetic and do not change the trial's main results.

Table 2 (38 rows, one check): each row's Grade 1 to 2 count plus Grade 3 to 4 count equals the printed total, and each printed whole-number percentage equals the total over 30 (exact values run from 3.33 to 66.67). All 38 rows reproduce.

Text percentages: 19 of 30 gives 63.333 (printed 63); 27 of 30 gives 90.000 (printed 90); 14 of 30 gives 46.667 (printed 47); 3 of 27 gives 11.111 (printed 11.1); 18 of 19 gives 94.737 (printed 95); 4 of 19 gives 21.053 (printed 21); 17 plus 2 equals 19, which matches the text's n = 19 for two or more prior lines.

Rows that reproduce but sit close to a rounding boundary: no passing value lies within 0.02 percentage points of a boundary. The closest are 46.667 (0.167 from 46.5), 63.333 (0.167 from 63.5), 86.667 (0.167 from 86.5) and 26.667 (0.167 from 26.5), so none is near enough to the boundary to need a sensitivity test.

The adverse-event table and the text were compared with the cached registry record for NCT03250273. Arm B (pancreatic cancer) in the registry matches the paper: 30 started; 13 female and 17 male; 1 Hispanic or Latino, 27 not Hispanic or Latino and 2 unknown; 2 Black and 28 White; 3 of 27 with an objective response; 19 of 30 with a grade 3 or higher treatment-related event. The registry lists a second arm (cholangiocarcinoma, 13 started) and an enrolment count of 44, which the paper does not report. That difference is a disclosure question rather than a kernel result, so no registry_diff check was sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the Body row, the recomputation uses count 5 and N = 30. The exact value is 16.667 percent (derived). Rounding to whole numbers gives 17, so the printed 16 differs by one unit. The rounding allowance at whole-number precision is 0.5, and the gap is 0.667, which is outside it. Rerunning the kernel with the printed 16 and denominators from 31 to 32 gives a pass, but the paper prints N = 30 in the Table 1 header, and the Location block counts sum to 30 (derived), so neither denominator is stated. The sensitivity result is therefore that a single unit change in the printed percentage, from 16 to 17, closes the gap.

For the peritoneum row, count 13 on N = 30 gives 43.333 percent (derived). The printed 40 needs a count of 12 on the same denominator (12 of 30 gives 40.000 percent, derived). A count of 12 would also reproduce the printed percentage, so the sensitivity result is a one-unit change in the count.

Neither failing cell feeds the response rate, the adverse-event table, or the conclusion. The trial's objective response rate is computed from 3 of 27 evaluable patients, which reproduces (11.111 percent), and the grade 3 or higher treatment-related event count of 19 of 30 reproduces (63.333 percent). The two discrepancies are therefore confined to baseline descriptive percentages.

## Falsification Checks & Alternative Explanations

Alternative denominators were tested for both failing cells before they were sealed. For the Body row, denominators of 31 and 32 reproduce the printed 16, but the header N = 30 and the block sum of 30 rule them out. For the peritoneum row, no integer denominator reproduces 40 percent from 13, so no alternative denominator explains the value.

The two text attributions (n = 18 with 95 percent, and n = 4 with 21 percent) appeared as leads because they do not reproduce on N = 30 (18 of 30 is 60.0 percent). On the denominator of 19 implied by the text, both reproduce, and this is the reading recorded.

Text statements that are not sealed:

- "Six patients (20%) required entinostat dose reduction": the count is printed as a word, which cannot be bound to a numeric input. The percentage 6 of 30 is 20.0 (derived), consistent with the printed value.
- "Twenty-four of the 27 patients (89%) had an elevated pancreatic cancer marker": the count 24 is printed as a word. Table 1 prints 27 CA 19-9 secretors of 30 (90 percent). The two figures reconcile only if all three patients who were not evaluable were secretors (27 minus 3 is 24, derived), which the paper does not state. The percentage 24 of 27 is 88.9 (derived), rounding to the printed 89.
- The 95 percent interval for the objective response rate, 2.4 to 29.2 percent, reproduces by hand as the exact Clopper-Pearson interval for 3 of 27 (2.35 to 29.16 percent, derived). No kernel tests single-rate intervals, so it is not sealed.
- The p = 0.15 for the response rate reproduces by hand. The Methods give a one-sided design with a null response rate of 5 percent and an exact binomial test, and the chance of 3 or more responses in 27 at 5 percent is 0.150 (derived). No kernel tests a single-rate binomial p value, so it is not sealed.
- Median progression-free survival (1.89 months) and overall survival (2.729 months), with their confidence intervals, and the progression-free survival rates of 0.067 at 6 and 12 months, cannot be recomputed from the printed values. The rate 0.067 equals 2 of 30 (derived), consistent with N = 30.
- The figure legends describe the waterfall and spider plots as covering "all evaluable patients (n = 20 patients)", while the text defines the evaluable population as 27. The population behind the figure n = 20 is not defined in the paper.
- The abstract states that "27 evaluable patients were enrolled", while the Results text states that 30 were enrolled and 27 were evaluable. This is a wording difference, not a count conflict.

## Limitations & Scope of Verdict

The verdict, FINDING_CONFIRMED, rests on two sealed single-cell arithmetic failures in Table 1. The headline results of the trial (objective response rate, safety, and the conclusion that the primary endpoint was not met) were recomputed or reproduced, and the failing cells do not feed them. The finding is provisional until a reviewer with access to the source data or the registry's full results confirms the printed value for the Body and peritoneum rows.

The audit did not recompute survival curves, confidence intervals for medians, or the correlative immunology analyses, which have no printed statistic that a kernel can test. Supplementary Data 1 to 25 were not retrieved. The registry comparison was carried out by hand on the cached record and does not cover the registry's time frames beyond the primary outcome. Its second arm, enrolment of 44, and the reporting of the cholangiocarcinoma participants are unresolved and are listed in the inventory as inconclusive.
