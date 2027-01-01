# Audit Report: Plant-based diets and risk of frailty in community-dwelling older adults: the Seniors-ENRICA-1 cohort

- Work ID: `nutr-pmc9886709`
- Track: `nutrition-epi`
- DOI: `10.1007/s11357-022-00614-3`
- PMCID: `PMC9886709`
- Journal: GeroScience

## Target Work & Canonical Source Anchors

This audit examines the article with DOI 10.1007/s11357-022-00614-3, published in GeroScience and indexed in PubMed Central as PMC9886709. The canonical source is the PMC full-text JATS record, retrieved from the NCBI efetch endpoint as XML. The analysed population is the Seniors-ENRICA-1 cohort of community-dwelling Spanish adults. After the exclusions stated in the methods, the analytic sample is 1880 participants, with 136 frailty cases over a follow-up described in the Table 2 title as 3.3 years. Exposure is analysed as tertiles of a healthful plant-based diet index and of an unhealthful plant-based diet index. The article prints three tables and one figure. One trial-registry entry, NCT02804672, was cached with the record. Its content was not used to verify any printed figure in the article.

## Audited Claims & Verbatim Quotes

The audit covered the printed participant flow, the baseline summary rows of Table 1, the tertile group sizes printed in Table 1 and Table 2, the BMI row of Table 1, and the odds ratio intervals in Tables 2 and 3 and the results text. Each sealed check is anchored to a verbatim passage from the article's full text, located through the verified quote tool rather than typed from the raw XML.

The Table 1 BMI row for 25 to 29.9 prints a count of 937 with a percentage of 49.69 against a total of 1880. The Table 1 tertile group sizes are 429, 765 and 686 for the healthful index and 879, 639 and 362 for the unhealthful index. The Table 2 n/N rows print group sizes of 309, 701 and 870 for the healthful index and 764, 772 and 344 for the unhealthful index, in the same tertile ranges as Table 1. Each Table 2 row also carries a frailty count, with 30, 54 and 52 cases for the healthful index and 34, 55 and 47 for the unhealthful index.

The analysed claims in the results text include the fully adjusted odds ratios for the healthful and unhealthful indices, the fish and seafood odds ratio of 0.46 with interval 0.28 to 0.86, and the Table 3 odds ratio for muscle weakness in the second unhealthful tertile of 1.01 with interval 0.82 to 1.33. The participant flow states that 3289 initial participants were screened, from which exclusions were applied to reach the analytic sample.

## Deterministic Forensic Verification

Thirteen checks were sealed. Six are claim-consistency comparisons between the Table 1 tertile group sizes and the Table 2 denominators. For the healthful index the Table 2 denominators differ from Table 1 by 120, 64 and 184 participants in tertiles 1, 2 and 3. For the unhealthful index the differences are 115, 133 and 18 participants. Both Table 2 denominator sets sum to 1880, as do the Table 1 sets, so the two tables partition the same total sample differently. Table 2 is the set that stands apart. Table 3 prints two outcomes with N = 1880 (exhaustion and low physical activity), and their rows use 429, 765 and 686 for the healthful index and 879, 639 and 362 for the unhealthful index, the Table 1 sizes. The kernel returned CLAIM_CONSISTENCY_MISMATCH for each of the six comparisons.

One contingency check covers the BMI row. The count 937 divided by 1880 is 49.84 percent (derived), against the printed 49.69 percent, a difference of 0.15 points. For a whole count over 1880, the printed value would require a count between 934.08 and 934.27 (derived), and no integer lies in that range. The other BMI counts reproduce: 368 of 1880 is 19.57 percent and 575 of 1880 is 30.59 percent, and the three BMI counts sum to 1880. The kernel returned CONTINGENCY_MARGIN_IMPOSSIBILITY for this check.

Five weighted-mean checks reproduce the Table 1 overall means from the tertile means weighted by the tertile sizes. The healthful index score, the unhealthful index score, the age row, the energy row and the alcohol row all returned REPRODUCED_CLEAN. The energy check reproduces to within rounding of the printed total of 2031. One log-scale interval check, for the unhealthful index second tertile in model 3 (1.81, 1.12 to 2.94), also returned REPRODUCED_CLEAN.

