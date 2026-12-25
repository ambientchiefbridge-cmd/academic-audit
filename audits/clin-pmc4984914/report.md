# Audit Report: Phase I trial of mipsagargin in advanced solid tumours

- Work ID: `clin-pmc4984914`
- Track: `clinical-trials`
- DOI: `10.1038/bjc.2016.72`
- PMCID: `PMC4984914`
- Journal: British Journal of Cancer (2016)

## Target Work & Canonical Source Anchors

The target is an open-label, multicentre phase I first-in-man study of mipsagargin, a PSMA-activated thapsigargin prodrug, given intravenously on days 1, 2 and 3 of 28-day cycles to patients with advanced solid tumours. The study reports safety, a two-stage dose escalation, an expansion cohort at the recommended phase II dose, pharmacokinetic parameters and progression-free survival. The canonical source is the PMC JATS XML for PMC4984914, cached as `PMC4984914_fullText.xml`, with its hash recorded in `source_snapshot.json`. The article prints ten tables: a dose schema (Table 1), baseline characteristics and dose levels (Tables 2A and 2B), adverse-event tables (Tables 3A to 3D), pharmacokinetic parameters (Table 4), and progression-free survival tables (Tables 5A and 5B). The registry record cited in the paper is NCT01056029; a cached copy exists, but no registered-outcome claim was compared with it. No supplement was present in the cache. Figures were not read as data.

## Audited Claims & Verbatim Quotes

The enrolment claims were checked first. The abstract and Results give 44 treated patients, 28 in escalation and 16 in expansion. Table 2B prints 28 patients across eight escalation dose levels (3+3+3+3+3+4+6+3, derived 28) and 16 in the expansion cohort, so these reconcile.

The renal claim is the one sealed discrepancy. The Safety section states:

> "Three (8.8%) patients experienced an AE with the preferred term of renal injury, including two of Grade 2 in severity"

Table 3B prints the same term as "Renal injury 3 (6.8)", and the denominator of 44 is printed in the Results ("A total of 44 patients were treated") and in Table 2A.

The adverse-event statements were checked against Tables 3A to 3D. The Safety section states:

> "All other AEs, including those related and unrelated to mipsagargin administration, of Grade ⩾3 occurred in >10% of patients."

The sentence before it states that GGT elevation was "the only AE of Grade ⩾3 occurring in at least 10% of patients".

The progression-free survival statement reads:

> "among the 12 patients with SD as best response, progression-free survival (PFS) was considerably higher: 129 days with 8 patients censored at the date of last study visit (Table 5A)."

The Pharmacokinetics section states that clearance "is >1% of hepatic blood flow of patients (i.e., clearance was very low relative to hepatic blood flow)".

## Deterministic Forensic Verification

Rows run: all 21 adverse-event rows of Table 3A (four grade counts, total and percentage each), all rows of Tables 3B, 3C and 3D (count and percentage), and the Table 2A rows (sex, race, ECOG, tumour type and prior therapy). Each count and percentage was checked against the denominator of 44 by exact arithmetic at one decimal, or at integer precision where the table prints integers (derived). Every printed percentage in Tables 3A to 3D and the sex, race, ECOG and prior-therapy rows reproduces; the tumour-type percentages reproduce at integer precision. The Table 3A grade counts sum to each printed total, because each patient is counted once at the highest grade.

Sealed checks: two.
- `chk-renal-injury-percent` (contingency): the text's 8.8% for three patients does not reproduce from a denominator of 44. Three of 44 is 6.82%, which rounds to 6.8 (derived). The discrepancy is FINDING_CONFIRMED.
- `chk-tbl3a-ae-counts` (contingency, substantive pass): all 21 Table 3A rows, with grade counts summing to the printed totals and each total reproducing its printed percentage of 44 at one decimal.

Derived figures used in the text: 17 of 44 is 38.6%; 29 of 44 is 65.9%; 4 of 44 is 9.1%; 12 of 42 is 28.6%; the mean of the twelve Table 5A progression-free survival values is 129.0 days; the mean of the five part 2 hepatocellular values in Table 5B is 166.4 days, which rounds to the printed 166.

