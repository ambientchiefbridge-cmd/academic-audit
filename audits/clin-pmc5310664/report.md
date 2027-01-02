# Audit Report: Curcumin supplementation improves vascular endothelial function in healthy middle-aged and older adults by increasing nitric oxide bioavailability and reducing oxidative stress.

- Work ID: `clin-pmc5310664`
- Track: `clinical-trials`
- DOI: `10.18632/aging.101149`
- PMCID: `PMC5310664`
- Journal: Aging

## Target Work & Canonical Source Anchors

- `pmc_pmc5310664` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5310664&retmode=xml` (SHA-256: `3664e6245808591709e33d517f4565efce4cdef5f1756a36c482bd7f0dbce2d2`)
- `ctgov_nct01968564` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01968564` (SHA-256: `6775655971308940812b72248d8c517e8763aad0cd02b5b43dc919ee422aeb32`)

The target is a randomized, double-blind, placebo-controlled trial published in Aging in 2017. It tested whether 12 weeks of 2000 mg/day Longvida curcumin improves resistance and conduit artery endothelial function and large elastic artery stiffness in healthy men and postmenopausal women aged 45 to 74 years. The paper reports 39 analysed participants (19 placebo, 20 curcumin). The full-text JATS record contains four tables (Tables 1 to 4) and eight figures; the figures exist only as images and were not read. The registry record NCT01968564 was cached as JSON. It lists three arms (high-dose, low-dose and placebo), an enrollment of 118 (actual), and a start date of June 2013. Its first submission date is 19 October 2013. The Ethics statement of the paper says the study was registered on ClinicalTrials.gov. No supplementary file was in the cache.

## Audited Claims & Verbatim Quotes

The following sentences were compared with the printed tables, the registry record, and each other.

- Sample: "Thirty-nine healthy men and postmenopausal women aged 45 to 74 years from Boulder County, Colorado and the surrounding areas were studied."
- Group sizes in the abstract: "curcumin (2000 mg/day Longvida®; n=20) or placebo (n=19) supplementation."
- Table 1 sex split: "N, men/women 11/8 - 10/10 -"
- Nitroglycerin subset: "placebo n=9, curcumin n=6" (Results); "# Placebo, n=9, curcumin, n=6" (Table 3 footnote).
- Participant flow: "One hundred and eighteen participants were consented for the study. Fifty-seven individuals did not meet inclusion criteria." Later: "Twenty-one participants were randomized to the placebo group and twenty-three participants to the curcumin group."
- Registration: "This study was registered on ClinicalTrials.gov (NCT01968564)."
- Adverse events: Table 2 prints "Subjects with ≥ 1 adverse event, n 0 0", while the text reads "Four placebo group participants also experienced adverse events" and "Three curcumin group participants experienced" adverse events.
- Headline resistance artery result: "Forearm blood flow response to acetylcholine infusions (FBFACh; resistance artery endothelial function) increased 37% following curcumin supplementation (107±13 vs. 84±11 AUC at baseline, P=0.03)."
- Headline conduit artery result: "brachial artery flow-mediated dilation (conduit artery endothelial function) increased 36% in the curcumin group (5.7±0.4 vs. 4.4±0.4% at baseline, P=0.001)."

## Deterministic Forensic Verification

Eight kernel checks were run and are sealed. Four are passing checks and are recorded as REPRODUCED_CLEAN: the placebo sex split of Table 1 (11 + 8 = 19, the abstract's placebo n), the curcumin sex split (10 + 10 = 20, the abstract's curcumin n), and the nitroglycerin subset counts for placebo (9 in both the Table 3 footnote and the Results text) and curcumin (6 in both). One check compares the registry record with the paper and is recorded as REGISTERED_ENDPOINT_DIVERGENCE. It finds that the registration was first submitted on 19 October 2013, about 111 to 140 days after the registry's June 2013 start date, and that the paper does not disclose this. The enrollment comparison was not run as a check. The registry's enrollment of 118 equals the number of participants the paper says were consented (118 consented, 57 ineligible, 17 withdrawn before randomization, 44 randomized, 39 analysed), so the registry count measures consent rather than randomization. The kernel has no mode for that difference, and it is recorded as inconclusive in the inventory.

Several claims were recomputed but could not be sealed. The headline FBFACh increase of 37% is not reproduced by the printed AUC means: 107 divided by 84 is 27.4%, and the printed rounding gives a range of 26.0% to 28.7%. The abstract also labels both AUC values as 'at baseline', which is ambiguous. The headline FMD increase of 36% matches the absolute change in Table 3 (0.14 mm to 0.19 mm, which is 35.7%), but not the percent values in the abstract (5.7% and 4.4%, which give 29.5%). Because the metric behind the 36% is not stated and no kernel mode takes percent change, neither result was sealed.

