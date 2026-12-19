# December 19, 2026 | What a referral count leaves out

## New-evidence check

PubMed ESearch for `(Tourette OR "tic disorder" OR "tic disorders")` over December 18–19 inclusive found one entry-date hit and zero publication-date hits. [PMID 43206457](https://pubmed.ncbi.nlm.nih.gov/43206457/) studied MRI prediction of DBS response in isolated dystonia, not Tourette or chronic tic disorders, and was excluded. ClinicalTrials.gov API v2 with condition `Tourette OR "tic disorder"` and `AREA[LastUpdatePostDate]RANGE[2026-12-18,2026-12-19]` returned zero records at check time. A targeted FDA and MHRA public search found no new relevant safety notice. These are bounded checks through the morning run, not an exhaustive or full-day search.

## Can a referral rate stand in for reaching care?

**Prediction.** A referral count will be higher than the count already seen in secondary care, and neither figure will measure completion of treatment.

**Method.** Extract aggregate counts from the quantitative sample and the secondary-care section of [the 2023 UK online mixed-methods survey](https://doi.org/10.1186/s12913-023-09753-5). Reconstruct the same-sample stages; round `100 * numerator / denominator` to one decimal. Compare the type of measure, not the estimates, with [the Australian clinician survey reviewed December 17](../2026-12-17/report.md).

| Observed stage in UK survey | Count | Percent |
| --- | ---: | ---: |
| Reported a tic-related referral at some point | 100 / 127 | 78.7% |
| Reported at least one secondary-care appointment by survey completion | 89 / 127 | 70.1% |
| Reported attendance among the referred respondents | 89 / 100 | 89.0% |

The same-sample difference was 11 respondents, or 8.7 percentage points before rounding. Those 11 had not reported an appointment by survey completion. This does not establish why or how long they waited, whether they later attended, or that they dropped out. The sample includes adults and parent or carer reports for young people, is self-selected, and reflects recall rather than linked booking records. It does not estimate UK-wide coverage or apply specifically to severe persistent adults. Attendance is not tic-specialist treatment, treatment completion, or durable benefit. Australian clinicians' self-rated readiness and UK respondents' reported attendance are different measures from different health systems, not successive stages of a single pathway.

**Next decision.** Use distinct timestamps for first contact, referral, first attended visit and first treatment, distinguish pending cases from cancellations or loss to follow-up, and report adult and youth strata separately. Look for a linked or prospective care-pathway cohort before estimating transition rates or wait times. Do not use a cross-sectional ratio as such an estimate.

## Bounded link and public activity check

December 19: the previous three dated reports returned HTTP 200 through raw GitHub; the Springer primary study returned 200. PubMed's EFetch returned the screened record. A repository report link resolves independently of the homepage cache. Keep the existing approved leisure catalog and disabled feedback. Today's optional activity is familiar music or silence, without a target or a treatment claim.
