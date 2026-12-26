# Audit Report: MRI 2-D Parameters Associated with Native Tissue or Transvaginal Mesh Surgical Apical Prolapse Repair Failure.

- Work ID: `clin-pmc13426472`
- Track: `clinical-trials`
- DOI: `10.1007/s00192-026-06699-0`
- PMCID: `PMC13426472`
- Journal: International Urogynecology Journal

## Target Work & Canonical Source Anchors

The target is a planned secondary imaging analysis within the SUPeR randomized trial of two repairs for uterovaginal prolapse: sacrospinous hysteropexy with vaginal mesh (VM-hysteropexy) and vaginal hysterectomy with uterosacral suspension (NTR-hysterectomy). The MRI subset came from the DEMAND study. The paper reports 94 enrolled women in DEMAND, 93 with MRI, five exclusions (four for incomplete vaginal imaging and one for an incomplete examination), and 88 analysed: 45 VM-hysteropexy and 43 NTR-hysterectomy. These counts were checked: 93 - 5 = 88 and 45 + 43 = 88.

The canonical source is the PMC JATS full text for PMC13426472, recorded in the source snapshot with its SHA-256 hash. The trial registry record NCT01802281 is listed in the snapshot. It was not used for any check. Figure images were not read, and no supplementary file was retrieved.

## Audited Claims & Verbatim Quotes

Claims were drawn from the abstract, the Results text and Tables 1 to 3. Each checked claim is listed in the proof with its locator and bindings. Main quotes: the Results text states the urethral rotation was "71.4 and 59.4 degrees, respectively, with no inter-group difference (p = 0.42)". Table 1 prints "Strain -71.4 (13.5) -59.4 (6.3) -23.8 [-47.8, 0.2] 0.42". Table 3 prints the VM-hysteropexy urethral angle strain value as "-12.0 [-41.6, 17.7]". Table 1 prints the urethrocele strain odds ratio as "3.33 [0.75, 14.73]", and Table 3 prints "2.55 [0.44, 14.69]". Table 2 prints the rectocele row as "5 (35.7) 14 (50.0) 0.56 [0.15, 2.12] 0.39" under "Clinical success ( N = 29)".

The abstract and Results text values for 8/45 (17.8%), 14/43 (32.6%), 22/88 (25.0%), 3/8 (37.5%), 17/37 (45.9%), 10/14 (71.4%) and 14/29 (48.3%) were compared with the tables. They match, as do the printed p values for the H-line, M-line, apex, vaginal width and circumference comparisons, which were checked by hand. Those comparisons were not sealed.

## Deterministic Forensic Verification

Scope: 28 count and percentage pairs in the urethrocele, rectocele, enterocele, paravaginal and asymmetry rows of Tables 1 and 2, plus six claim-consistency checks on the urethral angle and urethrocele rows. All Table 3 arm estimates and intervals were also compared by hand with Tables 1 and 2. Of the 28 pairs, 20 were sealed in pass checks (10 in Table 1, 10 in Table 2). Two Table 2 pairs, the rectocele row, were sealed in a failing check (success, 14 of 29 printed as 50.0). Four pairs (the two Table 1 Change cells and the two Table 2 Change cells) were not sealed, because they reproduce on a smaller denominator that the table implies (see below). The Table 1 enterocele cells (0 of 8, 0 of 37) were checked by hand and left out of the kernel table as a zero row.

Nine checks were sealed: three reproduce and six fail. Three are contingency checks: chk-1 (Table 1 passing rows, reproduced), chk-2 (Table 2 rectocele, CONTINGENCY_MARGIN_IMPOSSIBILITY) and chk-3 (Table 2 passing rows, reproduced). Six are claim-consistency checks: chk-4 (Table 1 against Table 3 for the urethral angle at strain, mismatch), chk-5 (Table 1 against Table 3 for the urethrocele strain odds ratio, mismatch), chk-6 (a two-group Wald test reproducing the urethral angle p-value of 0.42, reproduced), chk-7 (Table 1 -2.0 against Table 3 3.1 for the urethral angle at rest, mismatch), chk-8 (-21.8 against -15.0 for the urethral angle difference row, mismatch) and chk-9 (4.10 against 3.00 for the urethrocele change row odds ratio, mismatch). These five Table 1 estimates are the whole urethral block apart from the urethrocele row at rest. Every other mesh-arm estimate and interval in Table 3 repeats Table 1, and every NTR-hysterectomy estimate and interval repeats Table 2. The difference-row p-value of 0.26 was checked by hand only. The abstract and Results percentages above were checked by hand and are not part of any sealed check.

