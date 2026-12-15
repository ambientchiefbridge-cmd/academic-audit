# Audit Report: Whole-genome sequencing as an investigational device for return of hereditary disease risk and pharmacogenomic results as part of the All of Us Research Program.

- Work ID: `appl-pmc8962531`
- Track: `applied-econ`
- DOI: `10.1186/s13073-022-01031-z`
- PMCID: `PMC8962531`
- Journal: Genome medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc8962531` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8962531&retmode=xml` (SHA-256: `e48ff5dc430b95519f753228adcbae717b145ff876fd05c1a0598c72e0b75a38`)

The target is a 2022 Genome Medicine article reporting an investigational device exemption (IDE) validation of whole-genome sequencing (WGS) for return of hereditary disease risk and pharmacogenomic results in the All of Us Research Program. The canonical source is the PMC JATS XML identified above. The article contains three tables. Table 1 lists specimen counts by study cohort. Table 2 reports positive percent agreement (PPA) and negative percent agreement (NPA) of WGS calls against a comparator, by variant class and genomic context. Table 3 lists allele-level call concordance for pharmacogenomic genes. This audit covers Table 2 only. Table 1 and Table 3 were not recomputed in this bundle. The precheck counted two supplementary files and two figures; neither was opened for this audit.

The bundle track in the scaffold reads `applied-econ`, which does not match the subject of the article. The track value was left as scaffolded because track assignment is made by the routing step, not by this audit.

## Audited Claims & Verbatim Quotes

The methods state how the agreement statistics are defined: "the positive and negative percent agreement (PPA and NPA, respectively) of the device calls compared to a high-quality comparator assay". The Table 2 footnote defines the same statistics and reads, in part, "The impact on overall performance measures is small." Footnote c of Table 2 reads, in part, "additional review indicated that this number should in fact be a total of 21 panel positive, but WGS negative variants distributed across the various subcategories (some". The methods also state that "Confidence intervals were calculated using the normal distribution (i.e., mean ± 1.96 (standard deviation/square root of n ) where n is the number of samples)."

The All compiled row of Table 2 prints the counts 76, 201, 29,475 and 45,847,148 with PPA 99.74% and NPA 100%. The columns are labeled Panel+/WGS-, Panel-/WGS+, Panel+/WGS+ and Panel-/WGS-. The Heterozygous variants only row prints 75, 147, 18,295 and 45,858,382. The Homozygous variants only row prints 1, 83, 11,180 and 45,865,561.

## Deterministic Forensic Verification

Thirteen rows of Table 2 were run: the All compiled row and twelve variant-class rows. For each row, PPA was derived as Panel+/WGS+ divided by (Panel+/WGS+ plus Panel+/WGS-), and NPA as Panel-/WGS- divided by (Panel-/WGS- plus Panel-/WGS+). The printed PPA values reproduce to two decimals in twelve of the thirteen rows. The exception is Insertions only, where the derived PPA is 96.1538 and the printed value is 96.20. That is a difference of 0.046 points, which is below the 0.2-point threshold for discrepancies this audit records, so it is listed as an uncounted discrepancy. NPA prints as 100% in every row, and each derived NPA rounds to 100 at zero decimals. The printed 95% confidence intervals were not recomputed, because the methods give n as the number of samples and do not give a per-row n for the variant-level counts.

Three contingency checks were sealed, all REPRODUCED_CLEAN and all substantive. chk-2 reproduces the All compiled PPA: 29,475 divided by 29,551 is 99.7428, which rounds to the printed 99.74. chk-1 reproduces the PPA of seven variant-class rows: SNVs 99.920 (printed 99.92), deletions 94.241 (94.24), segmental duplications 99.437 (99.44), known pseudogenes 99.170 (99.17), low mappability 98.344 (98.34), low complexity 97.551 (97.55) and low GC 97.044 (97.04). chk-3 reproduces the zygosity rows: heterozygous 99.592 (99.59) and homozygous 99.991 (99.99). The P/LP and high GC rows print 100% with zero discordant counts and were not sealed because they test nothing. Insertions only is the uncounted row described above.

