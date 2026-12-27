# Audit Report: Long-term safety of adjunctive cenobamate in patients with uncontrolled focal seizures: Open-label extension of a randomized clinical study.

- Work ID: `clin-pmc8456960`
- Track: `clinical-trials`
- DOI: `10.1111/epi.17007`
- PMCID: `PMC8456960`
- Journal: Epilepsia

## Target Work & Canonical Source Anchors

- `pmc_pmc8456960` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8456960&retmode=xml` (SHA-256: `6ca2e8c66066aae7199140b78e772364b8fbadd9a94bb2d056201c02db438740`)
- `ctgov_nct01397968` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01397968` (SHA-256: `c2a33636691a7175673500bb012f8041017cb1ed4cde161072b4161fb92aa3da`)

The target article reports a single-arm open-label extension (OLE) of study YKP3089C013, a 12-week double-blind trial of adjunctive cenobamate in adults with uncontrolled focal seizures. The OLE enrolled 149 patients: 76 originally randomized to cenobamate and 73 to placebo (sum 149, printed). The data cutoff was July 1, 2019. Retention is shown as Kaplan-Meier estimates, and safety as counts and percentages of treatment-emergent adverse events (TEAEs). The article has two tables (Table 1, demographics; Table 2, TEAE summary) and four figures. No supplement is listed in the PMC record. The registry record was retrieved from ClinicalTrials.gov; no check in this bundle compares it with the article text.

The canonical source is the JATS XML of the article. Every quotation in the proof is taken from that XML with the verification tool. Figure images were not retrieved, so nothing printed only in a figure was tested.

## Audited Claims & Verbatim Quotes

The audit covered every count and percentage in Table 1 and Table 2, and the count-and-percentage pairs in the Results text. Pairs recomputed by hand and not sealed: 85/149 (57.0%) remaining in the study and the three "1.3%, 2/149" discontinuation reasons, all of which reproduce. Quotations are short and come from the cached XML.

- Table 1: sex, race, ethnicity, baseline antiseizure medication (ASM) count, seizure-type percentages and concomitant-ASM percentages, all of N = 149 ("n = 149").
- Table 2: any TEAE "133 (89.3)", serious TEAEs "38 (25.5)", severity "42 (28.2)", "70 (47.0)", "21 (14.1)", and TEAEs in at least 10% of patients, all of N = 149.
- Results 3.1: the transition and no-cenobamate breakdowns of the 76 cenobamate-arm patients ("(19/76)", "(56/76)", "(2/56)", "(5/56)", "(4/56)", "(80.4%, 45/56)") and "(13/19)".
- Results 3.2: discontinuation reasons "(19.5%, 29/149)", "(10.1%, 15/149)", "(5.4%, 8/149)", and the 79.4% continuing figure "(85/107)".
- Results 3.3: the last recorded dose distribution, nine categories, each printed as a count with a percentage of 149.
- Results 3.4: "(80/149)", "(39/149)" and "(61/80)".
- Results 3.5: the first sentence after the TEAE count: "TEAEs were primarily mild (28.2%, 42/133) or moderate (47.0%, 70/133) in severity."

The last quotation is the only text sentence in which a printed percentage does not reproduce on the printed denominator. It is the basis of the sealed findings below.

## Deterministic Forensic Verification

Nineteen contingency checks were run with the kernel. Seventeen reproduce: every printed count, row total and percentage matches its printed denominator to the printed decimals. Two fail, and both are sealed as discrepancies.

The two failing checks are `chk-text-teae-mild` and `chk-text-teae-moderate`. The sentence prints 28.2% with 42/133. On 133, 42 gives 31.6% (31.58%, derived), so the printed pair fails by 3.4 percentage points, far outside the half-unit tolerance of 0.05 points. The same sentence prints 47.0% with 70/133. On 133, 70 gives 52.6% (52.63%, derived), a gap of 5.6 points. Neither printed percentage can be produced by any whole count out of 133: 28.2% would need a count between 37.44 and 37.58, and 47.0% a count between 62.4 and 62.6 (both derived from the rounding interval).

The same percentages do reproduce on N = 149, the denominator that Table 2 prints for the same severity rows. 42/149 = 28.19% (rounds to 28.2) and 70/149 = 46.98% (rounds to 47.0). The printed 133 is the TEAE-patient total, since 42 + 70 + 21 = 133 (derived). The discrepancy is therefore in the denominator printed in the sentence, not in Table 2.

Passing checks include the following. Table 1 sex, race, ethnicity and baseline-ASM counts sum to 149, and every printed percentage reproduces at one decimal (for example 99/149 = 66.4%, 137/149 = 91.9%, 70/149 = 47.0%). Table 2 any-TEAE (133/149 = 89.3%) and serious-TEAE (38/149 = 25.5%) percentages, the severity percentages on N = 149, and the TEAE rows of at least 10% all reproduce. The last-recorded-dose distribution sums to 149 and reproduces (for example 39/149 = 26.2%). The Results 3.1 breakdowns (19/76 = 25.0%, 56/76 = 73.7%, 2 + 5 + 4 + 45 = 56) reproduce. Also reproducing are 13/19 = 68.4%, 61/80 = 76.25% (printed 76.3%, a value on a half-unit boundary that reproduces with half-up rounding), 85/107 = 79.4%, and the discontinuation counts 29, 15 and 8 out of 149.

