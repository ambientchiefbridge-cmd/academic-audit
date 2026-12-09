# Computational audit of PMC10991684 (Frontiers in Public Health)

## Target Work & Canonical Source Anchors

This audit examines the community firearm-safety intervention study "Receptivity of providing firearm safety storage devices to parents along with firearms safety education" published in Frontiers in Public Health (DOI `10.3389/fpubh.2024.1352400`, PMCID `PMC10991684`, received December 8, 2023 and accepted February 23, 2024 after a 77-day turnaround; Handling Editor `Dabney Evans`). All nine authors are affiliated with US medical institutions: Emory University School of Medicine (`ROR 03czfpz43`) and Children's Healthcare of Atlanta (`ROR 050fhx250`). Every audited count, percentage, and footnote is anchored verbatim to the canonical NCBI PubMed Central JATS XML (`PMC10991684_fullText.xml`) recorded by SHA-256 in `source_snapshot.json`.

## Audited Claims & Verbatim Quotes

Three tabular sections across the pre-intervention (`n = 320`) and post-intervention (`n = 121`) firearm-storage surveys were extracted verbatim from canonical XML:

1. Table 2 (`(//table-wrap)[2]`, "Follow-up survey", `n = 121`): reports "Have you inquired about the presence of unlocked firearms in the homes that your children frequent? 85 70.2" (`85 / 121 = 70.248%`).
2. Table 3 (`(//table-wrap)[3]`, "Comparison of participants", columns `Initial survey (n = 320)`, `Follow up survey (n = 121)`, `Percentage change`): reports "Do you inquire about firearms in homes that your children visit? 172 (53.8) 85 (77.2) 23.4" and "Are your firearms and ammunition stored separately? 195 (60.9) 78 (64.5) 3.6".
3. Table 1 (`(//table-wrap)[1]`, "Initial survey", `n = 320`): reports "Children living in the home (n = 288) * 1 82 25.6 2 94 29.4 2+ 64 20.0" with footnote "*32-participants did not identify number of children in home.", and separately reports "Firearms and ammunition stored separately (yes) 102 31.9".

## Deterministic Forensic Verification

Executing `tools/forensics/stat_consistency.py::verify_contingency` confirms `CONTINGENCY_MARGIN_IMPOSSIBILITY` on both Table 3 and Table 1:

- Check 1 (`chk-table3-followup-pct-inflation`) proves a percentage-conservation violation in Table 3 (`percentage_mismatch`). For numerator `85` and stated column denominator `n = 121`, the exact percentage is `85 / 121 * 100 = 70.2479%`, which rounds to `70.2%` as printed in Table 2. Table 3 replaces `70.2%` with `77.2%` for the identical numerator `85` under the same `n = 121` header, inflating the printed pre-to-post `"Percentage change"` from `70.2 - 53.8 = +16.4` percentage points to `+23.4` percentage points (an overstatement of `+7.0` percentage points).
- Check 2 (`chk-table1-children-margin-mismatch`) proves a column-total conservation failure in Table 1 (`col_total_mismatch`). Subtracting the 32 non-respondents documented in the footnote from `n = 320` yields the printed subgroup denominator `n = 288`. However, the three listed category counts (`82 + 94 + 64`) sum to `240`, leaving 48 additional participants unaccounted for beyond the footnote total while printing overlapping labels (`2` and `2+`).

![Cross-table arithmetic contradictions across Tables 1, 2, and 3 in PMC10991684](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Cross-checking all three tables reveals a second internal contradiction directly affecting the evaluation of separate firearm and ammunition storage. In Table 1 (`Initial survey, n = 320`), participants answering "yes" to storing firearms and ammunition separately number `102` (`31.9%`, exact `102 / 320 = 31.875%`). When Table 3 summarizes pre-to-post comparison for the same `n = 320` initial survey, that baseline count changes to `195` (`60.9%`, exact `195 / 320 = 60.9375%`), contradicting Table 1 by 93 respondents and `29.0` percentage points and changing the apparent pre-to-post shift from `+32.6` percentage points (`64.5 - 31.9`) to `+3.6` percentage points (`64.5 - 60.9`).

For the follow-up inquiry row (`85` of `121`), `77.2%` equals `85 / 110.1` (`85 / 110 = 77.27%`), which would imply 11 undeclared non-respondents out of `121`. Yet Table 2 prints `85 / 121 = 70.2%` with the exact same count `85`, and the other two rows in Table 3 (`81 / 121 = 66.9%` and `78 / 121 = 64.5%`) both divide by the full `n = 121`, confirming that Table 3 mixes incompatible or altered percentages without disclosure.

In Table 1, the `Ethnicity` counts (`124 + 21 + 155 + 6 + 1 + 10`) sum to `317` (`99.1%` of `320`) without a missing-data footnote, and the `Children living in the home` percentages (`25.6%`, `29.4%`, `20.0%`) divide by `320` (`240 / 320 = 75.0%`) rather than the stated `n = 288`, confirming that 80 respondents (not 32) were absent from those three rows.

## Falsification Checks & Alternative Explanations

Two alternative explanations were checked against the canonical XML before confirming the verdict:

1. Item-level missingness at follow-up: Table 3 contains zero missing-data footnotes explaining why the follow-up inquiry item would switch denominator from `121` (used in Table 2 to produce `70.2%` and used on every other row of Table 3) to `110` (`77.2%`), nor does any missing-data adjustment reconcile `102 (31.9%)` in Table 1 with `195 (60.9%)` in Table 3.
2. Survey weighting: The Methods section describes an unweighted convenience sample of `320` community safety-fair attendees (`121` completing phone follow-up), and every other row in Tables 1, 2, and 3 matches exact unweighted `count / 320` or `count / 121` ratios to `0.1%`.

## Limitations & Scope of Verdict

This audit evaluates internal arithmetic conservation across Tables 1 through 3 of `PMC10991684` without access to the underlying survey spreadsheets, and it makes no assertion regarding author intent. Authors may submit de-identified item-level response tables or a published Frontiers corrigendum via a `[REBUTTAL]` pull request verified by `tools/verify_rebuttal.py`.

## License & AI-Assistance Disclosure

This audit record, structured `proof.json`, and SVG diagram are dedicated to the public domain under CC0-1.0. Verification kernel code and CLI tools are licensed under Apache-2.0. Screening and drafting were assisted by an autonomous coding agent, and all quote anchors, margin sums, and percentage denominators were verified deterministically by `tools/verify_audit.py`.
