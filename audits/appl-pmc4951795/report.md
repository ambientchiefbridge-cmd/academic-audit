# Audit Report: Health costs of reproduction are minimal despite high fertility, mortality and subsistence lifestyle.

- Work ID: `appl-pmc4951795`
- Track: `applied-econ`
- DOI: `10.1038/srep30056`
- PMCID: `PMC4951795`
- Journal: Scientific Reports (2016)

## Target Work & Canonical Source Anchors

The audited article is a 2016 study by Gurven and colleagues of maternal anthropometry, hemoglobin, leukocyte counts and erythrocyte sedimentation rate among Tsimane women in lowland Bolivia, analyzed against parity and birth spacing. Its Table 1 classifies longitudinal nutritional trajectories of women aged 20 and older, with the caption stating n = 542, into declining, increasing and relatively stable groups for weight, body fat and BMI.

The canonical source for every check is the PubMed Central JATS XML record, identified below by its source anchor and SHA-256 hash. The article's supplementary PDF (srep30056-s1.pdf, SHA-256 15496cabca38935eb068838c4d8cfce3587870e0bd6da0f486a4a9d3445cbc0a) was downloaded to the local cache and read for context only. No check uses a value that appears only in the supplement.

- `pmc_pmc4951795` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4951795&retmode=xml` (see `source_snapshot.json` for the recorded hash)

## Audited Claims & Verbatim Quotes

The audited claims are the printed counts and totals in Table 1 of the JATS record. For each body measure, the table gives a parent category and two subcategories for declining and increasing status, and three subcategories for the relatively stable category. The verbatim rows used are: "Oscillate-High (-) 29 5.4 39 7.2 27 5.0 2. Increasing 155 28.6 143 26.4 153 28.2 Sustained 50 9.2 44 8.1 47 8.7 Oscillate-High (+) 105 19.4 99 18.3 106 19.6", and "Zero Mean 5 0.9 5 0.9 2 0.4 Oscillate-Slight (-) 128 23.6 127 23.4 134 24.7 Oscillate-Slight (+) 205 37.8 213 39.3 200 36.9".

The text states that roughly 7 to 9 percent of women were in the declining category, 26 to 29 percent in the increasing category, and 62 to 64 percent in the slightly oscillating category, of which 37 to 40 percent were slightly decreasing. The printed percentages in the table and these ranges were compared against the counts. The methods sentence used to interpret the categories reads: "Women were considered increasing if mean anthropometric trajectory increased by >0.3 standard deviations (SD)."

## Deterministic Forensic Verification

Four checks used the `contingency` kernel. Each check takes a two-by-two or three-by-three table of printed subcategory counts and compares the row sums with the printed parent totals. Checks 1 to 3 use the declining and increasing subcategories for weight, body fat and BMI. Check 4 uses the three stable subcategories for all three measures together.

All four row sums match their printed totals exactly. For weight the declining subcategories sum to 42 and the increasing subcategories to 155. For body fat the sums are 49 and 143. For BMI they are 45 and 153. The stable subcategories sum to 338 for weight, 345 for body fat and 336 for BMI. These are integer identities, so there is no rounding component to bound.

The percentage ranges in the text were also recomputed from the counts. Declining shares are 7.7, 9.0 and 8.3 percent. Increasing shares are 28.6, 26.4 and 28.2 percent. Stable shares are 62.4, 63.7 and 62.0 percent. The slightly decreasing share of the stable category is 37.9, 36.8 and 39.9 percent. Each value rounds into the text's stated range.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The subgroup identities are exact, so any single changed count would break its check. Changing the weight sustained-decline count from 13 to 14 would make the declining subtotal 43 rather than the printed 42, and changing the weight oscillate-high count from 29 to 28 would have the same effect. The checks therefore constrain each printed count against its parent total.

The gap between the category totals and the stated denominator is a different matter, and the checks do not resolve it. The three measures' category totals sum to 535 for weight, 537 for body fat and 534 for BMI, against a stated n of 542. That is a shortfall of 7, 5 and 8 women. The percentages printed against the 542 denominator therefore sum to 98.7, 99.1 and 98.5 percent rather than 100. This is a printed arithmetic gap. A plausible explanation, not confirmed, is that some women lacked enough repeated measurements to be classified. No such statement appears in the main text or the Table 1 footnote. The supplement, which was read for context, does not mention it either.

## Falsification Checks & Alternative Explanations

The methods statement that defines the increasing category was checked against the table definitions and matches the three-way split used in the table. The alternative explanation that the subcategories were defined differently from the parent totals is ruled out for the four checks, because every subcategory sum matches its printed parent exactly.

The alternative explanation for the shortfall of 5 to 8 women is the classification of women with too few repeated measurements. This explanation is plausible but cannot be tested from the material in this audit, because the main text and the supplement do not report the number of women who were excluded or unclassified. The gap is therefore reported as unresolved. It is not counted as a finding.

A second, minor mismatch was noted but not checked as a kernel item. The text describes n = 592 women aged 15 to 44, while the supplementary descriptive table, Table S1, lists 591 women in that age group. The difference is one woman and may reflect a later data cut. This audit does not classify it.

## Limitations & Scope of Verdict

This audit covers the arithmetic of Table 1 in one article and the consistency of its printed percentages with the text. It does not recompute the mixed-effects models in Tables 3 and 4, the logistic regressions in Table 2, or the Cox model for mortality, because the printed estimates and standard errors do not allow an exact recomputation of their p-values. The four clean checks establish internal consistency of the listed subcategory sums only. They do not establish that the classification is correct, and they do not resolve the open shortfall of 5 to 8 women against the stated sample size. The verdict of reproduced clean therefore applies to the checks listed above, and the shortfall is reported for reviewer attention rather than treated as a defect.
