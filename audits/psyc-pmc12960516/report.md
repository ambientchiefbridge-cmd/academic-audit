# Computational audit of PMC12960516 (Frontiers in Public Health)

## Target Work & Canonical Source Anchors

This audit examines the minority-stress structural equation modeling study "Centering transgender and gender nonconforming people of color in the study of minority stress, transition-related factors, and mental health" published in Frontiers in Public Health (DOI `10.3389/fpubh.2026.1716010`, PMCID `PMC12960516`, received September 30, 2025 and accepted January 27, 2026 after a 119-day turnaround). All eight authors are affiliated with US universities: Saint Louis University (`ROR 01p7jjy08`, St. Louis, MO) and Washington University in St. Louis (`ROR 01yc7t268`, St. Louis, MO). Every audited count, percentage, mean, and standard deviation is anchored verbatim to the canonical NCBI PubMed Central JATS XML (`PMC12960516_fullText.xml`) recorded by SHA-256 in `source_snapshot.json`.

## Audited Claims & Verbatim Quotes

Three demographic subtables in Table 3 (`(//table-wrap)[3]`, "Demographic, mental health, and stressor characteristics of participants (n = 149)") and the summary statistics in Table 1 (`(//table-wrap)[1]`) were extracted verbatim from canonical XML:

1. Education subtable (`Highest level of education completed (n = 149)`): prints `Less than HS grad 5 (3.4%)`, `HS Degree or equivalent 24 (16.1%)`, `Vocational or technical program/training 21 (14.1%)`, `Some college 40 (26.8%)`, `Associate degree 15 (28.2%)`, `Bachelor's degree 42 (28.2%)`, and `Master's degree or higher 2 (1.3%)`.
2. Relationship status (`n = 149`): prints `In a relationship 45 (30.2%)`, `Divorced 4 (2.7%)`, `Civil Union/domestic partnership 7 (4.7%)`, `Married 37 (24.8%)`, `Separated 2 (1.3%)`, `Single (not looking) 14 (9.4%)`, `Single (casually dating) 40 (26.8%)`, `Widowed 1 (0.7%)`, and `Prefer not to answer 1 (0.7%)`.
3. Relationship type: prints "In a monogamous relationship 60 (41.2%) In a non-monogamous or polyamorous relationship(s) 56 (39.2%) Not in a relationship 26 (18.2%)".

## Deterministic Forensic Verification

Running `tools/forensics/stat_consistency.py::verify_contingency` confirms `CONTINGENCY_MARGIN_IMPOSSIBILITY` across both checks:

- Check 1 (`chk-table3-education-pct-duplication`) confirms an exact percentage violation (`percentage_mismatch`): the seven education counts (`5 + 24 + 21 + 40 + 15 + 42 + 2`) sum to exactly `149`, matching the explicit `(n = 149)` header. Under `n = 149`, `15` participants equal `15 / 149 * 100 = 10.067%` (`10.1%`), not `28.2%`. Printing `28.2%` on `Associate degree` duplicates the `28.2%` value from `Bachelor's degree` (`42 / 149 = 28.19%`) immediately below it and pushes the mutually exclusive education percentages to `118.1%`.
- Check 2 (`chk-table3-relstatus-and-impossible-denominator`) confirms two simultaneous arithmetic impossibilities. First, the nine `Relationship status` counts (`45 + 4 + 7 + 37 + 2 + 14 + 40 + 1 + 1`, including `Prefer not to answer = 1`) sum to `151`, exceeding the stated sample size `n = 149` (`col_total_mismatch`). Second, in `Relationship type` (where `60 + 56 + 26 = 142`), `60 (41.2%)` fails not only under `n = 142` (`42.25%`) and `n = 149` (`40.27%`), but across every positive integer denominator (`impossible_for_any_integer_denominator = true`): `60 / 145 = 41.38%` (rounds to `41.4%`) and `60 / 146 = 41.10%` (rounds to `41.1%`), leaving zero integers `N` for which `60 / N * 100` rounds to `41.2%`.

![Integer-granularity percentage impossibilities and sample-size drift in PMC12960516](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Inspecting the surrounding rows of Table 3 and comparing Table 1 with Table 3 and Table 4 shows that transcription errors and undeclared sample-size shifts affect both descriptive and modeling tables:

- In `Relationship type`, the second and third rows (`56 -> 39.2%` and `26 -> 18.2%`) both match denominator `143` (`56 / 143 = 39.16%`, `26 / 143 = 18.18%`), yet the counts sum to `142` and `60 / 143 = 41.96%` (`42.0%`), never `41.2%`.
- In `Outcomes of showing ID with incongruent name or gender marker`, `Verbal harassment` prints `83 (55.75%)`, whereas `83 / 149 = 55.7047%` (`55.70%`), and no integer denominator produces `55.75%` (`83 / 0.5575 = 148.88`).
- Comparing Table 1 (`Mean (±sd)`) against Table 3 for the identical mental-health scales reveals substantial drift without explanation: `Depression (PHQ-9)` shifts from `8.7 (±5.2)` in Table 1 to `9.19 (±5.38)` (`n = 135`) in Table 3; `Anxiety (GAD-7)` shifts from `7.0 (±4.0)` in Table 1 to `7.45 (±4.27)` (`n = 133`) in Table 3; and `Proximal stress` shifts from `49.6 (±13.2)` in Table 1 to `48.41 (±14.61)` (`n = 111`) in Table 3. Table 4's saturated structural equation model then drops to `n = 94` (a `36.9%` reduction from `n = 149`), likely reflecting listwise deletion across the missing scales (`135`, `133`, `113`, `111`, `130`), which explains why Table 1 (computed on the `n = 94` complete-case subset) diverges from Table 3 without a footnote noting the different denominators.

## Falsification Checks & Alternative Explanations

Two alternative explanations were checked against the canonical XML before confirming the verdict:

1. Multi-select demographic items: Even if respondents could select multiple categories on `Sexual orientation` (`54 + 51 + 52 + 41 + 2 = 200`), `Highest level of education completed` is explicitly singular ("Highest level", counts summing to exactly `149`), so `15 (28.2%)` cannot be explained by multi-select responses. Likewise, no multi-select mechanism can produce `60 / N = 41.2%` when zero integer denominators exist.
2. Survey weighting: The Methods describe an unweighted convenience survey (`n = 149`), and adjacent rows (`42 / 149 = 28.2%`, `40 / 149 = 26.8%`, `56 / 143 = 39.2%`) confirm unweighted integer ratios.

## Limitations & Scope of Verdict

This audit evaluates internal arithmetic conservation across Tables 1, 3, and 4 of `PMC12960516` without access to the underlying survey dataset, and it makes no assertion regarding personal intent. Authors may submit de-identified cross-tabulations or a published Frontiers corrigendum via a `[REBUTTAL]` pull request verified by `tools/verify_rebuttal.py`.

## License & AI-Assistance Disclosure

This audit record, structured `proof.json`, and SVG diagram are dedicated to the public domain under CC0-1.0. Verification kernel code and CLI tools are licensed under Apache-2.0. Screening and drafting were assisted by an autonomous coding agent, and all quote anchors, margin sums, and integer-denominator checks were verified deterministically by `tools/verify_audit.py`.
