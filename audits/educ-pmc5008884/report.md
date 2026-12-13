# Audit Report: Coming Out in Class: Challenges and Benefits of Active Learning in a Biology Classroom for LGBTQIA Students

- Work ID: `educ-pmc5008884`
- Track: `education-policy`
- DOI: `10.1187/cbe.16-01-0074`
- PMCID: `PMC5008884`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc5008884` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5008884&retmode=xml` (SHA-256: `af11b47b8b72ae8a0960eac2c6552020176e2e719fca35d28cad14a6ee0ad1f2`)

Cooper and Brownell (2016) report an exploratory qualitative interview study examining how undergraduate students who identify as lesbian, gay, bisexual, transgender, queer, intersex, or asexual (LGBTQIA) experience an active-learning biology course compared with traditional lecture courses. Participants were recruited by whole-class email from a single upper-level undergraduate biology course (`N = 181` enrolled students) at a large public research-intensive university in the U.S. Southwest. Lecture sessions of approximately 180 students met twice weekly (roughly 70% student-centered group activities), and weekly studio recitations of 45 to 60 students met at six-student tables (approximately 90% student-centered group work). Seven students volunteered and completed two semistructured interviews each (mid-term and within one month after course completion), conducted by K.M.C. and coded via content analysis and grounded theory by both authors under an approved IRB protocol. Table 1 provides a 23-term glossary, Table 2 profiles the seven pseudonymized interviewees (Sonja, Allan, Josephine, Margaret, Alex, Mar, and Florence), and Figures 1 and 2 are conceptual adaptations of Tinto's model of student departure. The 11-page supplemental PDF (`supp_15.3.ar37_CombinedSupMats.pdf`) contains only the reflection prompts and interview scripts for Interviews 1 and 2. JATS front-matter metadata record receipt on `2016-01-19`, revision receipt and acceptance on `2016-05-17`, PMC release on `2016-09-01` (Fall 2016 issue), and Pat Marsteller as Monitoring Editor.

## Audited Claims & Verbatim Quotes

All checked claims in `proof.json` are anchored directly to `pmc_pmc5008884` via Gate-A verbatim locators:

1. **Course enrollment and respondent share** (`chk_sample_contingency`):
   > "community. Students were informed that they would receive a gift card in return for participating. Of the 181 students enrolled in the course, seven students responded with an interest to participate in the interviews. This 3.9% of the class aligns with the national estimate of 3.6% of the population identifying as part of the LGBTQIA community ( Gates and Newport,"
2. **Editorial chronology** (`chk_review_timeline`):
   > "correspondence to: Sara E. Brownell ( sara.brownell@asu.edu ). Fall 2016 15 3 275056 ar37 19 1 2016 17 5 2016 17 5 2016 01 09 2016 09 09 2016 10 09 2016 © 2016 K. M. Cooper and S. E. Brownell."
3. **Handling editor identification** (`chk_editor_citation_stuffing`):
   > "Education Research Lab, School of Life Sciences, Arizona State University, Tempe, AZ 85287 Marsteller Pat Monitoring Editor *Address correspondence to: Sara E. Brownell ( sara.brownell@asu.edu"
4. **Qualitative data-collection methods and manuscript prose** (`chk_llm_prompt_residue`):
   > "opinions of these students are sufficient to begin to explore these questions. Data Collection We conducted two sets of semistructured interviews, all of which were conducted by one interviewer (K.M.C.). Each interview was audio-recorded,"

## Deterministic Forensic Verification

Four deterministic kernel checks in `audits/educ-pmc5008884/proof.json` evaluate the quantitative, editorial, bibliographic, and textual surface of `pmc_pmc5008884`:

1. **`chk_sample_contingency` (`contingency`, `REPRODUCED_CLEAN`)**: Representing the recruitment partition as a 1x2 table `[[7, 174]]` against reported course enrollment `181` confirms exact row-total conservation (`7 + 174 = 181`). Recomputing `7 / 181 * 100` yields `3.8674%`, which rounds to `3.9%` at one decimal place under standard half-up and half-even rounding.
2. **`chk_review_timeline` (`editorial_and_cartel_forensics`, `review_timeline_impossibility`, `REPRODUCED_CLEAN`)**: Evaluating JATS dates (`received_date = 2016-01-19`, `revised_date = 2016-05-17`, `accepted_date = 2016-05-17`, `published_date = 2016-09-01`) for an empirical article confirms monotonic ordering and an elapsed turnaround of `119` days, well outside the 0 to 2 day anomaly window.
3. **`chk_editor_citation_stuffing` (`editorial_and_cartel_forensics`, `editor_or_reviewer_citation_stuffing`, `REPRODUCED_CLEAN`)**: Parsing all 86 entries in the JATS `<ref-list>` and testing author surnames against the disjoint Monitoring Editor (`Marsteller`) yields `0` matched references (`0.0%`), below both the 6-reference and 25% concentration thresholds.
4. **`chk_llm_prompt_residue` (`llm_and_reference_forensics`, `llm_prompt_residue`, `REPRODUCED_CLEAN`)**: Full-text scanning across `pmc_pmc5008884` (`paper_studies_llms_or_prompts = false`) yields `0` raw or unquoted hits for unedited AI assistant prefatory or refusal boilerplate.

