# Audit Report: Ninety-Day Readmission and Morbidity Following Liver Transplantation for MASLD.

- Work ID: `nutr-pmc12873555`
- Track: `nutrition-epi`
- DOI: `10.1111/ctr.70461`
- PMCID: `PMC12873555`
- Journal: Clinical Transplantation (2026), e70461

## Target Work & Canonical Source Anchors

- `pmc_pmc12873555` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12873555&retmode=xml` (SHA-256: `82f2da1862ca9471e238d56f7b83be9256c11d43ad6b14712cad4aeba3cbb912`)

The study is a retrospective cohort analysis of liver transplant recipients in the US National Readmissions Database, 2016 to 2022. Its primary objective is to compare 90-day readmission and morbidity between recipients transplanted for MASLD and recipients transplanted for other etiologies. The analysed cohort is a weighted total of 58,148 procedures, of which 11,235 (19.3%) have a MASLD etiology. The printed tables are Table 1 (yearly counts by etiology), Table 2 (characteristics and outcomes, MASLD against non-MASLD), Table 3 (MASLD recipients split by BMI, under or over 40) and Table 4 (recipients with class 3 obesity, MASLD against non-MASLD). The supplementary Tables S1 to S3 and Figure S2 were not retrieved. Figure 1 and the CONSORT diagram carry no printed values that were used.

The printed counts are weighted estimates from a sample, so each printed percentage is computed from unrounded weighted values. Printed values are the counts, denominators and percentages. Derived values are the rounding bounds and the partition sums computed from them.

## Audited Claims & Verbatim Quotes

The primary result is 90-day readmission. The Results text gives "The overall rate of 90-day readmission and morbidity in MASLD LT recipients was 58.1% and 67.3%, respectively, compared to 57.5% and 70.5% (p < 0.05) for non-MASLD LT recipients." Table 2 prints "Readmission 26 989 (57.53%) 6529 (58.11%)" and "Morbidity 33 094 (70.54%) 7566 (67.34%)". These values match at one decimal when recomputed by hand. The Table 2 rows cannot be bound as kernel checks, because the denominators 46 913 and 11 235 are printed with a space separator.

Table 3 gives the same outcome within the MASLD BMI strata: "Readmission 5766 (58.15%) 786 (59.59%)". Both values reproduce exactly and are included in chk-1. The Results 3.3 sentence reads "Among MASLD LT recipients, 1319/11 234 (11.7%) of patients had class 3 obesity (BMI ≥ 40)", which presents the Table 3 groups as a split of the MASLD recipients.

## Deterministic Forensic Verification

Twenty-eight checks were sealed. Two are contingency checks that reproduce, and 26 are claim-consistency checks that record a mismatch.

Passing checks (REPRODUCED_CLEAN):
- chk-1, Table 3: 50 of 60 printed cells reproduce exactly at the printed precision against the denominators 9,915 and 1,319. The other 10 cells are within weighted rounding and are listed below.
- chk-2, Table 4: 45 of 60 printed cells reproduce exactly against the denominators 1,779 and 1,319. The other 15 cells are within weighted rounding and are listed below.

Failing checks (CLAIM_CONSISTENCY_MISMATCH). In each row, Table 2 gives the MASLD count and Table 3 gives the BMI-under-40 and BMI-40-or-over counts. Table 3 partitions the MASLD recipients, so the two parts should sum to the Table 2 total within rounding. Differences of two or more cannot arise from rounding of integer counts.
- chk-3, Female sex: 4,941 against 4,327 + 571 = 4,898 (difference +43).
- chk-4, High volume: 4,303 against 3,927 + 519 = 4,446 (difference -143).
- chk-5, Elective: 1,791 against 1,567 + 200 = 1,767 (difference +24).
- chk-6, Chronic heart failure: 837 against 724 + 125 = 849 (difference -12).
- chk-7, Coronary heart disease: 1,626 against 1,511 + 151 = 1,662 (difference -36).
- chk-8, COPD: 420 against 403 + 57 = 460 (difference -40).
- chk-9, Presence of coronary graft: 575 against 573 + 48 = 621 (difference -46).
- chk-10, CKD: 2,892 against 2,581 + 381 = 2,962 (difference -70).
- chk-11, Hypertension: 4,265 against 3,723 + 493 = 4,216 (difference +49).
- chk-12, Hyperlipidemia: 3,609 against 3,205 + 384 = 3,589 (difference +20).
- chk-13, Smoker: 296 against 320 + 22 = 342 (difference -46).
- chk-14, Type 2 diabetes: 6,586 against 5,910 + 742 = 6,652 (difference -66).
- chk-15, Prior bariatric surgery: 284 against 213 + 55 = 268 (difference +16).
- chk-16, Readmission: 6,529 against 5,766 + 786 = 6,552 (difference -23).
- chk-17, Morbidity: 7,566 against 6,551 + 822 = 7,373 (difference +193).
- chk-18, In-hospital mortality index: 141 against 134 + 18 = 152 (difference -11).
- chk-19, Acute renal failure: 302 against 242 + 30 = 272 (difference +30).
- chk-20, Sepsis: 2,524 against 2,146 + 279 = 2,425 (difference +99).
- chk-21, Infection: 3,452 against 3,036 + 398 = 3,434 (difference +18).
- chk-22, Blood transfusion: 4,344 against 3,560 + 447 = 4,007 (difference +337).
- chk-23, UTI: 2,175 against 1,944 + 247 = 2,191 (difference -16).
- chk-24, Pulmonary embolism: 960 against 815 + 109 = 924 (difference +36).
- chk-25, DVT: 135 against 131 + 6 = 137 (difference -2).
- chk-26, Cardiac arrest: 153 against 141 + 21 = 162 (difference -9).
- chk-27, Ventilator dependency: 2,116 against 1,929 + 203 = 2,132 (difference -16).
- chk-28, Pneumonia: 1,404 against 1,247 + 132 = 1,379 (difference +25).

Not sealed, class III obesity. Table 2 prints 1,288 MASLD recipients (11.46%) and 1,794 non-MASLD recipients with "Class III or higher obesity". The BMI ≥ 40 groups hold 1,319 and 1,779. The Methods say that BMI was missing for many recipients and was imputed, using class III obesity status as one of the predictors. The Table 2 row can therefore be a coded diagnosis while Tables 3 and 4 use a partly imputed BMI. The two definitions can differ for some recipients, so these gaps are reported and not treated as findings.

Not sealed, abstract wording. The abstract says MASLD recipients "had lower rates of 90‐day readmission, morbidity, and cardiovascular complications (all p < 0.05)". Table 2 gives a higher unadjusted readmission rate for MASLD (58.11% against 57.53%, p = 0.17), and Results 3.2 calls the rates similar. The adjusted odds ratio is 0.93 [0.87, 0.98]. The abstract sentence fits only the adjusted result and does not say so.

Not sealed, COPD P value. Table 2 prints p < 0.05 for 3.69% against 3.74%. An unweighted chi-squared test on the printed counts gives P = 0.82 (derived). The paper used a weighted logistic regression, which cannot be refit from the table.

Within rounding and not sealed: Dialysis (379 against 378, difference +1), cardiovascular event (1,423 against 1,422, +1), MI (349 against 350, -1) and home discharge (6,336 against 6,335, +1). Each difference is one count, which weighted rounding can produce. Table 3 and Table 4 cells that are within weighted rounding but not exact are not sealed: Table 3 has ten (for example High volume in BMI-40 at 519 of 1,319 printed 39.34%, computed 39.348%) and Table 4 has fifteen (for example Morbidity in non-MASLD at 1,313 of 1,779 printed 73.79%, computed 73.806%). Table 2 percentages cannot be bound, so they were recomputed by hand: 62 of 64 cells reproduce exactly, and the two others (16,394 of 46,913 printed 34.94% and 13,232 of 46,913 printed 28.20%) lie within rounding.

The sums of the MASLD yearly counts in Table 1 reach 11,235, which matches the Table 2 denominator. The text denominator in Results 3.3 and 3.4 is 11,234, one less, which is within rounding. The text statement that MASLD incidence rose by 57% is stated against 1,122 in 2016 and 1,770 in 2022, a rise of 57.8%; this is not sealed because the incidence risk ratio cannot be recomputed from the printed counts.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each partition check, the MASLD total from Table 2 is compared with the sum of the two BMI strata from Table 3. The check is sealed when the difference is two or more, because each printed integer can be off by at most half a unit, which bounds a two-part sum to a difference of one. A difference of two or more needs a different cohort or a different definition, and the paper states neither. The counterfactual that would reproduce each total is a stratum sum that equals the Table 2 total. For female sex, that would require the BMI-40 stratum to hold 614 women rather than 571, or the BMI-under-40 stratum to hold 4,370 rather than 4,327. The same arithmetic gives the Table 2 totals for the other rows.

For the primary outcomes, the Table 3 groups give a MASLD morbidity of 7,373 of 11,234, or 65.6%, against 67.3% in Table 2. Readmission is 58.3% against 58.1% (derived). Non-MASLD morbidity is 70.5%, so MASLD morbidity is lower under either count, and the direction of the main comparison does not change.

Sensitivity to the denominator was checked. Using 11,234 for the Table 2 MASLD column changes the percentages but not the counts compared in chk-3 to chk-28, so no difference is reduced below two.

## Falsification Checks & Alternative Explanations

Each sealed mismatch was tested against the alternative explanations the paper does not rule out. The Methods state that "Rows were removed if they had a missing value for any of the variables used in this study", which applies the same exclusion to every row of every table. Body mass index was imputed. Under these two statements, the MASLD total and the BMI strata should describe the same recipients. A variable-specific exclusion would have to remove up to 337 recipients from one outcome only, and the paper does not describe one.

Two other explanations were tested. First, weighting. The counts are weighted estimates, but a weighted count is a sum over recipients, so two groups that make up the whole must still add to the whole. Only rounding remains, and it allows a difference of 1. Second, a different set of recipients. The Table 3 groups add to 11,234 against 11,235. Pooling the Table 3 means gives an age of 60.08, a BMI of 33.17 and a Charlson index of 3.15 (derived), against 60.07, 33.17 and 3.16 in Table 2. Dialysis, cardiovascular events, MI and home discharge also agree within 1. The two tables therefore describe the same recipients. Imputed BMI values can move a recipient between the two groups but cannot change their sum.

Chk-1 and chk-2 use only the Table 3 and Table 4 denominators, which are printed without separators, so no alternative denominator enters those two checks.

The paper does not explain the differences. One possibility is that some variables were defined differently when the two tables were produced, but nothing in the text states this.

## Limitations & Scope of Verdict

The verdict covers the printed counts and percentages in Tables 2, 3 and 4, the Table 1 yearly sums and the Results text statements that name those tables. Twenty-eight checks were sealed: two reproduced and twenty-six recorded a mismatch. The mismatches are discrepancies between printed tables, and the verdict does not state which table is correct. Not sealed: the Table 2 percentages (denominators are space-separated and cannot be bound; 62 of 64 cells reproduce by hand), the 25 cells in Tables 3 and 4 within weighted rounding, the four count differences of one, the 57% rise in MASLD incidence, the adjusted regression estimates and the supplementary Tables S1 to S3 and Figure S2, which were not retrieved. The verdict does not assess the causal interpretation, the ICD-10 coding, or the choice of comparators.
