# Audit Report: Placebo-controlled randomized clinical trial of fish oil's impact on fatigue, quality of life, and disease activity in Systemic Lupus Erythematosus

- Work ID: `clin-pmc4538741`
- Track: `clinical-trials`
- PMCID: `PMC4538741`
- Trial registration: `NCT02021513`
- Journal: Nutrition Journal

## Target Work & Canonical Source Anchors

The canonical sources are the PMC JATS XML full text for PMC4538741 (`pmc_pmc4538741`, `jats_xml`, SHA-256 `5dd5eea0420a7720b87bdbe549dfb018c0ad53d6bc1f47ba48256105e8431f2a`) and the ClinicalTrials.gov v2 study record for NCT02021513 (`ctgov_nct02021513`, `clinicaltrials_json`, SHA-256 `40a918d5912822907cc3214089f4742845d446e495f2cbd64f50bba7f6b7c368`), both listed in `source_snapshot.json`. The article reports a single-blind, placebo-controlled randomized trial in 50 patients with systemic lupus erythematosus, randomized 1:1 to fish oil or olive oil placebo for six months. The Methods state that 25 patients were randomized to each arm, and 32 patients completed the study (18 fish oil, 14 placebo).

The precheck run reported three tables, five figures, one NCT identifier, no supplements, and no retracted references. The registry record lists a single primary outcome, "Metabolomic profile," with a start date of 2012-01, a primary completion date of 2013-06 (type ACTUAL), and a first-submitted date of 2013-12-13. The article states the registration identifier and the registration date, "registered 13 December 2013."

## Audited Claims & Verbatim Quotes

The registration claim is quoted from the abstract: "Trial registration ClinicalTrials.gov Identifier: NCT02021513 (registered 13 December 2013)." The registry comparison described below as an observation relies on this sentence together with the registry record.

The randomization denominator is quoted from the Methods: "A total of 50 patients were randomized, 25 to fish oil and 25 to olive oil placebo." Checks 2 through 6 use this sentence as their justification.

The side-effect dropout claim is quoted from the Results: "Side-effects that were cited as the cause for dropout were all gastrointestinal (2 fish oil and 5 placebo p = 0.42) and not significant (burping, 1 in each arm p > 0.99; nausea, 3 in the placebo group, p = 0.23; diarrhea, 1 in the fish oil group, p > 0.99; and abdominal pain, 1 in the placebo group, p > 0.99)." The pill-burden dropout claim reads: "requirement to take what was considered too many pills by patients including 2 in the fish oil group and 3 in the placebo group (p > 0.99)."

The baseline table claims are quoted from Table 1. The verified text reads: "Sex, female 22 (88 %) 20 (80 %) 11 (79 %) 14 (78 %)" and "Ethnicity Hispanic/Latino 11 (44 %) 11 (44 %) 7 (50 %) 8 (44 %) Black/African American 13 (52 %) 14 (56 %) 6 (43 %)." The column order is All placebo, All fish oil, completers placebo, and completers fish oil.

The Conclusions claim is quoted from the abstract: "In this randomized, placebo-controlled 6-month trial, SLE patients randomized to fish oil supplementation demonstrated improvement in their PGA, RAND SF-36, and some circulating inflammatory markers." Its statistical support is discussed below.

## Deterministic Forensic Verification

Five contingency checks (checks 2 through 6) were scored, and all five returned REPRODUCED_CLEAN, so the overall verdict is REPRODUCED_CLEAN. An earlier draft also scored a registry comparison (check 1) as an endpoint divergence. On review it was removed from the scored checks and is reported here as an observation only.

Registry observation (not scored). The registry's only primary outcome is "Metabolomic profile," with fatigue (FSS), SF-36, and SELENA-SLEDAI listed as secondary outcomes. The article does not label a primary outcome. Its stated objective is to evaluate fish oil's effect on clinical measures of fatigue, quality of life, and disease activity, which are the registry's secondary outcomes, and the abstract also reports circulating inflammatory markers, which fall within the registry's description of the metabolomic primary. Because the article names no primary outcome, any comparison requires mapping its objective onto a primary outcome, and that mapping is an inference rather than a printed claim. The registry dates show a start of 2012-01, a primary completion of 2013-06 (ACTUAL), and a first submission on 2013-12-13, which the article states as its registration date. The registration was therefore made after the listed completion date, a fact readers can see from the registry but which the article does not discuss.

