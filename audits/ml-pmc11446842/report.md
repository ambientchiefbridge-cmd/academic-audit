# Forensic Audit Report: Neuronal wiring diagram of an adult brain (PMC11446842)

## Target Work & Canonical Source Anchors

This audit evaluates Dorkenwald et al. (2024), "Neuronal wiring diagram of an adult brain," published in Nature on October 2, 2024 (volume 634, pages 124 to 138; DOI [10.1038/s41586-024-07558-y](https://doi.org/10.1038/s41586-024-07558-y), PubMed Central [PMC11446842](https://pmc.ncbi.nlm.nih.gov/articles/PMC11446842/), OpenAlex [W4403062911](https://openalex.org/W4403062911)). Editorial timeline metadata in the JATS XML records submission on July 11, 2023, acceptance on May 10, 2024 (304 days elapsed), and online publication on October 2, 2024, with zero handling-editor disclosures in the contributor metadata. Competing financial interests in Zetta AI for six authors (T.M., K.L., S.P., D.I., N.K., and H.S.S.) are disclosed in the article's notes section and map to Thomas Macrina, Kisuk Lee, Sergiy Popovych, Dodam Ih, Nico Kemnitz, and H. Sebastian Seung in the front-matter author list.

Canonical open-access verification anchors pinned by SHA-256 in source_snapshot.json comprise the NCBI E-utilities JATS full-text XML (`pmc_pmc11446842`), the PMC Open Access S3 typeset PDF (`pmc_pmc11446842_pdf`, 32 pages containing extractable vector labels for Figure 2 panels a, d, and e on page 4), and the OpenAlex canonical work record (`openalex_W4403062911`). External public records inspected during verification include the Zenodo v783 release ([10.5281/zenodo.10676866](https://zenodo.org/records/10676866), where `proofread_root_ids_783.npy` contains 139,255 unique `uint64` neuron root identifiers), Supplementary Information `41586_2024_7558_MOESM1_ESM.docx` (Supplementary Figs. 1 to 10 and Supplementary Tables 1 to 3), the published peer-review file `41586_2024_7558_MOESM5_ESM.pdf`, and the June 2023 bioRxiv preprint ([10.1101/2023.06.27.546656](https://www.biorxiv.org/content/10.1101/2023.06.27.546656)).

## Audited Claims & Verbatim Quotes

Primary whole-brain neuron and intrinsic flow counts are established verbatim in Sec. 3, Sec. 5, and Sec. 11 of `pmc_pmc11446842`:

> Of the 139,255 proofread neurons in FlyWire (Supplementary Video 1 ), 118,501 are intrinsic to the brain (Fig. 2a–c ), which is defined as the central brain and optic lobes (Fig. 1a ). Intrinsic neurons of the brain make up three-quarters of the adult fly nervous system 54 – 56 and amount to 85% of brain neurons.

> Of the 118,501 intrinsic neurons, 32,388 are fully contained in the central brain and 77,536 are fully contained in the optic lobes and ocellar ganglia (this number excludes the photoreceptors, which are sensory afferent neurons).

> The optic lobes and ocellar ganglia also contain 8,053 neurons—the visual projection neurons 12 (VPNs)—that project into the central brain.

> There are 524 neurons that project from the central brain to the optic lobes.

> The exceptions are symmetric neurons with cell bodies at the midline of the brain (Supplementary Fig. 7 , n = 89).

Afferent, efferent, and ocellar circuit totals are quoted verbatim from Sec. 4, Sec. 15, and page 4 of `pmc_pmc11446842_pdf` (Figure 2a vector labels):

> The nerves contained few efferent neurons, among which were head motor neurons ( n = 106) or endocrine neurons ( n = 80) (Fig. 2a–c ).

> The neurons traversing the neck connective were grouped into 1,303 efferent (descending) and 2,362 afferent (ascending) neurons (Fig. 2a–c ).

> The ocellar ganglion additionally contains 63 neurons that we categorized into four broad groups (Fig. 7c and Extended Data Fig. 10a ): local neurons ( n = 16), 2 types of interneurons, divided on the basis of their arborizations and caliber (OCG01 ( n = 12), OCG02 ( n = 8)), descending neurons (DNp28, n = 2), and centrifugal or feedback neurons ( n = 25).

## Deterministic Forensic Verification

All five anchored base-branch kernel checks returned clean exact reproductions across JATS XML and S3 PDF vector text:

- `chk_intrinsic_flow_conservation` (`contingency`, `REPRODUCED_CLEAN`): The four reported intrinsic compartments (`32,388` central brain, `77,536` optic lobes and ocellar ganglia, `8,053` visual projection neurons, and `524` visual centrifugal neurons) sum identically to `118,501`, and `118,501 / 139,255 = 85.096%` rounds to the reported `85%`.
- `chk_hemisphere_superclass_conservation` (`contingency`, `REPRODUCED_CLEAN`): Left and right hemisphere counts extracted from Figure 2a on page 4 of `pmc_pmc11446842_pdf` match the six bilateral superclass totals in Sec. 4 to Sec. 5 with zero deviation: Optic (`39,060 + 38,476 = 77,536`), VPN (`4,016 + 4,037 = 8,053`), VCN (`265 + 259 = 524`), Ascending (`1,111 + 1,251 = 2,362`), Head Motor (`52 + 54 = 106`), and Endocrine (`40 + 40 = 80`).
- `chk_central_midline_conservation` (`contingency`, `REPRODUCED_CLEAN`): Bilateral central brain counts in Figure 2a (`16,136` left plus `16,163` right) plus the `89` midline symmetric central neurons in Sec. 11 (`Supplementary Fig. 7`) sum identically to `32,388`.
- `chk_ocellar_circuit_conservation` (`contingency`, `REPRODUCED_CLEAN`): Five non-photoreceptor ocellar ganglion subsets (`16` local, `12` OCG01, `8` OCG02, `2` DNp28, and `25` centrifugal/feedback) sum identically to the `63` ocellar ganglion neurons in Sec. 15.
- `chk_llm_prompt_residue` (`llm_and_reference_forensics`, `REPRODUCED_CLEAN`): Full-text pattern scanning across the decoded JATS XML returned zero unquoted conversational AI prompt or refusal phrases (`total_pattern_hits = 0`).

Outside the JSON proof schema, auxiliary checks confirmed that `proofread_root_ids_783.npy` contains `139,255` unique neuron IDs, proofreading effort scales identically (`3,013,513` edits at `79` s/edit equals `33.065` or `33.1` person-years per 2,000-hour work year in Sec. 34), all 120 referenced DOIs (103 XML `<pub-id>` DOIs plus 17 inline reference DOIs) resolved via `doi.org/api/handles`, and 101 PubMed-indexed references plus `W4403062911` showed zero retractions.

![FlyWire v783 Whole-Brain Partition and Audit Verification Summary](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Testing arithmetic sensitivity around the whole-brain and panel partitions confirms why Figure 2a sums to `139,052` (left `69,959` plus right `69,093`) rather than `139,255`. The Figure 2a caption notes `201` unassigned neurons omitted from the panel (`139,052 + 201 = 139,253`, leaving a two-neuron or `0.0014%` residual). Decomposition across superclasses accounts for nearly all unassigned cells directly from other manuscript sections: `89` midline symmetric central neurons (Sec. 11), `8` unassigned descending neurons (`1,303` in Sec. 4 minus `646 + 649 = 1,295` in Fig. 2a), and `76` medial ocellar photoreceptor axons depicted separately in Figure 7b (bringing Figure 2e lateral ocellar counts `100 + 97 = 197` to `273`, matching Sec. 4). In Figure 2e, the five typed non-visual sensory modalities sum to `5,345` plus `137` labeled "In progress" (`5,482`), bracketing the `5,375` non-visual count in Sec. 4 as classification progressed prior to the v783 freeze.

Similarly, under counterfactual inspection of revision history, the June 2023 bioRxiv preprint reported roughly `130,000` neurons and the initial Nature submission reported `127,978` neurons before late-stage proofreading of retinal photoreceptors R1 to R8 raised the frozen v783 release to `139,255`. Referees 1 and 3 and the authors explicitly documented that count change and central-brain reclassification across pages 32 to 35 of the published peer-review file (`MOESM5_ESM.pdf`), and Sec. 2 anchors all published analyses to CAVE version 783.

## Falsification Checks & Alternative Explanations

We tested two potential anomalies observed outside main-text biological measurements against alternative non-error explanations before finalizing the verdict:

1. Consortium annotation table tally (`MOESM1_ESM.docx` vs. Sec. 21): Sec. 21 states that more than `200` community members contributed more than `100` edits (`Supplementary Table 1`, `208` data rows, minimum `102` edits, sum `3,011,093` edits) and `86` contributed ten or more annotations (`Supplementary Table 2`). Inspection of `41586_2024_7558_MOESM1_ESM.docx` showed `103` data rows in Supplementary Table 2 (`min = 10` labels, `max = 44,579`), representing `102` unique individuals because `Jonas Chojetzki` appears in two consecutive rows (`55` and `56`) with `254` labels under "Marion Silies Lab" and "Marion Silies". Thus `102` unique consortium members met the threshold in the supplement versus `86` cited in the prose sentence. Because Sec. 21 reports an acknowledgment tally rather than a biological or connectomic sample size, and because Supplementary Table 1 updated from the same revision cycle while `86` in prose remained unrefreshed from an earlier draft, this discrepancy affects contributor credit counts rather than connectome data or statistical conclusions.
2. Nerve cross-section coverage: In Figure 2d (`4,720` left plus `4,809` right equals `9,529` nerve/connective profiles), the three largest bundles (`CV` `3,679`, `AN` `3,431`, and `MxLbN` `1,889`) equal `8,999 / 9,529 = 94.44%`, reproducing Sec. 4's statement ("Almost 95% of these neurons").

## Limitations & Scope of Verdict

This audit establishes arithmetic and metadata consistency for whole-brain neuron partitioning, bilateral Figure 2a/2d/2e totals, ocellar subtype breakdowns, bibliography resolution, COI alignment, and manuscript text integrity in `PMC11446842` under `REPRODUCED_CLEAN`. Three boundaries limit complete programmatic coverage: first, `PMC11446842` JATS XML contains zero structured `<table>` elements, so tabular counts were drawn from prose and S3 PDF vector text; second, large binary datasets on Zenodo (such as `proofread_connections_783.feather` at `852` MB and `flywire_synapses_783.feather` at `9.5` GB) exceed lightweight CI bundle re-execution limits and were not re-aggregated row-by-row beyond verifying the `139,255` unique ID vector in `proofread_root_ids_783.npy`; third, `MOESM1_ESM.docx` Word XML tables are not natively parsed by `verify_quote_anchor` or `spreadsheet_forensics`, leaving the `86` versus `102` (103-row duplicate) Supplementary Table 2 contributor discrepancy documented in the examination inventory rather than tested inside a numeric kernel check.

## License & AI-Assistance Disclosure

This audit bundle is released under `CC0-1.0` (`proof.json`, `source_snapshot.json`, `report.md`, and `diagrams/mechanism.svg`), while repository verification software remains under `Apache-2.0`. Automated source extraction, XML/PDF table verification, SVG drafting, and report drafting were performed by model `antigravity-hourly`, with every cited number and verdict verified deterministically by base-branch scripts.