Rows that sit near a threshold: 61/80 (76.25%, half-up rounding applied), and three Table 2 rows of 16/149 = 10.74%, printed as 10.7, which reproduce with a margin of 0.04 points. The two Table 1 blocks whose categories overlap (seizure types and concomitant ASMs) were tested on percentages only, because their categories are not mutually exclusive and no total is printed.

Cross-checks by hand, not kernel checks: the abstract's dizziness 32.9% (49/149), headache 26.8% (40/149) and somnolence 21.5% (32/149) match Table 2. The Discussion's 79% continuing figure matches 79.4%. The Discussion's 1-year (73%) and 2-year (67%) retention match Results 3.2. The serious-TEAE count of six for seizures in the Discussion matches Results 3.5.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism of the two discrepancies is a denominator label. Table 2 uses N = 149 and the sentence uses 133. A rerun on the other printed denominators gives the following, all derived from printed counts. On N = 149, the sentence's percentages reproduce, and the implied counts are 42.0 for 28.2% and 70.0 for 47.0%. On 133, no integer count reproduces either percentage. Under the kernel's rounding tolerance (half a unit in the last printed decimal, 0.05 percentage points), the 133 readings are off by 3.4 and 5.6 points, so the rounding tolerance does not explain them.

No sensitivity analysis changes the headline. The abstract's TEAE percentages (any TEAE, dizziness, headache, somnolence) reproduce on N = 149, and the Results 3.5 severity sentence is not repeated in the abstract or key points. The discrepancies therefore do not change any figure in the abstract.

## Falsification Checks & Alternative Explanations

Benign alternatives for the two failing checks were tested. First, a different denominator: 149 reproduces, which is consistent with the table, so the printed 133 is the only element that fails; this does not clear the check, because the sentence prints 133 explicitly and no footnote states that the severity percentages use a different base. Second, a rounding convention: half-up and half-even rounding both give the same result at these values, so no convention reproduces 28.2% or 47.0% on 133. Third, a footnote: Table 1 footnote a states that patients may be reported in more than one category, and Table 2 has only abbreviations. Neither footnote gives a denominator for the severity percentages.

Other points in the Results were examined and are not sealed. They are listed here with the reason.

- Results 3.1: 201 completers less 43 at non-OLE sites gives 158 (reproduces). The article then says 149 of the 158 entered the OLE. The text does not state what happened to the other nine, and Figure 3, which shows patient disposition, was not examined. No kernel check can test a flow whose parts the text does not say make up the total.
- Results 3.2 and Discussion: the median duration of 6.25 years (325 weeks) among all 149 patients cannot be checked by a kernel. Arithmetic on printed values shows a tension: the 85 patients still in the OLE are printed with a range starting at 6.4 years, so at most 64 patients (149 less 85, derived) can have a duration below 6.4 years. The median of 149 durations is the 75th-ranked value, so it must be at least 6.4 years, which is above the printed 6.25 years (325 weeks). This holds unless the two groups use different duration measures, which the text does not state.
- Results 3.3: the nine dose counts sum to 149, the whole population. The closing words "in patients who had discontinued treatment" can be read as describing only the four patients at 0 mg/day, so no discrepancy is recorded.
- Results 3.5: dizziness "mild (44.9%) or moderate (51.0%)", headache "mild (80.0%) or moderate (20.0%)" and somnolence "mild (56.3%) or moderate (43.8%)" reproduce on their stated denominators of 49, 40 and 32 with derived counts (22, 25, 32, 8, 18 and 14). The counts are not printed, so no kernel check was run on them.
- Kaplan-Meier percentages (73, 67, 63, 61, 60 and 59%) and the 92, 87, 83 and 82% conditional continuation values were not tested. They depend on censoring that the text does not tabulate.
- Patient-years (652.8), median weeks, onset medians and the 9.0, 11.0 and 12.3 month completers depend on participant-level values that are not printed.
- Discontinuation in the double-blind period (11/113 = 9.7%; 10/109 = 9.2%) reproduces. The denominators 113 and 109 are not reconciled with the 201 completers in the text, and no check uses them.

## Limitations & Scope of Verdict

The verdict covers arithmetic consistency of the printed counts, percentages and the sentences that pair them, from the article's XML text and two tables. It does not evaluate the trial design, the retention method, the handling of censoring, or the conclusions about safety and tolerability.

Figures 1 to 4 were not retrieved and were not examined. Figure 1 and Figure 2 are Kaplan-Meier plots, Figure 3 is the disposition chart, and Figure 4 is a comparison of retention across other trials. Figure-only values are untested. No supplement is listed in the PMC record, so none was tested. The ClinicalTrials.gov record was retrieved; no check compares its enrolment, dates or outcome list with the article.

Nineteen contingency checks were run; seventeen reproduce and two discrepancies are sealed as findings. Two items are listed as inconclusive in the examination inventory: the nine patients unaccounted for in the participant flow, and the median duration. These are not kernel checks, and this report does not resolve them. The two sealed discrepancies concern the printed denominator of one sentence in Results 3.5. Their size is 3.4 and 5.6 percentage points, and they do not change any abstract figure. The overall verdict is FINDING_CONFIRMED on that basis.