Check 2 (contingency, GI dropout p = 0.42) used a 2x2 table of gastrointestinal side-effect dropouts, 2 of 25 fish oil and 5 of 25 placebo. The Fisher exact two-sided p value for that table is 0.4174 (computed with SciPy), which rounds to the printed 0.42. The kernel accepted it as REPRODUCED_CLEAN. The denominators of 25 per arm are the randomized totals, not the dropout totals. The dropout totals derived from the completer counts (7 fish oil and 11 placebo) give a Fisher p of 0.637, which does not reproduce the printed value. The printed p value therefore appears to correspond to the randomized arms rather than to the dropouts, and the article does not state which denominator was used.

Check 3 (contingency, nausea p = 0.23) used 0 of 25 fish oil and 3 of 25 placebo. The Fisher exact two-sided p value is 0.2347, which rounds to the printed 0.23. The article does not state the fish oil count for nausea; the value 0 is implied by the sentence "nausea, 3 in the placebo group."

Check 4 (contingency, pill burden p greater than 0.99) used 2 of 25 and 3 of 25. The Fisher exact two-sided p value is 1.000, which is consistent with the printed inequality.

Check 5 (contingency, sex in the all-randomized groups) used 22 of 25 and 20 of 25 female participants. The printed percentages 88 and 80 match the exact values 88.0 and 80.0. Check 6 (contingency, ethnicity in the all-randomized groups) used the three printed categories per arm, which sum to 25 in each arm (11 + 13 + 1 and 11 + 14 + 0). The printed percentages 44, 52, 4, 44, 56, and 0 match the exact values. Derived percentages were computed by me.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the two recomputation paths. Printed counts in the Results text and Table 1 feed the contingency kernel, which recomputes Fisher and chi-square p values and percentages. The registry record and the article's registration statement feed the registry kernel, which compares primary outcomes, timeframes, enrollment, and registration timing.

For the registry observation, a deterministic divergence verdict would require the article to name a primary outcome that differs from the registered one. The article names none, so the comparison depends on how its objective is read, and no printed value can be shown to contradict the registry.

For checks 2 through 4, the sensitivity to rounding is small. Each printed p value has two significant figures, and each recomputed value lies within 0.005 of the printed value. The denominator sensitivity is the larger issue, as described above: the printed side-effect p values reproduce with 25 per arm and do not reproduce with the derived dropout totals. These bounds were computed by me.

## Falsification Checks & Alternative Explanations

For the registry observation, two benign explanations were considered. The article may be a report of the trial's clinical secondary outcomes, with the metabolomic primary analysis reported separately or in part through the inflammatory markers mentioned in the abstract. The registry start date may also reflect a grant or pilot date rather than first enrollment. Neither can be excluded from the cached sources, which is why the registry comparison was not scored.

One alternative for checks 2 and 3 is that the side-effect p values were computed on all randomized participants by design, which the Fisher test on the 25-per-arm totals supports. The sentence states that the side effects were "cited as the cause for dropout," so the dropout denominator is the natural reading. The article does not define the test population for these p values.

For the Conclusions, the printed change-score comparisons in Table 3 are not below 0.05 for any of the eight RAND SF-36 domains. The six-month-minus-baseline p values range from 0.070 (emotional well-being) to 0.878 (role functioning/physical), and the article itself calls the energy and emotional well-being results "trends." The Conclusions sentence that describes "improvement" in RAND SF-36 is therefore not supported by any change-score p value below 0.05 in the printed table. This is a discrepancy seen and reported here, not counted as a finding.

Some printed table entries contain transcription artifacts, which are discrepancies seen but not counted. The hypertension cell for the all-fish-oil group reads "20 (8O%)," with a letter O. The diabetes cell for the all-placebo group reads "21 (4 %)," which likely contains a stray digit. The tobacco cell for completers in the fish oil group reads "6 (33)%." None of these changes a recomputed value in the checks above.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on five contingency checks covering three side-effect and dropout p values and two baseline count tables. The registry comparison is reported as an observation only, because the article does not name a primary outcome.

The audit did not recompute the Mann-Whitney p values for the SF-36, FSS, SLEDAI, PGA, ESR, or cytokine comparisons, because the article reports medians and interquartile ranges and not the patient-level data. The "ease of treatment" p value of 0.897 and the completer-level p values were also not recomputed, because the group-level category counts are not printed. The audit did not test the cytokine or inflammatory-marker claims.

No pre-completion registry snapshot is in the cached sources, so no historical registry comparison was run.

Every number in this report is either printed in the article or registry record, derived by arithmetic from printed values, or computed by SciPy or the forensic kernel from printed inputs. The Fisher p values, the rounding comparisons, the percentages, and the registry day counts were computed by me or by the kernel, and each section above states which.
