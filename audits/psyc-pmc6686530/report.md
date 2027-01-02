# Audit Report: Patients' willingness to share digital health and non-health data for research: a cross-sectional study.

- Work ID: `psyc-pmc6686530`
- Track: `psych-behavior`
- DOI: `10.1186/s12911-019-0886-9`
- PMCID: `PMC6686530`
- Journal: BMC medical informatics and decision making

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC6686530 (`pmc_pmc6686530`, `jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6686530&retmode=xml` (SHA-256: `92d4162b1bcaeb9a40a3d716c3f9ae439199a9decd7c4218497902ad4f0b51d1`). The study is a cross-sectional survey of patients seen in one urban academic emergency department between July and November 2017. Of 595 people approached, 206 (35%) consented, and the paper reports N = 206 throughout Table 1. The paper was received 2019-02-25, accepted 2019-07-31 and published 2019-08-08, according to the cached editorial metadata.

All four printed tables were recomputed from the table markup in the JATS XML. The two figures (Figure 1 and Figure 2, the proportion of patients agreeing to donate data and the health-relatedness ratings) were not retrieved, so no value was read from a figure image. The two supplementary files (the questionnaire and Figure S1 on device use) were also not retrieved. Every number used in this report was either printed in the JATS text or tables, or computed from them, and the report says which is which where it matters.

## Audited Claims & Verbatim Quotes

The audited claims are the percentages in Table 1 (demographics) and Table 4 (feedback and result-sharing preferences, and general privacy and data-concern items), together with the counts and percentages restated in the Results text. Tables 2 and 3 report factor loadings only, with no counts or percentages, so no kernel check applies to them.

Quotes used as source locators include the Results sentence "One hundred four participants (65%) agreed to share at least one digital data type", the Abstract sentence "206 agreed to participate, of whom 104 agreed to share", the Results sentence "Patients were most interested in receiving feedback about potential risk factors 139 (67%)", the Table 4 row "Potential risk factors 140 (65%)", the Results sentence "defrauded online or their personal information would be abused 149 (73%)", and the Table 1 row "Other 1 (2%)" under Gender. Each quote was taken with the repository's quote tool from the cached JATS XML and is stored with its check.

## Deterministic Forensic Verification

Table 1 has 21 percentage rows. Sixteen reproduce on the printed N of 206. Four do not round correctly on 206 but do on a slightly smaller base: 35–44 years (50, 25%) on the Age sum of 203, White (38, 19%) on the Race sum of 205, High School Graduate (81, 40%) on the Education sum of 205, and Male (71, 35%) on 203 to 205. They are left unsealed because the printed counts themselves show one to three people missing from those blocks. One row fails on both bases: Gender "Other", printed 2%, where 1 of 206 is 0.49% and 1 of 203 is 0.49%. It is sealed as `chk-table1-gender-other-2pct`. The Income block sums to 99 + 43 + 30 + 33 = 205. It is left unsealed: Race and Education also sum to 205, and all four income percentages fit 205 as well as 206, so one participant missing from the demographic items explains the gap.

Table 4 has 12 feedback and result-sharing rows and 11 privacy or data-concern items with three answer options each (33 cells). All 33 privacy cells reproduce on 206, and each item's three counts sum to 206. Of the 12 feedback and sharing rows, 11 fail on 206 and none has a smaller base up to 206 that fits. They are sealed individually as `chk-table4-*` checks. The one passing row is Social network, 8 (4%), where 8/206 = 3.9% rounds to 4. The 11 sealed rows are listed in the counterfactual section below.

Three Results-text statements were also checked against the counts. The text prints "One hundred four participants (65%)" for agreeing to share at least one data type. The Abstract gives the same count with its base, 206 who agreed to participate "of whom 104 agreed to share", and 104/206 = 50.5%. It is sealed as `chk-text-share-104-65pct`. The text gives "139 (67%)" for potential risk factors, where 139/206 = 67.5% is consistent, but Table 4 gives 140 (65%) for the same item, and 140/206 = 68.0%. The claim is sealed as a matched-value mismatch, `chk-text-table-risk-factors-feedback`. The text gives "149 (73%)" for the defrauded or abused concern, where 149/206 = 72.3%. The table gives 150 (73%), and 150/206 = 72.8%. That text pair is sealed as `chk-text-defraud-149-73pct`.

In total, 15 checks are sealed, all as discrepancies. The rows that reproduce were recomputed by hand and are not sealed as separate checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The Table 4 feedback and result-sharing percentages reproduce as a block on a base of 216, which is larger than the 206 participants in Table 1. On 216, every one of the 11 rows matches: 130 gives 60.2%, 137 gives 63.4%, 47 gives 21.8%, 62 gives 28.7%, 140 gives 64.8%, 30 gives 13.9%, 155 gives 71.8%, 77 gives 35.6%, 111 gives 51.4%, 89 gives 41.2% and 58 gives 26.9%. On the printed base of 206 the same counts give 63.1%, 66.5%, 22.8%, 30.1%, 68.0%, 14.6%, 75.2%, 37.4%, 53.9%, 43.2% and 28.2%. Each printed value sits within half a unit of the 216 value and more than half a unit from the 206 value. The block sums (546 for feedback and 498 for sharing) are multi-select totals and do not fix a base.

Each rounding bound was taken at the printed precision, half a percentage point at whole-number decimals. The 216 base is a computed fit, not a printed number, and no footnote or sentence in the paper states it. The paper's smallest printed base is 206. A base of 216 is therefore not an accepted benign alternative, and it is reported as the reason the block does not reproduce.

The two Results-text sentences give a different base. The text's 139 (67%) fits 206 and does not fit 216 (139/216 = 64.4%), while the table's 140 (65%) fits 216 and not 206. The two statements therefore do not use the same base, and the sealed check records that difference.

For the Table 1 gender row, the printed 2% from a count of 1 needs a base between 41 and 66, while Female is 131 and Male is 71 in the same block. A count of 4 would give 2% on 206 and would bring the gender counts to 206, but Male would then still be 34% and not the printed 35%, so that reading does not settle the block.

For the sharing result, a printed 65% from 104 people needs a base of 159 to 161. On 206, 65% corresponds to 133 or 134 people. The paper prints neither a base near 160 nor a count near 134. An undisclosed group of about 160 respondents would reproduce the percentage, but the Abstract states the base as the 206 participants.

## Falsification Checks & Alternative Explanations

The alternative explanations tested were a smaller base, a larger base, the block's own sum, and a multi-select denominator. For each sealed row the smaller-base test found no base from 1 to 206 that rounds to the printed percentage, so no smaller denominator excuses the failure. The larger base of 216 fits every sealed Table 4 row, and it is recorded as the only explanation found. Because 216 exceeds the 206 participants the paper reports, it is not accepted as a benign alternative.

The multi-select nature of the feedback and sharing questions does not change the base. A respondent may choose several options, so the row counts can exceed a single partition, but each row's percentage still uses one base for all its respondents. The privacy items are single-choice and each sums to 206, so they are a partition and serve as a control: they reproduce exactly on the printed base.

Three text percentages without printed counts were tested with grim at n = 206: 85% (k = 175 or 176), 75% (k = 154 or 155) and 74% (k = 152 or 153). All three are feasible and were not sealed.

Table 1 block sums below 206 are left unsealed. The Age block sums to 203, and the Race, Education and Income blocks to 205. Their percentages reproduce on their own sums. The Female and Male gender rows both reproduce on a base of 204 or 205 (131/204 = 64.2%, 71/204 = 34.8%), so a small amount of missing data explains them.

## Limitations & Scope of Verdict

The verdict covers only the cached JATS XML text and tables. The two figures and the two supplementary files were not retrieved, so Figure 1, the proportions that patients agreed to donate each data type, and Figure S1 on device use were not examined. The questionnaire was not retrieved, so the question wording was taken from the table labels and the Results text only.

The Table 2 and Table 3 factor loadings have no counts or percentages, so no kernel check applies. Figures quoted in the Discussion from other studies, such as the genetic-testing percentages, were not checked because no data from this survey support them.

The verdict is FINDING_CONFIRMED with 15 sealed discrepancies. One concerns the paper's first main result, the share of participants willing to donate data, where 104 is printed as 65%. Eleven concern Table 4 feedback and sharing percentages that reproduce on 216 rather than 206. The Abstract repeats one of them as "72% participants wanted to know the results", where 155 of 206 is 75.2%. The effect of these twelve on the main findings is recorded as unclear, because the paper states neither base. The other three change no main finding: the 139 (67%) against 140 (65%) difference, the 149 against 150 text count, and the gender 2% row. The audit reports what the printed numbers support and does not infer the intent behind any number.
