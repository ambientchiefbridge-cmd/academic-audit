# Audit Report: The impact of artificial intelligence on learner–instructor interaction in online learning

- Work ID: `educ-pmc8545464`
- Track: `education-policy`
- DOI: `10.1186/s41239-021-00292-9`
- PMCID: `PMC8545464`
- Journal: International journal of educational technology in higher education

## Target Work & Canonical Source Anchors

- `pmc_pmc8545464` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8545464&retmode=xml` (SHA-256: `20c74c108ba7fb9f3aea270bdadbbf515b4a2c60adf1e64ed0819ffef9bb543d`)

Seo et al. (2021) is an exploratory qualitative study using Speed Dating with four-cut storyboards to examine how students and instructors perceive artificial intelligence (AI) systems affecting learner–instructor interaction in online higher education. The study proceeds in two stages: (1) storyboard ideation by six human–computer interaction (HCI) designers (four faculty and two PhD candidates) followed by validation interviews with six AI experts (Table 7), yielding 11 AI system scenarios across communication, support, and presence (Table 2); and (2) semi-structured Speed Dating interviews with 12 undergraduate students across 11 majors (Table 3) and 11 instructors across nine subjects (Table 4), analyzed via reflexive thematic analysis.

Canonical JATS XML metadata record manuscript receipt on `2021-04-20`, acceptance on `2021-07-29`, and electronic publication on `2021-10-26` (100-day turnaround). The study reports no null-hypothesis significance tests (`p`-values), regression models, confidence intervals, or quantitative survey scores; quantitative reporting is limited to participant counts, summary means and standard deviations for experience and interview durations, Table 3/4/7 participant rosters, and in-text thematic counts (`x out of 12` students or `x out of 11` instructors). Public materials linked in the article point to an OSF view-only repository (`https://osf.io/3aj5v/?view_only=bc5fa97e6f7d46fdb66872588ff1e22e`) hosting storyboards and example qualitative codes rather than quantitative microdata.

## Audited Claims & Verbatim Quotes

All audited numerical claims and metadata anchors were extracted directly from `pmc_pmc8545464`:

1. AI experts' research and teaching experience (`Sec5`):
   > "learner-instructor interaction, we enacted additional interviews with six AI experts with an average of 10.8 years (SD = 7.8 years) of research experience and 8 years (SD = 6.2 years) of teaching experience (see Appendix A , Table 7 , for details)."
2. AI experts' interview duration (`Sec5`):
   > "The interviews lasted around 41 min on average (SD = 7.3 min). Each AI expert was compensated 100 Canadian dollars for their time."
3. Speed Dating interview duration (`Sec5`):
   > "The entire interview lasted around 50.9 min (SD = 10.7 min), with 3-5 min spent to share each storyboard and probe participants on its specific implications."
4. Review timeline (`article-meta/history`):
   > `received`: `2021-04-20`; `accepted`: `2021-07-29`; `epub`: `2021-10-26`.
5. Competing interests and funding (`notes`, `funding-group`):
   > "This study was financially supported by Seoul National University of Science & Technology."
   > "The authors declare that they have no competing interests."
6. Additional audited passages examined during falsification screening (`Sec5`, `Sec11`, `Tab4`):
   > "six designers from our lab (four faculty members and two PhD candidates) with an average of 15.4 years (SD = 4.7 years) of design experience in human-computer interaction (HCI)."
   > "Similarly, other instructors (five out of 12)—primarily those in humanities-based fields—were concerned “it may take the creativity away"
   > `Tab4` row `I7`: `Occupational Therapy | 45 years | 50 | 51 | W`.

## Deterministic Forensic Verification

Seven deterministic checks were executed in `proof.json` against `pmc_pmc8545464`, and all seven returned `REPRODUCED_CLEAN`:

- `chk-1` (`grimmer`, `n = 6`, mean `10.8`, SD `7.8`, `mean_decimals = 1`, `sd_decimals = 1`, `sample_sd = True`): Reproduces cleanly (`feasible = True`). Cross-checking against Table 7's six integer research-experience values (`[11, 15, 24, 3, 8, 4]`) yields sum `65`, exact mean `10.8333` (rounds to `10.8`), and exact sample SD `7.8337` (rounds to `7.8`).
- `chk-2` (`grimmer`, `n = 6`, mean `8`, SD `6.2`, `mean_decimals = 0`, `sd_decimals = 1`, `sample_sd = True`): Reproduces cleanly (`feasible = True`). Cross-checking against Table 7's six integer teaching-experience values (`[2, 5, 18, 10, 2, 11]`) yields sum `48`, exact mean `8.0`, and exact sample SD `6.2290` (rounds to `6.2`).
- `chk-3` (`grimmer`, `n = 6`, mean `41`, SD `7.3`, `mean_decimals = 0`, `sd_decimals = 1`, `sample_sd = True`): Reproduces cleanly (`feasible = True`, integer-minute witness sum `244`, sum of squares `10186`, exact sample SD `7.2595`).
- `chk-4` (`grimmer`, `n = 23` combining 12 students and 11 instructors, mean `50.9`, SD `10.7`, `mean_decimals = 1`, `sd_decimals = 1`, `sample_sd = True`): Reproduces cleanly (`feasible = True`, integer-minute witness sum `1170`, sum of squares `62014`, exact sample SD `10.6528`).
- `chk-5` (`editorial_and_cartel_forensics`, mode `review_timeline_impossibility`): Monotonic chronology (`2021-04-20` -> `2021-07-29` -> `2021-10-26`, turnaround `100` days) with zero anomalies.
- `chk-6` (`llm_and_reference_forensics`, mode `llm_prompt_residue`): Full-text scan of `PMC8545464` returned zero unquoted conversational AI assistant boilerplate or refusal matches.
- `chk-7` (`funding_coi`, mode `intra_xml_industry_funder_omission`): Declared university funding (`Seoul National University of Science & Technology`) does not match any omitted industry sponsor contradicting the no-competing-interests statement.

In addition, independent OpenAlex metadata queries across all 27 bibliography entries carrying explicit DOIs confirmed that 27/27 DOIs resolve to matching author surnames and titles with `is_retracted = false`. Table 3 (`12` students across `11` unique majors) and Table 4 (`11` instructors across `9` unique subjects) match the sample descriptions in `Sec5`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Because Table 7 reports the individual experience values for all six AI experts, `chk-1` and `chk-2` verify exact arithmetic identity rather than mere existence of a feasible witness. For `chk-3` and `chk-4`, integer-minute rounding leaves multiple valid sample configurations; for instance, `chk-4` (`N = 23`, mean `50.9` min) permits sums from `1170` (`50.8696`) to `1171` (`50.9130`) and sample SDs within `[10.65, 10.75)`. Under alternative rounding assumptions (for example, `mean_decimals = 1` on `8.0` or population SD `ddof = 0`), Table 7 raw values yield population SDs `7.1511` and `5.6862`, confirming that the authors used Bessel-corrected sample standard deviations (`n - 1`) throughout.

## Falsification Checks & Alternative Explanations

Before finalizing the `REPRODUCED_CLEAN` verdict, three potential anomalies observed during manual inspection were evaluated against benign explanations and kernel boundaries:

1. **HCI designers' mean experience (`15.4` years, `N = 6`)**: Under strict integer-year granularity (`items_per_score = 1`), `6 * 15.4 = 92.4` lies between integer sums `92` (`15.33` years) and `93` (`15.50` years). However, design experience in years is a continuous time duration that can be reported in fractional years or months (e.g., `92.4` total years across six designers), not a discrete integer count or Likert item score. Because integer granularity is not guaranteed by the underlying measurement, GRIM cannot establish an arithmetic impossibility here.
2. **Instructor denominator typo in `Sec11` (`"five out of 12"`)**: The participant roster (Table 4) and all other instructor counts in the paper (`"five out of 11"`, `"10 out of 11"`, `"All 11 instructors"`, `"nine out of 11"`) establish `N = 11` instructors and `N = 12` students. The single phrase `"other instructors (five out of 12)"` in `Sec11` swaps the student sample denominator (`12`) into an instructor sentence, which is an observable copy-editing error rather than a statistical test discrepancy.
3. **Table 4 row `I7` experience-age pair (`45 years` teaching experience, age `51`)**: Across all other instructors (`I1`–`I6`, `I8`–`I11`), `Age - Experience` ranges from `23` to `36` years, whereas `I7` implies `51 - 45 = 6` years. While inconsistent with typical career progression and plausibly a typographical entry (such as `4.5`, `15`, or `25` years, or age `61`/`71`), this demographic table entry does not enter any summary statistic or statistical model in the paper.

## Limitations & Scope of Verdict

This audit is bounded to the canonical JATS XML of `PMC8545464` and OpenAlex metadata for its 27 DOI-bearing references. Because the study is qualitative and reports no inferential statistics, survey scales, or quantitative datasets, quantitative verification is confined to the four reported `(mean, SD)` pairs, participant table counts, bibliographic DOIs, review timeline dates, full-text LLM boilerplate screening, and competing-interest consistency. The external OSF link containing qualitative storyboards and example coding excerpts was not downloaded or re-coded, and the 35 bibliography entries without explicit DOIs (books, conference proceedings, dissertations, and web articles) were not exhaustively resolved via multi-database search. Accordingly, `REPRODUCED_CLEAN` reflects clean verification across all seven applicable deterministic checks while documenting the two minor prose/table copy-editing discrepancies noted above.
