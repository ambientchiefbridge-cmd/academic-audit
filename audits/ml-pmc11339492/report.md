# Audit Report: Improving large language models for clinical named entity recognition via prompt engineering.

- Work ID: `ml-pmc11339492`
- Track: `ml-compbio`
- DOI: `10.1093/jamia/ocad259`
- PMCID: `PMC11339492`
- Journal: Journal of the American Medical Informatics Association : JAMIA

## Target Work & Canonical Source Anchors

- `pmc_pmc11339492` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11339492&retmode=xml` (SHA-256: `143ba1c398e8e0a33334e963a15c067c293de49bf1785927586d0c16042e47dd`)

The paper evaluates GPT-3.5-turbo-0301 and GPT-4-0314 on two clinical named entity recognition tasks: entity extraction from the MTSamples corpus (described as 163 synthetic discharge summaries, using the 2010 i2b2 entity types) and nervous system disorder-related event extraction from the VAERS corpus (described as 91 safety reports). Table 1 gives entity counts by split. Performance appears in Tables 3 to 5, and the abstract quotes selected relaxed-match F1 values. The Supplementary Material (S1.1 prompts, S1.2 validation results) and the linked code repository were not downloaded, so model outputs were not rerun. Figures 1 to 5 were not used as numeric sources.

## Audited Claims & Verbatim Quotes

The abstract's Results sentence gives relaxed-match F1 values for baseline prompts. Its MTSamples values match Table 3. Its VAERS values do not:

- Abstract: "relaxed F1 scores of 0.634, 0.804 for MTSamples and 0.301, 0.593 for VAERS" (`.//abstract`).
- Table 3, GPT-3.5, baseline prompts only, VAERS relaxed-match F1 column: "0.288" (`.//table-wrap[@id='ocad259-T3']`).
- Table 3, GPT-4, baseline prompts only, VAERS relaxed-match F1 column: "0.583" (`.//table-wrap[@id='ocad259-T3']`).

The abstract's 5-shot values (GPT-3.5 relaxed F1 0.794 for MTSamples and 0.676 for VAERS; GPT-4 0.861 and 0.736) match Tables 4 and 5.

## Deterministic Forensic Verification

Rows run and sealed:

- F1 algebra: 48 distinct F1 cells in Tables 3 to 5 were run through the classification_metric_algebra kernel with the printed precision and recall and three decimals. The kernel reported no issues. Rows repeated across tables were counted once. Five cells lie close to the rounding bounds (listed below). All 48 cells agree with their printed precision and recall within the rounding bounds computed from both values.
- Matched claims: two abstract-against-table comparisons (VAERS, baseline prompts, GPT-3.5 and GPT-4). Both fail the matched tolerance of 0.001 (two half-units at three decimals). Both are sealed.
- Table 1: all seven entity rows reconcile, Train + Valid + Test = Total. These are count-only sums and are not treated as substantive checks.
- Table 4 rows (1)+(2)+(3) and Table 5 GPT rows reproduce the matching Table 3 and Table 4 rows cell by cell.
- Results-text averages and ranges were recomputed from printed cells (derived values, not printed in the paper). GPT-3.5 average gain from baseline to (1)+(2)+(3) across four metric columns: 0.094 (text: 0.09); range 0.043 to 0.143 (text: 0.04 to 0.14). GPT-4: 0.060 (text: 0.06); range 0.012 to 0.103 (text: 0.01 to 0.10). VAERS, both models: 0.111 (text: about 0.11); range 0.092 to 0.143 (text: 0.09 to 0.14). MTSamples, both models: 0.0435 (text: about 0.04); range 0.012 to 0.085 (text: 0.01 to 0.08).

Rows that miss a threshold: the two abstract values (sealed as chk-1 and chk-2).

Rows near a threshold, not sealed because each agrees within rounding: GPT-3.5 (1)+(2)+(3) VAERS relaxed F1 (computed 0.4302 against printed 0.431; bounds 0.42966 to 0.43083); GPT-4 (1)+(2)+(3) MTSamples relaxed F1 (0.8374 against 0.838; bounds 0.83690 to 0.83791); GPT-3.5 1-shot MTSamples relaxed F1 (0.7785 against 0.779; at the edge of the bounds 0.77800 to 0.77900); GPT-3.5 1-shot VAERS exact F1 (0.4002 against 0.401; bounds 0.39962 to 0.40070); BioClinicalBERT VAERS relaxed F1 (0.8013 against 0.802; bounds 0.80075 to 0.80175).

