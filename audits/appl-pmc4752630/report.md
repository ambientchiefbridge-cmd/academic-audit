# Audit Report: The global burden of injury: incidence, mortality, disability-adjusted life years and time trends from the Global Burden of Disease study 2013.

- Work ID: `appl-pmc4752630`
- Track: `applied-econ`
- DOI: `10.1136/injuryprev-2015-041616`
- PMCID: `PMC4752630`
- Journal: Injury prevention : journal of the International Society for Child and Adolescent Injury Prevention

## Target Work & Canonical Source Anchors

- `pmc_pmc4752630` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4752630&retmode=xml` (SHA-256: `88e9217f474f6ac628b1061359ed221932297678babe8d017505bb0b79cf301b`)

The target is a 2015 Injury Prevention article that reports global incidence, deaths, years of life lost (YLLs), years lived with disability (YLDs), disability-adjusted life years (DALYs), and time trends for injury, drawn from the 2013 update of the Global Burden of Disease (GBD) study. The article is a descriptive burden estimate and does not report a sample. Its numeric outputs are four tables with 95% uncertainty intervals (UI). The canonical source is the PMC JATS XML record, retrieved from the NCBI efetch endpoint and pinned by the SHA-256 digest recorded in `source_snapshot.json`. The precheck parsed four tables and found no editors, no NCT identifiers, no linked code repositories, and no retracted references. The cached timeline lists receipt on 2015-03-22, acceptance on 2015-07-30, and publication on 2015-12-03.

## Audited Claims & Verbatim Quotes

Two printed totals were audited. Each total is the Total row of Table 1, which breaks global 2013 injury burden into cause-of-injury groups. The audited claim is that the group values printed in the table add up to the printed total. The verbatim Total row from the canonical XML is: "Total 916 (895-951) 8257 (8025-8645) 56.2 (55.6-57.3) 461 (453-473) 4787 (4508-5073) 66.9 (63.0-70.9)". The first group is the deaths column (thousands), and the second group of values is the death rate per 100,000 population.

The partition assumption behind the sums rests on the methods text, quoted verbatim: "For GBD 2013, injury was categorised into 26 mutually exclusive and collectively exhaustive external cause-of-injury categories." The same section states that "The DALY is calculated by adding YLLs and YLDs." That sentence was read as context only. It was not used as a check.

## Deterministic Forensic Verification

Two checks were run with the `supplement_conservation` kernel in `denominator_conservation` mode. The kernel flags a gap when the subgroup values do not sum to the main value. A gap of zero is the clean outcome.

- `chk-1` (deaths, thousands, 2013): printed total 4,787. Printed top-level values are Transport injuries 1,483, Unintentional injuries (not transport) 2,007, Intentional injury 1,247, and War and disaster 50. The subgroup sum is 4,787, so the gap is 0. Verdict: `REPRODUCED_CLEAN`.
- `chk-2` (outpatient incidence, millions, 2013): printed total 916. Printed top-level values are Transport injuries 102, Unintentional injuries (not transport) 758, Intentional injury 30, and War and disaster 26. The subgroup sum is 916, so the gap is 0. Verdict: `REPRODUCED_CLEAN`.

The printed values were read from the table. The sums and gaps were computed by the kernel. Nested rows were also summed by hand as a secondary cross-check. For deaths, Road injuries 1,396 plus Other transport injuries 87 equals 1,483, matching Transport exactly. Self-harm 842 plus Interpersonal violence 405 equals 1,247, matching Intentional exactly. Exposure to forces of nature 19 plus Collective violence and legal intervention 31 equals 50, matching War and disaster exactly. The nine unintentional subcategories sum to 2,008, which is one thousand above the printed 2,007. For outpatient incidence, Road injuries 86 plus Other transport injuries 17 equals 103, one million above the printed Transport value of 102. Both one-unit differences are at the level of the printed rounding and were not counted as discrepancies.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual for each check is the printed total that would have produced a non-zero gap. For deaths, the printed total would have needed to be 4,786 or 4,788 for the kernel to report a one-unit gap; the printed value is 4,787. For outpatient incidence, the printed total would have needed to be 915 or 917 for a one-unit gap; the printed value is 916. Neither counterfactual value appears in the table, and the printed values match the subgroup sums exactly.

Rounding bounds were computed, not assumed. Each printed value is rounded to its printed unit, so each printed value can differ from its unrounded value by at most half a unit. The conservation sum uses four subgroup values and one total, so the largest discrepancy that rounding alone could create is 5 times 0.5, or 2.5 units. For deaths this is 2.5 thousand, and for outpatient incidence it is 2.5 million. The observed gap of zero is inside that bound, so the check shows that the printed values are arithmetically consistent at their printed precision. It does not show that the unrounded values sum exactly. The mechanism diagram shows the three steps: the printed source values, the kernel check, and the verdict with the computed gap.

## Falsification Checks & Alternative Explanations

The required falsification fields were recorded for each check. The table footnote defines inpatient and outpatient injuries as injuries warranting hospital admission and injuries warranting other care, and no footnote describes an overlap between the top-level groups. The methods sentence describes the external cause categories as mutually exclusive and collectively exhaustive, and the nested-row sums match the top-level values for Transport, Intentional, and War and disaster.

Three alternative explanations were considered. First, the top-level rows could overlap, so that a sum would exceed the total; the observed sums equal the totals, so this explanation is not supported by the printed values. Second, a missing top-level category could leave the printed total unexplained; the sums close exactly, so no missing top-level group is implied at printed precision. Third, rounding could hide a gap; the bound above shows that rounding alone can account for up to 2.5 units, and the observed gap is zero. None of these alternatives is indicated by the printed numbers.

The check does not evaluate whether the GBD modelling inputs, population denominators, or uncertainty intervals are correct. The death rates in Table 1 cannot be recomputed without the population denominators, which the article does not print. These are outside the scope of the verdict and are not treated as alternative explanations of the sums.

## Limitations & Scope of Verdict

The verdict covers two arithmetic conservation checks on the printed Total row of Table 1, one for deaths and one for outpatient incidence. It reports that the printed top-level values sum to the printed totals at the printed precision. It does not reproduce the GBD estimates, does not test the modelling, and does not validate the uncertainty intervals. Tables 2, 3, and 4 were not checked by a kernel mode, although the precheck parsed them. The precheck found one supplementary file, which was not retrieved, so no supplementary material was checked. The work metadata lists the subfield as Economics for an injury epidemiology article. This metadata label was recorded as a discrepancy and was not counted as a finding. The verdict describes arithmetic consistency only and makes no judgement about the quality or purpose of the study.
