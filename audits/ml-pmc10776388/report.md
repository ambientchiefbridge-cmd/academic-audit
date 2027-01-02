# Audit Report: AlphaFold predictions are valuable hypotheses and accelerate but do not replace experimental structure determination.

- Work ID: `ml-pmc10776388`
- Track: `ml-compbio`
- DOI: `10.1038/s41592-023-02087-4`
- PMCID: `PMC10776388`
- Journal: Nature methods

## Target Work & Canonical Source Anchors

- `pmc_pmc10776388` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10776388&retmode=xml` (SHA-256: `77b458011163e367603f3cecb5e6f29131229c62302561edb3ee9d10c9b22d37`)

The target article compares AlphaFold predictions with experimental evidence. Its analysis uses 102 crystallographic electron density maps, each determined without reference to deposited models, together with the corresponding deposited models. A further 215 structures from an earlier redetermination set are used for the distortion analysis. Residues are grouped into four pLDDT confidence bins (above 90, 80 to 90, 70 to 80, and under 70). The article reports a median prediction error and the percentage of C alpha atoms whose error exceeds 2 Å for each bin. These values are printed in Table 1 and repeated in the results text and the discussion.

The canonical source is the PMC JATS XML listed above. It was parsed from the cached copy. The supplementary information, the source data files and the deposited coordinate files were not retrieved for this audit, so nothing in this report depends on them. The automated screen found one table, four figures, no retraction notices and no expression of concern. The screen found no statistical tests to recompute: no p values, t, F, chi-square or confidence intervals on the table values.

## Audited Claims & Verbatim Quotes

The results text states the error percentages by bin and cites Table 1:

> For the structures analyzed here, about 10% of C α atoms with pLDDT over 90 are found to be in error by over 2 Å, along with 22% of those with pLDDT between 80 and 90, 33% of those between 70 and 80, and 77% of those with pLDDT under 70 (Table 1 ).

The same paragraph group reports the median errors by bin:

> The median prediction error for high-confidence (pLDDT > 90) residues was 0.6 Å, while for residues with pLDDT between 80 and 90 it was 1.1 Å, and for those between 70 and 80 it was 1.5 Å (Table 1 ).

The table that both passages cite reads, in the source:

> Table 1 Median prediction error and percentage with prediction error over 2 Å by AlphaFold confidence. AlphaFold confidence (pLDDT); Median prediction error (Å); Percentage with error over 2 Å. >90: 0.6, 10. 80-90: 1.1, 22. 70-80: 1.5, 33. <70: 3.5, 77.

The method for these values is stated in the Methods as follows. The authors superimposed each prediction on its deposited model, determined the distance between the C alpha atoms, and recorded the pLDDT of each atom. The discussion repeats the values for the highest-confidence bin: a median coordinate difference of 0.6 Å, and about 10% of residues with very high confidence differing by more than 2 Å.

## Deterministic Forensic Verification

Seven rows were run and sealed as matched text-against-table comparisons, and all seven passed. Four rows compare the percentages of atoms with error over 2 Å (10, 22, 33 and 77 percent). Three rows compare the median errors (0.6, 1.1 and 1.5 Å). An eighth check recomputes a percentage from its counts: 53 of 733 named residues is 7.23%, which rounds to the printed 7%. In each of the seven matched rows the text value and the Table 1 value are equal, so the gap is 0. The tolerance for a matched pair is the sum of two half-units of the printed precision: 1.0 for whole percentages and 0.1 for values printed to one decimal place. Every gap is below its tolerance.

Hand recomputations were also performed where the printed numbers allow them. These are not sealed, because no verifier could bind them to a printed source value. The text says that one third of side chains with at least 1.5 Å difference account for 7% overall; one third of 20% is 6.7%, which rounds to 7%. The bin shares given in the text (86%, 10%, 2% and 2%) add to 100%. These hand checks are consistent with the printed values. They are recorded here for transparency and sit outside the sealed checks.

Values in the text that depend on figures or on unprinted counts were not recomputed. These include the map-model correlations (mean 0.56 for predictions and 0.86 for deposited models, and 0.67 after morphing), the side-chain percentages of 6% and 2% for the crystal comparison, and the 5% figure for matched pairs in different space groups. Each of these needs per-residue or per-structure data that the article does not print. The 0.76 correlation between pLDDT and LDDT is cited from the DeepMind paper and was not tested here.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the comparison structure. The text value and the table value are read from different locations, the two values must agree within the tolerance for their printed precision, and the check passes if they do.

For the percentages, a printed Table 1 value of 11 or 9 in place of 10 would have been exactly 1.0 from the text value and would still pass. A printed value of 12 or 8 would differ by 2.0 and would have produced a mismatch. For the medians, the tolerance is 0.1 Å. A printed table value of 0.7 or 0.5 in place of 0.6 would still pass, while 0.8 or 0.4 would not. For the 1.1 and 1.5 bins the same tolerance applies: a table value of 1.0 or 1.2 for the 1.1 bin, or 1.4 or 1.6 for the 1.5 bin, would pass, while 0.9 or 1.3 for the 1.1 bin, or 1.3 or 1.7 for the 1.5 bin, would fail.

The sensitivity of the verdict to the half-unit convention is small here, because every value matches exactly. The verdict would change only if a printed table value differed from its text value by more than the stated tolerance. No such difference was found.

## Falsification Checks & Alternative Explanations

The main alternative explanation is that the text and Table 1 describe different residue sets. The text says the percentages refer to the structures analyzed in the article, and Table 1 does not name a population. Both sides of each row were therefore given the same population, and the table itself does not state one. If Table 1 had been computed on a different subset, an exact match across all seven values would be unlikely, so the matches are not explained by that alternative.

A second alternative is that the text values were copied from an earlier version of the table. The article gives no version history, so this cannot be excluded from the printed material alone. The discussion repeats the 10% value and the 0.6 Å value, which supports the same numbers being used in more than one place.

A third alternative is that the percentages are shares of residues rather than shares of atoms. The text says C alpha atoms in the percentage sentence and residues in the discussion. The sealed rows use the text's own wording for the endpoint, so this does not change the match. The discussion's residue-based figure of about 10% is consistent with the table.

No kernel check could test the percentages against residue counts, because the counts per bin are not printed. For that reason the Table 1 part of the verdict rests on agreement between printed values, not on an independent recomputation from counts.

## Limitations & Scope of Verdict

This verdict is REPRODUCED_CLEAN, and it is thin. Seven of the eight checks are text-against-table matches, and only the named-residue percentage is recomputed from counts. The residue counts per pLDDT bin that a fuller recomputation would need are not printed. The verdict should be read with that limit in mind. Seven of the eight sealed checks are text-against-table comparisons, which show that two printed numbers agree and do not show that either is correct. The article does not print the residue counts per pLDDT bin, so the percentages in Table 1 cannot be recomputed from counts. The median values cannot be recomputed from the deposited coordinates here, because those files were not retrieved.

The scope is the printed text and Table 1 in the cached JATS XML. Figures 1 to 4 were not digitized, and no value read from a figure is used. The supplementary information and the source data were not retrieved. The one-third of 20% figure (6.7%) is consistent with the printed 7% and is reported here without a sealed check.

The verdict covers the eight sealed checks only. It does not cover the map-model correlation values, the crystal-contact percentages, the distortion statistics or the comparison with the AlphaFold database, all of which depend on data the article does not print. Nothing in this report asserts an error in the article.
