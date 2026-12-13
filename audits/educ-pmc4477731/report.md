# Audit Report: Differences in metacognitive regulation in introductory biology students: when prompts are not enough

- Work ID: `educ-pmc4477731`
- Track: `education-policy`
- DOI: `10.1187/cbe.14-08-0135`
- PMCID: `PMC4477731`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc4477731` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4477731&retmode=xml` (SHA-256: `953a9225215f568192aa8feca10aacd879c3e1633b0118421f090c5cfde2a247`)

Stanton, Neider, Gallegos, and Clark (2015) report a qualitative content analysis of two post-exam metacognition assignments administered in a large introductory cell biology and genetics lecture-and-lab course (`BIOL107`) at Washington State University during Fall 2013 (IRB 12702 exempt). Out of 346 students who completed `BIOL107`, 245 met all inclusion criteria (aged 18 years or older, signed written informed consent, and completed both assignments). Following Exam 1, students completed a self-evaluation assignment (`E1-SE`, Supplemental Appendix 1) paired with a list of study strategies used by high-scoring students in prior semesters (Supplemental Appendix 3). Following Exam 2, students completed a follow-through assignment (`E2-FT`, Supplemental Appendix 2). Each assignment counted for five points, or 0.7% of the total course grade (10 points or 1.4% combined).

Canonical JATS XML metadata record submission on `2014-08-29`, revision on `2015-02-13`, acceptance on `2015-02-24` (179-day peer-review turnaround), and publication on `2015-06-01`, handled by Monitoring Editor Debra Tomanek. Supplementary materials (`supp_14.2.ar15_CombinedSupMats.pdf`, 6 pages) and the two embedded raster graphics (`ar15fig1.jpg` for Figure 1 and `ar15ufig2.jpg` for Table 3) were inspected alongside the canonical JATS XML.

## Audited Claims & Verbatim Quotes

All numerical claims in the main text and Tables 1 and 2 were anchored verbatim against `pmc_pmc4477731` via `tools/desk.py quote`:

> "In the Fall 2013 semester, 245 of the 346 students who completed BIOL107 met these criteria (n = 245 for this study). One student was not included because he was a minor, 18 students did not sign the consent form, and the remaining nonparticipating students did not turn in one or both of the assignments"

Table 1 (`Monitoring learning-strategy effectiveness for exam 1 (E1-SE)`) and the accompanying Results narrative state:

> "Sufficient evidence 49.0 (120/245)"
> "Insufficient evidence 51.0 (125/245)"
> "Thirty-three students (13.5%) recognized that success in the course would require active approaches to learning."

Table 2 (`Evaluating and planning for exam 2 (E1-SE)`) and the corresponding Results text state:

> "Sufficient evidence (willing to change) 44.9 (110/245)"
> "Insufficient evidence (willing to change) 53.5 (131/245)"
> "Insufficient evidence (unwilling to change) 1.6 (4/245)"
> "Surprisingly, 241 out of 245 students (98.4%) were willing to change their initial study plan."
> "The remaining students, 135 out of 245 (55.1%), did not provide evidence that they were reflecting on and adjusting their plans based on exam 1 performance"

For the second assignment (`E2-FT`), the Results section reports two exhaustive partitions across `n = 245`:

> "On the E2-FT, 183 of 245 students (74.7%) said they spent more time studying for exam 2."
> "Sixty-two students (25.3%) said they did not spend more time."
> "We found that 125 out of 245 students (51.0%) followed key parts of their plans."
> "The other 49.0% (120 out of 245 students) did not provide evidence that they followed their study plans for exam 2."

## Deterministic Forensic Verification

All eight deterministic checks in `proof.json` executed through the verification kernel and returned `REPRODUCED_CLEAN`.

