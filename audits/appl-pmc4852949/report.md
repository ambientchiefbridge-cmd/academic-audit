# Audit Report: The Effectiveness, Costs and Coastal Protection Benefits of Natural and Nature-Based Defences

- Work ID: `appl-pmc4852949`
- Track: `applied-econ`
- DOI: `10.1371/journal.pone.0154735`
- PMCID: `PMC4852949`
- Journal: PLOS ONE (published 2016-05-02, received 2016-01-11, accepted 2016-04-18, 98 days)
- Verdict: FINDING_CONFIRMED (headline finding unaffected, Tier 2 table/statistical arithmetic)

## Target Work & Canonical Source Anchors

This audit anchors to four immutable sources retrieved from NCBI/PMC and the PMC OA S3 bucket:

- JATS XML (`pmc_pmc4852949`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4852949&retmode=xml`, SHA-256 `80a6c5d97aff6a96c85bac02ecd2c213b613e4f3d0709aca49021f80bcd0695b`.
- S3 Table (`s009_s3_table`, 52 restoration projects): `https://pmc-oa-opendata.s3.amazonaws.com/PMC4852949.1/pone.0154735.s009.txt`, SHA-256 `3ce6fe94c71911ac3f1808db6e9b8a5ba709cda74b87eb04fcd8517aa1391a3c`.
- S2 Table (`s010_s2_table`, 69 field wave measurements): `https://pmc-oa-opendata.s3.amazonaws.com/PMC4852949.1/pone.0154735.s010.txt`, SHA-256 `f861286675c99da76440b78901c82804409e1749021e48ac58d2da84c4403b5d`.
- S4 Table (`s011_s4_table`, 13 project-field pairs): `https://pmc-oa-opendata.s3.amazonaws.com/PMC4852949.1/pone.0154735.s011.txt`, SHA-256 `a8f5134000e8f95ce6edfa35d0c00a877d882271b1ac24997b79d96a19a02230`.

All ten `<contrib contrib-type="author">` entries were verified directly from JATS XML (correcting the scaffold, which omitted five middle authors): Siddharth Narayan, Michael W. Beck, Borja G. Reguero, Inigo J. Losada, Bregje van Wesenbeeck, Nigel Pontee, James N. Sanchirico, Jane Carter Ingram, Glenn-Marie Lange, and Kelly A. Burks-Copes. The single `<contrib contrib-type="editor">` handling editor is Maura (Gee) Geraldine Chapman (University of Sydney). No retraction, correction, or PubPeer record was found. Crossref metadata confirms zero `update-to` or `updated-by` notices and resolves all six JATS reference DOIs cleanly with zero retractions.

Cross-audit context: `priority_profile.json` links this article to `educ-pmc9387834` (another PLOS ONE article, published 2022, by unrelated authors on undergraduate exam preparation). That prior audit recorded `CLAIM_CONSISTENCY_MISMATCH`, `CONTINGENCY_MARGIN_IMPOSSIBILITY`, and `MINOR_NHST_DRIFT`. No author, team, editor, or funder overlaps between the two studies.

## Audited Claims & Verbatim Quotes

All sealed checks anchor verbatim to the JATS XML `Results and Discussion`, `Table 1`, and `Methods` sections:

- Wave height reduction (`sec003`): "Coral reefs reduce wave heights by 70% (95% CI: 54-81%), salt-marshes by 72% (95%CI: 62-79%), mangroves by 31% (95% CI: 25-37%) and seagrass/kelp beds by 36% (95% CI: 25-45%)."
- Storm-event protection claim (`sec004`): "mangrove projects state that such habitats provide improved protection from storm events (41% in salt-marshes and 50% in mangroves; see Table 1 )."
- Table 1 Coral Reefs (`n = 19`): cost "115.62 (2-7490)", coastal protection "5", high exposure "80", benefits "ER- 5; FL- 5".
- Table 1 Oyster Reefs (`n = 4`): cost "135.63 (107-316)", coastal protection "75", high exposure "50", benefits "NA".
- Table 1 Salt-Marshes (`n = 17`): cost "1.11 (0.01-33)", coastal protection "69", high exposure "77", benefits "ER- 6; FL- 41; ST- 18; BC- 6".
- Table 1 Mangroves (`n = 12`): cost "0.1 (0.05-6.43)", coastal protection "76", high exposure "35", benefits "FL- 50; ST- 34; BC- 41".
- Wave meta-analysis method (`sec008`): "For each habitat the effect of habitat presence on wave height reduction was measured using a random effects statistical model [59]; see S1 Methods)."
- Cost standardization method (`sec009`): "All costs were summarised on a per m2 basis. All reported monetary values were standardised to 2014 US$ equivalents by inflating these from the project year to 2014 using appropriate Consumer Price Index (CPI) inflator indices and converting the inflated costs to 2014 US $ [61,62]."

## Deterministic Forensic Verification

Nine `reexecution_sandbox` checks ran `repro.py` in a network-disabled temporary directory over the SHA-256-verified S2, S3, and S4 datasets. Seven checks returned `REPRODUCED_CLEAN` (`expected_mode="clean_reproduction"`) and two returned `UNDECLARED_SUBSET_DEPENDENCE` (`expected_mode="mechanism_finding"`, where substituting S3 Table's 17 Salt-Marsh rows for the 12 Mangrove rows reproduces Table 1's Mangroves cells within 0.5 percentage points).

All four wave-reduction meta-analyses reproduce within 0.5 percentage points using a DerSimonian-Laird random-effects model on `ln(Hs.t / Hs.i)` with `Hs.Err` treated as standard deviation: coral reefs `70.24%` (95% CI `53.7%-80.9%` vs printed `70%`, `54%-81%`, `k = 34`), salt-marshes `71.81%` (`62.0%-79.1%` vs `72%`, `62%-79%`, `k = 15`), mangroves `31.20%` (`25.4%-36.5%` vs `31%`, `25%-37%`, `k = 14`), and seagrass/kelp `35.56%` (`24.7%-44.9%` vs `36%`, `25%-45%`, `k = 6`).

Three of four habitat median project costs in Table 1 also reproduce to the nearest cent using midpoint averaging `(V1 + V2) / 2` for range rows and the stated unit conversions to 2014 US$/m2: coral reefs `$115.63` (range `$1.85-$7,490.50`, `n = 16`, printed `115.62 [2-7490]`), oyster reefs `$135.64` (`$106.81-$316.44`, `n = 3`, printed `135.63 [107-316]`), and mangroves `$0.101` (`$0.047-$6.44`, `n = 10`, printed `0.1 [0.05-6.43]`).

Two sealed row-substitution checks reproduce Table 1's Mangroves row using Salt-Marsh S3 rows (`chk_repro_mg_cp_objective` and `chk_repro_mg_high_exp`), and five additional Salt-Marsh Table 1 vs S3 Table divergences are reported directly from `repro.py` diagnostics:

- `chk_repro_sm_fl_pct`: S3 Table contains only `1` of `17` salt-marsh projects coded `FL` (ID 39 Barbier, `5.88%`), whereas Table 1 and Results prose state `41%`.
- `chk_repro_sm_er_pct`: S3 Table contains `8` of `17` salt-marsh projects coded `ER` (`47.06%`), whereas Table 1 prints `6%`.
- `chk_repro_sm_cp_objective`: S3 Table contains `13` of `17` salt-marsh projects with coastal protection objective `E` or `F` (`76.47%`), whereas Table 1 prints `69%`.
- `chk_repro_sm_high_exp`: S3 Table contains `6` of `17` salt-marsh projects coded `Exposure=H` (`35.29%`), whereas Table 1 prints `77%`.
- `chk_repro_mg_high_exp`: S3 Table contains `9` of `12` mangrove projects coded `Exposure=H` (`75.00%`), whereas Table 1 prints `35%`.
- `chk_repro_mg_cp_objective`: S3 Table contains `8` of `12` mangrove projects with objective `E` or `F` (`66.67%`, or `8/9 = 88.89%` excluding `NaN`), whereas Table 1 prints `76%`.
- `chk_repro_sm_median_cost`: Applying the exact cost formula that reproduces the other three habitats yields salt-marsh median `$6.62/m2` (range `$0.26-$123.75`, `n = 9`), versus Table 1's `$1.11/m2` (`$0.01-$33`).

Additional discrepancies verified from `repro.py` diagnostics, S1 Methods (`s007.docx`), and visual checks of `t001.jpg` and `g003.jpg`:

1. Additional Table 1 vs S3 Table mismatches: Coral Reefs (`n = 19`) prints high exposure `80%` (infeasible for any integer `k/19`) versus `13/19 = 68.4%` (`13/15 = 86.7%` non-NA), `FL` `5%` versus `2/19 = 10.5%` (IDs 16 and 17), and omits `STR` (`1/19 = 5.3%`, ID 15). Oyster Reefs (`n = 4`) prints coastal protection `75%` versus `4/4 = 100%` (IDs 32-35). Mangroves (`n = 12`) prints `ST` `34%` (infeasible for `k/12`) versus `4/12 = 33.3%`, and `BC` `41%` (infeasible for `k/12`) versus `6/12 = 50.0%` (IDs 22-26 and 29).
2. S4 Table (`s011.txt`) project cost per metre coastline: Every row matches `Reported.Cost.V1 * CPI.2014 * USD.2014 / Area * Width` to `$0.00`. Four S3 projects have `Area != Width * Length`: `P50` OMReG (Abbotts Hall, UK, `Area = 840,000 m2`, matching Abbotts Hall's 84 ha area, while `Width = 2800 m` and `Length = 3000 m` multiply to `8,400,000 m2`) yields `$1,598.64/m` versus `$159.86/m` via `Total / Length` (`10.00x`). `P44` ESA_PWA yields `$2,008.12/m` versus `$4,016.25/m` (`0.50x`), `P24` IFRC yields `$150.47/m` versus `$112.85/m` (`1.33x`), and `P25` IFRC yields `$101.10/m` versus `$214.20/m` (`0.47x`). Figure 3b plots `P50` (`Width = 2800`) at roughly `$1,600/m`, right next to the breakwater curve.
3. S2 Table (`s010.txt`) coding errors: Rows 64-67 (Ysebaert 2013, Yang 2009, Vuik 2015 Hellegat and Bath) store `Hs.t / Hs.i` in column `R` instead of `1 - Hs.t / Hs.i`, matching a typo in the file's header description. Row 68 from the same Vuik 2015 paper uses `1 - Hs.t / Hs.i`. Because the meta-analysis operates on `Hs.i` and `Hs.t` directly, its pooled estimates are unaffected. In addition, row 5 (`Falter 2004`, USA, Kaneohe Bay) carries Ningaloo Reef, Australia coordinates (`-22.20418333, 113.8409028`), identical to `Taebi 2011` (ID 4) and `Pomeroy 2010` (ID 29).
4. S1 Methods (`s007.docx`) text errors: Paragraph 27 states `"39 of the 52 projects report quantitative measurements of project costs"`, whereas both the main text (`52 - 14 = 38`) and S3 Table (`38`) count 38 costed projects. Paragraph 51 states `V_rep = 36 m3` and `C_rep = 2700 US$ per metre` give `C_struc_unit` of `"around 761 US$ per m3 per metre"`, whereas `2700 / 36 = 75` (a tenfold omission relative to `$27,400/m`, which Figure 3b's breakwater curves near `$13,000/m` at `3.65 m` depth match).
5. Prose range mismatch (`sec003`): Text states `"On average, coastal habitats reduce wave heights between 35% and 71%"` immediately before reporting `70%`, `72%`, `31%`, and `36%`.
6. Competing interests note: The statement reports `"one author is employed by a commercial company, Deltares"` (`ID 21` in S3 Table cites `Deltares 2011` as a mangrove project at `51.80 N, 4.87 E` in the Netherlands). Co-author Nigel Pontee's affiliation lists `CH2M HILL / University of Southampton`, and `CH2M HILL` is not separately named in the Competing Interests statement.

## Counterfactual Mechanism & Sensitivity Analysis

![Comparison of Table 1 printed values against S2 and S3 supplementary tables](diagrams/mechanism.svg)

Panel A shows that S2 Table's raw wave-height columns reproduce every pooled effect size reported in Results. Panel B exposes the structural pattern in Table 1: the values printed in the `Mangroves` row for coastal protection objective (`76%`) and high exposure (`35%`) match the `Salt-Marshes` counts in S3 Table (`13/17 = 76.47%` and `6/17 = 35.29%`). Similarly, the `Salt-Marshes` row prints `77%` high exposure, close to the `Mangroves` S3 Table figure (`9/12 = 75.00%`). Both sealed `UNDECLARED_SUBSET_DEPENDENCE` checks test row substitution (substituting Salt-Marsh rows for Mangrove rows) rather than selective row dropping. For the unsealed Salt-Marsh `FL` claim (`41%` vs `1/17 = 5.88%`), no subset of S3 Table's 17 salt-marsh rows yields `41%`, because only one row carries `FL`.

For salt-marsh median cost, dividing the two per-metre-coastline rows (ID 45 and ID 51) by `Area` instead of `Width` drops the median from `$6.62/m2` to `$1.38/m2` and the maximum from `$123.75/m2` to `$33.47/m2` (matching Table 1's rounded upper bound `33`), while the minimum drops to `$0.12/m2`, still above Table 1's `0.01`. For Figure 3b replacement cost ratios, using `Total / Length` (`$159.86/m`) instead of `Total / Area * Width` (`$1,598.64/m`) increases `P50`'s estimated ratio tenfold while decreasing `P44` twofold. Approximate van der Meer reconstruction yields mean mangrove ratios of `3.68` (reported costs) vs `3.27` (`Total / Length`), and salt-marsh ratios of `1.35` (reported costs) vs `3.62` (`Total / Length`). Exact crest-width optimization parameters were not deposited, so Table 1's replacement cost ratios (`2 [0.95-3.01]` and `5 [3.1-6.9]`) are marked `untested`.

## Falsification Checks & Alternative Explanations

We tested five alternative explanations:

1. Non-missing denominators: Excluding `NA`/`NaN` rows changes `CR` high exposure from `13/19 = 68.4%` to `13/15 = 86.7%` (still not `80%`), `CR` coastal protection from `1/19 = 5.3%` to `1/16 = 6.3%`, and `MG` coastal protection from `8/12 = 66.7%` to `8/9 = 88.9%` (still not `76%`). Neither `SM` nor `OR` has any missing `Objective` or `Exposure` values.
2. Cost averaging conventions: Checking `V1` only, midpoint `(V1 + V2)/2`, and pooling both endpoints shows only midpoint averaging matches `CR` (`115.625` vs `115.62`), `OR` (`135.640` vs `135.63`), and `MG` (`0.101` vs `0.1`). For `SM`, all three conventions yield median `$6.62` to `$8.89/m2` (minimum `$0.26/m2`), far from `$1.11/m2` (`$0.01-$33`).
3. Rounding tolerance on `Table 1` integer percentages: Five printed percentages (`CR 80%` at `n = 19`, `SM 69%` and `77%` at `n = 17`, `MG 76%`, `35%`, `34%`, and `41%` at `n = 12`) are mathematically infeasible for any integer numerator over the row's printed `n`, ruling out simple rounding.
4. Irregular polygon area in S3 Table: Non-rectangular habitats can have `Area != Width * Length`, which may explain modest differences on `P24` (`0.75x`), `P25` (`2.12x`), and `P44` (`2.00x`). For `P50` OMReG (Abbotts Hall, 84 ha), `Area = 840,000 m2` matches the published site area, whereas `Width = 2800 m` and `Length = 3000 m` multiply to 840 ha (`10x` larger), making a `Width` decimal/zero error likely.
5. `Hs.Err` interpreted as standard error instead of standard deviation: Re-running the meta-analysis with `Hs.Err` as SE yields `MG = 23.7%` (`12.6%-33.3%`) and `SG = 40.9%` (`29.5%-50.5%`), far from printed `31%` and `36%`, confirming `Hs.Err` represents SD.

## Limitations & Scope of Verdict

The `FINDING_CONFIRMED` verdict rests on deterministic discrepancies between Table 1 and the deposited S3 Table (`s009.txt`). Because the primary wave-height reduction meta-analyses (`70%`, `72%`, `31%`, `36%`) and three of four habitat median costs (`CR`, `OR`, `MG`) reproduce cleanly, the headline finding is unaffected (`does_not_affect_headline`, `tier2_table_arithmetic`). Without the authors' original R script and unrounded breakwater optimization outputs, this audit cannot exactly reproduce Table 1's replacement cost ratios or resolve whether Table 1 was compiled from an earlier spreadsheet version of S3 Table. The S4 Table `P50` cost discrepancy, S2 Table inverted `R` values (`IDs 64-67`), `Falter 2004` coordinates, S1 Methods text mismatches, and the `CH2M HILL` COI omission are documented as contextual findings outside the sealed checks. No allegation of intent is made. This audit bundle was generated by `antigravity-hourly` using deterministic verification scripts (`Apache-2.0` tooling, with report and structured proof released under `CC0-1.0`).
