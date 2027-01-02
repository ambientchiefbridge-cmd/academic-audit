# Audit Report: Multidimensional analysis of social discourse on Twitter (X) around Venezuelan migration in Colombia

- Work ID: `psyc-pmc13667793`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0360050`
- PMCID: `PMC13667793`
- Journal: PLOS One (2026)

## Target Work & Canonical Source Anchors

The audited article analyses about 7.4 million posts from the former Twitter (now X) streaming API that mention Venezuelan migration in Colombia, collected between January 2014 and June 2022. It applies geolocation and relevance classifiers, sentiment labelling, changepoint detection, topic modelling and correlation analysis. The canonical source is the PubMed Central JATS XML record PMC13667793, hashed as listed above. Every value in this report was read from that cached XML.

The article prints seven tables. Table 1 (geolocation classifier), Table 2 (relevance classifier), Table 3 (sentiment classifier), Table 4 (changepoint results), Table 5 (Venezuelan migrants by territory), Table 6 (changepoints by territorial unit) and Table 7 (correlations with department indicators) were all read. Figure values were not read from images. The supplementary S1 Text, S2 Text and S1 Fig were not retrieved.

## Audited Claims & Verbatim Quotes

The Methods state how the relevance-labelled subset was built: "We first extracted a subset of 4,684 posts from our dataset for manual labeling." The same paragraph continues: "This process resulted in 2,990 posts labeled as relevant and 1,693 as irrelevant." This pair is the subject of the sealed finding.

The final analysed dataset is described as: "After filtering for relevance, the final dataset used in the analysis comprised 1,664,903 posts. Of these, 647,733 correspond to original posts, while the remaining 1,017,170 are reposts." The same section prints the shares: "original posts represent approximately 38.9% of the corpus, while reposts account for 61.1%."

The geolocation paragraph states: "Of the 2.35 million, the most frequent countries were Venezuela (47%), Colombia (28.4%, with 353,776 posts), the United States (16.9%), and Spain (14.2%)." This sentence is examined below as an unsealed item.

The Results state: "All detected breaks fall within the June 2017–January 2018 window and are highly significant (all p < 10−30), with post-break monthly volumes exceeding pre-break means by 797–1,843% depending on sentiment category and whether reposts are included." The printed range matches the minimum (797, original negative posts) and maximum (1,843, all neutral posts) in Table 4.

## Deterministic Forensic Verification

Three checks were sealed and verified. One is a `supplement_conservation` check that failed. Two pass: one count-sum check and one `contingency` check on printed shares. The bundle holds 1 sealed finding and 2 passing checks. The verdict is counted from the bundle after the final seal.

Relevance labels (finding). The printed subset of 4,684 posts does not equal the sum of its two printed label counts, 2,990 + 1,693 = 4,683. The gap is one post. A one-digit change closes it: the irrelevant count would be 1,694, or the relevant count would be 2,991. The Methods state that each post received one of the two binary labels, so no excluded or unlabelled posts are described. The finding is sealed as a tier-3 count discrepancy.

Final dataset counts (pass). 647,733 + 1,017,170 = 1,664,903, exactly the printed total, with zero difference.

Shares (pass). 647,733 / 1,664,903 = 38.905 percent, printed 38.9. 1,017,170 / 1,664,903 = 61.095 percent, printed 61.1. Both reproduce at one decimal, so 2 printed percentages were run and 2 reproduced.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the sealed finding, the two printed counts give 4,683. The rerun under a declared exclusion of one post would pass, but the article does not print any such exclusion, so that rerun was recorded and not used to clear the check. The printed total of 4,684 is consistent with one additional labelled post that no count in the article accounts for.

For the shares, the rounding bound at one decimal is 0.05 percentage points. The exact shares lie 0.005 points from the printed values, so the printed rounding is consistent.

Several other printed numbers were checked by hand and were not sealed. They are listed below with the computed values they were compared against.

Table 4 percent changes. The row for negative posts including reposts prints +971%. From the printed means 992 and 11,615, the change is +1,070.87%, with rounding bounds of 1,070.23% to 1,071.51%. The printed value lies outside those bounds. Five other rows fall within their bounds: including neutral posts (exact 1,843.88%, printed 1,843), including positive posts (exact 1,418.18%, printed 1,419), original negative posts (exact 797.40%, printed 797), original neutral posts (exact 937.04%, printed 937) and original positive posts (exact 884.16%, printed 883). No kernel mode computes a percent change between two printed means, so the mismatch is reported, not sealed.

Colombia share. 353,776 posts out of the printed 2.35 million is 15.05% (bounds 15.02% to 15.09%), against a printed 28.4%. The printed 28.4% would correspond to about 667,400 posts. The denominator is printed in words, so it cannot be bound to an exact token, and the mismatch is reported, not sealed. The four printed country shares also sum to 106.5%. The paper does not state that the countries are mutually exclusive, so that sum is not treated as a finding.

Intercoder reliability. 61.4% for the feminine term (305 posts) has no integer count over 305: 187/305 is 61.31% and 188/305 is 61.64%. The overall n of 1,175 does give it, since 721/1,175 is 61.36%. The paper does not state the base or formula of this figure, and it prints no 100 that would let a check bind the percentage, so the value is not sealed.

Training split. The 2,170 training and 938 evaluation posts sum to 3,108, but they are 69.8% and 30.2%. An exact 70/30 split would give 2,175.6 training posts. The stated ratio is approximate, so it is not tested.

## Falsification Checks & Alternative Explanations

The sealed finding was rerun under the benign alternative that one post was excluded after labelling. That rerun passes, but the paper does not state any exclusion, so it does not clear the check. The discrepancy may also come from a transcription error in either count; the article itself cannot settle which.

Table 7 correlations. Every printed (r, p) pair reproduces at printed precision with one N per variable: 33 for the mugging rows, 24 for the unemployment, poverty, extreme-poverty and Gini rows, and 32 for the homicide rows. The article does not print N, so the degrees of freedom cannot be bound, and the rows are not sealed. The authors' own wording, that the Gini and unemployment correlations are significant at the 5% level, matches p = 0.026 and p = 0.050.

Table 5 shares. The six printed shares, 21.0% to 5.6%, all fit one national total between 2,815,947 and 2,818,315. No national total is printed, so this is a hand check only.

Table 1 and Table 3. Per-class F1 values recompute from the printed precision and recall within rounding: 0.796 and 0.792 for the geolocation classifier, and 0.720, 0.668 and 0.712 for the sentiment classifier. The macro averages fall within the rounding bounds of the printed values.

Abstract figure of 7.4 million posts. The printed 2.35 million geolocated plus 5.1 million unlocated gives 7.45 million, which is consistent with 7.4 million at one decimal of rounding.

## Limitations & Scope of Verdict

The verdict covers arithmetic consistency of the printed counts, shares and rounded statistics that this report could recompute. It does not assess whether the classifiers are accurate, whether the sentiment labels are valid, or whether the thematic and temporal conclusions follow from the data. No row-level data were available to this audit, so the unsealed values could not be checked against the underlying posts.

The authors state that X users are not demographically representative of the Colombian population, and that geolocation was inferred for most posts. The sealed finding concerns a labelling count in a validation step. It does not affect the headline findings: the gap is one post in the subset used to train the relevance classifier, and none of the reported sentiment, changepoint or correlation results is computed from that count.