The Table 2 row "Subjects with ≥ 1 adverse event, n" prints 0 for both groups. The text says that four placebo participants had adverse events (n=2, n=1 and n=1 by type) and that three curcumin participants did (n=1 for each of three types). In each group the counts by type add up to the number of participants the text names, so they are separate people, and the subject row should read 4 and 3. Both groups are sealed as mismatches. The event rows of the same table (placebo 1, 0, 2, 1; curcumin 1, 1, 1, 0) agree with the text.

The last check compares one P value in two places. For brachial artery dilation in the placebo group, the abstract prints "no change in placebo (P=0.1)" and the Results print "no changes in the placebo group (P=0.8". Both sentences describe the same 12-week comparison, and the week 4 comparison has its own value (P=0.2). This is sealed as a mismatch. Neither value is significant.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the group sizes, the printed placebo counts give 19 and the curcumin counts give 20, and these sum to the 39 analysed participants. If the placebo column counted the 21 randomized participants, the sex split would sum to 21 rather than the printed 19. The check therefore distinguishes analysed from randomized counts. For the nitroglycerin subset, the sizes of 9 and 6 agree between the table and the text, so the subset is the same in both places.

For the FBFACh result, the printed AUC values give 27.4% (range 26.0% to 28.7%). Reaching 37% from the baseline value of 84 would require a week 12 value of about 115 rather than 107. Because the paper does not say whether 37% is a mean of individual percent changes, the discrepancy could be a difference in method rather than in the printed numbers. For the FMD result, the 36% is reproduced only by the absolute change in Table 3. Had the paper reported percent change from the abstract's means, the figure would be about 30%. Neither outcome changes the direction of the reported effect, which the paper reports as significant for both measures.

For the adverse-event row, the 0 in the subjects row would need to be 4 (placebo) and 3 (curcumin) to agree with the event counts and the text. This would take two cells (placebo 0 to 4, curcumin 0 to 3), after which the table would agree with the text. The registration timing finding does not depend on any printed number in the paper. It depends only on the registry's start date, which is printed to month precision. Any start date in June 2013 gives 111 to 140 days before the first submission, so the conclusion holds across the full month.

## Falsification Checks & Alternative Explanations

For the sex split checks, the alternative explanation is that Table 1 reports a different population, such as the randomized 21 and 23 participants. That alternative fails: 11 + 8 = 19 and 10 + 10 = 20 match the abstract's analysed sizes, not the randomized sizes of 21 and 23. For the nitroglycerin checks, the alternative is that the footnote and the text describe different sub-samples. The two places agree in both arms, so the alternative is not supported.

For the registration timing finding, three alternatives were checked. First, the registry's start date could be an estimate rather than the actual start. The record gives the start as 2013-06 without an estimate flag, so the check uses it as printed. Second, the paper could disclose the timing elsewhere. The search covered the Methods, the Ethics statement and the Results, and the only registration statement is the one quoted above. Third, the registry could have been created earlier under a different identifier. No prior identifier appears in the record. The finding is therefore an undisclosed timing difference, not evidence about the trial's conduct, and the neutral description above is the scope of the verdict.

For the FBFACh and FMD percent changes, the alternative explanation is that the percent values are means of individual percent changes, which can differ from a ratio of means. This explanation cannot be tested without the individual data. For the adverse-event row, the likeliest reading is a typographical error in the subject count row, or a row meant for severe or unexpected events, since the text says that none of those occurred. The printed label does not say so, and the table has no footnote that does. For the placebo P value, a typing error in one of the two places is the likeliest reading, and the paper alone does not show which value is right.

## Limitations & Scope of Verdict

The verdict covers the four printed tables, the Results and Methods text, the abstract and the cached registry record. Figures were not read. No supplementary file was available, so Supplemental Tables 1 and 2 and Supplemental Figures 1 to 3 were not checked. No pre-completion registry snapshot was cached, so post-completion edits to the registry could not be tested. The paper does not label its primary outcomes, so the registry's primary outcome list (arterial stiffness and nitric oxide-mediated dilation) was not matched against a published primary list. The registered low-dose 500 mg arm and the registered biopsy endothelial cell outcome are not reported in the paper and are recorded as inconclusive, because no kernel mode applies.

The statistical results (the group by time P values, the mixed-model tests, and the carotid and stiffness P values) were not reproduced because the model statistics are not printed. The verdict does not address the appropriateness of the design, the dose, or the conclusions about cardiovascular risk. It only states which printed numbers reconcile, which do not, and what could not be tested.
