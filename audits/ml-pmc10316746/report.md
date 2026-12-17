# Audit Report: Epigenetic plasticity cooperates with cell-cell interactions to direct pancreatic tumorigenesis.

- Work ID: `ml-pmc10316746`
- Track: `ml-compbio`
- DOI: `10.1126/science.add5327`
- PMCID: `PMC10316746`
- Journal: Science (New York, N.Y.)

## Target Work & Canonical Source Anchors

- `pmc_pmc10316746` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10316746&retmode=xml` (SHA-256: `c02bbaf2316eb3ccbfc3099e0b765cd163f2a801b5fe259c6400be43405d6802`)

The target work profiles mouse pancreatic epithelial cells by single-cell RNA and chromatin accessibility sequencing across normal, regenerating, premalignant and malignant stages. It defines a measure of epigenetic plasticity, introduces an algorithm named Calligraphy for inferring cell-cell communication from receptor and ligand co-expression modules, and tests a predicted IL-33 feedback loop in a genetically engineered mouse model. The article body in PubMed Central contains no data tables; quantitative results appear in six figures and ten supplementary files. This audit is anchored to the open-access JATS XML, plus two OpenAlex metadata snapshots used to check references.

## Audited Claims & Verbatim Quotes

Few statements in the article text can be recomputed from the text alone. The one that can is in the cell-cell communication results: "Whereas CellphoneDB (50) predicts a highly dense network of 720 out of 729 (98.8%) of possible interactions". Two reference-list entries tied to specific statements were also selected: reference 50, cited for the CellPhoneDB method in that same sentence, and reference 49, cited for the association of Csf2, Cxcl1 and Cxcr2 with malignant progression.

The article's main statistical statement, "plasticity increases significantly (p value = 0.006; one-tailed t-test, t = 2.5511)", was examined but is listed in the examination inventory as untested, because the degrees of freedom are not printed.

## Deterministic Forensic Verification

Three kernel checks were run and all three returned a clean result. For the percentage, 720 divided by 729 is 98.77 percent, which rounds to the printed 98.8 percent at one decimal; the complement is 9 interactions. The denominator of 729 equals 27 squared, which fits the article's description of pairwise combinations of cell-states. For each reference, the DOI printed in the reference list was looked up in OpenAlex. DOI 10.1038/s41596-020-0292-x resolved to the CellPhoneDB paper by Efremova, Vento-Tormo, Teichmann and Vento-Tormo, and DOI 10.1016/j.ccr.2012.04.024 resolved to the 2012 Cancer Cell paper by Pylayeva-Gupta and colleagues, each with the cited title.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The percentage check is tight. With a denominator of 729 and one printed decimal, only a numerator of 720 rounds to 98.8 percent: 719 gives 98.6 and 721 gives 98.9. A miscount of a single interaction would therefore have been detected. The reference checks would flag an entry only if the resolved record shared no author surname with the citation and had an unrelated title, so they detect a wrong or nonexistent DOI but not an incorrect page range or year.

For the t-test, a one-tailed p-value for t = 2.5511 is 0.0095 at 20 degrees of freedom, 0.0067 at 60, 0.0061 at 100 and 0.0054 in the large-sample limit. The printed 0.006 is therefore compatible with the statistic for roughly 100 or more degrees of freedom and not for small samples. Since the comparison is between populations of single cells, large degrees of freedom are plausible, but the article text does not state them.

## Falsification Checks & Alternative Explanations

All sealed checks were consistent, so there is no discrepancy to explain. The quoted passages were extracted from the canonical XML and matched verbatim. The percentage was tested at the precision the authors printed. The automated screening step ran over the full text and reported no flagged statistics, no duplicated panels among the figure files it scanned, and no assistant-style text residue. Its retracted-reference lookup returned a service error and did not run, so the reference list was not screened for retractions.

## Limitations & Scope of Verdict

This is a narrow audit and the clean verdict should be read narrowly. It covers one percentage and two of the 100 references. It does not re-run any part of the single-cell analysis, does not evaluate the Calligraphy algorithm or its code repository, and does not examine the supplementary tables, which hold most of the quantitative results. Several other percentages in the text (5.6, 45, 72 and 99 percent) are printed without the counts behind them and could not be recomputed. Nothing here bears on whether the reported cell-states, the plasticity measure or the IL-33 loop are biologically correct.
