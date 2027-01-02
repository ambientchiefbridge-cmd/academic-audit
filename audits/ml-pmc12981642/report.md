# Audit Report: Information extraction from clinical notes: are we ready to switch to large language models?

- Work ID: `ml-pmc12981642`
- Track: `ml-compbio`
- DOI: `10.1093/jamia/ocaf213`
- PMCID: `PMC12981642`
- Journal: Journal of the American Medical Informatics Association (JAMIA), 2026

## Target Work & Canonical Source Anchors

The audited article compares instruction-tuned LLaMA-2 and LLaMA-3 models with fine-tuned BERT models for clinical named-entity recognition and relation extraction. The corpus is described in the abstract and Table 1 as 1588 clinical notes from four sources: UT Physicians (1342 notes), MTSamples (146), MIMIC-III (50) and i2b2 (50). Table 1 gives the training and test documents per source, and the Table 2 footnote gives the totals (1413 training documents and 175 test documents). Tables 2 and 3 report GPU hours, memory, energy, carbon emissions and seconds per note.

The canonical source is the PubMed Central JATS XML for `pmc_pmc12981642` (`jats_xml`). Quotations were taken from that cached XML with the verification tool the bundle contract requires. The article's supplementary material (Tables S1 to S7 and annotation guidelines) was not retrieved. The F1 values that the abstract and Results describe are shown in Figure 2 and supplementary Table S2; they are not printed in the cached tables.

The precheck found no retraction or expression of concern for the article's references and no prior public scrutiny in the cached metadata.

## Audited Claims & Verbatim Quotes

Four corpus-count claims were sealed as REPRODUCED_CLEAN checks:

1. Training documents by source (Table 1: UTP 1292, MTSamples 96, MIMIC-III 25) against the Table 2 footnote total of 1413. Quote: "Documents 1292 96 25 50 50 25 50" and "Training: 1413 documents; Test: 175 documents."
2. Test documents by source (Table 1: UTP 50, MTSamples 50, MIMIC-III 25, i2b2 50) against the footnote total of 175. Same quotations.
3. The abstract's corpus total of 1588 against its four source counts (1342, 146, 50 and 50). Quote: "We developed a comprehensive annotated corpus of 1588 clinical notes from 4 data sources—UT Physicians (UTP) (1342 notes), Transcribed Medical Transcription Sample Reports and Examples (MTSamples) (146), Medical Information Mart for Intensive Care (MIMIC)-III (50), and Informatics for Integrating Biology and the Bedside (i2b2) (50)".

The resource arithmetic in Tables 2 and 3 was recomputed by hand and is reported in the Deterministic Forensic Verification section. It is not sealed as a kernel check.

## Deterministic Forensic Verification

Three supplement-conservation checks and one contingency percentage check were run with the denominator-conservation mode of the kernel. Each returned REPRODUCED_CLEAN. The training subgroups (1292 + 96 + 25 = 1413, derived), the test subgroups (50 + 50 + 25 + 50 = 175, derived) and the abstract's corpus subgroups (1342 + 146 + 50 + 50 = 1588, derived) each conserve their printed total with no declared missing or excluded documents.

The Table 1 sub-rows for entities and modifiers have no printed totals and were not checked for conservation.

Resource arithmetic was recomputed by hand from the printed values, and each cell was compared at its printed precision, with a half-unit tolerance on every printed input. Rows run and rows that reproduce, counted from the recomputation:

