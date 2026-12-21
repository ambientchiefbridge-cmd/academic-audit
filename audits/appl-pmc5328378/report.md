# Audit Report: Porphyromonas gingivalis is the most abundant species detected in coronary and femoral arteries

- Work ID: `appl-pmc5328378`
- Track: `clinical-trials` (scaffold track; the paper is a descriptive microbiome study)
- DOI: `10.1080/20002297.2017.1281562`
- PMCID: `PMC5328378`
- Journal: Journal of Oral Microbiology (2017)

## Target Work & Canonical Source Anchors

The paper reports 16S rRNA profiling (HOMINGS, ProbeSeq) of clinically non-atherosclerotic coronary (n = 32) and femoral (n = 10) artery tissue collected from 42 patients undergoing bypass surgery. It is a descriptive study. It has no treatment arms and no pre-specified inferential primary test. Its headline claim is that Porphyromonas gingivalis is the most abundant species detected.

The only canonical source is the JATS XML, `pmc_pmc5328378` (`jats_xml`), at `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5328378&retmode=xml`, SHA-256 `f5590384b9f6108159d8805081f0839a73661cdf0354f37fb83b78fd03112f50`. The paper references no trial registration, so no registry source was used. Precheck reported five tables, one figure, no supplement, and no retracted references. The scaffold work metadata lists the subfield as "Economics", which does not match the microbiology content of the paper. That field was not used in any check.

## Audited Claims & Verbatim Quotes

The audited claims are the sex and age-group counts in Table 1 and the Results text, the sex-split age mean and standard deviation in Table 1, and the relative-abundance percentages for P. gingivalis (Table 4) and the genus Porphyromonas (Table 5). The Results text states that P. gingivalis accounts for 79.2% of total species probe hits and that the genus Porphyromonas accounts for 46.8% of combined hits.

The methods quote used on every check reads: "Demographic information (age, sex, and ethnicity) were collected for all patients." The Table 4 and Table 5 denominators are printed in their footnotes as 1,490,502 species probe hits and 2,524,132 genus hits.

## Deterministic Forensic Verification

Rows run: 5. Rows sealed: 5. Substantive checks counted toward the verdict: 3 (chk-1, chk-2, chk-3). Percentage-only reproductions: 2 (chk-4, chk-5); these are reported but do not carry the verdict.

- chk-1 (contingency, Table 1 sex): 31 male and 11 female sum to the cohort total of 42, and the printed 73.8% and 26.2% reproduce (31/42 = 73.81; 11/42 = 26.19).
- chk-2 (contingency, Results age groups): 15 participants aged 60 or younger and 27 older sum to the cohort total of 42.
- chk-3 (subgroup conservation, Table 1 age): the male (n = 31, mean 62.3, SD 9.46) and female (n = 11, mean 68.7, SD 9.84) subgroups reproduce the overall mean of 64 (exact weighted mean 63.98) and the overall SD of 9.86 (pooled SD 9.859). Mean rounding is treated at half a unit of 1 (conservative).
- chk-4 (contingency, Table 4): P. gingivalis, 1,180,493 of 1,490,502 species probe hits, gives 79.20%.
- chk-5 (contingency, Table 5): genus Porphyromonas, 1,180,564 of 2,524,132 genus hits, gives 46.77%.

Sibling-variable rule for Table 1. The sex split was run together with the other Table 1 categories. The ethnicity block is a sibling: its counts are 38 (White), 3 (African American), 1 (Hispanic), and 0 (Other), which sum to 42 against a subset n of 41. The paper does not state that the ethnicity categories are mutually exclusive, so the sum is not treated as a finding under the category rule. The White percentage fails separately. The printed 38 (90.3%) does not reproduce: 38 of 41 is 92.7%, and 38 of 42 is 90.5%. The other two ethnicity percentages do reproduce against 41 (3 is 7.3%; 1 is 2.4%). This sibling failure is listed here and not counted (see the discrepancy section below).

