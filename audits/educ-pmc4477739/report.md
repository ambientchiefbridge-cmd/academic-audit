# Audit Report: PORTAAL: A Classroom Observation Tool Assessing Evidence-Based Teaching Practices for Active Learning in Large Science, Technology, Engineering, and Mathematics Classes

- Work ID: `educ-pmc4477739`
- Track: `education-policy`
- DOI: `10.1187/cbe.14-06-0095`
- PMCID: `PMC4477739`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

This audit examines Eddy, Converse, and Wenderoth (2015), *PORTAAL: A Classroom Observation Tool Assessing Evidence-Based Teaching Practices for Active Learning in Large Science, Technology, Engineering, and Mathematics Classes*, published in *CBE—Life Sciences Education* (Vol. 14, No. 2, ar23). The paper introduces a 21-element classroom observation rubric organized into four dimensions (Practice P1–P4, Logic Development L1–L8, Accountability A1–A3, and Apprehension Reduction R1–R6), reports face-validity ratings from seven discipline-based education research (DBER) reviewers, assesses interrater reliability across 15 class sessions and four pairs of novice raters, and applies the rubric to 75 recorded class sessions across 25 introductory biology instructors alongside two reference instructors.

Canonical source anchor pinned in `source_snapshot.json`:

- `pmc_pmc4477739` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4477739&retmode=xml` (SHA-256: `a0bcbc0bac7eaeaf15e0c9132130250750ec70daaa5871fe23c93088b2de249e`).

Supplemental material (`supp_14.2.ar23_CombinedSupMats.pdf`) and Figures 2–5 (`ar23fig2.jpg` through `ar23fig5.jpg`) hosted on the PMC Open Access S3 archive were also inspected for falsification context, while all deterministic kernel assertions in `proof.json` anchor directly to `pmc_pmc4477739`.

## Audited Claims & Verbatim Quotes

Under Goal 3 (*Face Validity.*), the authors describe consolidating the 21 PORTAAL elements into 18 survey observations and summarize the agreement of seven BER reviewers:

> "Though there are 21 elements in PORTAAL, three of the elements could be consolidated into other elements for an online face-validity survey (see the Supplemental Material). We presented these 18 observations to seven BER researchers who have published in the field within the past 2 yr." (`.//body`)

> "There was 100% agreement for 11 of the 18 observations. Seven elements had 86% agreement, and one element had 71% agreement (see Validity (DBER researcher agreement) column in Supplemental Table 2: BER Review Comments for more details)." (`.//body`)

Three additional structural claims in the main text and JATS front matter were anchored for clean verification controls:

> "We used PORTAAL to document the teaching practices of 25 instructors teaching in the three-quarter introductory biology series at a large public R1 university... The majority (*n* = 21) of the instructors in this study only taught half of the 10-wk term, while four taught the whole term." (`.//body`)

> "on their first attempt to score a video, the four pairs of novice observers exactly matched the expert ratings ≥ 90% of the time for 19 of the 21 dimensions of PORTAAL. There were only two dimensions with less than an 85% match with the experts." (`.//body`)

JATS front-matter publication history records receipt on `2014-06-04`, revision on `2015-01-08`, acceptance on `2015-01-12`, and publication on `2015-06-01` under Monitoring Editor Jeff Schinske.

## Deterministic Forensic Verification

All five checks in `proof.json` were executed through the deterministic forensic kernel in `tools/verify_audit.py`:

