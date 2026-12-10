# Audit Report: ml-pmc11019967

## Target Work & Canonical Source Anchors

This audit examines Gary S. Collins et al., TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods, BMJ 2024;385:e078378 (`DOI: 10.1136/bmj-2023-078378`, `PMCID: PMC11019967`, accepted `2024-01-17`, published `2024-04-16`, cited 8,534 times in OpenAlex; a publisher correction notice is linked in JATS metadata as `BMJ 2024;385:q902`, `PMC11025451`, published `2024-04-18`). The work replaces TRIPOD 2015 with a consensus-derived reporting guideline for diagnostic and prognostic prediction models developed or evaluated using regression or machine learning methods.

The canonical NCBI PMC JATS XML document (`pmc_pmc11019967`, `PMC11019967`, 207,122 bytes) is SHA-256-pinned in `source_snapshot.json` with digest `9c52df19a6fa9d92735b327cf43cf9a069c851ad091f6ec72fb6d85d85ff1129`. All 34 byline contributors in the JATS XML front matter carry `contrib-type="author"` and none are marked as handling editors. Although the competing interests note mentions editorial roles at The BMJ for co-authors Gary S. Collins, Richard D. Riley, and Elizabeth W. Loder, they are authors of the statement rather than handling editors, so `work_meta.editors` is recorded as empty.

In the repository priority queue (`ml-compbio` rank 3, priority score `69.25`), `ml-pmc11019967` was queued based on high citation impact and shared-author or shared-institution links to prior audited works: co-author Robert M. Golub (`appl-pmc8546498`), Harvard University (`appl-pmc8546498` and `clin-pmc5884496`), and Utrecht University (`psyc-pmc7790395`). These catalog links provide queue context only and carry no presumption of error in `PMC11019967`.

## Audited Claims & Verbatim Quotes

`PMC11019967` contains no statistical hypothesis tests, confidence intervals, or regression tables (`nhst_candidates_scanned = 0`, `ci_mentions = 0`). Its verifiable quantitative surface consists of its two-round international Delphi survey participant distributions and its multi-stage checklist item-pool accounting across manuscript sections. Four multi-cell margin claims are anchored verbatim to canonical JATS XML XPaths:

- Check 1 (`c1_delphi_round1_continent_margins`, XPath `//body/sec[1]/sec[5]/p[1]`): "Of 292 people invited, 170 completed the survey, including eight who provided partial responses. Survey participants came from 22 countries, predominantly the UK (n=52), US (n=31), Netherlands (n=23), and Canada (n=20), representing five continents (Europe: 100, South America: 2, North America: 51, Australasia: 4, Asia: 13). Seven participants did not declare their country."
- Check 2 (`c2_delphi_round2_continent_margins`, XPath `//body/sec[1]/sec[6]/p`): "Invitations for round 2 were sent to 395 people, of whom 200 completed the survey, including 15 who provided partial responses. Survey participants came from 27 different countries, again predominantly the UK (n=70), US (n=37), Netherlands (n=19), and Canada (n=19), and represented six continents (Europe: 123, South America: 3, North America: 56, Australasia: 7, Asia: 10, Africa: 1)."
- Check 3 (`c3_delphi_round1_candidate_items`, XPath `//body/sec[1]/sec[2]/p`): "The steering group harmonised the initial list of items to form a final list of 65 unique candidate items covering the title (one item); abstract (one item); introduction (three items); methods (37 items); results (15 items); discussion (five items), and other (three items)."
- Check 4 (`c4_delphi_round2_candidate_items`, XPath `//body/sec[1]/sec[7]/p[2]`): "In round 2, participants rated 59 candidate items, covering the title (one item), abstract (one item), introduction (four items), methods (32 items), results (11 items), discussion (eight items), and other (two items)."

## Deterministic Forensic Verification

Running `tools/forensics/stat_consistency.py` (`verify_contingency`) against the SHA-256-pinned JATS XML of `PMC11019967` confirms exact arithmetic conservation (`REPRODUCED_CLEAN`) across all four anchored checks:

- Check 1 (`c1_delphi_round1_continent_margins`): `table = [[100, 2, 51, 4, 13]]`, `reported_row_totals = [170]`, `computed_row_totals = [170]`, `anomalies = []`, `feasible = true`, `verdict_code = REPRODUCED_CLEAN`.
- Check 2 (`c2_delphi_round2_continent_margins`): `table = [[123, 3, 56, 7, 10, 1]]`, `reported_row_totals = [200]`, `computed_row_totals = [200]`, `anomalies = []`, `feasible = true`, `verdict_code = REPRODUCED_CLEAN`.
- Check 3 (`c3_delphi_round1_candidate_items`): `table = [[1, 1, 3, 37, 15, 5, 3]]`, `reported_row_totals = [65]`, `computed_row_totals = [65]`, `anomalies = []`, `feasible = true`, `verdict_code = REPRODUCED_CLEAN`.
- Check 4 (`c4_delphi_round2_candidate_items`): `table = [[1, 1, 4, 32, 11, 8, 2]]`, `reported_row_totals = [59]`, `computed_row_totals = [59]`, `anomalies = []`, `feasible = true`, `verdict_code = REPRODUCED_CLEAN`.

