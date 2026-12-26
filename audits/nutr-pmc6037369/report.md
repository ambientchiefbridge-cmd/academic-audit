# Audit Report: Are electronic nicotine delivery systems helping cigarette smokers quit? Evidence from a prospective cohort study of U.S. adult smokers, 2015-2016.

- Work ID: `nutr-pmc6037369`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0198047`
- PMCID: `PMC6037369`

## Target Work & Canonical Source Anchors

The target is a prospective cohort study of a random probability sample of 1284 US adult smokers recruited from GfK's KnowledgePanel in August and September 2015 and re-contacted in September 2016. The abstract says 1081 baseline smokers were still in the panel and the Methods say 1018; both say 858 completed the follow-up survey (printed). The primary outcome is 30-day abstinence at follow-up. Secondary outcomes are at least one quit attempt during the study and cigarettes per day at follow-up.

The canonical source is the PubMed Central JATS XML full text for PMC6037369, cached with the bundle's source snapshot. The supplementary tables S1 to S4 cited by the paper were not retrieved, so no statement in this report depends on them. The analytic samples in Tables 3 and 4 are 822 baseline smokers and 613 baseline daily smokers, after 36 cases were dropped for missing covariates (printed footnote). Every number labelled "printed" is copied from the paper, and every number labelled "derived" was computed from printed values.

## Audited Claims & Verbatim Quotes

Five Results sentences and one abstract sentence were found to differ from another printed value. First, the daily-smoker paragraph states that non-daily ENDS users had "AOR = 2.56, 95% CI: 1.2, 3.7". Table 4, Model 3b prints "Non-daily ENDS use 212 94 53.22 42.12, 64.02 2.56 1.37, 4.78". Second, the all-smoker paragraph states "(58.5% vs. 44.4%; AOR = 1.92, 95% CI = 1.15-3.19) (Model 2a)". Table 3 prints "No ENDS Use (Reference) 486 197 44.2 37.32, 51.27". Third, the same paragraph states "cartridge ENDS users ... (60.1%; AOR = 1.96, 95% CI: 1.02,3.8)". Table 4 prints "Cartridge ENDS 149 80 60.76 47.57, 72.55 1.96 1.02, 3.75". Fourth, the daily-smoker paragraph states "53.8% of daily ENDS users" for Model 3b, and Table 4 prints "Daily ENDS use 35 20 53.87". Fifth, the dual-user paragraph states "53.5%, 95% CI = 43.5%, 63.1%", and Table 1 prints "120 53.47 43.56, 63.11". Sixth, the abstract states "Among the 1081 baseline smokers who remained members of KnowledgePanel, 858 completed the follow-up survey", and the Methods state "1018 baseline current smokers who had remained members".

The methods statement that the models are weighted logistic regressions was checked against the table notes, which describe the adjusted odds ratios and the weighting. The Results text values for Model 1a, Model 2a, Model 2b, Model 3a, Model 4a, Model 4b, Model 5a, Model 5b and Model 6a were compared with the corresponding table rows, and the abstract values were compared with Tables 3 and 4.

## Deterministic Forensic Verification

Six checks were sealed as FINDING_CONFIRMED. The first is a log-scale arithmetic check on the Model 3b text interval, which is not possible for a symmetric interval: the geometric mean of 1.2 and 3.7 is 2.107 (derived), against the printed 2.56. The second and third are text-to-table matched comparisons. The Model 2a no-ENDS percentage is 44.4 in the text and 44.2 in Table 3, a difference of 0.2 points against a matched tolerance of 0.10. The Model 6a cartridge percentage is 60.1 in the text and 60.76 in Table 4, a difference of 0.66 points against a matched tolerance of 0.055 (derived). The fourth compares 53.8 in the text with 53.87 in Table 4 (difference 0.07, tolerance 0.055). The fifth compares the dual-use interval; the estimate and upper limit agree, and the lower limit is 43.5 in the text and 43.56 in Table 1 (difference 0.06, tolerance 0.055). The sixth compares the panel count, 1081 in the abstract and 1018 in the Methods. The printed 84% follow-up rate reproduces from 858/1018 (84.3%, derived) and not from 858/1081 (79.4%, derived).

Other rows were recalculated and not sealed. All 60 odds-ratio intervals printed in Tables 3 and 4 were tested for log-scale symmetry. Fifty-eight have a positive lower limit, and each of those has a log midpoint within 0.025 of the printed odds ratio (derived). Two intervals print a lower limit of 0.00 and cannot be tested on the log scale. Count sums were checked. The Table 1 counts 17, 9, 102 and 120 sum to 248 (derived), and the Table 3 subgroup denominators sum to the overall denominators (for example 123 + 52 + 160 = 335, derived). Where a subgroup sum is lower, as in Model 4a (45 + 245 = 290 against 335) or Model 5a (95 + 57 + 174 = 326), the footnote gives a missing-data reason. The weighted percentages could not be recomputed from counts, because the survey weights are not printed.

Three further points are recorded without a check. The text value 35.1% and the Table 7 value 35.2 differ by exactly the matched tolerance, so they agree within rounding. The interval 66.8 to 81.2 is printed for both 73.5% and 74.7%, and no table prints either interval. The device-type group sizes in the Methods equal the daily-smoker denominators of Model 6b, not the all-smoker denominators of Model 6a, and the Methods do not say which population they describe.

Most Results text values reproduce the tables as printed. Examples are 53.7% against 48.6% with AOR 0.99 (Model 1a), 7.7% against 22.2% with AOR 0.25 (Model 2a), 59.7% against 44.2% with AOR 2.14 (Model 3a), and 55.5% against 31.2% with AOR 2.38 (Model 4b). Two Results contrasts, AOR 3.4 and 2.0 with intervals 0.48 to 24.1 and 0.38 to 10.2, and AOR 2.5 with interval 0.60 to 10.2, are not printed in any table, so they were not tested.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram groups the six mismatches. For the Model 2a and Model 6a percentages, the unweighted shares are 197/486 = 40.5% and 80/149 = 53.7% (derived). Neither gives the printed text value. The printed table intervals contain 44.4 and 60.1, so the text values are inside the intervals but do not match the printed point estimates.

For the Model 3b interval, a symmetric log-scale interval around 2.56 must have limits whose geometric mean is 2.56. The limits 1.37 and 4.78 give 2.559 (derived), which matches the table. Limits of 1.2 and 3.7 would require a midpoint near 2.11, so the text limits cannot be correct for that estimate. They match the rounded limits of the all-smoker non-daily estimate in Model 3a (AOR 2.14, interval 1.24 to 3.69), which suggests a transcription error, but the paper does not say so, and this report does not establish the cause.

The Model 3b percentage and the dual-use lower limit each differ from the rounded table value by one unit in the last digit. The two panel counts, 1081 and 1018, contain the same digits in a different order, but the paper does not say which was intended; the printed 84% supports 1018.

## Falsification Checks & Alternative Explanations

The first alternative is an asymmetric interval method. It is ruled out for the 58 testable intervals in Tables 3 and 4, which all reproduce the symmetric log-scale midpoint. The paper's methods use weighted logistic regression, which produces symmetric intervals on the log scale. The second alternative is an imputed-data source for the 44.4 and 60.1 percentages. The multiply imputed results are in S3 and S4 Tables, which were not retrieved, so this alternative cannot be excluded for the quit-attempt percentages, and those matched findings are provisional on that point. It does not apply to the panel count, which is not a modelled value. The third alternative is a different denominator. The unweighted shares given above do not reproduce either text value. The fourth alternative is that the text reports a different subgroup in the same sentence. For the Model 6a sentence, the AOR 1.96 and interval 1.02 to 3.8 match Table 4 exactly, which makes this less likely for that figure.

## Limitations & Scope of Verdict

The verdict covers the printed text and tables only. The microdata, the survey weights and the supplementary tables were not available, so no weighted percentage was recomputed from counts. The six findings do not affect the paper's central conclusion about 30-day abstinence, because each concerns a quit-attempt estimate, one text interval, one dual-use limit or the panel count. The abstract's conclusion that ENDS use did not raise quit rates is consistent with the printed abstinence estimates in Tables 3 and 4.

Rows run: 60 printed odds-ratio intervals, 6 mismatches sealed, and the abstract and Results values for Models 1a to 6a compared by hand with the tables (individual comparisons are not listed one by one). Checks sealed: 6, all FINDING_CONFIRMED with headline impact recorded as not affecting the headline. Items left unsealed: the Results contrasts listed above, the weighted tables, and the supplementary material.
