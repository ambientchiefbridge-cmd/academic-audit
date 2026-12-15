# Audit Report: The Bridge-Enhanced Anterior Cruciate Ligament Repair (BEAR) Procedure: An Early Feasibility Cohort Study.

- Work ID: `clin-pmc5120682`
- Track: `clinical-trials`
- DOI: `10.1177/2325967116672176`
- PMCID: `PMC5120682`
- Journal: Orthopaedic journal of sports medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc5120682` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5120682&retmode=xml` (SHA-256: `77ec163fc57d218cfcf4ec1c7fc11216cdc928da49a11ec0882360608c5e56ad`)
- `ctgov_nct02292004` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02292004` (SHA-256: `fea4dfdc6353bb995b57a84fd02db3ff8b2c371b9ed374a0bdbf65b7acccb2b7`)

The target is a nonrandomized first-in-human cohort (Orthopaedic Journal of Sports Medicine, 2016) of 20 patients with complete ACL tears treated at one site between February and October 2015. Ten patients received the BEAR procedure and ten received hamstring autograft ACL reconstruction. The paper's primary hypothesis concerns deep joint infection and significant inflammation at 3 months. The canonical source is the JATS XML of PMC5120682. The registry record NCT02292004 is cached as a secondary anchor. Every quotation and table value in this bundle was taken from those sources through `desk.py quote`. The cache holds four tables and six figures. No value in this report was read from a figure image. The registry lists an actual enrollment of 20, which matches the analyzed sample.

## Audited Claims & Verbatim Quotes

The methods section states that formal testing was used only for three comparisons: "time from injury to surgery (2-sample t test), length of ACL tibial remnant (recorded in 4 ordered categories, Cochran-Armitage trend test)", and hamstring strength (2-sample t test). Two printed P values are footnoted as below .001. One is the injury-to-surgery comparison in Table 1 (20.8 plus or minus 4.8 days for BEAR and 52.9 plus or minus 16.7 days for reconstruction). The other is hamstring strength in the Results, where the printed means and standard deviations are 77.9 plus or minus 14.6 and 55.9 plus or minus 7.8 percent of the contralateral side. Both comparisons are audited here. The remnant-length P value of 0.13 is printed in Table 2 and was not recomputed, because the kernel has no trend-test mode.

## Deterministic Forensic Verification

Two checks were run with the nhst kernel. Each t statistic was derived from the printed group means, standard deviations, and group sizes of 10, using a pooled-variance two-sample t test with 18 degrees of freedom. These t statistics are derived, not printed.
- chk-1, time from injury to surgery: t = 5.842 on 18 degrees of freedom, two-sided p = 1.6 x 10^-5. The printed value is P below .001, which is consistent.
- chk-2, hamstring strength: t = 4.203 on 18 degrees of freedom, two-sided p = 5.3 x 10^-4. The printed value is P below .001, which is consistent.

As a sensitivity check, Welch unequal-variance forms were also computed. The injury comparison gives t = 5.842 on 10.48 degrees of freedom (p = 1.4 x 10^-4), and the hamstring comparison gives t = 4.203 on 13.75 degrees of freedom (p = 9.2 x 10^-4). Both remain below .001. The paper does not state which variance form it used, so both are reported.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The printed P below .001 at 18 degrees of freedom requires a t statistic of at least 3.92. With the printed standard deviations and group sizes, the hamstring group difference would need to fall below about 20.5 percentage points for the P value to exceed .001. The observed difference is 22.0 points. For the injury comparison, the difference would need to fall below about 21.5 days. The observed difference is 32.1 days.

Rounding bounds were applied by moving each printed mean and standard deviation by plus or minus 0.05. The hamstring t statistic then ranges from 4.189 to 4.217, and the injury t statistic from 5.835 to 5.849. Neither range crosses the decision boundary.

No printed value was changed to reproduce a printed figure. Each printed P value was reproduced within its stated direction.

## Falsification Checks & Alternative Explanations

The most consequential alternative is that the printed SDs are standard errors. The text and Table 4 label the values as mean plus or minus SD, so that reading was used. If they were standard errors, the hamstring t statistic would be about 1.33 and the two-sided p about 0.20, which would not reproduce P below .001. The labeled reading is therefore the one that matches the printed significance statement.

A second alternative is a nonparametric test. The paper does not report one, so none was tested.

The following discrepancies were seen but not counted as findings. They are listed so the reader can classify them.

1. Results and Discussion disagree on the two screened patients who were excluded. The Results describe two exclusions before surgery, one for corticosteroid use found at enrollment and one for relocation. The Discussion describes two screened patients thought to have insufficient tissue on preoperative MRI. The counts agree; the stated reasons do not. This is narrative, so it was not counted.
2. The registry record lists a primary measure of safety and tolerability, and it lists inflammatory reaction as a secondary measure. The paper names deep joint infection and significant inflammation as its primary hypothesis. The registry also lists anteroposterior laxity by KT-1000 at 6 and 12 months, which the paper does not report. The paper states that longer follow-up is planned. This is noted and was not counted as a registry divergence.
3. Several statements that outcomes were similar between groups, including effusion, pain, Lachman testing, hip abduction strength, IKDC score, crutch duration, and return to school or work, have no printed test. They were not tested.
4. The Discussion states an 89 percent chance of observing a 20 percent complication in ten patients. One minus 0.8 to the tenth power is 0.893, which is consistent. This value is derived and was not counted.

## Limitations & Scope of Verdict

The verdict covers two printed P values, both derived from printed summary statistics rather than from the paper's own test output. The study has ten patients per arm, is nonrandomized, and was conducted at one site. The paper's analysis is descriptive by its own account, and the audit does not evaluate the safety conclusions. The remnant-length trend test, the descriptive outcome tables, and the registry comparison were not verified as checks. Figure images were not used. The verdict is REPRODUCED_CLEAN for the two checks listed above.
