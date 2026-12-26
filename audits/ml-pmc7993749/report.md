# Audit Report: Genomic insights into the formation of human populations in East Asia.

- Work ID: `ml-pmc7993749`
- Track: `ml-compbio`
- DOI: `10.1038/s41586-021-03336-2`
- PMCID: `PMC7993749`
- Journal: Nature

## Target Work & Canonical Source Anchors

The target is a 2021 Nature research article reporting genome-wide data from ancient people of East Asia and from present-day groups. The canonical source is the PubMed Central JATS XML record listed above (`pmc_pmc7993749`, SHA-256 `1ce8ae3506dfac3f609f3ee563306f0fe9755328c7a303a0e7d9b64bebf4d46b`). The audit used the main-text sentences and the two Extended Data tables carried in that XML. The figure images were not used, and no value in this report was read off a figure.

The sample description in the main text states that DNA was collected from 383 people from 46 populations, of whom 337 were from China and 46 from Nepal. The introduction states genome-wide data from 166 East Asians of ancient date. Extended Data Table 1 lists the present-day individuals by population and location, and Extended Data Table 2 lists kinship among ancient individuals. The supplementary files, including the ancient-sample table (Online Table 1) and the Online Tables that carry the admixture and FST statistics, were not retrieved, so those values are outside this audit.

## Audited Claims & Verbatim Quotes

Claim 1 is the sample total for China. The text reads: "We collected DNA from 383 people from 46 populations from China (n=337) and Nepal (n=46) who provided informed consent for broad studies of population history". This sentence is the main locator for both checks in `proof.json`.

Claim 2 is the Nepal subtotal, which the same sentence prints as 46. The Nepal rows of Extended Data Table 1 are quoted in `proof.json` as additional locators, for example "Bahun Nepali, Indo-European Nepal 27.4 85.3 5".

Claim 3 is the total of 383. It is printed in the same sentence and is tested against all 46 table rows.

The table rows themselves are quoted from the Extended Data Table 1 XML. Examples used as locators include "Chamdo, Tibet, China 31.1 97.2 12" and "Yugur-Westem Turkic Sunan, Gansu, China 38.9 99.6 1". Each row count is bound to a locator that quotes its own row, and the same row quotes are reused across the three flow checks.

## Deterministic Forensic Verification

Printed values are the 337 China total, the 46 Nepal total, the 383 overall total and the 46 population count, all from the sample-description sentence. Derived values are the sums of the printed row counts in Extended Data Table 1: the 38 China rows sum to 338, the 8 Nepal rows sum to 46, and all 46 rows sum to 384. No percentage, p value, confidence interval or regression statistic is printed in either table, so no rounding bound applies. Counts are exact integers, and the flow comparison used for these checks has zero tolerance.

Two checks fail and are sealed as mismatches. Check `chk-1-china-total` is a flow check with the 38 China rows as parts and the printed total of 337; the kernel computes 338 and records a mismatch. Check `chk-2-all-total` uses all 46 rows as parts and the printed total of 383; the kernel computes 384 and records a mismatch. Both are sealed as CLAIM_CONSISTENCY_MISMATCH, provisional, with severity tier 2 for table arithmetic and headline impact recorded as not affecting the headline.

The Nepal check, which sums the 8 Nepal rows against the printed 46, passes and is sealed as a clean flow check, check `nepal-subtotal`. Two further counts were checked by hand and are not sealed as kernel checks. The 46 population rows match the printed count of 46 populations. For all 13 kinship families in Extended Data Table 2, the printed N equals the number of individual identifiers listed in the family row. These are recorded in the examination inventory as hand checks or untested items.

In total, the audit ran 3 kernel checks on printed counts and sealed all 3: two flow checks that fail by one person, and one clean Nepal check. Two further hand checks, on the population count and the kinship counts, are not sealed. Automated screening of the source found no count or percentage leads and no estimate-against-interval leads. That screen is advisory and does not replace the row-level sums above.

Rerun under benign alternatives. Excluding the one-person row Yugur-Westem (N = 1) gives a China sum of 337, which matches the printed total, and gives an overall sum of 383, which also matches. The paper does not state that this individual was excluded, and exclusion is not one of the genuine non-finding categories, so the check is kept sealed and marked provisional. Reducing any single China row by one person closes both gaps at once, for example Han Shanghai from 2 to 1. The paper does not identify which row, if any, is affected. Adding the Nepal rows does not change either result.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual is a single-individual reduction. If one China row contained one fewer person, the China sum would be 337 and the overall sum would be 383, matching both printed totals. The same reduction is the smallest change that closes both checks, and no other combination of rows would be needed. The row count of 46 and the Nepal subtotal of 46 are not affected by this change.

The sensitivity to the test definition is worth stating. A matched-claim comparison with integer precision would allow a gap of up to one unit, because the half-unit tolerance on each side adds to 1.0. That comparison would pass a gap of exactly one person. The flow comparison used here does not allow that tolerance, because the two quantities are exact counts of people in a partition, and a difference of one person is a difference in the count. The choice of test therefore decides whether the gap is reported, and this report reports it.

## Falsification Checks & Alternative Explanations

The required falsification fields for the mismatch verdict are recorded in each check. The matched context is the sample-description sentence, which states both totals and describes the collected people as the people genotyped. The alternative explanations checked are the following.

The first alternative is a one-person exclusion. Removing one individual from the table would reconcile the figures, but the text does not state an exclusion, so the alternative is not ruled out and is not treated as a non-finding. The second is a transcription difference in one row or in the printed text. The printed text is internally consistent, since 337 plus 46 equals 383, so the table is the component that disagrees with the text. The third is double assignment: a person listed under two population rows would raise the table sum above the true count. The paper states no assignment rule, so this is not ruled out either. The fourth is that the table title, which refers to newly genotyped individuals, excludes some individuals from the table. That alternative would lower the table sum, not raise it, so it does not explain the surplus of one.

Because each of these alternatives requires an unstated fact, the check is sealed as provisional and is not a confirmed defect in the paper's population-history conclusions. The audit does not test those conclusions.

## Limitations & Scope of Verdict

The verdict covers the main-text sample sentence and the two Extended Data tables in the canonical XML. It does not cover the supplementary files, which were not downloaded. The ancient-sample total of 166, the admixture percentages, the FST values, and the qpAdm and qpWave results depend on Online Tables and Supplementary Information, and they are not retrieved. Those statements are not tested here, and nothing in this report says they are correct or incorrect.

The finding is a difference of one person between printed counts and the sum of printed rows. The headline impact is recorded as not affecting the headline finding, because the discrepancy concerns a sample description and not a result. This impact judgement is an assessment, not a kernel output, and it does not rest on any test of the population-history results. The verdict is provisional for the reasons given under falsification.

The audit used the cached XML version of the article. The hash of that source is listed above. Any later correction to the article, the tables or the supplementary files is outside the scope of this report.