Two odds ratio intervals were examined and not sealed as findings. The fish and seafood ratio of 0.46 sits below the geometric midpoint of its interval, which is 0.49 (derived). The Table 3 muscle weakness ratio of 1.01 sits below the geometric midpoint of its interval, which is 1.04 (derived). The kernel accepted both spacings under its tolerance, so they are recorded as untested in the inventory rather than counted as discrepancies.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows where the two table sets enter the analysis. Each Table 2 tertile row divides a frailty count by a group size. If the Table 1 group size is the correct denominator, the crude frailty proportions in those rows change. For the lowest healthful tertile, 30 cases over 309 participants is 9.7 percent (derived), while 30 over 429 is 7.0 percent (derived). For the highest unhealthful tertile, 47 over 344 is 13.7 percent (derived), while 47 over 362 is 13.0 percent (derived). These two rows show how far the crude proportions move when the denominator changes. The direction of the crude comparison also depends on the choice. For the healthful index, highest against lowest tertile, the printed case counts give a crude odds ratio of 0.59 on the Table 2 sizes and 1.09 on the Table 1 sizes (derived). For the unhealthful index the crude ratios are 3.40 and 3.71 (derived). The printed adjusted ratios of 0.43 and 2.89 are on the same side of 1 as the Table 2 version. This comparison pairs Table 2 case counts with Table 1 sizes, which may not belong together. The adjusted odds ratios were not recomputed under the alternative denominators, so the effect of the choice on them is not known.

The BMI defect is small. Replacing the printed 49.69 percent with the computed 49.84 percent changes no inference in the article, because the BMI row is descriptive. The odds ratio spacing findings carry no inferential weight because the kernel accepted them. The headline impact of the Table 2 group-size discrepancy is unclear from the article alone, since the article does not state which set the models used.

## Falsification Checks & Alternative Explanations

An alternative explanation is that the Table 2 denominators count a different population, such as participants with complete covariates for each model. The article prints a single n/N row per index rather than one per model, and the Table 2 rows carry the same tertile ranges as Table 1. A model-specific sample would also be smaller than 1880, and both sets sum to 1880. The methods describe the exposure as baseline tertiles, with no second definition for Table 2.

A second explanation is that integer rounding explains the gaps. Counts are whole numbers, and differences of 18 to 184 participants cannot arise from rounding a percentage or a mean.

A third explanation is a typographical error in one of the two tables. The article's own arithmetic is internally consistent within each table, since the tertile sizes sum to 1880 in both. Neither table is wrong on its own face, so the discrepancy is between the tables. Table 3 agrees with Table 1, which points to the Table 2 row.

The weighted-mean checks were designed to fail if a table mean were inconsistent with its tertile sizes, and they did not, which shows the means themselves reconcile with the Table 1 group sizes. The BMI check would have passed at 49.84 percent and failed at 49.69 percent, as it did.

## Limitations & Scope of Verdict

The verdict covers only the printed tables and text in the cached full-text record. The online supplementary resource was not retrieved. Individual-level data were not available, so p-trend values, criterion-specific models and the fully adjusted estimates were not recomputed from raw data. The abstract's four odds ratios match the fully adjusted rows of Table 2. The cached trial-registry entry was not compared with the article's design or outcomes. The flow arithmetic reconciles by hand, with the exclusions summing to 1880 from 3289, but the sealing kernel rejected the parameter form, so that arithmetic is recorded as untested. The other Table 1 percentages were recomputed and reproduce; they are not sealed as separate checks. The criterion-specific odds ratios in Table 3 are listed as untested in the inventory.

The two defects that were sealed are arithmetic discrepancies between printed values. They do not establish that the underlying association is absent or overstated, and the article alone cannot determine whether the group-size differences reflect a typographical error, a different counting rule, or a reporting choice.
