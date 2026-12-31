# 31 December 2026: Improvement at a clinic visit is not the same as lasting remission

## Daily scan

At 03:06 UTC, PubMed ESearch, exact query `(Tourette[tiab] OR "tic disorder"[tiab] OR "tic disorders"[tiab] OR "Tourette Syndrome"[mh])`, with December 30–31 inclusive entry-date (edat) and publication-date (dp) filters: HTTP 200, zero records for each. ClinicalTrials.gov v2, `query.cond=Tourette OR "tic disorder" OR "tic disorders"`, `AREA[LastUpdatePostDate]RANGE[12/30/2026,12/31/2026]`, HTTP 200, zero matching records. Targeted FDA/MHRA/EMA search results did not identify a qualifying new warning in that window; general surveillance pages and older unrelated notices are not new evidence. This early partial-day, bounded search is not exhaustive and database indexing may lag.

## Bounded question and prediction

Can the promising findings reported in a retrospective breathing-method cohort establish sustained benefit without continuing practice, including in adults with persistent tics? Evidence supporting that interpretation would include a predefined common follow-up interval, known practice/other treatment status, repeated low tic and impairment scores, accounting for all enrolled participants, and a controlled comparison. We examined the reported denominators, distinct endpoints and earlier case series instead of assuming a durable remission rate.

### Primary evidence record: Kaido et al.

