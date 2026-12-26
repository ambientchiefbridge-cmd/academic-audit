# Audit Report: Association between media exposure and behavioral problems among preschool children

- Work ID: `educ-pmc10403062`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2023.1080550`
- PMCID: `PMC10403062`
- Journal: Frontiers in psychology (2023)

## Target Work & Canonical Source Anchors

- `pmc_pmc10403062` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10403062&retmode=xml` (SHA-256: `1659e4b8d4a4a77f02d5ce006faa31a2396622c2e68516ed1729d4fba97663b2`)

The target is a 2023 survey study of 560 preschool children from ten nurseries in El-Mansoura, Egypt. Parents completed a media-exposure questionnaire and the Conners Comprehensive Behavior Rating Scales (CBRS-48). The paper reports demographic tables (Table 1), media-exposure tables (Table 2), Pearson correlations between media exposure and the CBRS-48 scales (Table 3), and a one-way MANOVA of the scales by exposure group (Table 4). Figure 1 shows levels of behavioral problems as an image and was not retrieved. The canonical source is the JATS XML above; no supplementary file was identified.

## Audited Claims & Verbatim Quotes

The audited claims are the printed counts and percentages in Tables 1 and 2, the eight correlations in Table 3, and the text figures that restate them.

- Results, Table 3: "Table 3 illustrates that the duration of media exposure was significantly and positively correlated to Conners CBRS-48, the hyperactivity index, learning problems, hyperactivity/impulsivity, conduct problem, anxiety, and psychosomatic problems (r = 0.372, 0.356, 0.323, 0.306, 0.298, 0.291, and 0.255, respectively)."
- Results, Table 3 (other activities): "No significant correlation was observed between the duration of media exposure and exposure to other activities where parents engaged with children."
- Results, demographics: "41.4% had one sibling, whereas 38.8% were the oldest children according to order of birth."
- Results, Table 2: "Lastly, 62.9% of the parents monitored what their children were watching or playing."
- Methods: "Thus, the final sample obtained was 560 children with consenting parents."

Table 1 has twelve blocks and Table 2 has six blocks, each with printed counts and printed percentages. Table 3 has eight rows, each with a printed r and a printed p. Each block and row was tested as described below.

## Deterministic Forensic Verification

Eighteen count blocks were sealed as supplement-conservation checks (chk-1 to chk-18). Each block's printed counts sum exactly to 560, the printed N. Every printed percentage in those blocks was recomputed as count divided by 560 and rounded half-up to the printed decimals; all of them reproduce, including values printed without a decimal (32, 72, 37). This percentage recomputation was done by script and is a hand check, not a kernel output.

The eight Table 3 correlations were run as nhst r-tests with df = 558 (N = 560 minus 2), two-tailed, against the printed p values (chk-20 to chk-26 for the seven CBRS-48 rows; chk-27 for the other-activities row). Seven rows print p as "<0.001" and were tested as inequalities; each has a two-tailed p far below 0.001. The other-activities row prints p = 0.089, and the two-tailed p is 0.0887, which rounds to 0.089.

One multi-response percentage does not reproduce (chk-28). Table 2 prints 325 children, 58.1%, for cartoon channels under the header "No. = 560". 325 / 560 is 58.036%, which prints as 58.0%, and the Results text repeats 58.1%. The other three rows of the block (111, 13 and 18 children) reproduce on 560 as 19.8, 2.3 and 3.2. The ten availability rows of Table 1 also reproduce on 560 by hand.

One cross-block count does not reconcile (chk-19). The number-of-siblings block prints 122 children with no siblings (21.8%). The birth-order block prints 102 children in the category "No sibling" (18.2%). Both labels describe the same children in the same 560-child sample, and both percentages reproduce on 560. The gap is 20 children. The birth-order categories with siblings also total 458 (217 + 96 + 145), while the sibling-number categories with siblings total 438 (232 + 148 + 58), a gap of the same 20.

