# Audit Report: Beyond the Biology: A Systematic Investigation of Noncontent Instructor Talk in an Introductory Biology Course

- Work ID: `educ-pmc4710404`
- Track: `education-policy`
- DOI: `10.1187/cbe.15-03-0049`
- PMCID: `PMC4710404`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc4710404` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4710404&retmode=xml` (SHA-256: `b587b7286f3adf2156ed7ff5359c3fe7c75f5015a4a7075f6d29ae25119ebc55`)

Seidel, Reggi, Schinske, Burrus, and Tanner (2015) analyzed noncontent instructor utterances ("Instructor Talk") across a semester-long, cotaught introductory biology course (`n = 270` students) at a large public university. Out of 43 scheduled 50-minute class meetings, 29 sessions with recordings exceeding 35 minutes were transcribed and coded using grounded theory into five categories and 17 subcategories. The JATS XML record shows a manuscript timeline of received 2015-03-18, accepted 2015-08-10, and published 2015-12-01 (145-day turnaround), with Debra Tomanek listed as monitoring editor and funding from NSF (1226361, 1226344) and HHMI (52007556). No supplementary data files or raw quote spreadsheets are attached to the PMC record.

## Audited Claims & Verbatim Quotes

Seven deterministic checks in `proof.json` anchor the study's total quote count, category-level counts, Table 2–6 subcategory counts and percentages, and recorded class-session partition against the canonical JATS XML:

1. Semester quote total (`.//body`):
   > "In total, 666 quotes were identified over the course of 29 recorded class sessions."
2. Single-category assignment rule (`.//body`):
   > "While some quotes may fit into multiple subcategories, we were generally able to identify a single category that best fit the spirit of the quote."
3. Category 1 count and Table 2 (`.//body` and `.//table-wrap[@id='T2']`):
   > "In total, 236 quotes were classified as Building the Instructor/Student Relationship, representing 35.4% of the total quotes for the semester."
   > "Table 2. Building the Instructor/Student Relationship a ... % Quotes a ( n = 236) Demonstrating Respect for Students ... 53 ( n = 121) ... Revealing Secrets to Success ... 34 ( n = 76) ... Boosting Self-Efficacy ... 13 ( n = 29)"
   > "a % Quotes is the percentage of quotes from the category Building the Instructor/Student Relationship that fit into a given subcategory."
4. Categories 2–5 counts and Tables 3–6 (`.//body` and `.//table-wrap[@id='T3']` to `T6`):
   - Establishing Classroom Culture (Table 3): `224` quotes (`33.6%`), subcategories `126` (`56%`), `40` (`18%`), `24` (`11%`), `19` (`8%`), `15` (`7%`).
   - Explaining Pedagogical Choices (Table 4): `123` quotes (`18%`), subcategories `34` (`28%`), `31` (`25%`), `27` (`22%`), `22` (`18%`), `9` (`7%`).
   - Sharing Personal Experiences (Table 5): `52` quotes (`8%`), subcategories `29` (`56%`), `23` (`44%`).
   - Unmasking Science (Table 6): `41` quotes (`∼6%`), subcategories `32` (`78%`), `9` (`22%`).
5. Recorded class-session partition (`.//body`):
   > "In total, 29 class sessions of more than 35 min were recorded."
   > "class sessions in which the two instructors cotaught ( n = 4) were excluded from comparative analysis. Therefore, this analysis focuses on the 25 class sessions in which Instructor A ( n = 17) or Instructor B ( n = 8) taught individually."
6. Additional prose claims inspected outside the formal kernel checks (`.//body`):
   > "On average, there were 26 quotes per class session, with an SEM = 2.9."
   > "Both instructors used 13 of the 17 emergent subcategories, while we identified four subcategories that were unique to Instructor A." (Results) vs. "Both instructors used all five categories of Instructor Talk, and 14 of the 17 subcategories were commonly used, as well." (Discussion)

## Deterministic Forensic Verification

Running the base-branch forensic kernel against `proof.json` confirms two arithmetic conservation defects and five clean reproductions:

- `chk_table2_building_relationship` (`contingency` -> `CONTINGENCY_MARGIN_IMPOSSIBILITY`): In Table 2, the three reported subcategory counts (`121 + 76 + 29`) sum to `226`, not the stated category total `236` (`row_total_mismatch`: `226` vs. `236`, gap `-10`). Using `236` as the denominator yields `51.27%`, `32.20%`, and `12.29%` (sum `95.76%`), contradicting all three published integer percentages (`53%`, `34%`, `13%`).
- `chk_category_sum_conservation` (`supplement_conservation` -> `SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY`): Under the stated single-category coding rule (`declared_missing_or_excluded = 0`), summing the five published category totals yields `236 + 224 + 123 + 52 + 41 = 676`, exceeding the stated semester total of `666` by `10` quotes.
- `chk_table3_classroom_culture` (`contingency` -> `REPRODUCED_CLEAN`): Subcategories `126 + 40 + 24 + 19 + 15 = 224` and percentages `56%`, `18%`, `11%`, `8%`, and `7%` match exact rounding (`56.25%`, `17.86%`, `10.71%`, `8.48%`, `6.70%`).
- `chk_table4_pedagogical_choices` (`contingency` -> `REPRODUCED_CLEAN`): Subcategories `34 + 31 + 27 + 22 + 9 = 123` and percentages `28%`, `25%`, `22%`, `18%`, and `7%` match exact rounding (`27.64%`, `25.20%`, `21.95%`, `17.89%`, `7.32%`).
- `chk_table5_personal_experiences` (`contingency` -> `REPRODUCED_CLEAN`): Subcategories `29 + 23 = 52` and percentages `56%` and `44%` match exact rounding (`55.77%`, `44.23%`).
- `chk_table6_unmasking_science` (`contingency` -> `REPRODUCED_CLEAN`): Subcategories `32 + 9 = 41` and percentages `78%` and `22%` match exact rounding (`78.05%`, `21.95%`).
- `chk_session_partition_conservation` (`supplement_conservation` -> `REPRODUCED_CLEAN`): Recorded sessions satisfy `17 + 8 + 4 = 29` with zero unexplained sessions.

Two additional prose arithmetic inconsistencies were observed directly in the JATS XML without separate kernel check types. First, `666` quotes across `29` recorded sessions gives a mean of `666 / 29 = 22.97` quotes per session, whereas the Results prose reports `26` quotes per session (which across `29` sessions implies `754` quotes, or `740` to `768` under integer rounding `[25.5, 26.5)`). Notably, `17 * 28 + 8 * 10 = 556` quotes across the 25 solo sessions leaves `110` quotes (`27.5` per session) for the 4 cotaught sessions. Second, Results states that `13` of `17` subcategories were used by both instructors (with four unique to Instructor A), whereas Discussion states that `14` of `17` subcategories were commonly used.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

A single `10`-unit discrepancy (`236` vs. `226`) accounts simultaneously for Table 2's internal row-sum mismatch, Table 2's percentage mismatch, and the five-category grand-total excess (`676` vs. `666`). When `226` replaces `236`:

1. Table 2 subcategory counts sum cleanly (`121 + 76 + 29 = 226`).
2. Table 2 percentages match `226` as the denominator: `76 / 226 = 33.63%` rounds to `34%`, `29 / 226 = 12.83%` rounds to `13%`, and `121 / 226 = 53.54%` (adjusted down by 0.54 percentage points so `53 + 34 + 13 = 100%` rather than `101%`).
3. The five categories sum to `226 + 224 + 123 + 52 + 41 = 666`, matching the headline total exactly.
4. Under `n = 226`, Building the Instructor/Student Relationship accounts for `226 / 666 = 33.9%` of total quotes rather than `236 / 666 = 35.4%`, placing it nearly tied with Establishing Classroom Culture (`224 / 666 = 33.6%`, a 2-quote difference rather than a 12-quote difference).

## Falsification Checks & Alternative Explanations

Three benign explanations were tested against the text and rejected by the observed numbers:

- Double-coding across categories: Methods notes that rare ambiguous quotes were assigned a single best-fitting category, and even if 10 quotes had been double-coded between categories, that would not cause Table 2's three subcategories (`121 + 76 + 29 = 226`) to fall 10 short of `236` while Table 2's own percentages (`34%` and `13%`) divide by `226`.
- Unclassified residual subcategory within Category 1: If 10 quotes in Building the Instructor/Student Relationship had been omitted from the three Table 2 subcategories, the reported percentages would have been computed against `236` (`51%`, `32%`, `12%`, sum `96%`), not against `226` (`53%`, `34%`, `13%`, sum `100%`), and the five categories would not sum to `676` against `n = 666`.
- Rounding tolerance: No rounding convention allows `76 / 236 = 32.20%` to round to `34%` or `29 / 236 = 12.29%` to round to `13%`. By contrast, Tables 3–6 all pass exact integer-rounding checks under standard rounding (`ROUND_HALF_UP` and `ROUND_HALF_EVEN`).

## Limitations & Scope of Verdict

This audit relies solely on the canonical PMC JATS XML (`PMC4710404`). No raw classroom transcripts, session-by-session quote spreadsheets, or underlying JMP statistical output files were deposited with the article. Consequently, the nonparametric Mann-Whitney `t` tests, Pearson chi-square tests, and session-level bar heights in Figures 1–4 cannot be independently recomputed from raw observations, and the origin of the `26` quotes-per-session figure (versus `666 / 29 = 22.97`) remains unresolved without session-level counts. All confirmed defects rest strictly on deterministic arithmetic identities observed in the published text and tables.