Column conservation across subcategories was run for every sibling split and does not hold in the Panel-/WGS+ column. Zygosity: het plus hom gives 147 + 83 = 230 against the printed 201. Variant type: SNVs, insertions and deletions give 6 + 8 + 12 = 26 against 201. The Panel+/WGS+ column reconciles under both splits (18,295 + 11,180 = 29,475, and 28,710 + 225 + 540 = 29,475). The Panel+/WGS- column reconciles under zygosity (75 + 1 = 76) but not under variant type (23 + 9 + 33 = 65). Because one split exceeds the total and the other falls far short, the subcategory rows do not form a stated partition of the Panel-/WGS+ column, and footnote c discloses that variants were misannotated across subcategories. A drafted finding on the het plus hom sum was therefore withdrawn at review and is recorded as an uncounted discrepancy.

Sensitivity to the footnote c correction was derived. Footnote c states that the Panel+/WGS- count should be 21 rather than 76. With 21 in place of 76, the derived PPA would be 99.9288, or 99.93 at two decimals, which differs from the printed 99.74 by about 0.19 points. Holding the printed 29,475 positives fixed, the printed 99.74 is consistent with a Panel+/WGS- count between 75.35 and 78.32. The count 76 falls in that interval and the count 21 does not. The footnote discloses that the table was not updated, so this is a disclosed discrepancy and is not counted as a finding. The paper's statement that the impact is small is consistent with the 0.19-point difference computed here.

Each Table 2 value above is a printed table value. The PPA and NPA values are derived from printed counts. The 29 count gap is derived from printed counts. No value was read from a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the column relation that does not close. The het and hom counts for the Panel-/WGS+ column sum to 230 and the SNV, insertion and deletion counts sum to 26, while the All compiled row prints 201. Because PPA uses the Panel+/WGS- and Panel+/WGS+ cells, and NPA is 100 at the printed precision whether this column is 26, 201 or 230, the printed agreement percentages do not depend on it.

The printed PPA of 99.74 is consistent with a Panel+/WGS- count between 75.35 and 78.32 for the 29,475 positive cell (derived). Under the kernel tolerance a PPA row flags only when derived and printed values differ by more than 2 half-units, that is 0.01 point at two decimals; the insertion row differs by 0.046 point and would be flagged on that rule, but the miss is under the 0.2-point threshold for counted discrepancies.

## Falsification Checks & Alternative Explanations

Alternative explanations for the Panel-/WGS+ column were considered. A transcription error in the All compiled cell would explain one split but not both, since the zygosity split sums to 230 and the variant-type split to 26. Multi-allelic sites counted in both zygosity rows, or WGS-positive variants not assigned to SNV, insertion or deletion, would each produce the observed sums; the paper does not describe either rule. Footnote c states that variants were misannotated across subcategories in the original tables. With these unresolved explanations, the column sums are not a deterministic defect and are not counted.

The footnote c correction was also checked against an alternative denominator. Changing the Panel+/WGS- count from 76 to 21 changes the derived PPA by about 0.19 points, and the paper discloses that the table was not updated. The discrepancy is disclosed by the paper and is listed above as uncounted.

The insertion PPA difference of 0.046 points was checked. It is below the 0.2-point threshold and is listed as uncounted.

## Limitations & Scope of Verdict

This audit recomputes Table 2 from its printed counts and checks one column-total relation across the het and hom rows. Table 1 and Table 3 were not recomputed. The two supplementary files and the two figures were not opened, so the verdict does not address them. Confidence intervals were not recomputed, because the per-row sample counts needed for the stated normal-approximation method are not printed. The agreement statistics are measured against a comparator assay rather than a ground-truth assay, and this audit does not evaluate the comparator. The verdict is REPRODUCED_CLEAN on three PPA reconciliations. It does not assert which subcategory cell is in error, and it does not assess the device's clinical performance.