Derived checks not sealed. The Table 2 mean columns equal the total divided by 42: 1,490,502/42 = 35,488.1; 1,033,630/42 = 24,610.2; 1,221,851/42 = 29,091.7. The three mean relative abundances sum to 100.00 (39.79 + 27.59 + 32.62). The denominator for that sum is 3,745,983 (the three totals added), which is derived and not printed. The Table 3 union identities hold in every row: 230 + 118 - 103 = 245; 45 + 30 - 28 = 47; 84 + 58 - 56 = 86; 8 + 7 - 6 = 9; 92 + 65 - 62 = 95. The Table 4 mean hits times 42 match the printed totals within mean rounding: 28,107.0 x 42 = 1,180,494 against 1,180,493. The Table 5 footnote total of 2,524,132 equals 1,490,502 + 1,033,630. The Results claim that the top five genera represent 88.5% of hits is the sum of the printed values (88.46, rounded 88.5). None of these identities uses a kernel mode, so they are recorded only.

Rows not sealed, with reasons. The Methods specimen split (23 coronary and 8 femoral male; 9 coronary and 2 femoral female) was not sealed. The digits are spelled out as words in the text, so no bindable numeric token exists. Its arithmetic reconciles to the printed totals of 31, 11, 32, and 10, as recorded above. The Mann-Whitney p value of 0.0005 for P. gingivalis against Escherichia cannot be recomputed because the U statistic is not printed. The Spearman correlation (r = 0.02552, p = 0.87252, n = 42) gives p = 0.87255 under the t-approximation with 40 degrees of freedom. The difference is in the fifth decimal and does not change the decision, so it is not counted. The "data not shown" diversity comparisons cannot be checked.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Single-cell sensitivity. The White ethnicity cell is the only printed value that misses its rounding bound. Its printed percentage (90.3%) and its printed count (38) point to different values. The percentage implies a count of 37: 37 of 41 is 90.24%, which rounds to 90.2. The printed 90.3 therefore misses that value by 0.06 point, below the 0.2-point threshold. If the White count were 37, the ethnicity counts would sum to 41, equal to the subset n (37 + 3 + 1 + 0 = 41). With 38, they sum to 42. The count and the percentage together indicate that the printed 38 is a single-cell discrepancy. It is recorded here and not counted.

Mean-rounding sensitivity. Chk-3 uses a half-unit tolerance on the means because the total mean is printed as a whole number. Under that conservative tolerance, the weighted mean lies inside the bound. The pooled SD computed from the printed subgroup values (9.859) also rounds to the printed 9.86 with no tolerance applied.

Percentage sensitivity. For chk-4, a count one below 1,180,493 would give 79.20 minus about 0.00007 percentage points, which still rounds to 79.20. The printed percentage is therefore not sensitive to a one-participant or one-read change in the count. The same holds for chk-5 at the scale of 2,524,132 hits.

## Falsification Checks & Alternative Explanations

Alternative denominators for the White ethnicity percentage were tested. No integer count over 41 or over 42 reproduces 90.3%: over 41, the nearest counts give 90.24 (37) and 92.68 (38); over 42, they give 88.10 (37) and 90.48 (38). The discrepancy therefore does not disappear under any plausible denominator, and it is attributable to the printed count rather than to the choice of denominator.

The sex split uses the full cohort of 42, which the paper states in the Table 1 header. Using the subset of 41 used for ethnicity would not reproduce the printed 73.8% and 26.2%, so the cohort denominator is the one the paper uses for that row.

The Spearman p value was tested under a t-approximation only. An exact Spearman procedure was not available, so the fifth-decimal difference may reflect the method rather than a printed error. No decision changes.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers five checks: three count or mean reconciliations (chk-1, chk-2, chk-3) and two printed percentages with printed denominators (chk-4, chk-5). It does not assess the paper's abundance inferences, its Mann-Whitney and Spearman statistics, its diversity comparisons reported as data not shown, or its species-level identification accuracy, which depends on the HOMINGS probe design and is outside a deterministic recomputation. The abstract was not checked numerically beyond the Table 4 and Table 5 values it restates. No supplementary material was present. The scaffold subfield label ("Economics") is inconsistent with the paper and was not used. Every number in this report is either printed in the paper or computed by this audit from printed values, as stated above.
