# Audit Report: Alzheimer's disease drug development pipeline: 2019.

- Work ID: `clin-pmc6617248`
- Track: `clinical-trials`
- DOI: `10.1016/j.trci.2019.05.008`
- PMCID: `PMC6617248`
- Journal: Alzheimer's & dementia (New York, N. Y.)

## Target Work & Canonical Source Anchors

- `pmc_pmc6617248` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6617248&retmode=xml` (SHA-256 recorded in the source snapshot)

The target is a 2019 review that catalogues Alzheimer's disease agents and trials in phases 1, 2, and 3 as of February 12, 2019, using ClinicalTrials.gov. The review also tabulates sponsors, biomarkers, and devices. Its stated total is 132 agents in 156 trials, with phase totals of 42 trials in phase 3, 83 in phase 2, and 31 in phase 1. The article is a descriptive survey, not a trial report, so the checks concern the internal arithmetic of its tables and counts.

The canonical source is the PMC JATS XML listed above. The registry records cached for the 195 NCT identifiers in the paper were not used, because the registry comparison kernel tests outcomes and enrollment claims, and the review makes no such claims about individual trials. No value in this report was read from a figure image.

## Audited Claims & Verbatim Quotes

The review states, in its results overview, that "there were 132 agents in 156 trials of anti-AD therapies". Its phase 3 population sentence reads "There were six prevention trials enrolling cognitively normal participants; 14 trials in patients with prodromal AD" and continues through the mild-to-moderate and mild-to-severe categories. The phase 2 population sentence reads "Three of the phase 2 trials were prevention trials; 36 trials involved patients with prodromal or prodromal and mild AD". Table 4 gives sponsor counts with percentages for each phase, beginning "Biopharma 18 (58) 39 (47) 28 (67)". The Methods state that "We assayed clinicaltrials.gov as of February 12, 2019, and the tables and discussion provided apply to the information available at that time."

## Deterministic Forensic Verification

Six checks were counted, all in the denominator_conservation mode of the supplement_conservation kernel. Each takes a printed total and a set of mutually exclusive printed counts and tests whether the counts sum to the total.

Table 4 sponsor columns: the phase 1 counts (18, 8, 0, 0, 0, 0, 2, 1, 2, 0) sum to 31, matching the footnote total of 31 trials. The phase 2 counts (39, 20, 0, 5, 2, 2, 5, 2, 2, 6) sum to 83 (derived), matching the 83 phase 2 trials in the footnote. The phase 3 counts (28, 7, 0, 2, 1, 0, 2, 0, 0, 2) sum to 42, matching the 42 phase 3 trials. The printed whole-number percentages in all three columns reproduce from these counts (derived).

Population partitions in the text: the phase 3 categories (6, 14, 12, 10) sum to 42 (derived). The phase 2 categories (3, 36, 38, 2, 2, 1, 1) sum to 83 (derived). Both match the phase totals.

Trial totals: 42 + 83 + 31 = 156 (derived), matching the printed total of 156 trials. All three phase tables list disjoint sets of identifiers, so the sum does not double count trials.

The six counted checks reproduce. Values in this section are printed (footnote totals, sponsor counts, population counts, the 156 total) or derived (the sums and the percentage roundings).

Discrepancies observed but not counted. The kernel has no mode that compares a count of listed identifiers with a printed total, so these are recorded here rather than sealed as checks. Table 2 lists 89 distinct ClinicalTrials.gov identifiers, of which 11 are marked as phase 1/2 trials and 78 are not marked. The footnote, the text, the Table 4 column, and the population breakdown all total 83 phase 2 trials, and neither 89 nor 78 equals 83. Table 3 lists 32 distinct identifiers against a footnote and Table 4 total of 31. Table 6 lists 32 distinct identifiers, several cells containing two or three identifiers, against a footnote total of 33 device trials.

The agent totals are also not counted. The footnotes give 28, 74, and 30 agents for phases 3, 2, and 1, which sum to the 132 in the text. Several agent names appear in more than one phase table, for example Aducanumab, which is listed in Tables 1, 2, and 3, so the sum counts agent-phase entries rather than distinct agents. The paper does not state which count it intends.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the three phase totals and the sponsor and population partitions that were counted. Two further arithmetic checks were run by hand and are not counted. The biomarker percentages in Table 5 reproduce from the phase denominators of 42 and 83 (derived). The disease-modification shares in the text also reproduce: 96 of 132 agents is 73% (derived), 38 of 96 is 40% (derived), and 17 of 96 is 18% (derived). The kernel cannot test overlapping biomarker categories or agent-level shares, so these are not counted.

Sensitivity to the identifier question is direct. If the phase 2 total were 89 rather than 83, the sponsor and population partitions would no longer sum to the printed totals, and the phase 2 checks would flag. The counted checks therefore depend on the footnote totals and on the text categories, and not on the identifier lists.

## Falsification Checks & Alternative Explanations

Each counted check carries the methods quote required for its REPRODUCED_CLEAN verdict. The partition checks test only whether the printed counts add to the printed total. They do not test whether each trial was classified correctly, and they cannot detect a trial that is counted in the right total but in the wrong category.

The identifier discrepancies have several possible explanations: trials counted under a different phase label on ClinicalTrials.gov than in the table, trials withdrawn after the data collection date, or a transcription error. The paper states that it reports "terminated or completed" trials after February 12, 2019 with a symbol. The paper does not state how phase 1/2 trials were assigned between the phase 1 and phase 2 counts, so the exact cause of the 89 and 32 figures cannot be determined from the paper.

The footnote totals and the population partitions agree with each other, which argues against a simple listing error in the phase 2 footnote. That consistency is also an alternative explanation for the 89 identifiers rather than a confirmation of them.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers six denominator checks on the sponsor columns, the population categories, and the phase totals. It does not cover the registry content of individual trials, the mechanism classifications, the biomarker table, the device table, or the duration and enrollment averages in the text, all of which need registry-level or subject-level data that the review does not provide in the printed form. The snapshot is dated February 12, 2019, so the counts describe that date and not the present registry.

The identifier-count discrepancies in Tables 2, 3, and 6, and the agent-count definition, are recorded above and not counted. The reviewers are the appropriate parties to decide whether the printed trial lists or the footnote totals are correct. Nothing in this report asserts intent, and each discrepancy is described only as a difference between printed values.
