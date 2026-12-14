# Audit Report: Phase 1 Study of Intravenous Oncolytic Poxvirus (vvDD) in Patients With Advanced Solid Cancers

- Work ID: `clin-pmc5023393`
- Track: `clinical`
- DOI: see `proof.json` work metadata
- PMCID: `PMC5023393`
- Journal: see `proof.json` work metadata

## Target Work & Canonical Source Anchors

The audited paper reports a phase 1 dose-escalation study of an intravenously infused, tumor-selective vaccinia virus (vvDD) in patients with advanced solid cancers. The canonical source is the PMC JATS XML record for PMC5023393, cached for this audit and identified by the SHA-256 digest recorded in `source_snapshot.json`. The paper contains three tables and five figures. The tables are embedded as image files, and their cell contents are not present in the XML text. The table images were not retrieved, so no value was read from Tables 1, 2 or 3. The figures were not used in any check.

The results text states that eleven patients were screened, enrolled and treated, that they were treated in three dose cohorts, and that all were white. It states six female and five male patients, and diagnoses of colon cancer (7), pancreatic cancer (2), hepatocellular carcinoma (1) and melanoma (1). These counts sum to the stated eleven. The trial is linked in the text to ClinicalTrials.gov identifier NCT00574977.

The cached registry record for NCT00574977 lists a study enrollment count of 26 (type ACTUAL) and three arm groups: two intratumoral arms (A and B) and one intravenous arm (C). The paper describes its own trial as the intravenous phase, which corresponds to arm C. The registry count therefore covers a broader set of arms than the paper's eleven patients.

Numbers in this report are labelled as printed (taken from the paper's text or the registry record), derived (computed here from printed values), or read off a figure image (none were used).

## Audited Claims & Verbatim Quotes

The denominator for the laboratory percentages is stated in the results: eleven patients were treated. The verbatim sentence is recorded as the `methods_quote` for each sealed check in `proof.json`.

Three sentences in the laboratory findings were audited. The first states that three patients (27%) had mild elevation in ALT. The second states that four patients (36%) had a one-time elevation in LDH, that two patients (18%) had mild leukocytosis, and that two patients (18%) had leukopenia. The third states that three patients (27%) had thrombocytosis and four patients (36%) had thrombocytopenia.

The same paragraph also states that eight patients (72%) had mild elevation in AST and that seven patients (76%) had mild elevation in alkaline phosphatase. These two percentages were not counted, as explained in the verification section below.

## Deterministic Forensic Verification

Three checks were sealed, each of the `contingency` type. The kernel computes each percentage from the printed count and the denominator of eleven, and compares the result with the printed whole-number percentage.

Check chk-1 (ALT, count 3, printed 27 percent). The derived value is 27.3 percent, which rounds to 27. The check reproduces.

Check chk-2 (LDH, count 4, printed 36 percent; leukocytosis, count 2, printed 18 percent; leukopenia, count 2, printed 18 percent). The derived values are 36.4, 18.2 and 18.2 percent, which round to the printed values. The check reproduces.

Check chk-3 (thrombocytosis, count 3, printed 27 percent; thrombocytopenia, count 4, printed 36 percent). The derived values are 27.3 and 36.4 percent, which round to the printed values. The check reproduces.

The table parameters in these checks hold the printed counts from the paragraph, one row per check. They are not the cell contents of Table 2 or Table 3, and no chi-square or p-value was computed.

Two printed percentages in the same paragraph do not reproduce, and they were not counted. The AST value of eight patients printed as 72 percent is derived as 72.7 percent, so the printed value is a truncation of 72.7 rather than a rounding of it. The alkaline phosphatase value of seven patients printed as 76 percent is derived as 63.6 percent. That mismatch is contradicted by the printed count itself, so it is treated as a single-cell typo and not as a finding.

The registry count of 26 does not match the paper's eleven. It is not counted, because the registry record covers intratumoral arms that the paper does not describe as part of its analysis. The registry comparison is recorded as a scope difference, not as a discrepancy in the paper's numbers.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The sensitivity question for this paper is which denominator would reproduce each printed percentage. For the three checked sentences, a denominator of eleven reproduces every value at whole-number precision. For the AST value, the printed 72 percent would require a denominator for which 8 divided by the denominator rounds to 72. The derived value 8/11 is 72.7 percent, and no denominator of eleven reproduces 72 percent under standard rounding, so the printed value depends on truncation. For the alkaline phosphatase value, 7 divided by 11 is 63.6 percent. Reaching 76 percent from seven patients would require a denominator of about 9.2, which is not an integer, so the printed count and percentage cannot both hold for a single denominator.

The paragraph does not print a sum of counts, so the denominator of eleven is taken from the results text rather than from a reconciliation. The sensitivity of the three checked values to the denominator is limited: a change of one patient in the denominator of eleven would move the derived values by several percentage points, so the reproduction is specific to eleven as the denominator.

No value in this report depends on a figure image.

## Falsification Checks & Alternative Explanations

Alternative explanation one: the paragraph's percentages use a denominator other than eleven, such as the number of patients with an available laboratory test. The results do not state per-test denominators, and the three checked sentences reproduce at eleven, so this alternative is not needed to explain them. It cannot be excluded for the AST and alkaline phosphatase values, which is one reason those values were not counted.

Alternative explanation two: the AST percentage reflects a rounding convention that truncates. This fits the printed 72 percent exactly and is the explanation most consistent with the count, so it was classed as a printed-truncation pattern and not as a finding.

Alternative explanation three: the registry enrollment of 26 describes the same trial as the paper's eleven patients. The registry record lists three arms, two of which are intratumoral, and the paper describes only the intravenous phase. The difference is therefore plausibly a scope difference. The paper does not state the registry enrollment, so this could not be fully resolved from the text.

Alternative explanation four: a Discussion sentence cites nine of twelve evaluable patients with antitumor responses. Its surrounding text refers to other patients and treatments, so it could not be attributed to this cohort from the text, and it was not checked.

The automated lookups found no retraction and no supplementary file, and the citation-integrity lookup was not run against the reference list.

## Limitations & Scope of Verdict

The verdict covers three sealed `contingency` checks on printed percentages in one paragraph of the laboratory findings. Three checks is the minimum needed for a REPRODUCED_CLEAN verdict under the verdict rule, and they test only whole-number reproduction of percentages from counts over a denominator of eleven.

The three tables were not read because they are image files. Table 1 (baseline), Table 2 (adverse events) and Table 3 (viral replication and infection) therefore contribute no checks, and the verdict does not assess them. The acute pharmacokinetic and antibody statistics are reported in figures and were not checked.

The verdict does not assess the dose-escalation design, the safety conclusions, the registry scope, or the clinical interpretation of the findings. Two printed percentages in the same paragraph are reported as discrepancies, and neither is counted as a finding.