Totals: 28 kernel checks were sealed (26 passed and 2 were findings); 18 count blocks and 8 correlations were tested; the text figures in the Results that restate these blocks were traced to their rows.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For chk-28, no whole count out of 560 prints as 58.1%: 325 gives 58.0% and 326 gives 58.2%. A denominator of 559 would give 58.1%, but the table header prints 560.

For chk-19, the discrepancy is a count mismatch of 20 between two labelled "No sibling" groups. Changing the birth-order "No sibling" count alone to 122 would make the birth-order categories sum to 580, which cannot equal the printed 560. Changing any one of the three sibling-positioned counts by 20 would restore the sum, but each of those counts also has a printed percentage that reproduces only at its printed value (for example, 217 is 38.8 percent of 560 and would be 35.2 percent at 197), so no single-cell change fits both blocks. The printed counts and percentages are internally consistent within each block; the mismatch sits between the two blocks.

The sensitivity of the percentages to rounding was checked. The closest printed value to a rounding boundary is 17.1 (96 of 560 is 17.143 percent), about 0.007 below the boundary at 17.15; it reproduces. The two-tailed p for r = 0.072 is 0.0887; a one-tailed reading would give 0.0443, which would print as 0.044. The printed 0.089 therefore matches the two-tailed test only.

The sample arithmetic in the Methods was checked by hand. Ten nurseries with 70 children each give 700 invitations. An 80 percent response gives 560, which matches the analysed sample. The OpenEpi formula with N = 3,861, p = 50 percent, d = 5 percent and 95 percent confidence gives 349.5, which rounds to the printed minimum of 350. These are computed values, not kernel checks.

## Falsification Checks & Alternative Explanations

For chk-19, the benign readings are: (a) the birth-order block counts a different set of children; (b) "No sibling" in the birth-order block means something other than having no brothers or sisters; (c) a typographical error in one of the two cells. The paper rules out none of them. It prints no missing-data count, footnote or definition for either block, and both blocks sum to 560 exactly. Reading (a) would need a stated subset, which is absent. Reading (b) would need a definition, which is absent. Reading (c) would show as a single-cell error, which is the form this finding takes. The check is therefore sealed as a finding, provisional on the authors' definitions. The finding does not touch the Table 3 correlations, which use the full 560, so the headline is unaffected.

For chk-28, the block footnote says only that more than one response was allowed. That explains why the rows need not sum to 560; it does not change the denominator of a single row.

For the eight correlations, the paper names no tail convention, so both tails were computed. The two-tailed p for each of the seven "<0.001" rows is far below 0.001, and the one-tailed p is also below 0.001, so those rows do not depend on the tail choice. For the other-activities row, the printed p matches only the two-tailed value.

The Discussion says the majority of children were aged more than 5 years. Table 1 prints only "three years or less" (27.1 percent) and "more than 3 years" (72.9 percent). A majority over 5 years cannot be checked from these bins, and the mean of 3.98 years with SD 1.73 is compatible with such a majority in principle. The statement is listed as unsealed.

The abstract lists seven correlation values after six subscale labels with the word "respectively", and it omits the total score as a label. The Results paragraph gives the correct order, with the total first, and the abstract values match Table 3 as a set. This is a wording issue, not a numeric one, and was not sealed.

## Limitations & Scope of Verdict

The verdict FINDING_CONFIRMED rests on chk-19, a count mismatch of 20 children between two blocks, and chk-28, a 0.1-point percentage miss. The rest of the paper reproduces: 18 count blocks and 8 correlations passed. The verdict does not extend to the MANOVA in Table 4, which has no printed degrees of freedom or group sizes, so its F statistic and partial eta squared could not be recomputed. Table 4 means and SDs were not tested. Figure 1 was not retrieved and no value was read from it. The multi-response items in Table 2 and the availability items in Table 1 are not partitions and were not summed. The sample is 560 children from ten nurseries in one city, and the findings describe that sample only. A correlation shows association, and this audit checks arithmetic and reporting, not causal claims.