Rows near the threshold: the Table 2 urethrocele Strain pair (14 of 29 printed as 48.3) and the Table 1 Strain pair (20 of 37 printed as 54.1) are both at the printed precision. The Table 2 rectocele odds ratio is 0.56 against 0.60 from the printed counts with a success denominator of 29.

## Counterfactual Mechanism & Sensitivity Analysis

Derived values, all computed from printed numbers. Two-sample Wald test on the Table 1 urethral angle means: strain z = (-71.4 - (-59.4)) / sqrt(13.5^2 + 6.3^2) = -0.81, p = 0.42. Difference row: z = (-68.9 - (-53.8)) / sqrt(12.1^2 + 5.6^2) = -1.13, p = 0.26. The raw difference of the strain means is -12.0 degrees, which is the Table 3 value. The raw difference of the difference rows is -15.1, close to the Table 3 value of -15.0. At rest, -2.5 - (-5.6) = 3.1, the Table 3 value; Table 1 prints -2.0, with the opposite sign.

By contrast, the Table 1 model estimate of -23.8 with CI [-47.8, 0.2] gives a normal-approximation p of about 0.05, not 0.42. Either the estimate and CI or the printed p is from a different analysis. The printed p and the raw means agree with each other and with Table 3, so the model estimate and CI in Table 1 are the outlying values. The schematic in diagrams/mechanism.svg summarizes the sealed checks and the unsealed rows.

Odds ratio: the crude odds ratio from the printed urethrocele strain counts (6 of 8 failures and 20 of 37 successes) is (6/2)/(20/17) = 2.55, matching Table 3. The printed 3.33 is not produced by any crude combination of these counts.

Rectocele, Table 2: 14/29 = 48.3%. The printed 50.0% needs 14/28. The odds ratio in the same row, 0.56, also needs 28: (5/9)/(14/14) = 0.556. With 29 the value is 0.595, which would print as 0.60. So the printed percentage and odds ratio both imply a success denominator of 28, which the header does not state.

Change rows: Table 1 prints 17 (50.0) under N = 37, and 17/37 is 45.9%. The value fits 17/34, and 34 is 37 minus the 3 participants with a urethrocele at rest. In Table 2 the row prints 5 (55.6) and 10 (40.0), which fit 5/9 and 10/25; 9 and 25 are 14 minus 5 and 29 minus 4, again those without a urethrocele at rest. The row therefore counts new urethroceles among participants who could develop one, and its percentages are not discrepancies. On these denominators the crude odds ratios are (6/2)/(17/17) = 3.00 for the mesh arm, which matches Table 3 and not the 4.10 in Table 1, and (5/4)/(10/15) = 1.875 for the NTR arm, which matches the printed 1.87.

## Falsification Checks & Alternative Explanations

Table 1 against Table 3 (chk-4, chk-5, chk-7, chk-8 and chk-9). A joint model that includes the NTR arm could give different VM-hysteropexy estimates from a VM-only model. The paper describes one modelling approach, with surgical group, success or failure and their interaction, and it states no different covariates for the two tables. All other mesh-arm rows are identical in both tables, so a different model for Table 1 would have to apply to the urethral rows alone. The printed means, the crude counts and the p-value of 0.42 at strain agree with Table 3, which is evidence against the Table 1 values. Both tables carry the same label, so the mismatch was sealed. Its severity is recorded as table-level.

Table 2 rectocele (chk-2). The alternative is a success denominator of 28. The paper does not state it and prints no missing-data count for this row. The Results text reports the rectocele comparison without a percentage. A 28 denominator was not treated as a genuine non-finding, so the check stayed sealed. The report states the implied count so that the discrepancy can be read directly.

Table 3 difference-in-difference signs. For the posterior plate angle, the mesh estimate minus the NTR estimate gives +1.9, -6.7 and -8.8, while the table prints -1.9, 6.7 and 8.6. The sign is reversed in all three rows, although every other continuous row in Table 3 follows mesh minus NTR. In the same block the mesh difference-row estimate is printed as -3.1 [-13.9, 8.1], but the interval is centered on -2.9, which is also the difference of the printed means (-17.8 and -14.9) and gives 8.6. No kernel mode tests these comparisons, so they are listed here and not sealed.

## Limitations & Scope of Verdict

The verdict covers only the printed tables and text in the cached article XML. Figure images, supplementary files and the registry record were not examined. The model specifications behind the "model-estimated" values are not printed, so the two-group Wald checks reproduce the printed p-values from unadjusted group means and SEs, not from the paper's model. A reproduced p-value under those assumptions does not establish that the paper's model gives the same value. The severity tier is table-level arithmetic; the headline MRI associations for failure versus success are not affected by these entries. Entries not sealed were not recomputed by the kernel and remain open to the reader's own check.