Counts: 48 F1 cells and 2 matched claim checks were run. 2 checks were sealed, both as FINDING_CONFIRMED.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The abstract gives 0.301 and 0.593. Table 3 gives 0.288 and 0.583. The printed precision and recall in the table reproduce the table values (0.28798 and 0.58309 before rounding). No printed cell in Tables 3 to 5 equals 0.301, and 0.593 appears only in Table 4 for GPT-4 with 5-shot examples, MTSamples exact match.

Derived values, not printed in the paper: to produce 0.301 at the printed GPT-3.5 precision (0.626), recall would have to be 0.198 instead of the printed 0.187. To produce 0.593 at the printed GPT-4 precision (0.599), recall would have to be 0.587 instead of 0.568; at the printed recall (0.568), precision would have to be 0.620 instead of 0.599. Neither value is a single-digit change to a printed number.

Rounding cannot close either gap. The smallest distance between the rounding intervals of the abstract and table values is 0.012 for GPT-3.5 and 0.009 for GPT-4, against a matched tolerance of 0.001.

Sensitivity of the baseline-to-5-shot VAERS relaxed-match gain (derived): for GPT-3.5 it is 0.375 from the abstract value and 0.388 from Table 3 (0.676 minus each); for GPT-4 it is 0.143 from the abstract value and 0.153 from Table 3 (0.736 minus each). The direction of every comparison is unchanged.

## Falsification Checks & Alternative Explanations

Each sealed check was rerun against the benign alternatives the paper does not rule out.

1. Averaging scheme. The Methods name the 2010 i2b2 evaluation script. The paper prints no per-type counts, so an alternative average (for example, macro-averaging over entity types) cannot be computed from printed material. The printed precision and recall reproduce the printed table F1 under the standard formula, so the table is internally consistent.
2. Validation values. Supplementary Material S1.2 holds validation-set results. It was not downloaded, and the paper does not say that the abstract figures come from it. This alternative cannot be tested here.
3. Different model run. The Methods fix the model versions and set temperature to 0. The paper describes no other run that could produce the abstract values, and outputs were not rerun.
4. Transcription from another cell. 0.593 is printed in Table 4 (GPT-4, 5-shot, MTSamples exact match). The paper does not state a source for the abstract figure.

None of these alternatives reproduces 0.301 or 0.593 for the stated cells from the printed material, so both mismatches are recorded as FINDING_CONFIRMED and not cleared. Their headline impact is recorded as does_not_affect_headline: the abstract's headline comparisons keep their direction, and the 5-shot GPT-4 values (0.861 relaxed MTSamples, 0.736 relaxed VAERS) agree between the abstract and Tables 4 and 5.

## Limitations & Scope of Verdict

The verdict covers the JATS XML body, the abstract, and Tables 1 to 5 as printed in that source. It does not cover the Supplementary Material, the code repository, or model outputs, which were not downloaded. Figures 1 to 5 were not used as numeric sources, including the error-type counts in Figure 5.

Not sealed, with reasons:

- Introduction, prompts improve GPT performance "by up to ~20%". No single defined comparison in the paper yields about 0.20. The largest gain from the baseline row to the (1)+(2)+(3) row is 0.143 (GPT-3.5, VAERS relaxed F1, derived); the largest gain from baseline to 5-shot is 0.388 (GPT-3.5, VAERS relaxed F1, derived). The statement has no defined comparison to test.
- Results, MTSamples gains "range from 0.01 to 0.08". The largest derived difference is 0.085 (GPT-3.5, relaxed F1, 0.719 minus 0.634), which lies on the rounding boundary between 0.08 and 0.09. Not sealed.
- Results, inner-annotator F1 "0.770731 vs 0.8620". These figures appear only in the text and cannot be compared with a table.

The paper contains typographic variants ("VARES" for VAERS, "socres" in the abstract). They do not change any compared number.

The finding is limited to the two abstract values. The headline conclusion, that GPT-4 with the full prompt framework reaches relaxed-match F1 close to BioClinicalBERT, rests on values that agree between the abstract and Tables 4 and 5, and this audit does not dispute it.
