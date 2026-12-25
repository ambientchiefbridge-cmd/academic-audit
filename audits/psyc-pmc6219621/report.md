# Audit Report: PET staging of amyloidosis using striatum.

- Work ID: `psyc-pmc6219621`
- Track: `psych-behavior`
- DOI: `10.1016/j.jalz.2018.04.011`
- PMCID: `PMC6219621`
- Journal: Alzheimer's & dementia : the journal of the Alzheimer's Association

## Target Work & Canonical Source Anchors

- `pmc_pmc6219621` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6219621&retmode=xml` (SHA-256: `501ec026810f04d0ac36f3feec3a35d035b106484f7f01f75aa58219485093b0`)

The target study uses amyloid PET imaging, with a striatal-based staging scheme, to classify participants from two cohorts (the Harvard Aging Brain Study and the Alzheimer's Disease Neuroimaging Initiative) into PET-Abeta stages 0, 1 and 2. Table 1 reports baseline diagnostic groups (cognitively normal, mild cognitive impairment and Alzheimer's disease) with stage counts. Table 2 reports how baseline stage groups were classified at a three-year PET follow-up. Table 3 reports cognitive slopes by PET stage. The audit used the cached PMC JATS full text only. Precheck found three tables and three figures; the tables print counts and percentages, so the paper was audited rather than released. No supplement text was available in the cache.

## Audited Claims & Verbatim Quotes

The audited claims are the printed stage counts and percentages in Table 1 and Table 2, and the printed count-to-percentage relationships used in the Results text. Table 2 is described in its own legend as classifying participants in each baseline PET stage at follow-up, with percentages expressed as proportions of participants in each possible follow-up stage from the total in that baseline stage. The legend's total sample of 829 participants is quoted in the source as "total N = 829". Each contingency check binds every count and printed percentage to a locator in the table block that carries it, so the verbatim quotes in the bundle come from the source XML.

## Deterministic Forensic Verification

Every sealed check recomputes printed percentages as exact fractions and rounds them half-up to the printed number of decimals. The sealed set has five contingency checks. Three cover the Table 2 baseline blocks by cohort, one covers the Total column of the baseline stage 0 block, and one covers the Table 1 PET-Abeta stage distribution for the HABS mild cognitive impairment, HABS Alzheimer's disease and ADNI mild cognitive impairment columns. The Table 1 check reproduces cleanly: each column sums to its printed group size and every printed percentage matches its count. The Table 2 baseline stage 2 block also reproduces cleanly, including the printed ADNI cell of 137 at 84.0 percent and the printed cell of 26 at 16.0 percent.

Two Table 2 cells do not reproduce, and the sealed checks record them as contingency margin findings. In the baseline stage 0 block, the ADNI column for follow-up stage 1 prints the count 34 with the percentage 10.5. The printed percentage equals 35 over 332 (10.54 percent), and 34 over 332 gives 10.2 percent. The ADNI column also sums to 331, not the printed baseline of 332, and the printed Total-column count of 49 for this cell equals HABS 14 plus ADNI 35. In the baseline stage 1 block, the ADNI cell for follow-up stage 2 prints the count 26 with the percentage 9.2. Over the baseline of 184, the printed percentage matches 17 (9.24 percent), not 26 (14.1 percent). The ADNI column in that block sums to 193, not 184, and the printed row total of 26 equals HABS 9 plus ADNI 17, which agrees with the implied count of 17 and not the printed ADNI count of 26. Under the alternative denominators tested (the column sums), neither cell reproduces its printed percentage, so no benign denominator explains either discrepancy.

## Counterfactual Mechanism & Sensitivity Analysis

The sensitivity question for each flagged cell is whether a single printed count change restores agreement across the cell, its column sum, its row total and its percentage. For the baseline stage 0 ADNI cell, changing the printed count from 34 to 35 restores the percentage (10.5), makes the ADNI column sum equal the printed baseline of 332, and makes the Total-column count of 49 equal the HABS and ADNI counts. For the baseline stage 1 ADNI cell, changing the printed count from 26 to 17 restores the percentage (9.2), makes the ADNI column sum to 184, and makes the row total of 26 equal HABS 9 plus ADNI 17. Both changes are single-cell changes, and each reproduces every other printed quantity in its block that depends on that cell. The provenance of the printed values cannot be established from the paper, so the bundle states the implied counts as a reconstruction rather than a correction.

A third, smaller discrepancy is also sealed, as a rounding-level finding. The Total-column percentage for baseline stage 0 to follow-up stage 1 prints 11.1 percent, while 49 over the total baseline of 439 (107 plus 332) gives 11.16 percent, which rounds to 11.2. The Total-column counts in that block sum to 439 (384 + 49 + 4 + 2), so the denominator agrees with the printed baselines, and the other three percentages in the column reproduce. The Results text repeats the 11.1 percent figure. The gap is 0.06 percentage points and does not change which transition is the most frequent.

## Falsification Checks & Alternative Explanations

Several alternatives were considered for the two sealed cell discrepancies. A typographic transposition would not explain the stage 1 case, because 26 and 17 are not transpositions of one another and the row total independently implies 17. A different baseline denominator was tested for each block, using the column sums and the printed baseline counts; none reproduced the printed percentages for the flagged cells. The table legend and footnote were checked: the legend supplies the total of 829 but does not state a missing count for these cells, so the footnote does not explain the margin gaps. The contingency margin findings therefore stand as recorded.

In Table 1, the stage counts for three groups sum to fewer than the printed group size: 276 of 279 (HABS clinically normal), 366 of 367 (ADNI clinically normal) and 196 of 197 (ADNI Alzheimer's disease). Their percentages reproduce on the smaller sums. The Results text says participants with low cortical and high striatal signal were excluded from the staging, which accounts for shortfalls of this kind, so these columns are recorded as inconclusive.

For the cohort-level comparisons described in the Results text, the chi-square statistics could not be reproduced under the construction a reader would most likely use. The stage 2 versus other comparison between cohorts gives values near the printed figures for the Alzheimer's disease group, but the printed statistic for the cognitively normal group differs from the recomputed value under each construction tested. These comparisons were left inconclusive because the test is not specified in the paper and the stratified counts are not printed.

## Limitations & Scope of Verdict

The verdict covers only the printed counts and percentages that the cached JATS text exposes. Table 3 reports cognitive slopes and P values without standard errors, confidence intervals or sample sizes, so no regression check could be bound and those values were left inconclusive. Several Results statements, including dementia survival percentages and the trial sample sizes that the paper compares against, depend on counts or supplementary figures that are not in the cache. The supplementary figures were marked unavailable. The verdict does not assess the biological validity of the staging method, the choice of cohorts or the analysis models, and it does not decide whether the three flagged cells change any conclusion of the paper. The printed Table 2 discrepancies are reported as arithmetic findings in the printed table, and the overall result is marked as not affected by these cells because the audit did not find any of them feeding a headline quantity that it tested. The mechanism diagram at `diagrams/mechanism.svg` summarises the audit steps only.