1. **`chk-01-face-validity-partition` (`contingency`, `CONTINGENCY_MARGIN_IMPOSSIBILITY`)**: Testing the reported agreement-tier counts `[[11, 7, 1]]` against the stated total `reported_row_totals = [18]` reproduces exact rounding for the seven-reviewer percentages (`7/7 = 100%`, `6/7 = 85.71%` rounded to `86%`, `5/7 = 71.43%` rounded to `71%`), but fails row-sum conservation because `11 + 7 + 1 = 19`, exceeding the stated denominator of `18` by `+1`.
2. **`chk-02-instructor-term-partition` (`contingency`, `REPRODUCED_CLEAN`)**: The 21 half-term instructors and 4 full-term instructors sum exactly to the 25 total instructors observed (`21 + 4 = 25`), matching the 75 scored class videos (three sessions per instructor).
3. **`chk-03-novice-rater-dimensions` (`contingency`, `REPRODUCED_CLEAN`)**: The 19 dimensions with `>= 90%` novice-to-expert agreement and 2 dimensions below `85%` sum exactly to all 21 PORTAAL dimensions (`19 + 2 = 21`).
4. **`chk-04-editorial-timeline` (`editorial_and_cartel_forensics`, `review_timeline_impossibility`, `REPRODUCED_CLEAN`)**: The JATS chronology (`2014-06-04` received, `2015-01-08` revised, `2015-01-12` accepted, `2015-06-01` published) is strictly monotonic with a 222-day review turnaround.
5. **`chk-05-llm-prompt-residue` (`llm_and_reference_forensics`, `llm_prompt_residue`, `REPRODUCED_CLEAN`)**: Screening the full JATS XML text returns zero conversational assistant boilerplate or refusal matches.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Supplemental Table 2 (`supp_14.2.ar23_CombinedSupMats.pdf`, pages 3–4) lists all 21 PORTAAL elements individually in the `Validity (DBER researcher agreement)` column: 11 elements received `7/7` (`100%`: P2, P4, L1, L3, L4, L7, L8, A1, A2, R5, R6), 9 elements received `6/7` (`86%`: P1, P3, L2, L6, A3, R1, R2, R3, R4), and 1 element received `5/7` (`71%`: L5), summing to `11 + 9 + 1 = 21`. Because three elements pair with other elements in the 18-observation survey and in Figures 2–4 (`L6` paired with `P4`, `A2` paired with `L4`, and `R1` paired with `A3`), removing those three redundant rows (`A2` from the `7/7` group; `L6` and `R1` from the `6/7` group) yields `10` observations at `100%`, `7` at `86%`, and `1` at `71%`, which sums to `10 + 7 + 1 = 18`.

The main text therefore appears to mix counts from two incompatible denominators: it reports `11` at `100%` from the unconsolidated 21-row list (which counts `A2` separately) alongside `7` at `86%` from the consolidated 18-observation list (which excludes `L6` and `R1`), plus `1` (`L5`), producing `11 + 7 + 1 = 19` instead of `18`. Replacing `11` with `10` restores exact conservation (`10 + 7 + 1 = 18`) under the consolidated `n = 18` framing; conversely, reporting the unconsolidated `n = 21` counts would require `11` at `100%`, `9` at `86%`, and `1` at `71%`.

## Falsification Checks & Alternative Explanations

Several benign explanations for the `19` vs. `18` discrepancy were evaluated and ruled out:

- **Rounding tolerance**: The counts `11`, `7`, `1`, and `18` are exact integer item tallies, not rounded means or percentages. Only the reviewer agreement rates (`86%` and `71%`) involve rounding from `6/7 = 85.71%` and `5/7 = 71.43%`.
- **Non-mutually-exclusive categories or double counting**: Supplemental Table 2 assigns exactly one fractional agreement score (`7/7`, `6/7`, or `5/7`) to each row; no element spans multiple tiers.
- **Unreported exclusions or lower agreement tiers**: No missing rows or elements below `5/7` exist in Supplemental Table 2. Note also that `P4` received `7/7` while its paired element `L6` received `6/7`; regardless of whether `P4/L6` is treated as `7/7` or `6/7` after consolidation, any valid partition of 18 observations sums to 18, not 19.
- **Bibliography and reference integrity check**: All 21 DOI-bearing references in the XML were independently queried against OpenAlex; all 21 resolved to active, non-retracted records matching the cited authors and titles.

## Limitations & Scope of Verdict

This audit could not recompute instructor-level PORTAAL medians, quartiles, or intraclass correlation coefficients because no raw observation dataset is deposited (`data_deposit_urls: []`) and the paper reports no parametric test statistics, means, or standard deviations for NHST, GRIM, or GRIMMER screening. In addition, cross-checking the main text against Supplemental Table 2 and Figures 2–5 (`ar23fig2.jpg`–`ar23fig5.jpg`) surfaced four clerical inconsistencies outside the JATS XML arithmetic kernel: (1) Supplemental Table 2 lists identical 2nd–4th quartile bounds (`7.5%`, `9.5%`, `21.4%`) for both `P3` and `R2`, and the main text reports `7.5%` as the `R2` median whereas Figure 5A plots the `R2` median line at `0%` (with values up to `95–100%`) and Figure 2B plots `P3` with a median of `4.2%` and max below `15%`; (2) Figure 5B (`R3`) displays 12 instructors with a median line near `22.5%` rather than the `12.2%` median reported in the text and Supplemental Table 2; (3) the text cites `(A2; Figure 4D)` although Figure 4 contains only panels `(A)` and `(B)`, and Supplemental Table 2 points `L6` to `"See P3"` rather than `P4`; and (4) the text states that both reference instructors scored in the fourth quartile on `52%` of PORTAAL elements, whereas fewer than half of the plotted panels show both reference lines in the shaded fourth quartile. Because the underlying 25-instructor table is unavailable, the confirmed formal verdict in `proof.json` is restricted strictly to the verified `11 + 7 + 1 = 19` vs. `18` face-validity conservation discrepancy.
