# Audit Report: Ion identity molecular networking for mass spectrometry-based metabolomics in the GNPS environment (ml-pmc8219731)

## Target Work & Canonical Source Anchors

This audit evaluates Robin Schmid, Daniel Petras, Louis-Félix Nothias, Mingxun Wang, Alexander A. Aksenov, Pieter C. Dorrestein, and 39 co-authors, "Ion identity molecular networking for mass spectrometry-based metabolomics in the GNPS environment," published in Nature Communications on June 22, 2021 (DOI: 10.1038/s41467-021-23953-9; PMCID: PMC8219731; PMID: 34158495; OpenAlex: W3174482775; CC-BY-4.0). JATS editorial metadata records submission on June 11, 2020, acceptance on April 26, 2021 (turnaround 319 days), and online publication on June 22, 2021. No JATS contrib element carries contrib-type="editor"; handling editor metadata is therefore empty.

Primary canonical source bytes were retrieved on December 25, 2026 at 10:33 PM CST (2026-12-26T04:33:00Z):

- Target JATS XML (`pmc_pmc8219731`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8219731&retmode=xml` (136,950 bytes, SHA-256 `6b5ef6dc573df256a3682c55aa1c95cb6153e1fcb172f467e7b3af35550f625e`).
- Comparator JATS XML (`pmc_pmc7987574`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7987574&retmode=xml` (103,501 bytes, SHA-256 `95aa68abb2d9b66108d5c6c5af080849a44d1de704513d2e43e3a8911c241480`), Nature Chemical Biology, DOI `10.1038/s41589-020-00724-z`, epub February 15, 2021 (70 days before acceptance of PMC8219731).
- Contextual external reference (not hashed in `sources`): bioRxiv preprint version 1, DOI `10.1101/2020.05.11.088948`, posted May 13, 2020, examined to verify editorial provenance of the spectral library entry count.

Cross-audit priority context from `priority_profile.json` links PMC8219731 through shared NIH funders (NIAID NIH HHS, NCI NIH HHS, and NIGMS NIH HHS) to 10 prior confirmed audits, including 5 audits coded `CONTINGENCY_MARGIN_IMPOSSIBILITY` (`appl-pmc7850547`, `appl-pmc9140236`, `clin-pmc13157340`, `clin-pmc6656521`, `nutr-pmc13653217`), 4 coded `UNDECLARED_SUBSET_DEPENDENCE` (`ml-pmc12725706`, `ml-pmc9249733`, `prec-pmc10954546`, `psyc-pmc8939766`), 1 coded `DECISION_P_MISMATCH` (`ml-pmc9249733`), and 1 coded `NUCLEOTIDE_REAGENT_MISMATCH` (`appl-pmc5358512`). The catalog also flags two related works (`ml-pmc6884698` and `ml-pmc9712116`); `ml-pmc6884698` (Nature Methods, 2019) shares co-authors including Aksenov and Dorrestein. In this audit, `CONTINGENCY_MARGIN_IMPOSSIBILITY` recurs as a minor 2-entry caption residual.

## Audited Claims & Verbatim Quotes

Check `chk_01_coi_omission_aksenov` anchors the Competing interests block of PMC8219731 (`/pmc-articleset/article/back/notes[4]/p`):

> M.W. is the founder of Ometa Labs LLC. A.A. is a consultant for Ometa Labs LLC. S.B. and K.D. are co-founders of Bright Giant GmbH. A.K. is an employee of Bruker Daltonics GmbH & Co. KG.. P.C.D. is on the advisory board for Sirenas and Cybele. The other authors declare no competing interests.

The comparator disclosure in PMC7987574 (`/pmc-articleset/article/back/notes[4]/p`) states:

> A.A.A. is a consultant for Ometa Labs, Clarity Genomics and co-founder of Arome Sciences Inc.

Check `chk_02_fig6_library_total_mismatch` anchors Figure 6's caption (`/pmc-articleset/article/body/sec[2]/sec[4]/p/fig/caption/p`) against the two Methods Sec19 component statements:

> The IIMN-based numbers summarize the libraries from both the 24 experimental datasets and the two NIH natural product standards datasets with a total of 2659 library entries.

> With these strict rules, a total of 538 spectral entries were extracted from all 24 datasets.

> The IIMN library creation workflow resulted in 805 and 1314 new library entries for the qTOF-MS and the Q-Exactive datasets, respectively.

Check `chk_03_methods_library_sum_clean` anchors the Methods Sec19 total line alongside the component counts quoted above:

> In total, we generated 2,657 IIMN-based new spectral library entries.

Check `chk_04_solvent_ratio_sum_clean` anchors Methods Sec9:

> For salt addition UHPLC-MS2 experiments, a mixture of 300 natural products from the NIH NCGC collection was prepared in 100 µL methanol-water-formic acid (80:19:1, Fisher Scientific, San Diego, USA)

## Deterministic Forensic Verification

All four checks ran through the repository kernel (`tools/verify_audit.py`). The summary diagram is stored locally at [mechanism.svg](diagrams/mechanism.svg).

![Audit findings mechanism diagram](diagrams/mechanism.svg)

1. `chk_01_coi_omission_aksenov` (`funding_coi`, mode `cross_paper_orcid_coi_contradiction`): Kernel verdict `UNDISCLOSED_FUNDING_OR_COI`. Shared ORCID `0000-0002-9445-2248` (Alexander A. Aksenov) appears in `<contrib contrib-type="author">` in both PMC8219731 and PMC7987574. The trailing no-competing-interest clause in PMC8219731 and the comparator sentence in PMC7987574 both matched verbatim. Full-text case-insensitive searches across the entire PMC8219731 XML returned 2 hits for `Ometa`, 0 hits for `Clarity`, and 0 hits for `Arome`.

2. `chk_02_fig6_library_total_mismatch` (`contingency`): Kernel verdict `CONTINGENCY_MARGIN_IMPOSSIBILITY`. Summing the three Methods Sec19 library components gives `538 + 805 + 1314 = 2657`, which matches both Results Sec6 (`2657 entries`) and Methods Sec19 (`2,657 IIMN-based new spectral library entries`). Figure 6 caption reports `2659`, producing `row_total_mismatch` of `+2` entries.

3. `chk_03_methods_library_sum_clean` (`contingency`): Kernel verdict `REPRODUCED_CLEAN`. All three Methods Sec19 components sum cleanly to the published prose total (`538 + 805 + 1314 = 2657`, matching `2,657` in Methods Sec19 and `2657` in Results Sec6).

4. `chk_04_solvent_ratio_sum_clean` (`contingency`): Kernel verdict `REPRODUCED_CLEAN`. The Methods Sec9 solvent mixture parts conserve the stated volume (`80 + 19 + 1 = 100`). In addition, narrative checks outside the binding-constrained kernel calls confirm Figure 2c node reduction (`43` to `4 + 15 = 19` nodes; `24 / 43 = 55.814%`, reported as `−56%`) and the two 24-dataset partitions (`16 + 8 = 24` in Results Sec5 and `21 + 2 + 1 = 24` in Methods Sec18).

## Counterfactual Mechanism & Sensitivity Analysis

For `chk_01_coi_omission_aksenov`, the publication timeline establishes overlap before final acceptance. PMC7987574 appeared online on February 15, 2021, 70 days before PMC8219731 was accepted on April 26, 2021 and 127 days before PMC8219731 was published on June 22, 2021. Public company records indicate Arome Science Inc. was founded around 2018 to provide LC-MS/MS and GC-MS metabolomics services, directly overlapping the analytical domain of PMC8219731. The kernel check reflects a partial omission: Aksenov disclosed Ometa Labs LLC in PMC8219731 rather than submitting a blank declaration, while omitting both Clarity Genomics and Arome Sciences Inc.

For completeness, later comparator papers co-authored by Pieter C. Dorrestein (`0000-0002-3003-1030`) show additional roles: PMC8926923 (received April 9, 2021, published October 14, 2021) and PMC9054664 (received March 18, 2021, published November 5, 2021) list Galileo, Enveda, and Ometa alongside Sirenas and Cybele. Because those two papers were published after PMC8219731, they are recorded strictly as contextual timeline facts and are not treated as confirmed omissions in `proof.json`.

For `chk_02_fig6_library_total_mismatch`, inspecting bioRxiv preprint `10.1101/2020.05.11.088948` (version 1, May 13, 2020) explains the 2-entry offset. In the preprint, Results and Methods both report `2,659` total entries alongside `538` experimental entries. In the published version, Results Sec6 and Methods Sec19 were updated to `2,657` (`538 + 805 + 1,314`), while the Figure 6 caption retained `2659`. The 2-entry offset (`0.075%` of total entries) has no effect on any scientific conclusion.

## Falsification Checks & Alternative Explanations

1. Partial disclosure distinction (`chk_01_coi_omission_aksenov`): We verified that `A.A.` in PMC8219731 is not literally covered by "The other authors declare no competing interests" because he already disclosed Ometa Labs LLC. That nuance is stated explicitly here and in `proof.json`. Under Nature Communications' disclosure convention, listing one consulting role does not cover separate consulting or co-founder roles at Clarity Genomics and Arome Sciences Inc., both active in early 2021. We also checked 14 other ORCID-bearing co-authors across contemporaneous 2020 to 2022 Europe PMC records and found no other omitted commercial roles prior to April 26, 2021.

2. Missing footnote or duplicate-entry explanation (`chk_02_fig6_library_total_mismatch`): We searched Figure 6's caption, Results Sec6, and Methods Sec19 for any note explaining two extra entries (such as manual additions or merged duplicates). No such explanation appears; the matching `2,659` figure in bioRxiv v1 supports a residual caption-edit discrepancy rather than a separate counting rule.

3. Non-independent partitions: The two 24-dataset prose summaries (`16 + 8` and `21 + 2 + 1`) are kept separate in our analysis so no invalid chi-square comparison is performed on overlapping datasets.

## Limitations & Scope of Verdict

This audit makes no statement about personal intent or misconduct. Its scope is limited to canonical JATS XML records and the bioRxiv preprint text. Two publisher-hosted supplementary Excel workbooks referenced by the article (`41467_2021_23953_MOESM4_ESM.xlsx` for Supplementary Data 1 and `41467_2021_23953_MOESM6_ESM.xlsx` for Source Data) returned HTTP 503 from `static-content.springer.com` during this audit window, and the Europe PMC `supplementaryFiles` archive timed out. The 26 raw MassIVE MS2 datasets and Figure 3 Welch t-test raw points were therefore not re-executed. If those Excel files become reachable later, a follow-up audit can check the underlying per-dataset rows and Welch t-tests.

The overall verdict is `FINDING_CONFIRMED` because two deterministic kernel checks confirm objective documentary discrepancies: one partial commercial competing-interest omission (`UNDISCLOSED_FUNDING_OR_COI`) and one minor 2-entry residual count mismatch (`CONTINGENCY_MARGIN_IMPOSSIBILITY`). Neither finding alters the mathematical validity of the IIMN networking algorithm or the Figure 2c and 24-dataset summary arithmetic that reproduced cleanly.

## License & AI-Assistance Disclosure

Audit documentation, structured witness JSON (`proof.json`, `source_snapshot.json`, `manifest.json`), and local SVG diagrams in this bundle are released under CC0-1.0. Any verification or reproduction code used to validate this bundle is released under Apache-2.0.

AI assistance disclosure: This audit was executed by the automated `antigravity-hourly` agent using deterministic repository scripts (`tools/verify_audit.py` and `tools/forensics/`). All quoted passages, SHA-256 checksums, ORCID links, and arithmetic checks were verified against fetched canonical XML bytes.
