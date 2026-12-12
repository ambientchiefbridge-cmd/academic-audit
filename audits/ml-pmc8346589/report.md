# Audit Report: An omics-based framework for assessing the health risk of antimicrobial resistance genes.

- Work ID: `ml-pmc8346589`
- Track: `ml-compbio`
- DOI: `10.1038/s41467-021-25096-3`
- PMCID: `PMC8346589`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

This audit covers a 2021 Nature Communications paper that proposes a four-rank framework for ranking antimicrobial resistance genes (ARGs) by human-health risk. The canonical source is the PMC JATS XML record, registered as `pmc_pmc8346589` with the SHA-256 digest listed above. The paper applies the framework to a total of 4,050 ARGs from the Structured ARG Database, of which 2,579 were assessed and 1,471 were left unassessed because they were not detected in the metagenome dataset. The XML text contains no table-wrap elements. The precheck counted four figures and sixteen supplement references. None of the figures or supplements were opened, and no value in this report was read from a figure image.

The audited numbers are all printed in the Results text. They are the counts that accompany the percentages describing how the 2,579 assessed ARGs were split across Ranks I through IV, and whether each group was carried on mobile genetic elements. Because the paper prints counts beside each percentage, each percentage can be recomputed from its printed counts and compared with the printed rounded value.

## Audited Claims & Verbatim Quotes

The first audited claim reads "70% (1816 of 2579) of ARGs of the initial set were not “human-associated”; and thus, were assigned to Rank IV." The second reads "the majority (83%, 1505 of 1816) of them were not found on any mobile genetic elements." The third reads "Of all human-associated ARGs, 81% (618) of them were not detected on any MGEs." Together these three claims cover the split of the assessed ARGs into human-associated and non-human-associated groups, and the mobile element status within each group.

The second audited set reads "Of all human-associated and mobile ARGs, the majority (84%, 122) of them were already present in ESKAPE pathogens." It continues "The remaining 16% (23 genes) that were not present in any ESKAPE pathogen were classified as Rank II." The third claim in this set reads "Identification of 3.6% of ARGs as current and future threats." The paper's sentence stating the initial set size reads "We applied the risk framework to a total of 4050 ARGs from the Structured ARG Database."

The definition used to split human-associated from other ARGs is stated in the Results text as "we defined “human-associated” ARGs as those being ≥100-fold more abundant in metagenomes of anthropogenically impacted environments than in metagenomes of non-anthropogenically impacted environments." This definition is the falsification anchor for both checks. It appears in the Results rather than a separate Methods section, which is noted in the limitations.

## Deterministic Forensic Verification

Check chk-1 uses the contingency kernel with a two-row, two-column table. The rows are Rank IV (not human-associated, 1,816 genes) and human-associated genes (763 genes). The columns are not carried on a mobile element (1,505 and 618 genes) and carried on a mobile element (311 and 145 genes). The 311 and 145 values are not printed directly. The 311 is derived as 1,816 minus 1,505, and the 145 is the mobile-element count that the text implies for the human-associated group. The row totals of 1,816 and 763 are consistent with the printed 2,579 assessed ARGs. The three percentages checked are 1,816 of 2,579, which equals 70.41 percent and rounds to the printed 70; 1,505 of 1,816, which equals 82.87 percent and rounds to the printed 83; and 618 of 763, which equals 80.996 percent and rounds to the printed 81. The denominator 763 is derived, not printed.

Check chk-2 uses the contingency kernel on the mobile human-associated group, with counts 122 and 23 summing to 145. The percentages checked are 122 of 145, which equals 84.14 percent and rounds to the printed 84; 23 of 145, which equals 15.86 percent and rounds to the printed 16; and 145 of 4,050, which equals 3.58 percent and rounds to the printed 3.6 at one decimal. The denominator 145 is derived by adding the printed 122 and 23. The denominator 4,050 is printed in the text.

Denominator note. The 3.6 percent figure in the section heading is reproduced only with the 4,050-gene initial set as denominator. With the 2,579 assessed genes as denominator, the same 145 genes give 5.62 percent. The abstract describes the same quantity as human-associated, mobile genes making up "3.6% of all ARGs", which names the full 4,050-gene set as the denominator, so the printed value is consistent with the paper's own wording and is counted within chk-2.

