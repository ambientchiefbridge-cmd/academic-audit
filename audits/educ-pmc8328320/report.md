# Audit Report: Educational attainment and trajectories of cognitive decline during four decades-The Glostrup 1914 cohort

- Work ID: `educ-pmc8328320`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0255449`
- PMCID: `PMC8328320`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc8328320` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8328320&retmode=xml` (SHA-256: `419c558f04403a05e31f968b93209bb19427ae5fdf2aba50dbad0b44d5e5eaee`)

The article reports a longitudinal cohort study of 697 men and women from the Glostrup 1914 cohort in Denmark, with Wechsler Adult Intelligence Scale (WAIS) testing at ages 50, 60, 70, 80 and 85. Education was self-reported and dichotomised into a formal school exam group and a no-exam group. Table 1 gives the analysis sample, Table 2 the Verbal, Performance and Full Scale IQ means and standard deviations by education group, Table 3 and Table 4 the growth curve coefficients (all participants and the original 50-year sample), and Table 5 the Full Scale IQ by age at last follow-up. Fig 1 to Fig 4 are figures and were not checked because they carry no printed numbers.

The cached JATS XML is the only source used. The two supporting-information tables (S1 and S2, DOCX files) were not retrieved, so statements that depend on them are not tested here. The underlying cohort data are available only on request from the holding centre, so no participant-level recomputation was possible.

## Audited Claims & Verbatim Quotes

The passages used in the bundle are short verbatim extracts:

- Table 1 rows, such as "Sex, men (n, %) 391 (56%) 308 (56%) 73 (52%) 166 (48%) 65 (40%)" and "Number of participants 697 551 141 349 163".
- Table 2 blocks for Verbal, Performance and Full Scale IQ, such as "Formal exam 110.8 (12.0) 111.8 (11.8) 104.1 (13.2) 102.0 (13.9) 96.6 (17.0)".
- The Methods statement that "observed means and SDs were calculated for the Full Scale, Performance, and Verbal IQs" at each follow-up.
- The Methods statement that Performance and Full Scale IQs could not be calculated for some participants, with counts for each follow-up.
- The Results statement about the 54 and 61 percent who did not complete the 85-year assessment, with p = 0.29.

## Deterministic Forensic Verification

Eight checks were run through the kernel and sealed. All eight reproduce.

- `table_ratio_and_subgroup` (subgroup weighted-mean and pooled-SD conservation) on the Verbal IQ rows at 50, 60, 70, 80 and 85 years, and on the Performance and Full Scale IQ rows at 70 years. Each row compares the overall mean and SD with the two education groups. The overall weighted mean and the pooled SD from within and between sums of squares both fall inside the printed rounding. The Verbal rows and the 70-year rows are the rows where every participant has a score. The no-exam group size is the overall size minus the printed exam group size, which is valid because the Table 1 footnote limits the sample to participants with education information.
- `contingency` on the three Table 1 rows that print n (%): men, formal school exam, and original 50-year sample. All 15 cells are counts over the column's printed N, and each printed whole percentage equals the exact value rounded.

Rows checked through the kernel but not sealed: the Performance and Full Scale IQ rows at 50, 60, 80 and 85 years. Those overall values are computed over fewer participants (the Methods name 1, 1, 16 and 13 missing scores), and the education split of the missing participants is not printed. The kernel was run over every allocation of the missing participants between the two groups. For PIQ, 2 of 2 allocations pass at 50 years, 2 of 2 at 60 years, 8 of 17 at 80 years and 4 of 14 at 85 years. For FSIQ, 2 of 2 pass at 50 years, 2 of 2 at 60 years, 4 of 17 at 80 years and 3 of 14 at 85 years. Some allocations fail and others pass, so these rows are reported as inconclusive rather than as findings.

Rows checked by hand and not sealed: 15 group-difference p values in Table 2 (pooled two-sample t from the printed means, SDs and group sizes; every printed value reproduces when rounded, for example Performance IQ at 70 years gives t = 2.09 and p = 0.039, printed 0.04); 6 interaction p values in Tables 3 and 4 (each printed p lies in the range implied by its CI and the estimate, derived); 24 coefficient CI midpoints in Tables 3 and 4, all within a half unit of the printed estimate; the 54 and 61 percent attrition comparison (inferred counts 39 of 72 and 169 of 277 give an uncorrected Pearson chi-square p of 0.292); and the point-biserial correlation of 0.45 for the 50-year education difference (derived as 0.453).

Counts for this bundle: 8 checks sealed, 8 passing. Kernel rows in the missing-data allocation runs: 70 (not sealed). Hand-checked rows: 15 group p values, 6 interaction p ranges, 24 CI midpoints, one attrition test and one correlation.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The sealed checks depend on one structural fact: the overall mean and SD are a weighted combination of the two education groups. For the Verbal IQ rows, the overall mean moves by at most the rounding of the three printed means, and the pooled SD by the rounding of the three printed SDs. The kernel confirms that the printed values lie inside those bounds in all five rows. A rounding-only explanation is therefore available for any gap of up to half a unit in each printed value, and no larger gap is present in the sealed rows.

For the Performance and Full Scale IQ rows at 80 and 85 years, the result depends on which participants were missing a subtest-based score. Under some allocations the printed overall value is reproduced, and under others it is not. For Performance IQ at 80 years, the allocations with all 16 missing participants in one education group fail, while allocations that put 3 to 10 of them in the formal exam group pass (8 of 17 allocations pass). For Full Scale IQ at 80 years, 4 of 17 pass, those with 0 to 3 missing participants in the formal exam group. The article does not state the allocation, so the result is reported as inconclusive; no kernel failure is established.

The group-difference p values are sensitive to the test used. The article does not name the test. The pooled two-sample t-test used here reproduces every printed p value in Table 2 when rounded. Other test forms were not computed, and none is sealed.

The attrition comparison (54 and 61 percent) reproduces with an uncorrected Pearson chi-square on counts inferred from the percentages and the 80-year group sizes. The counts are inferred, not printed, so the match is reported, not sealed.

## Falsification Checks & Alternative Explanations

Rounding. Each sealed row is tested against the half-unit rounding of every printed mean and SD. No sealed row needed a tolerance beyond that.

Denominator. The no-exam group sizes used in the sealed rows are derived as the overall size minus the printed exam size. The Table 1 footnote limits the sample to participants with education information, so the derivation is valid for the Verbal rows and for the 70-year Performance and Full Scale rows, where every participant has a score.

Missing subtests. The Methods say Performance and Full Scale IQs could not be calculated for 1 participant at 50 and 60 years, 16 at 80 years and 13 at 85 years. The education split of those participants is not printed, so the Performance and Full Scale rows at those ages are reported as inconclusive (see the verification section). Verbal IQ is not affected by that statement.

Group sizes in Table 1. At 60 years, Table 1 lists 551 participants of whom 529 are from the original 50-year sample, so 22 participants are not. The Methods say new participants were recruited only at the 70- and 75-year follow-ups. At 80 years the gap is 141 participants and at 85 years it is 48. The article does not say who the non-original participants at 60 years are. This is a text-table difference that the cached source does not resolve, and it is reported here as unresolved rather than sealed as a finding, because the kernel cannot determine which people are counted.

Table 5 groups. The group sizes sum to 744, more than the 697 baseline participants, and later recruits had no 50-year score. The 50-year column therefore cannot be read as a partition of the printed N values. The text's differences of 1.3 points at 50 years and 7.2 at 80 years match the row means when the group for the next follow-up is compared with the group that stopped at that age (97.0 minus 95.7, and 89.5 minus 82.3). The statement that the drop-out difference is about 6 to 7 points is close to the derived values of 6.7 to 7.8, with the 70-year value at 7.8.

Typographic issue. Table 4 prints the sex coefficient lower limit for Performance IQ as "-8-44", which is probably -8.44. The printed limits give a midpoint of -6.555, within a half unit of the printed -6.55. This is not a kernel finding.

Growth curve p values. Table 3 and Table 4 print CIs and p values, but no standard errors or t statistics. The kernel tests CI containment only for such rows, which is not a substantive check, so the printed p values are reported as consistent with their CIs (derived) and not sealed.

Participation statement. The result that 54 percent of the formal exam group and 61 percent of the no-exam group did not complete the 85-year assessment uses percentages whose denominators are not printed. The derived counts reproduce p = 0.29 under the uncorrected chi-square, but that is a consistency, not a verified count.

## Limitations & Scope of Verdict

The verdict covers the arithmetic of the printed tables and the Methods text, as far as the kernel can test them. It does not assess whether education causes steeper IQ decline, whether the growth curve specification is correct, or whether selective attrition was handled adequately. The verdict is REPRODUCED_CLEAN because no sealed check failed and the unsealed items above are not kernel findings. Those items are the group-size discrepancy at 60 years, the Table 5 group sums, and the missing-subtest allocations. They are listed so a reader can check them against the full article and the supplementary tables, which were not retrieved.