- Table 2 training GPU hours against the sum of the three Table 3 training times: 6 rows run, 6 reproduce. The LLaMA2-70B row sums to 320.3 against a printed 320.2, which lies within the combined rounding of the three inputs.
- Table 2 test GPU hours against the sum of the four Table 3 inference times divided by 3600: 6 rows run, 6 reproduce at printed precision when one GPU is counted (for example, 0.5171 derived against 0.5 printed for LLaMA2-7B). The Methods define GPU hours as the number of GPUs multiplied by processing time, and the 70B models used two GPUs for testing. Under that definition the two 70B rows would be about 4.4 (derived), not the printed 2.2, if the Table 3 times are elapsed times. So these two rows reproduce only as elapsed hours.
- Table 2 GPU hours per epoch against training GPU hours divided by 2 epochs for the LLaMA models and 20 epochs for BERT (both stated in Methods): 6 rows run, 6 reproduce exactly.
- Table 2 carbon emissions against energy consumption at the 0.39 kg CO2/kWh factor stated in Methods: 12 rows run (six training, six test), all consistent with 0.39 once the printed rounding is allowed for.
- Table 3 seconds per note for training, computed as total training time over the training note count (1292, 96 and 25): 18 cells run, 18 reproduce within rounding.
- Table 3 training GPU hours per epoch, computed as total training time over the epoch count: 18 cells run, 18 reproduce.
- Table 3 seconds per note for inference, computed as total inference time over the test note count (50, 50, 25 and 50): 24 cells run, 24 reproduce.

In total, 90 printed cells were recomputed. Of these, 88 reproduce at printed precision under the stated definitions, and the two 70B test GPU-hour cells reproduce only if one GPU is counted. These recomputations are not sealed because no kernel type covers resource arithmetic; they are reported so that the reader can see what was tested.

Fourth, the Methods sentence "The majority of clinical notes (1342, 85%) were from UT Physicians (UTP)." was checked as a contingency percentage: 1342 of 1588 is 84.51 percent (derived), which rounds to the printed whole-number 85 percent. The kernel returned REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the three sealed corpus checks and the resource recomputation that was not sealed. No counterfactual is needed for the sealed checks, because each reproduces its printed total exactly.

For the unsealed resource claims, the sensitivity is as follows. The 70B test GPU hours would be 4.4 (derived, 2 times 2.2) under the Methods formula if two GPUs were counted, against the printed 2.2. The per-note inference ratios against BERT range from about 4.0 to about 58 (derived from printed per-note values), so the "up to 28 times" statement depends on which measure is meant. The only printed comparison that gives about 28 is the test GPU-hour ratio for LLaMA-3-70B against BERT, 2.2 divided by 0.08, which is 27.5 (derived).

## Falsification Checks & Alternative Explanations

For the corpus checks, the alternative explanation tested was that the footnote totals count documents differently from Table 1. The footnote totals (1413 and 175) equal the sums of Table 1's per-source counts, so no alternative count reconciles with the footnote while differing from Table 1. The alternative that the abstract's 1588 includes notes not in Table 1 was also tested: Table 1's train and test counts sum to 1342, 146, 50 and 50 by source (derived), so the abstract's source counts match Table 1.

For the resource arithmetic, the alternative that the printed values use different rounding was tested by carrying the half-unit tolerance through each calculation. The 90 cells remain consistent under that tolerance, with the two 70B test GPU-hour cells counted as one GPU.

The unsealed claims listed in the examination inventory are not findings. The 28-times statement has no stated measure, so the printed values do not test it. The 70B GPU-hour relation depends on whether the Table 3 inference times are elapsed times or already summed over the two GPUs, which the paper does not state. It also needs a multiplied quantity that the paper does not print and that no kernel mode takes. The F1 claims depend on figure and supplementary values that were not retrieved.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on four corpus-count checks, each with a pass from the kernel. These are a thin basis for a clean verdict because they test only arithmetic identities among printed counts. They do not test whether the extraction results are correct.

The F1 claims in the abstract and Results were not checked, because the values are in Figure 2 and supplementary Table S2, which were not retrieved. The annotation guidelines and the supplementary tables were not retrieved. The corpus counts are printed in the abstract, Methods, Table 1 and the Table 2 footnote and were checked against one another; the underlying notes were not retrieved.

The resource checks use the printed values only. They cannot confirm the hardware, the energy measurement method or the GPU accounting. The 70B GPU-hour relation and the "up to 28 times" comparison are listed as inconclusive for the reasons given above. Nothing in this bundle depends on the supplementary material.
