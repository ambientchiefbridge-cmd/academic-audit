# Audit Report: Anthropometric failures and its associated factors among preschool-aged children in a rural community in southwest Ethiopia

- Work ID: `educ-pmc8629177`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0260368`
- PMCID: `PMC8629177`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc8629177` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8629177&retmode=xml` (SHA-256: `6d55cdfff37ff59aba5f28f7bf1bd2fb6b3b334430845a92bf1b21a672e85a5f`)

The paper is a community-based cross-sectional study of preschool-aged children (24 to 59 months) in the rural Ilu Abba Bor Zone, southwest Ethiopia, in 2019. The Methods state a planned total of 588 caregivers, with a design effect of 2 and a 15 percent non-response allowance. The Results state that 569 subjects were analysed and give a response rate of 96.1 percent.

The precheck reported 5 tables, 0 figures, and 2 supplement files listed in the JATS record. The supplement files were not opened and are outside this verdict. Precheck found no retraction notices, no NCT identifiers, no linked code repository, no data-deposit URL, and no fabrication, fragility, or random-number-generator leads. Every number in this report is either printed in the JATS tables or text (marked printed), computed by me in Python or by the kernel from printed values (marked derived), or read off a figure image (none were needed, because the paper has no figures).

## Audited Claims & Verbatim Quotes

The audit tested three groups of statements. The first is the adjusted odds ratios (AOR) with 95 percent confidence intervals and p-values for sex, family size, and acute respiratory infection. The abstract states "being a female (AOR = 1.51, CI: 1.076, 2.12)" and "being from a large family (AOR = 1.78, CI: 1.19, 2.663)", and Table 5 gives "1.767(1.216,2.566)" for acute respiratory infection.

The second is the male count. Table 2 prints "Sex of the child Male 291 51.1 Female 278 48.9". The Results text prints "318 (55.9%) were male children".

The third is the male composite-index count. Table 3 prints "134(46.0)" for male children with composite index of anthropometric failure (CIAF), and Table 4 prints "161(50.6)" for the male CIAF row.

The fourth is the response rate. The Results text prints "response rate of 96.1%" and the Methods print "the total sample size was 588".

## Deterministic Forensic Verification

Six kernel checks are sealed in `proof.json`. Four are substantive and reproduced clean (chk-1 to chk-4). Two are sealed as confirmed discrepancies (chk-5 and chk-6). A response-rate statement was also run and passes under an unstated denominator, so it is recorded below and not sealed as a finding.

- chk-1, `table_ratio_and_subgroup` (log-ratio CI midpoint), sex AOR 1.51 (1.076, 2.12), p printed 0.017: the log-scale midpoint is 1.5103 (printed 1.51). The implied Wald p is 0.0172 (derived), which rounds to the printed 0.017. REPRODUCED_CLEAN.
- chk-2, same mode, acute respiratory infection AOR 1.767 (1.216, 2.566), p printed 0.003: midpoint 1.7664, implied p 0.0028 (derived). REPRODUCED_CLEAN.
- chk-3, same mode, family size AOR 1.78 (1.19, 2.663), p printed 0.005: midpoint 1.7802, implied p 0.0050 (derived). REPRODUCED_CLEAN.
- chk-4, `contingency`, sex by CIAF with printed row totals 291 and 278 (Table 2) and the 2 by 2 counts 134/157 and 155/123 (Table 5): the printed percentages 46.0 (134 of 291, derived 46.05) and 55.8 (155 of 278, derived 55.76) reproduce. REPRODUCED_CLEAN.
- chk-5, `claim_consistency` (matched), male count 291 (Table 2) against 318 (Results text): CLAIM_CONSISTENCY_MISMATCH. Both printed percentages reproduce, but against different denominators: 51.1 percent is 291 of 569 (derived 51.14), and 55.9 percent is 318 of 569 (derived 55.89).
- chk-6, `claim_consistency` (matched), male CIAF count 134 (Table 3) against 161 (Table 4): CLAIM_CONSISTENCY_MISMATCH. Table 3 percentage 46.0 reproduces against 291 male children. Table 4 percentage 50.6 reproduces only against 318 (derived 50.63; the interval consistent with 161 and 50.6 is n = 318 only).
- Recorded, not sealed: the response-rate statement (569 of 588 against the printed 96.1 percent). With the stated denominator of 588 the exact value is 96.77 percent (derived), which misses the printed value by 0.67 points. The same kernel check with a denominator of 592 (569 analysed and 23 not analysed) reproduces 96.1 percent (REPRODUCED_CLEAN under that assumption). The paper does not state 592, so the check passes only under an assumption the paper does not state, and it is recorded here with that assumption and not sealed.

Row counts for this run: six kernel checks were sealed, of which four are clean and two are confirmed. In addition I recomputed all seven AOR rows of Table 5 outside the kernel. For each, the log-scale CI midpoint and the Wald p implied by the CI agree with the printed AOR and p to the printed precision, apart from the vaccination row noted below. The crude odds ratios from the 2 by 2 counts reproduce the printed crude intervals for the sex, family-size, ARI, water and dietary-diversity rows. Only the three rows named above are sealed as checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The two sex splits in this paper are incompatible. The Table 2, Table 3 and Table 5 split is 291 male and 278 female children. The Results text and Table 4 split is 318 male and 251 female children, a shift of 27 children between the sexes. Table 4 male and female columns carry CIAF counts of 161 and 128, against 134 and 155 in Table 3.

Using the Table 5 counts, the crude odds ratio for female against male children is 1.4765, with an interval of 1.061 to 2.054 (derived from the 2 by 2 counts, Woolf method, which reproduces the printed crude interval). Using the sex-specific counts printed in Table 4 (male 154 no-failure and 161 CIAF; female 123 and 128), the same crude odds ratio is 0.9954, with an interval of 0.714 to 1.387 (derived). If the Table 4 male no-failure count were 157 so that the male column matches 318, the ratio would be 1.0148 (derived). The sex association therefore depends on which split is correct, and the printed numbers do not settle that. This is a derived sensitivity result, not a kernel verdict.

The response-rate sensitivity is simpler. 569 of 588 is 96.77 percent (derived). A printed 96.1 percent is reproduced by 569 of 592 (derived 96.11 percent), and 592 appears nowhere in the paper.

## Falsification Checks & Alternative Explanations

For the sex discrepancies (chk-5 and chk-6), I considered four benign explanations. First, a different analysed sample: the paper reports a single analysed set of 569 children, and no table reports a different set. Second, a missing-data exclusion: the Methods say that data entry searched for missing variables, but no exclusion count is printed, and no exclusion of 27 male children is described. Third, a different sex classification in Table 4: no footnote or heading gives one. Fourth, a different denominator: the male percentages in Table 4 reproduce only with 318, and the Table 2 percentages reproduce only with 291. Under none of these explanations do the printed numbers agree with each other, so both matched checks are sealed as mismatches.

For the response rate, the one benign alternative is a denominator of 592 rather than 588. Rerunning the kernel with 592 (569 analysed and 23 not analysed) returns REPRODUCED_CLEAN. Under the convention that a check passing under a benign alternative the paper does not rule out is recorded as passing with that assumption stated, the response-rate statement is recorded here as passing under a 592 denominator. The assumption is not stated in the paper, which gives 588 as the total sample size, so the statement is also reported as unexplained. It is not sealed as a finding and it is not sealed as clean. The 19 non-analysed children at 588 are derived as 588 minus 569.

The four clean checks (chk-1 to chk-4) required no benign-alternative rerun, because each reproduced its printed value directly.

## Limitations & Scope of Verdict

The verdict covers the JATS tables and the text of this one article. It does not cover the two supplement files, which were not opened, and no individual-level data were available, so no regression was refitted. The AOR checks use the printed intervals and p-values, not the underlying data. The crude odds ratios and the Table 4 sensitivity values were computed by me outside the kernel and are reported as derived. The verdict is FINDING_CONFIRMED with severity tier 2 (table arithmetic), and the headline impact is marked unclear, because the sex association can be read differently depending on which sex split is correct.

Discrepancies seen but not counted (single-cell typographic or internal inconsistencies, or direction and labelling issues in the text):

- Table 4, row A (no failure), age 36 to 47 months: the printed count of 103 (50.5 percent) reproduces its own percentage against 204. The other cells in that column sum to 98, so the column sums to 201, not 204. The Table 4 total column sums to 566, not 569, and Table 5 implies 280 no-failure children, which would need 106 in this cell. This is treated as a single-cell discrepancy and not counted.
- Table 4, CIAF total for all children printed as 189 (50.8 percent). The cells sum to 289, which matches Table 3 and Table 5. Typographic.
- Table 3, wasting in the 48 to 59 month group printed as "14.80" (intended 14.8). Typographic.
- Table 2, the "Divorced" row appears twice, once with 28 and 4.9 percent and once with 28 and 4.7 percent. 28 of 569 is 4.92 percent. Duplicated row with a differing percentage.
- Table 2, occupation label "Famer" (for farmer). Typographic.
- Table 5, incomplete vaccination, crude odds ratio interval 0.863 to 1.818 printed, against 0.864 to 1.818 from the 2 by 2 counts (Woolf, derived). The difference is 0.001 on one interval end. The Wald p from the adjusted interval is 0.2293 (derived), printed as 0.228. Neither changes a significance decision, so neither is counted.
- Results text, dietary diversity: the text says that preschoolers with a dietary diversity score of four or more food groups had AOR 1.5. Table 5 uses four or more groups as the reference category and reports 1.5 for fewer than four. The direction in the text is reversed relative to the table.
- Results and Discussion name caregiver occupational status as significantly associated with CIAF. Table 5 has no occupation row.

The response-rate statement is recorded above rather than counted, because it reproduces only under an unstated denominator.
