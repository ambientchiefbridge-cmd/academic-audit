# Audit Report: Faculty drivers and barriers: laying the groundwork for undergraduate STEM education reform in academic departments

- Work ID: `educ-pmc6310369`
- Track: `education-policy`
- DOI: `10.1186/s40594-017-0062-7`
- PMCID: `PMC6310369`
- Journal: International journal of STEM education (2017)

## Target Work & Canonical Source Anchors

Shadle, Marker, and Earl (2017) investigated faculty perceptions of barriers and drivers toward student-centered undergraduate STEM education reform at Boise State University. Data were collected during Spring 2014 across ten STEM departments (Biological Sciences, Chemistry, Civil Engineering, Computer Science, Electrical and Computer Engineering, Geosciences, Materials Science and Engineering, Mathematics, Mechanical and Biomedical Engineering, and Physics) and during Fall 2015 across two additional departments (Anthropology and Psychology) using prompts adapted from Dormant's Chocolate Model of Change and a modified Nominal Group Technique. The authors transcribed 2,792 participant excerpts and inductively coded them into 18 barrier categories and 15 driver categories (initial intercoder agreement 67.1%, final consensus agreement 92.5%).

The canonical primary source anchor pinned in `source_snapshot.json` is:

- `pmc_pmc6310369` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6310369&retmode=xml` (SHA-256: `4f2c25e9920b6e1becb963789401a357f8b6a0fbf48f615c84a25333f1d9ffa6`).

In addition, the PMC Open Data S3 media manifest (`PMC6310369_media_manifest.json`) indexes the published figures (`40594_2017_62_Fig1_HTML.jpg`, `40594_2017_62_Fig2_HTML.jpg`) and Additional file 1 (`40594_2017_62_MOESM1_ESM.docx`), containing Supplementary Tables S1 and S2 referenced in the main text. The manuscript was received on 2016-12-01, accepted on 2017-03-29 (118-day turnaround), and published on 2017-04-13 under NSF grant `DUE-1347830`.

## Audited Claims & Verbatim Quotes

All main-text assertions were extracted verbatim from the canonical JATS XML via `tools/desk.py quote`:

1. Total participant count (`Sec2`, Participants):
   > "participants were faculty or administrative staff at Boise State, a 4-year public institution. A total of 169 individuals completed the prompts described above. In each department meeting in which data were collected, all or nearly all, full time, and"

2. Self-identified rank breakdown (`Sec2`, Participants):
   > "Approximately 60% of the participants elected to self-identify their rank. Of these, 85 (83.3%) were department chairs or tenured/tenure-track faculty, 11 (10.8%) were lecturers, 1 (1%) was an adjunct faculty, and 5 (4.9%) were administrative personnel."

3. Coding unit and percentage definition (`Sec2`, Data analysis):
   > "on less than 8% of items coded. In these situations, both researcher’s codes were included. The results were then counted and expressed as the percent of participants that noted a particular barrier or driver (Saldana 2016 )."

4. Aggregate sample size in Figure 1 (`Sec6`, Results):
   > "Fig. 1 Categories of barriers ( a ) and drivers ( b ) to STEM education reform. Categories were emergent based on analysis of comments from 169 faculty, aggregated across all STEM departments. The length of the bar indicates the percent of participants"

5. Chemistry vs. Civil Engineering comparison in Figure 2 (`Sec6`, Results):
   > "Chemistry and the Department of Civil Engineering are presented in Fig. 2 . For example, the Department of Chemistry’s most common barrier is “time constraints” followed by “student resistance” and “inadequate"

6. Supplementary tables reference (`Sec14`, Additional file):
   > "Additional file 1: Table S1. Normalized frequency of departmental comments in each barrier category. Table S2. Normalized frequency of departmental comments in each driver category. (DOCX 23"

In Additional file 1 (`40594_2017_62_MOESM1_ESM.docx`), Tables S1 and S2 list 12 mutually exclusive departmental columns with header sample sizes: Anthropology (`n = 8`), Biology (`n = 17`), Chemistry (`n = 15`), Civil Engineering (`n = 10`), Computer Science (`n = 11`), Electrical and Computer Science Engineering (`n = 18`), Geosciences (`n = 15`), Material Science and Engineering (`n = 14`), Math (`n = 23`), Mechanical and Biomedical Engineering (`n = 18`), Physics (`n = 12`), and Psychology (`n = 11`), followed by `STEM Aggregate (n = 169)`.

## Deterministic Forensic Verification

Seven deterministic checks were executed in `proof.json` across the main text, JATS metadata, and Additional file 1:

- `chk-1` (`supplement_conservation`, `SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY`): Comparing `main_text_n = 169` against the 12 departmental `n` headers in Tables S1 and S2 (`[8, 17, 15, 10, 11, 18, 15, 14, 23, 18, 12, 11]`) yields a departmental sum of `172`, an unexplained discrepancy of `+3` participants (`discrepancy_raw = 3`, `min_unexplained_gap = 3`) with zero exclusions or missingness declared in the text or supplement footnotes.
- `chk-2` (`grim`, `ARITHMETIC_IMPOSSIBILITY`): In Table S2, the column headed `Math (n = 23)` reports `94%` (`0.94`) for "Encourages Collaboration & Shared Objectives." For binary participant indicators (`items_per_score = 1`, `scale_min = 0`, `scale_max = 1`) at `n = 23`, the closest achievable proportions are `21/23 = 0.9130` and `22/23 = 0.9565`. Across all 15 rows in this column, 12 reported percentages are impossible under `n = 23`.
- `chk-3` (`grim`, `ARITHMETIC_IMPOSSIBILITY`): In Table S2, the column headed `Material Science and Engineering (n = 14)` reports `77%` (`0.77`) for "Expands on Current Practices." At `n = 14`, the nearest achievable proportions are `10/14 = 0.7143` and `11/14 = 0.7857`. Across all 15 rows in this column, 10 reported percentages are impossible under `n = 14`.
- `chk-4` (`grim`, `ARITHMETIC_IMPOSSIBILITY`): In Table S1 and Figure 2A, `Chemistry (n = 15)` reports `79%` (`0.79`) for "Student Resistance." At `n = 15`, the nearest achievable proportions are `11/15 = 0.7333` and `12/15 = 0.8000`. Across Chemistry's columns, 16 of 18 Table S1 entries and 13 of 15 Table S2 entries are impossible under `n = 15`.
- `chk-5` (`contingency`, `REPRODUCED_CLEAN`): The four self-identified faculty rank counts (`85 + 11 + 1 + 5 = 102`, representing `60.36%` of `169`) and their reported percentages (`83.3%`, `10.8%`, `1%`, and `4.9%`) reproduce with zero error.
- `chk-6` (`editorial_and_cartel_forensics`, `REPRODUCED_CLEAN`): JATS review dates (`received_date = 2016-12-01`, `accepted_date = 2017-03-29`, `published_date = 2017-04-13`, `118` days) show strictly monotonic chronology.
- `chk-7` (`llm_and_reference_forensics`, `REPRODUCED_CLEAN`): Full-text screening across `pmc_pmc6310369` detected zero conversational AI boilerplate or prompt-residue hits.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Exhaustive integer-numerator reconstruction across all 18 barrier rows in Table S1 and all 15 driver rows in Table S2 identifies the exact arithmetic mechanisms behind both discrepancies.

First, for the `172` versus `169` conservation break, testing every candidate integer denominator `N in [1, 200]` against each department's 33 reported percentages (18 in Table S1, 15 in Table S2) shows that nine departments match their printed header `n` exactly, whereas three departments use `n - 1`: Biology (`n = 17` header; `16` denominator, e.g. `13/16 = 81.25% -> 81%`), Chemistry (`n = 15` header; `14` denominator, e.g. `11/14 = 78.57% -> 79%`), and Geosciences (`n = 15` header; `14` denominator, e.g. `11/14 = 78.57% -> 79%`). Replacing `[17, 15, 15]` with `[16, 14, 14]` gives a sum of `8 + 16 + 14 + 10 + 11 + 18 + 14 + 14 + 23 + 18 + 12 + 11 = 169`. Furthermore, summing the uniquely reconstructed integer participant counts across all 12 departments and dividing by `169` reproduces all 18 `STEM Aggregate (n = 169)` percentages in Table S1 and all 15 in Table S2 within `+-0.5` percentage points (and matches pixel-calibrated bar lengths in Figure 1A and Figure 1B). In Table S2, Math's driver column uses denominator `22` (`1` lower than `23`), yielding a respondent total of `168`, yet `STEM Aggregate (n = 169)` still divides by `169` (for example, `119/169 = 70.41% -> 70%`, whereas `119/168 = 70.83% -> 71%`).

Second, in Table S2, columns 8, 9, and 10 exhibit a cyclic header-to-data shift relative to Table S1's alphabetical ordering (`Material Science`, `Math`, `Mechanical and Biomedical Engineering`). The column labeled `Mechanical and Biomedical Engineering (n = 18)` matches `n = 14` across all 15 rows (`11/14 = 79%`, `14/14 = 100%`, `11` of `15` values impossible under `n = 18`); the column labeled `Material Science and Engineering (n = 14)` matches `n = 22` across all 15 rows (`17/22 = 77%`, `1/22 = 5%`, `10` of `15` values impossible under `n = 14`); and the column labeled `Math (n = 23)` matches `n = 18` across all 15 rows (`17/18 = 94%`, `1/18 = 6%`, `12` of `15` values impossible under `n = 23`).

## Falsification Checks & Alternative Explanations

We tested benign explanations before confirming any discrepancy:

1. Could the `+3` surplus (`172` vs. `169`) reflect exclusion of non-faculty administrative staff? No. Section 2 explicitly includes `5` administrative personnel inside the `102` self-identified subset (`85 + 11 + 1 + 5 = 102`, `102/169 = 60.36%`), which is inconsistent with a difference of `3`.
2. Could three attendees have submitted blank handouts or zero coded barriers/drivers? While that could explain why Biology (`17 -> 16`), Chemistry (`15 -> 14`), and Geosciences (`15 -> 14`) have effective denominators summing to `169`, neither the main text nor Additional file 1 discloses any non-respondents or exclusions, and the table column headers print `(n = 17)`, `(n = 15)`, and `(n = 15)` alongside percentages computed with `16`, `14`, and `14` (and plotted with `14` for Chemistry in Figure 2).
3. Could rounding rules (round-half-up vs. round-half-to-even), weighting, or multi-response denominators explain the GRIM failures? Both standard rounding variants were tested across every integer count `0 <= k <= n` for each stated `n`. Methods states that each coded category is a unweighted participant-level indicator (`items_per_score = 1`). No weighting or variable-denominator rule is disclosed in the manuscript or in `word/footnotes.xml`, `word/endnotes.xml`, or `word/footer1.xml` of the `.docx` archive.
4. For Table S2 columns 8-10, no missingness or rounding hypothesis can reconcile `n = 14` data sitting under an `n = 18` header, `n = 22` data under an `n = 14` header, and `n = 18` data under an `n = 23` header. Moving the `Mechanical and Biomedical Engineering (n = 18)` header cell without moving its underlying data column (or vice versa) accounts for all `33` failed cells across those three columns.

## Limitations & Scope of Verdict

This audit verified the canonical JATS XML (`PMC6310369`), Figures 1 and 2, and Additional file 1 (`40594_2017_62_MOESM1_ESM.docx`). Raw participant-level coding spreadsheets (`2,792` excerpts) were not deposited in PMC Open Data, so individual response coding and the intercoder reliability calculation (`67.1%` initial, `92.5%` consensus) could not be re-executed from microdata. The external citation-integrity API check in `precheck_leads.json` returned HTTP 429 during pre-screening and was not part of the confirmed findings. Finally, because `source_snapshot.json` pins only the canonical JATS XML, the supplementary `.docx` numerical claims are anchored through the main text's Additional file 1 descriptor and deterministic kernel checks rather than a separate snapshot entry. The verified anomalies are strictly arithmetic and tabular alignment defects in reporting subgroup denominators and Table S2 column headers; they do not invalidate the qualitative barrier and driver taxonomy or the aggregate `N = 169` totals in Figure 1.