1. **Table 1 monitoring contingency and percentage audit (`chk_1_table1_monitoring`)**: The partition `[120, 125]` sums to `245`, matching `stated_subject_n = 245`. Exact decimal division gives `120/245 = 48.9796%` (rounds to `49.0%`), `125/245 = 51.0204%` (rounds to `51.0%`), and `33/245 = 13.4694%` (rounds to `13.5%`).
2. **Table 2 evaluating and planning contingency audit (`chk_2_table2_eval_plan`)**: The three-category partition `[110, 131, 4]` sums to `245`, and the combined subtotals `110 + 131 = 241` (`98.3673%`, reported `98.4%`) and `131 + 4 = 135` (`55.1020%`, reported `55.1%`) match exactly alongside `44.9%`, `53.5%`, and `1.6%`.
3. **E2-FT study time partition (`chk_3_e2ft_time`)**: The counts `[183, 62]` sum to `245` (`183/245 = 74.6939%` -> `74.7%`; `62/245 = 25.3061%` -> `25.3%`).
4. **E2-FT study-plan follow-through partition (`chk_4_e2ft_plan`)**: The counts `[125, 120]` sum to `245` (`125/245 = 51.0204%` -> `51.0%`; `120/245 = 48.9796%` -> `49.0%`).
5. **Course-level sample conservation (`chk_5_enrollment_conservation`)**: Partitioning `346` course completers into `[245, 1, 18, 82]` (included participants, excluded minor, non-consenting students, and students missing one or both assignments) yields a sum of `346` with zero unexplained gap.
6. **Peer-review timeline verification (`chk_6_review_timeline`)**: JATS `<history>` dates progress monotonically from `2014-08-29` (received) to `2015-02-13` (revised) to `2015-02-24` (accepted, `turnaround_days = 179`) to `2015-06-01` (published).
7. **Handling editor citation concentration (`chk_7_editor_citation_rate`)**: Across all 56 bibliography entries, Monitoring Editor Debra Tomanek appears in exactly 1 entry (`B41`, Tomanek and Montplaisir 2004, `1.79%`), well below concentration thresholds (6 or more references and at least `25%`).
8. **LLM residue screening (`chk_8_llm_residue`)**: Full-text scanning of `pmc_pmc4477731` detects `0` conversational AI prompt or refusal boilerplate strings.

In addition, Crossref queries for all 6 references carrying DOIs (`B16`, `B26`, `B39`, `B41`, `B42`, `B54`) resolve to the exact cited authors and titles with zero retraction or correction notices.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

With a fixed denominator of `n = 245`, each single participant represents `1 / 245 = 0.4082` percentage points. Consequently, incrementing or decrementing any cell count by 1 student shifts the rounded one-decimal percentage by `0.4` or `0.5` percentage points, which is four to five times larger than the `+/-0.05` percentage-point rounding tolerance. Because every reported percentage in Table 1, Table 2, and the `E2-FT` Results sections lies within `0.033` percentage points of the exact fraction `count / 245`, each reported percentage uniquely identifies its integer numerator.

Two additional prose percentages appear without printed integer numerators: "More than half of the students (55.5%) saw the need to spend more time with the material" (`136 / 245 = 55.5102%`, unique integer solution `136`) and "Each assignment was worth five points or 0.7% of the total course grade (for a total of 10 points or 1.4%)" (consistent with a 700-to-715-point course scale, e.g., `5 / 700 = 0.714%` and `10 / 700 = 1.429%`).

## Falsification Checks & Alternative Explanations

Before concluding clean reproducibility, three potential discrepancy mechanisms were tested and ruled out:

- **Rounding convention sensitivity**: Every percentage in Tables 1 and 2 and the `E2-FT` narrative was tested under both `ROUND_HALF_UP` and `ROUND_HALF_EVEN`. All exact fractions (`48.9796%`, `51.0204%`, `13.4694%`, `44.8980%`, `53.4694%`, `1.6327%`, `98.3673%`, `55.1020%`, `74.6939%`, `25.3061%`) sit away from `.x5` half-ulp boundaries, so both rounding rules produce identical outputs.
- **Table 3 continuum consistency**: Table 3 (`ar15ufig2.jpg`) classifies students into four qualitative categories (`Not engaging`, `Struggling`, `Emerging`, `Developing`) without per-cell counts, describing `Not engaging` and `Developing` as rare and Figure 1 placing most students in `Struggling` through `Emerging`. Those qualitative bounds are consistent with Table 2 (`4` not engaging, `131` struggling, `110` combined emerging plus developing) and `E2-FT` (`125` followed plan across developing and part of struggling).
- **Editorial self-citation check**: Although Monitoring Editor Debra Tomanek is a co-author on reference `B41` (`Cell Biology Education`, 2004), that single citation accounts for `1.79%` of the 56-item bibliography and addresses undergraduate biology study strategies directly pertinent to the manuscript.

## Limitations & Scope of Verdict

This audit verifies internal arithmetic conservation, percentage-to-integer consistency, JATS editorial chronology, bibliography DOI resolution, editor citation concentration, and full-text boilerplate screening across the published `PMC4477731` JATS XML, Figure 1, Table 3, and the 6-page Supplemental Material PDF (`Appendices 1-3`). The study reports qualitative coding counts and one-decimal percentages rather than continuous group means, standard deviations, or null-hypothesis significance tests, so GRIM, GRIMMER, SPRITE, and NHST p-value checks do not apply. Raw student coding sheets and individual assignment transcripts (`E1-SE` and `E2-FT`) are not deposited in public supplements, so inter-coder qualitative classification judgments cannot be independently re-scored from source responses.