All four XPath quote anchors and anchored numeric tokens verify verbatim against `PMC11019967_fullText.xml`.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Beyond the four kernel-verified margin checks, we verified every secondary count, sub-count, and structural tally reported in the text and tables:

- North America sub-counts sum exactly in both rounds: Round 1 US (`31`) plus Canada (`20`) equals `51`, and Round 2 US (`37`) plus Canada (`19`) equals `56`. European top countries (UK plus Netherlands) total `75` of `100` in Round 1 and `89` of `123` in Round 2, strictly below the continent ceilings.
- The single reported Delphi agreement percentage (`69%` for the patient and public involvement item in Round 2, `//body/sec[1]/sec[7]/p[2]`) is integer-feasible under both the total respondent denominator (`138 / 200 = 69.00%`) and the complete-response denominator excluding 15 partial responses (`128 / 185 = 69.19%`).
- The consensus-meeting item-voting breakdown sums cleanly (`1` item below the 70% threshold plus `16` reworded or new items equals `17` plenary voting items, `//body/sec[1]/sec[9]/p[3]`).
- Table 2 (`id="tbl2"`) contains exactly `27` main items (`1` through `27`) and `52` individual subitems (`40` labeled `D;E`, `8` labeled `D`, and `4` labeled `E`; `40 + 8 + 4 = 52`), matching the prose claim in `//body/sec[2]/p[1]`. Table 3 (`id="tbl3"`) contains `13` abstract checklist items (`1` through `13`), matching the summary points box (`boxa`). The cited TRIPOD 2015 breakdown (`25 + 6 + 6 = 37`, `//body/p[3]`) also sums exactly.

## Falsification Checks & Alternative Explanations

Two minor cross-section ambiguities emerged during adversarial falsification and were evaluated before confirming `REPRODUCED_CLEAN`:

1. Round 1 undeclared-country statement (`//body/sec[1]/sec[5]/p[1]`): the five continent counts sum to `170` (`100 + 2 + 51 + 4 + 13 = 170`), matching the `170` completed surveys, while the next sentence states that "Seven participants did not declare their country." If continent was derived exclusively from declared country, the continent total would equal `163` rather than `170`. However, the text does not state that those seven respondents omitted their continent; continent could have been captured via a separate survey field or known from recruitment records. Because a plausible non-erroneous explanation exists, this ambiguity does not meet the mathematical impossibility standard for `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
2. Consensus-meeting attendance reconciliation across back-matter notes: `//body/sec[1]/sec[9]/p[1]` reports `28` attendees, `//body/sec[1]/sec[8]/p` reports `2` of `3` invited patient and public involvement (PPI) members attended, and Acknowledgments (`//back/ack/p[1]`) lists `35` working-group members with "The last seven participants in this list did not attend the virtual consensus meeting" (`35 - 7 = 28`, including `27` co-authors plus non-author Viknesh Sounderajah, with PPI co-author Emily Lam at position 31 among the seven non-attendees). By contrast, the Contributors footnote (`//back/notes[2]/fn-group/fn[1]`) states "All authors except SR, MMH, XL, SD, BG, and ALB attended the consensus meeting," naming six non-attending co-authors rather than seven by omitting Emily Lam and reusing the initials `ALB` for both Andrew L. Beam (survey design) and Anne-Laure Boulesteix (consensus non-attendee). This is an editorial initials omission in the Contributors note rather than an arithmetic failure in the study's reported Delphi data.

Screening of JATS XML back matter also confirmed zero spinbot tortured phrases, two public/charity FundRef records (Cancer Research UK `10.13039/501100000289` and Health Data Research UK `10.13039/501100023699`), and extensive ICMJE competing-interest disclosures across individual authors.

## Limitations & Scope of Verdict

This audit verifies internal arithmetic conservation across all four multi-cell Delphi participant and item-pool margins published inside `PMC11019967` and confirms `REPRODUCED_CLEAN`. Because `PMC11019967` is a consensus reporting guideline without original statistical modeling or raw participant-level datasets in the XML, this verdict does not audit external supplementary spreadsheets hosted on the Open Science Framework (`https://osf.io/zyacb/`). The Round 1 undeclared-country wording and the omitted co-author initial in the Contributors footnote are documented above as editorial notes outside the defect taxonomy.

## License & AI-Assistance Disclosure

Audit narrative, proof JSON, source snapshot, and SVG diagram are dedicated to the public domain under `CC0-1.0`. Verification code in `tools/` is licensed under `Apache-2.0`. This audit bundle was prepared with AI assistance (`antigravity-hourly`) and verified deterministically against the SHA-256-pinned NCBI PMC XML record and RFC 3161 cryptographic timestamping.
