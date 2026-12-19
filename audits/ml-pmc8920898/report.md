# Audit Report: Systematic reconstruction of cellular trajectories across mouse embryogenesis.

- Work ID: `ml-pmc8920898`
- Track: `ml-compbio`
- DOI: `10.1038/s41588-022-01018-x`
- PMCID: `PMC8920898`
- Journal: Nature genetics

## Target Work & Canonical Source Anchors

- `pmc_pmc8920898` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8920898&retmode=xml` (SHA-256: `d751685a824f6cd714577ee8892ee290d57fa7c3200b42dfe7df23ccb9fd631b`)

The target work integrates several single-cell RNA-sequencing datasets covering mouse development from embryonic day 3.5 to 13.5 and adds newly generated profiles of somite-staged embryos at about embryonic day 8.5. From these data the authors build a directed graph of cell states, which they call TOME, and use it to nominate transcription factors and cross-species cell-type counterparts. The article states that the combined data cover 19 stages, 480 samples and 1,658,968 cells or nuclei, and that 154,313 nuclei were newly profiled. Both of those totals appear twice in the article, once in Results and once in Methods, with identical values. This audit is anchored to the open-access JATS XML deposited in PubMed Central, plus three OpenAlex metadata snapshots used to check references.

## Audited Claims & Verbatim Quotes

The article text contains no data tables and no reported test statistics with degrees of freedom, so the audit is limited to statements that can be recomputed from the text itself. Two numeric statements were selected. The first is in Results: "we found relevant references for 494 of 533 (93%) nominations". The second is in Methods: "were used to collect 12 E8.5 embryos (5 males and 7 females) at The Jackson Laboratory". Three reference-list entries were also selected because the analysis depends on them directly: reference 2 (Pijuan-Sala, the gastrulation dataset), reference 4 (Cao, the organogenesis dataset that was sequenced more deeply here) and reference 97 (Bergen and colleagues, the RNA velocity method).

## Deterministic Forensic Verification

Five kernel checks were run and all five returned a clean result. For the percentage, 494 divided by 533 is 92.68 percent, which rounds to the reported 93 percent at zero decimals; the complement is 39 nominations. For the embryo count, 5 plus 7 equals the reported 12. For each of the three references, the DOI printed in the reference list was looked up in OpenAlex. Each DOI resolved to a record whose first author surname and title match the cited entry exactly: 10.1038/s41586-019-0933-9 for Pijuan-Sala, 10.1038/s41586-019-0969-x for Cao, and 10.1038/s41587-020-0591-3 for Bergen, Lange, Peidli, Wolf and Theis.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The percentage check has some slack, so its sensitivity is worth stating. With a denominator of 533, any numerator from 494 through 498 rounds to 93 percent, so the check would not detect a miscount of up to four nominations in that direction, and a numerator of 493 would round to 92 percent. The embryo sum has no slack: any other pair of counts would not total 12. The reference checks would flag an entry only if the resolved record shared no author surname with the citation and had an unrelated title, so they detect a wrong or nonexistent DOI but not a wrong page number or year.

## Falsification Checks & Alternative Explanations

Because every check was consistent, there is no discrepancy to explain. The relevant question is whether the clean results could be an artifact of the audit. The quoted passages were extracted from the canonical XML and matched verbatim, so the numbers are those printed in the article. The percentage was tested against the rounding precision the authors used. The automated screening step also ran over the full text and reported no flagged statistics, no duplicated figure panels among the 17 figure files it scanned, and no timeline irregularities. Its retracted-reference lookup returned a service error and did not run, so the reference list was not screened for retractions.

## Limitations & Scope of Verdict

This is a narrow audit and the clean verdict should be read narrowly. It covers two arithmetic statements and three of the 115 references. It does not re-run any part of the single-cell analysis, does not examine the supplementary tables where most of the quantitative results are reported, and does not evaluate the code repositories linked from the article. The source of the 494 and 533 counts is Supplementary Table 8, which was not opened, so the audit confirms only that the printed percentage follows from the printed counts. Nothing here bears on whether the reconstructed trajectories or the nominated transcription factors are biologically correct.
