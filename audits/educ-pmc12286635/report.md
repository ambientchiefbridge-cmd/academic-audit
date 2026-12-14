# Audit Report: Undergraduate Biology Students' Climate Change Communication Experiences Indicate a Need for Discipline-Based Education Research on Science Communication Education about Culturally Controversial Science Topics

- Work ID: `educ-pmc12286635`
- Track: `education-policy`
- DOI: `10.1187/cbe.23-07-0134`
- PMCID: `PMC12286635`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

The target is a 2025 research article in CBE life sciences education. Its abstract reports a survey of 191 biology students at 38 universities, 25 of whom were later interviewed. The only canonical source is the JATS XML record `pmc_pmc12286635`, retrieved from NCBI efetch and recorded with SHA-256 `7461bfa9ebe9006ae565f06e3cbf06d923730af501c7842c9b7098a98fcd92f3` in `source_snapshot.json`. The cached record contains seven tables and one figure. Precheck reported one supplement file, which was not opened.

The study is primarily descriptive. Its quantitative content is a set of percentages printed against stated denominators, and its qualitative content is theme frequencies from written responses and interviews. Only the percentage blocks in Table 1 are deterministic enough to recompute from the printed values.

## Audited Claims & Verbatim Quotes

The abstract states the sample: "We surveyed 191 biology students at 38 universities about their climate change communication frequency and preparedness." It also states: "We interviewed 25 of the survey participants."

The Table 1 caption reads "Demographic breakdown of students in this study. Survey % ( n = 191)". The audited claims are the printed Table 1 percentages for the religion block (eight categories) and the political identity block (three categories), each stated against the 191-respondent denominator.

The XML flattens table cells into one text run per row. For the religion row the eight labels and eight values appear in the same order, so the label-to-value pairing used here is inferred from position.

## Deterministic Forensic Verification

Printed values are the one-decimal percentages in Table 1. Derived values are the integer counts. For each block I tested every integer count k from 0 to 191 and kept those for which 100k/191, rounded to the printed number of decimals, equals the printed value under the kernel's rounding variants.

The religion block has a unique count vector: 81, 7, 7, 5, 3, 7, 74, 7, which sums to 191. The political identity block has a unique count vector: 116, 54, 21, which sums to 191. Both were run through the `contingency` kernel check with `reported_percentages` and `stated_subject_n` set to 191. Both returned REPRODUCED_CLEAN, with grand total 191 and no anomalies.

The other five Table 1 blocks (gender, race/ethnicity, year, major, and career) do not reproduce at n = 191 when their trailing ".0" is read as one-decimal precision. They do reproduce at n = 191 when the values are read as whole-number percentages printed with a trailing ".0": an integer count vector summing to 191 exists for each block (for example gender 31, 151, 8, 1; major 158 or 159, 24 or 25, 7 or 8). The precision of those rows is therefore ambiguous, and they were not entered as checks. Two cells are printed at two decimals: Woman 79.05 equals 151/191 = 79.058 truncated rather than rounded, and Multiracial 8.05 matches neither 15/191 = 7.85 nor 16/191 = 8.38 at two decimals, although both round to 8 at whole-number precision. These are discrepancies I did not count.

Tables 3 to 6 use n = 25. Every printed integer percentage there is a multiple of 4, which is what k/25 produces. This is consistent but is an integer-precision GRIM-type pattern, so I did not count it as substantive. Table 2 (n = 125, multi-coded themes) reproduces at 82.4 (103/125) and 16.0 (20/125). Its values 55.4 and 29.3 do not reproduce at 125; the nearest achievable values are 55.2 (69/125) and 29.6 (37/125).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism tested is count reconciliation. If a printed percentage is correct for sample size 191, some integer count must produce it at the printed precision. The two counted blocks satisfy this for every cell, and their counts add to the stated total.

For the two counted blocks, the kernel tolerance is two half-units (0.10 point at one decimal). A cell would be flagged only if no integer count k gives 100k/191 within that tolerance of the printed value. With the derived counts, every religion and political identity cell is within the printed rounding interval, so no cell in either block is near the threshold. Adjacent achievable values at n = 191 are 100/191 = 0.52 point apart, so each one-decimal cell is a real constraint: only about one printed value in five is achievable at this sample size.

For the uncounted rows, the result depends on the precision assumed. Read at one decimal, the gender, race, year, major, and career blocks each contain a cell outside every achievable value; read at whole-number precision, all five reproduce. The paper does not state which precision was intended, so no verdict is drawn on those rows. In Table 2 (n = 125), 55.4 and 29.3 are not achievable at n = 125 (nearest 55.2 = 69/125 and 29.6 = 37/125), while the other eight printed values reproduce exactly. Table 2 codes multiple themes per response and the paper does not state whether every response was codable for every theme, so these two isolated cells are recorded as uncounted discrepancies.

No value in this report was read off a figure image. Figure 1 was not used. The diagram is schematic and carries no numbers from the paper.

## Falsification Checks & Alternative Explanations

Several benign explanations were considered. First, the non-reproducing rows may use a denominator other than 191, such as item non-response. I tested every integer denominator from 100 to 399. At one-decimal precision the gender and race blocks reproduce at none of these denominators; at whole-number precision they reproduce at 191. The year, major, and career blocks reproduce at n = 191 under whole-number precision, which is the simpler explanation. Second, a transcription problem in the flattened XML could explain a row. The counted religion pairing depends on label order, and a misordering would make the reconciliation fail, so the pass is evidence that the order is consistent. Third, the 79.05 cell in the gender block matches 151/191 = 79.058 at two decimals. That is a truncation pattern, so it is not counted.

The falsification field for the REPRODUCED_CLEAN verdict is the methods sentence "We surveyed 191 biology students at 38 universities about their climate change communication frequency and preparedness." It supports the stated denominator. Reference-level citation checks were not completed because the citation service returned HTTP 429 during precheck.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers two checks: the religion and political identity count reconciliations in Table 1. It does not state that the remaining Table 1 rows, Table 2 cells, or the qualitative theme percentages in Tables 3 to 6 are correct. The interview coding, the survey instrument, and the supplement were not audited. The counts used in the checks are derived from printed percentages, not printed in the paper, and the verdict is limited to what those derivations show.