Figure-derived values. No value in this audit was read from a figure. The Rank I to Rank IV definitions in Figure 2b and the enrichment p-values in Figure 4 were not used.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a partition of the 2,579 assessed ARGs. The first split separates 1,816 non-human-associated genes, assigned to Rank IV, from 763 human-associated genes. The 763 value is derived by subtraction. The second split separates the human-associated genes into 618 without a mobile element, assigned to Rank III, and 145 with a mobile element. The 145 genes are then divided into 122 present in ESKAPE pathogens, assigned to Rank I, and 23 not present, assigned to Rank II. The mobile-element split within Rank IV is 1,505 without and 311 with a mobile element, where 311 is derived.

The sensitivity analysis uses the rounding interval of each printed percentage. For the 70 percent figure, the printed integer covers exact values from 69.5 to 70.5 percent, and the exact value 70.41 percent lies inside this interval. For the 83 percent figure, the interval is 82.5 to 83.5 percent, and the exact value 82.87 percent lies inside. For the 81 percent figure, the interval is 80.5 to 81.5 percent, and the exact value 80.996 percent lies inside. For the 84 percent figure, the interval is 83.5 to 84.5 percent, and the exact value 84.14 percent lies inside. For the 16 percent figure, the interval is 15.5 to 16.5 percent, and the exact value 15.86 percent lies inside. For the 3.6 percent figure, the interval at one decimal is 3.55 to 3.65 percent, and the exact value 3.58 percent lies inside.

These intervals show that the printed percentages are consistent with the printed counts under the stated denominators. They do not establish which denominator the authors used beyond the 3.6 percent case, where the 4,050 denominator is the only one of the two candidates that matches.

Every value in this section is either printed in the Results text or derived by addition or subtraction of printed values, or by a division that is shown above. No value was read from a figure image.

## Falsification Checks & Alternative Explanations

The first alternative explanation is that the percentages were computed over a different subset than the one labeled, for example over the 2,579 assessed ARGs for every claim. For the 70, 83, 81, 84, and 16 percent figures, the labeled denominators reproduce the printed values, so this explanation is not supported. The 3.6 percent figure is the one case where the denominator is not stated in the heading itself and the alternative denominator of 2,579 gives 5.62 percent, which does not match. The abstract's phrase "of all ARGs" identifies the 4,050-gene denominator, so this alternative is resolved in favour of the printed value.

The second alternative explanation is that a derived count, such as the 763 human-associated genes or the 145 mobile human-associated genes, was itself computed from a different subset. The printed text makes both derived values consistent: 1,816 plus 763 equals 2,579, and 618 plus 145 equals 763, and 122 plus 23 equals 145. These sums show that the derived counts are internally consistent with the printed counts.

The third alternative explanation is that the definition of human-associated ARGs differs between Results and Methods. The quoted definition is stated in the Results text. The check cites that definition as its falsification anchor. A separate Methods definition was not located in the XML text used for this audit.

A fourth point concerns the unassessed genes. The text states that 1,471 ARGs remain unassessed. The arithmetic 4,050 minus 1,471 equals 2,579, which matches the assessed count. This consistency supports the partition used in both checks.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers two contingency checks on percentages printed in the Results text. It does not assess the framework's scoring rules, its risk-rank assignments for individual ARGs, its metagenome survey, its hospital plasmid analysis, or its Fisher exact test p-values for enrichment in Rank I and Rank II. The Fisher p-values are printed only as inequalities or in figure panels, and the cell counts behind them were not available in the text.

The contingency table in chk-1 contains two derived cells, 311 and 145, and one derived row total, 763. These values are arithmetic consequences of printed numbers, and the check verifies consistency with those printed numbers but does not recover any unprinted source data. The supplementary data files, the Structured ARG Database, and the metagenome datasets were not opened, so no counts from those sources were recomputed.

The denominator for the 3.6 percent figure is not stated in the section heading; it is taken from the abstract's wording and from the arithmetic match with 4,050. The verdict also does not assess the paper's conclusions about health risk, which depend on the framework's assumptions and on data outside the audited text.
