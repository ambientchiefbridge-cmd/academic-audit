# Audit Report: Learning representations for image-based profiling of perturbations.

- Work ID: `ml-pmc10881515`
- Track: `ml-compbio`
- DOI: `10.1038/s41467-024-45999-1`
- PMCID: `PMC10881515`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

- `pmc_pmc10881515` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10881515&retmode=xml` (SHA-256: `7c89492cb9ccdfb725f53d26fd2a2a0a6d0f811b144abffd1827706d99f7dedb`)

The canonical source is the PMC JATS XML for this article, published in Nature Communications on 2024-02-21 (received 2022-10-11, accepted 2024-02-07 by the publisher's metadata). The XML carries four tables and six figure references. Table 1 gives training subsets of treatments, Table 2 lists the five source datasets of the combined training resource, Table 3 gives symbolic assumptions for the causal graph, and Table 4 lists CellProfiler feature groups without counts. The figure images, the Source Data file and the supplementary material were not downloaded, so values that appear only in figures are outside this audit. The cached metadata lists no editors, no trial registration numbers and no retracted references.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The audit covers the numbers printed in Table 1, Table 2, the Results text, the Fig. 4 caption and the Methods text. The quotations below are taken from the cached XML.

1. Table 1 prints three training subsets per dataset, each headed as 20% of treatments: "BBBC037 41 41 41 205 BBBC022 199 199 199 995 BBBC036 310 310 310 1,550". This is sealed as check `chk-1`.
2. The Results text states "selected 348 treatments from BBBC022 (strongest 35%), 354 from BBBC036 (strongest 23%) and 47 treatments from BBBC037 (strongest 23%)". This is sealed as check `chk-2`, with the dataset totals taken from Table 1.
3. The Fig. 4 caption states "the distribution of the 8.3 million single cells in this combined dataset". The Methods state "In total the dataset contains 490 classes (488 for treatments and 2 for negative controls), 8,423,455 individual single-cells (47% treatment and 53% control cells)". These two values are compared below and are not sealed.
4. The Results state "resulting in 488 treatments in total", and Table 2 lists plate counts of 136, 16, 55, 20 and 5.
5. The Results give relative gains of 7%, 8% and 23% (mean average precision) and 6%, 7% and 30% (Folds of Enrichment) over CellProfiler features. The abstract states an improvement "up to 30%". The gains are printed in the text, but the underlying values are plotted only in Fig. 5A.

## Deterministic Forensic Verification

Rows run: twelve percentage cells, in two contingency checks. Rows sealed: two. Rows failing among the sealed checks: none. Both sealed checks reproduce.

- `chk-1` (Table 1, nine cells). Each subset count divided by its All-column total gives exactly 20.00% in every case: 41/205, 199/995 and 310/1,550. The printed 20 at zero decimals has a rounding interval of [19.5, 20.5), and all nine cells sit at the exact value 20.0, which is inside it. Printed, derived: the counts and totals are printed; the percentages are derived.
- `chk-2` (Results text, three cells). 348/995 = 34.97% (printed 35, interval [34.5, 35.5)); 354/1,550 = 22.84% (printed 23, interval [22.5, 23.5)); 47/205 = 22.93% (printed 23, interval [22.5, 23.5)). All three reproduce. The denominators 995, 1,550 and 205 are the All-column totals of Table 1 and match the Treatments column of Table 2.

Sibling-split check: every Table 1 row was run in all three subset columns and each reproduces, so no sibling failure exists in this table.

Count sums that match printed totals, recorded but not treated as checks: plate counts 136 + 16 + 55 + 20 + 5 = 232, which matches the Fig. 4 caption; 488 treatments + 2 controls = 490 classes, which matches the Methods; 0.2 x 205 = 41, 0.2 x 995 = 199 and 0.2 x 1,550 = 310, which match Table 1; 672 features x 5 channels = 3,360, which matches the Methods; and bag bounds of 4/16 = 25% and 12/16 = 75%.

Discrepancy seen and not sealed. The Fig. 4 caption gives 8.3 million single cells, while the Methods give 8,423,455. The Methods value is 8.423455 million (derived). A printed value of 8.3 at one decimal has a rounding interval of [8.25, 8.35) million, and the Methods value lies 0.073 million above its upper edge (derived: 8,423,455 minus 8,350,000 equals 73,455 cells). On the matched-value comparison the gap is 0.123455 million against a combined tolerance of 0.0500005 million, so the two printed values do not reconcile. The check was not sealed because the binding must match a literal token to the stored value, and "8,423,455" cannot be bound to 8.423455 without a unit conversion. This is recorded for review rather than sealed.

Not testable from the printed numbers, listed without a result:
- The 488-treatment total. The text gives 348, 354 and 47 selected treatments from three datasets, a total of 749 before overlap, plus 7 compounds and 32 gene perturbations, but the overlap between sources is not printed (the Venn diagrams in Fig. 4 were not retrieved).
- The 47% treatment and 53% control shares of single cells. No count is printed for either group, so no kernel check applies.
- The "about 50%" average improvement from batch correction, which appears only in Fig. 6B.
- The "approximately 60% of cells" per well in the training split, which is an approximation.

## Counterfactual Mechanism & Sensitivity Analysis

Sensitivity of the sealed percentages. Each printed percentage fixes a set of integer counts that would reproduce it (derived from the rounding intervals). For the Table 1 subsets, a count of 40 to 42 out of 205, 195 to 203 out of 995 and 303 to 317 out of 1,550 reproduces 20%. The printed counts 41, 199 and 310 lie inside those ranges. For the Results text, 344 to 353 out of 995 reproduces 35%; 349 to 364 out of 1,550 reproduces 23%; and 47 or 48 out of 205 reproduces 23%. The printed counts 348, 354 and 47 all lie inside these ranges. A count outside them would be flagged under the kernel's half-unit tolerance at zero decimals, which is 0.5 percentage points.

Sensitivity of the single-cell total. A printed "8.3 million" at one decimal reproduces only if the true total is between 8,250,000 and 8,350,000 cells. The Methods value of 8,423,455 is outside that range by 73,455 cells. A different reading would require the caption to describe a subset of the cells that the paper does not state. Benign rounding alternatives do not close the gap: truncating 8.42 gives 8.4, not 8.3, and rounding to one decimal gives 8.4.

The counterfactual for the unsealed value is therefore a caption total of about 8.4 million, which is what the Methods count implies at one decimal. The caption does not say which figure is intended.

## Falsification Checks & Alternative Explanations

For `chk-1`, the printed "20%" could refer to a denominator other than the All column. The paper prints no other denominator for these subsets, and all nine cells reproduce on the All column, so no alternative is needed to explain the pass. The subsets are selected by percentile of the phenotypic-effect distribution (Methods, treatment strength), which the paper describes; the percentile method does not change the counts printed.

For `chk-2`, the percentages could in principle be taken over treatments remaining after filtering. The paper does not state a filtered denominator, and the printed totals reproduce all three percentages, so no alternative is needed for the pass. The shared-treatment overlap described in the Results affects the combined total, not the per-dataset percentages.

For the unsealed 8.3 million comparison, benign alternatives the paper does not rule out include a caption that refers to a filtered or earlier cell set, a different unit of counting, or a typographical error. The printed text does not distinguish among these. The paper also does not state the figure's inclusion criteria. Because the discrepancy is outside the rounding interval under every conventional rounding rule, it survives the benign-rounding rerun.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN is limited to the two sealed checks, which together cover twelve printed percentage cells. It is not an assessment of the model, its training procedure, or the headline accuracy gains, which are plotted only in Fig. 5A and were not retrieved. The batch-correction results (Fig. 6B), the supplementary figures and notes, and the code repositories listed in the cached metadata were not downloaded.

The unsealed 8.3 million versus 8,423,455 discrepancy is a deterministic mismatch between two printed values. It is recorded here and in the examination inventory with both values and the reason it is not sealed. The Results and abstract statements that rely on the 30% and 7% to 23% gains are not affected by this value as printed. The count of sealed checks is two, and the verdict should be read with that number in view.