Beyond the four bundled kernel checks, manual verification confirmed internal consistency of all qualitative subgroup counts (`7` participants in Table 2; `2` transgender/queer participants Alex and Mar; `6` of `7` reporting higher comfort with an LGBTQIA instructor, with Sonja as the noted exception; `6` of `7` noting cognitive load when changing groups). All 23 reference entries carrying explicit DOIs resolved via Crossref to matching authors and titles with zero retraction or erratum notices (`Evidence Guide` flagged one reference, `10.1037/a0025508`, solely for a clean Hartgerink 2016 `statcheck` scan reporting `0` inconsistencies). Minor bibliographic formatting typos in non-focal metadata (Waldo & Kemp `10.1300/j082v34n02_04` printed with year `2012` instead of `1997`, Ullrich et al. `10.1016/s0022-3999(02)00481-6` printed with `CB4` for `CD4`, and Tinto `J High Educ` `1997;69:599-623`) still map to real published works by the cited authors.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each deterministic check defines exact boundary conditions under which an anomaly would be triggered. In `chk_sample_contingency`, reporting `3.9%` at one decimal place requires an underlying proportion in `[3.85%, 3.95%)`; for `N = 181`, only an integer numerator of `7` (`3.8674%`) satisfies that interval, whereas `6 / 181` (`3.3149%`, rounding to `3.3%`) or `8 / 181` (`4.4199%`, rounding to `4.4%`) would fail percentage conservation. In `chk_review_timeline`, an acceptance date earlier than `2016-01-19` (`delta_days < 0`) or within `0` to `2` calendar days of submission (`2016-01-19` to `2016-01-21`) would have produced an editorial timeline anomaly. In `chk_editor_citation_stuffing`, citing `Marsteller` in at least `22` of `86` references (`>= 25%` and `>= 6`) would have triggered an editorial concentration flag, compared with `0` observed citations.

## Falsification Checks & Alternative Explanations

Before classifying every check as clean, potential benign and structural alternatives were evaluated:

1. **Course headcount rounding**: Methods describes lecture sessions as `"~180 students"` while later stating `"181 students enrolled in the course"`. Using `180` instead of `181` yields `7 / 180 = 3.8889%`, which also rounds to `3.9%`; the discrepancy between `"~180"` and `"181"` is an explicit approximation followed by the exact enrollment denominator, not an arithmetic inconsistency.
2. **JATS publication date parsing**: Automated metadata extraction parses `Fall 2016` (`<season>Fall</season><year>2016</year>`) as `2016-01-01`, which superficially precedes the `2016-05-17` acceptance date. Inspecting the JATS `<pub-history>` confirms actual electronic release occurred on `2016-09-01` (`pmc-release`) and `2016-09-09` (`pmc-live`), eliminating any apparent chronology inversion.
3. **External benchmark accuracy**: The paper's citation of `3.6%` U.S. LGBT population share (Gates and Newport, 2015) and `70%` workplace discomfort (Human Rights Campaign Foundation, 2014) matches the cited Gallup and HRC reports.
4. **Statistical-test absence**: Precheck scanned `0` NHST statistics and `0` tabular mean/SD tuples because the study is purely qualitative; zero statistical tests or Likert summary scores were omitted or suppressed from Table 1 (glossary) or Table 2 (participant profiles).

## Limitations & Scope of Verdict

This audit is bounded strictly to the canonical JATS XML (`PMC5008884`), the 11-page supplemental interview-protocol PDF (`supp_15.3.ar37_CombinedSupMats.pdf`), Crossref/Evidence Guide bibliographic records for the 23 DOI-bearing references, and the two conceptual model figures. Because the study reports qualitative grounded-theory interviews (`N = 7`) with no inferential hypothesis tests, continuous summary tables, regression coefficients, or raw audio/transcript microdata, statistical kernels such as GRIM, GRIMMER, SPRITE, NHST recomputation, and regression consistency are not applicable. Anonymized interview transcripts are not publicly deposited, so thematic coding reliability between K.M.C. and S.E.B. cannot be independently re-executed from raw transcripts. Within the verifiable numerical, editorial, bibliographic, and textual surface of the published record, all audited quantities and provenance markers reproduce cleanly.