[PubMed PMID 43110817](https://pubmed.ncbi.nlm.nih.gov/43110817/); [DOI 10.1016/j.jocn.2026.112432](https://doi.org/10.1016/j.jocn.2026.112432); [publisher abstract and section previews](https://www.sciencedirect.com/science/article/pii/S0967586826005837). Published online November 30, 2026, assigned to February 2027. PubMed EFetch returned the abstract; the publisher preview provided methods, flow and discussion excerpts, but full tables and figure are not accessible in this review. This is an older study newly audited, not a December 31 publication. Exact author/identifier search of the prior repository found only yesterday's planned review.

Single-center, retrospective, uncontrolled study of a breathing-based approach for tic disorders (NARA). Between August 2017 and June 2026, 114 records yielded 103 included participants, after excluding 10 already on a deep brain stimulation pathway and one who preceded development of the method. The included group had 58 adults and 45 children; includes eight with other specified tic disorder, not exclusively Tourette. No blinded raters or formal inter-rater reliability assessment, and exploratory hypotheses were not prespecified. The initial and longitudinal analyses each report n=96; identical counts do not prove identical participants. Attendance accounting uses a separate n=102. The abstract reports no adverse events attributed to the maneuver; a retrospective uncontrolled study cannot establish safety for everyone.

| Endpoint | Published aggregate | What it does not establish |
| --- | --- | --- |
| Single 120-second clinic trial (96) | Average tic count 41.6 to 5.0; 45.8% with no observed tics during the trial | Tic absence outside that period or remission |
| Longitudinal paired score (96) | Mean YGTSS Total Tic Score 28.1 to 11.1; 85.4% reached a reduction of at least 25%; median observed follow-up 88 weeks | A common 88-week endpoint or an independent treatment effect |
| Ever reached a score below 10 (60) | 25 subsequently crossed back above the low-severity threshold (41.7%); five lost the separate 25% response and later regained it | A standardized recurrence rate after treatment or practice cessation |
| Attendance (102) | 59 had not attended for at least 180 days; 42 of those were responders at their last documented visit | Why they stopped attending, later tic status or stopped practice |
| Baseline DBS eligibility subset (26) | 25 no longer met the study threshold at final assessment | Avoidance of surgery caused by this approach |

These are distinct measures. Low severity is not tic-free, and recurring above the threshold does not necessarily mean losing a relative response. The abstract's 17 people who discontinued meeting neither study criterion are not automatically nonresponders at a fixed endpoint, and the denominator 102 is not the longitudinal 96. Do not infer loss after a common period, or count all absent participants as cured or relapsed. The publisher's discussion excerpt reports greater improvement and earlier low-severity scores in children, an association with lower initial severity, but no association between magnitude of immediate reduction and time to the exploratory threshold. Thus the immediate response is not established as a marker of later remission. The full predictor model, age-stratified retention, impairment results and plotted attendance by 26-week intervals are not available for verification here.

### Original deterministic aggregate calculation

If the 85.4% figure refers to the same 96-person longitudinal set, standard rounding to one decimal point uniquely implies 82 responders. At least 51 and at most 58 of the 96 must be adults because there are only 45 children in the original 103. Enumerating feasible integer age/response counts:

```python
N = 96
possible_totals = [r for r in range(N+1) if round(100*r/N, 1)==85.4]
assert possible_totals == [82]
pairs = [(a,r) for a in range(51,59) for r in range(a+1)
         if 0 <= 82-r <= 96-a]
print(len(pairs), min(r for a,r in pairs), max(r for a,r in pairs))
print(min(r/a for a,r in pairs), max(r/a for a,r in pairs))
# 120 37 58
# 0.7254901960784313 1.0
```

Executed in Python, no random seed required and no individual clinical records. Under the shared-denominator assumption, **37–58 adults** must be responders in that set, corresponding to a possible measured-adult response fraction of 72.5–100%. These are mathematical count bounds, not an observed subgroup rate, confidence interval, probability, or causal effect. They do show a high pooled response cannot be explained solely by children. They do not show which adults improved, sustained relief after practice ended, had severe symptoms at baseline, or had improved daily function. Even the 59 people absent from follow-up must include at least 14 adults if drawn from the original cohort; lower bound only, not a measured adult discontinuation rate. The 60 who ever reached low severity include at least 15 adults under the same membership assumption. Age-specific cross-tabulations and subsequent assessments are required.

### Earlier reports: non-independent evidence and a numerical discrepancy

The earlier [2020 ten-adult report](https://doi.org/10.1016/j.jocn.2020.05.037), PMID 32417125, and [April 2026 eight-child case series](https://doi.org/10.1186/s12887-026-06856-w) are from the same clinical setting/authorship network; the 2019–2021 pediatric recruitment window sits inside the larger cohort's window. The 2020 report also precedes the later June 2026 cutoff. The new article itself cites both earlier studies. Exact participant overlap is unknown; do not pool these sample counts as independent validation.

The open-access pediatric paper describes habitual mouth breathing in the selected children, ongoing practice supported by parents, and reduced tic frequency in resting clinic recordings at final visits. Those recordings test tic expression outside the brief maneuver, not an interval after ceasing practice altogether. Two children received medications in the course of follow-up, one for tics and another for a separate indication. Three children returned to regular school attendance, meaningful observed functional changes but without a comparison group.

I rechecked the open-access [PDF](https://link.springer.com/content/pdf/10.1186/s12887-026-06856-w.pdf), Table 1 (page 2) and Results (page 5). The following means were independently calculated from the eight published rows using arithmetic column means, with the output limited to group aggregates, no patient rows retained in this repository.

| YGTSS measure | Table 1 first visit | Table 1 last visit | Last visit in Results prose |
| --- | ---: | ---: | ---: |
| Motor | 14.375 | 2.375 | 4.3 |
| Vocal | 13.625 | 3.625 | 4.1 |
| Impairment | 27.5 | 3.75 | 6.3 |

For reproducibility: sum each score column across all eight Table 1 rows and divide by eight; the six sums in the order motor first, motor last, vocal first, vocal last, impairment first, impairment last are 115, 19, 109, 29, 220, 30. The abstract's final motor 2.4 and vocal 3.6 agree with rounded table values; the Results prose differs. All eight table rows had lower combined tic and impairment scores at last visit (observed follow-ups 7–28 months). The discrepancy needs clarification before an exact effect-size synthesis; direction of recorded improvement is retained. No allegation about why numbers differ. Full participant-level data were neither requested nor published. The case series is small, uncontrolled, and practice status after the last visit is not known. The larger cohort's accessible data-sharing statement describes score and visit records subject to approved access, not a documented off-practice interval. No access application or author contact was made.

## Decision and next question

The data are encouraging as feasibility and preliminary observation, but the prediction for demonstrated off-practice durability was not met. Natural fluctuation, developmental course, regression to the mean, expectations, concurrent treatments and attrition are potential explanations. An independently controlled trial with blinded assessment, planned follow-ups with age-stratified denominators, explicit practice and medication status, functional outcomes and safety monitoring is needed. Do not propose a home breathing trial, tic suppression, changes to treatment, or a clinical cure from these results.

Next: examine direct evidence about pain and daily impairment, especially in adults, following the recently registered TOUDOUL study (NCT08018543). Determine whether published pain estimates describe everyone affected, tic-attributed pain, or selected people already experiencing pain, and whether parent and child measurements are interchangeable.

## Publication link checks

December 31, direct anonymous requests: displayed DBS PubMed and Isaacs PMC returned HTTP 203; Pappert publisher returned HTTP 403; Ivanova publisher HTTP 200. These access limits do not establish broken citations. Prior December 28–30 raw reports all HTTP 200. PubMed EFetch and publisher preview verified the current reviewed cohort; open-access pediatric PDF HTTP 200. The optional activity remains rest or leave, with no alteration to the six approved cards. Feedback stays disabled. Research evidence audit only; no cure established.