Not sealed, with reasons: the censored count, the ">10%" threshold sentence, the Table 3B header threshold and the hepatic blood flow sentence are described under the Falsification section. Each is either a non-numeric statement or depends on a count that the paper prints only as a symbol or does not print at all.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the renal percentage, the count and denominator that the printed 8.8% implies can be tested. With a denominator of 44, no integer count gives 8.8%: three gives 6.8% and four gives 9.1% (derived). The printed 8.8% is reproduced by three patients out of 34 (3/34 = 8.82%, derived). The paper does not state any group of 34 patients. The Safety section, the adverse-event tables and the baseline table all use the 44 treated patients. The counterfactual value is therefore 6.8% under the paper's own denominator, a difference of 2.0 percentage points. The count of three is consistent with Table 3B, the Safety text and the renal-injury description (two of grade 2 and one of grade 3).

For the Table 3A pass check, the counterfactual changes nothing: each total equals the sum of its grade counts, and each percentage reproduces from 44. No value was inferred from a figure.

## Falsification Checks & Alternative Explanations

Renal percentage. The benign alternative of a different denominator was rerun. Denominator 34 reproduces 8.8%, but the paper does not state it, and it contradicts the 44 used for the same term in Table 3B. The table footnote for Table 3B defines only the AST abbreviation and gives no denominator. The statement that all treated patients were included in the safety analysis (Statistical considerations) rules out an unstated exclusion from the denominator. No alternative clears the check, so it is recorded as FINDING_CONFIRMED.

Table 3A pass. The table footnote states that counts are the number of patients at the highest grade experienced, which supports the row-sum check. The Methods quote in the falsification field is that footnote.

Unsealed items, with reasons.
1. Censored count. The text says "8 patients censored" among the 12 patients with stable disease. Table 5A marks six observations with superscript a (01-012, 01-017, 01-022, 03-031, 03-037 and 03-044). The censored count is printed only as markers, so no literal can be bound, and it was not sealed. The discrepancy is noted here as a count of six derived from the markers against eight in the text.
2. Threshold sentence. The text says all other grade 3 or higher adverse events occurred in more than 10% of patients. Table 3C prints 9.1% (AST increased, anaemia, hyperkalaemia) and 6.8% (renal failure, thrombocytopenia, abdominal pain, ascites), all below 10%. The same paragraph says GGT elevation was the only such event at 10% or more. No kernel tests a threshold statement, so it was not sealed.
3. Table 3B header. The header reads "at least 3 (>10%)", but 3 of 44 is 6.8%. The text instead says "at least 5 (>10%)", which is consistent with the printed counts. The header is internally inconsistent; no kernel tests a header threshold.
4. Hepatic blood flow. The Pharmacokinetics section states that clearance of 199 ml/h/m2 is ">1% of hepatic blood flow" and also that it is "very low". Hepatic blood flow is not printed in the paper, so the percentage cannot be computed. The wording is noted without a kernel test.
5. Mean progression-free survival. The text's 129 days equals the arithmetic mean of the twelve Table 5A values (derived), although the text does not name the statistic. The 166-day mean for five part 2 hepatocellular patients rounds correctly from the Table 5B values.
6. Median in the Discussion. The Discussion calls the same 129 days a "median PFS". The median of the twelve printed values is 112 days (derived), and a Kaplan-Meier reading with the marked censoring puts the median between 119 and 133 days. The number is the mean, so the Discussion label does not match. No kernel recomputes a mean or median from listed values, so it was not sealed.
7. The 209-day figure. The text gives 209 days for hepatocellular patients who received more than 2 cycles. The Table 5B patients beyond 56 days average 248.7 days (derived), and including the 52-day patient gives 199.5 days. The patients behind this figure are not listed, so it was not sealed.

## Limitations & Scope of Verdict

The verdict covers the cached JATS XML and the printed tables and text in it. The PDF was not compared with the XML. No supplement was present in the cache, and the registry record for NCT01056029 was not compared with any outcome statement. The overall progression-free survival (median 52.0 days, n = 42, Q1 50.0 and Q3 112.0) and the pharmacokinetic summary statistics were not recomputed from patient-level data, which are not printed. The Table 4 values were not refitted. The coefficient of variation values (45.4% and 39.2%) and the dose-proportionality estimate (2.02-fold, 95% CL 1.86 to 2.19) have no printed source table and were not checked.

The sealed FINDING concerns one percentage in the Safety text. It does not change the reported dose-limiting toxicity, the recommended phase II dose or the conclusion of acceptable tolerability, so the headline impact is recorded as does_not_affect_headline. The Table 3A pass check supports the adverse-event counts only. Unsealed items 1 to 7 are text statements that the sealed checks do not cover.
