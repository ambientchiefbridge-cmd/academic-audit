# Audit Report: Ten-year trends in opioid prescribing and vaso-occlusive crises in sickle cell disease: a population-based national cohort study (2011-2022).

- Work ID: `appl-pmc12396581`
- Track: `applied-econ`
- DOI: `10.1016/j.lana.2025.101214`
- PMCID: `PMC12396581`
- Journal: Lancet regional health. Americas

## Target Work & Canonical Source Anchors

- `pmc_pmc12396581` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12396581&retmode=xml` (SHA-256: `982c21439ded9e15e5e4a77287843b669f8cac78adaa3308645e49d2cf001d09`)

The study is a retrospective cohort of 45,726 commercially insured and Medicaid enrollees with sickle cell disease in US administrative claims from 2011 to 2022. Its primary outcomes are monthly outpatient opioid prescriptions and vaso-occlusive crisis (VOC) acute care encounters, analyzed with joinpoint regression by insurance type and age group. The source is the JATS full text. The supplementary eMethods were not retrieved, so the joinpoint model outputs in the supplement were not checked. The paper is a 2025 article in Lancet regional health. Americas.

## Audited Claims & Verbatim Quotes

The audit covers the abstract and results text, and the single numeric table (Table 1, characteristics of the analytic sample). Every count and percentage pair in Table 1 was recomputed against its block's denominator: the column n for sex, age and utilization rows, the insurance n for the insurance and age-by-insurance rows, the Medicaid n for the race block, and the commercial n for the region block. That is 184 pairs. Fourteen pairs miss their printed percentage. Five of the misses are the race block in the All enrollees and Medicaid columns. The race counts sum to 24,180, the Medicaid n, and footnote b says race data exist only for Medicaid enrollees. Yet the printed percentages reproduce only on 21,546, the commercial n.

Two text statements were compared with the table. The abstract's "39.7% female" is the printed male share; the table's female share is 60.3%. The results text's "84.5% of the Medicaid cohort (n = 18,266)" is not the printed 84.8% for that cell, and the count reproduces neither 84.5 nor 84.8 on the Medicaid denominator.

## Deterministic Forensic Verification

The bundle seals 21 checks. Fourteen are contingency checks, one per failing Table 1 percentage: Male 28-45 (3961 of 12,595 gives 31.449, printed 31.5); Commercial 1-12 years (4169 of 21,546 gives 19.349, printed 19.4), in both the Commercial row and the 1-12 row; five race percentages on 24,180; Unknown race in 1-12 (460 of 7,868 gives 5.846, printed 5.9); North Central (3177 of 21,546 gives 14.745, printed 14.8); West (1499 of 21,546 gives 6.957, printed 6.9); South 18-27 (2617 of 4,308 gives 60.747, printed 60.8); outpatient opioid 28-45 (8054 of 12,595 gives 63.946, printed 64.0); and all-cause encounters (42,090 of 45,726 gives 92.048, printed 92.1). Every one is outside the half-unit rounding tolerance at its printed decimal.

Two supplement-conservation checks cover count sums. The 1-12 years row prints 1203, and the five age groups then sum to 34,892 against a printed n of 45,726. The VOC age groups sum to 23,652 against a printed 23,655. One substantive pass was run on the mean age: the insurance-specific means 29.1 and 21.5 weight to 25.08, which rounds to the printed 25.1. Two contingency checks reproduce the all-enrollee sex split (18,136 and 27,590 of 45,726) and the insurance split (21,546 and 24,180 of 45,726). Two claim checks compare the abstract and text values with the table.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the one-digit case, the count 1203 is not a rounding issue. Writing 12037 closes the age partition at 45,726 (derived), and the insurance split of the same group, 4169 plus 7868, is 12,037 (derived), which matches the 1-12 column header. The printed 1203 therefore reads as a dropped final digit. The VOC age-group sum is 3 short. Changing one cell by 3 would close it, for example 2077 to 2080, a one-digit change. The printed table does not identify which cell, so the gap is sealed as printed.

For the rounding misses, the counterfactual counts are derived from each printed percentage. Male 28-45 reproduces at 31.5 for counts from 3,962 to 3,973 over 12,595 (derived), while the printed female count of 8,634 and the header n leave the male count at 3,961. The percentage, not the count, is the miss. The other rounding misses each fall 0.001 to 0.007 points beyond the rounding boundary of their printed value (for example 14.745 against a printed 14.8, whose boundary is 14.75), so they are near-boundary misses rather than large errors.

For the race block, the printed percentages reproduce on 21,546, the commercial n (derived). Footnote b and the Results text both place race data in the Medicaid cohort, so the commercial n is not an admissible base for this block. On the Medicaid base, the five shares are 3.8, 75.5, 1.4, 13.5 and 5.8 per cent (derived), which differ from the printed values by 0.2 to 9.3 points.

## Falsification Checks & Alternative Explanations

Each failing contingency check reads the footnotes. Footnote d to f limit the mean and utilization rows to subsets, and footnote c limits region to commercial enrollees, so the region rows are tested on the commercial n. No footnote gives a different base for the race rows, the sex split, or the count rows in the age block. The subgroup means in rows d to f are not tested as a partition. Their bases are stated as subsets, so those rows were not sealed.

The text-versus-table claims were tested for the same quantity, population and time window on both sides. The abstract's female share is the printed male share. The results text's 84.5% for the non-Hispanic Black share of the Medicaid cohort does not reproduce on either candidate denominator. A label swap would explain the abstract mismatch; the text itself agrees with the table on 39.7% male.

Alternative denominators were tested for each of the fourteen misses. The five All-enrollee race values reproduce only on 21,546. For the other nine misses, no header n, insurance n, block sum, or VOC or sex total in the table reproduces the printed value at its decimal, so no benign denominator explains them.

Joinpoint results were not sealed. No kernel covers segment estimates or empirical-quantile intervals. The Results text's Medicaid post-2020 VOC change of 0.6% (95% CI 0.1%, 1.6%) lies inside its interval. The abstract's Medicaid 2011-2022 change of -0.5% carries an interval of [-0.6%, 0.5%]; its positive upper limit is not explained by the paper, and no kernel tests it.

## Limitations & Scope of Verdict

The verdict covers the printed Table 1 and the abstract and results sentences compared with it. The joinpoint trend estimates, the figures, and the supplementary eMethods were not checked. Mean prescription and encounter rates per 100 people, rows d to f, were not sealed because their bases are subsets stated in footnotes. Every sealed check is an arithmetic or text-consistency check on printed numbers. The race-block finding depends on footnote b, which the paper states once. The rounding misses are small and sit close to the half-unit boundary, so they are sealed as recorded rather than treated as material. The headline trend conclusions are not affected by these findings, but this audit did not test them.
