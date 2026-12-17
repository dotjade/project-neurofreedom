# Daily evidence check | December 17, 2026

## Scan

PubMed ESearch for `(Tourette OR "tic disorder" OR "tic disorders")` over December 16–17 inclusive returned one entry-date hit and no publication-date hits. NCBI ESummary dated the hit, [Kolc et al., PMID 43195948](https://pubmed.ncbi.nlm.nih.gov/43195948/), December 14 online and December 16 in PubMed. It is a clinician survey, not a new trial or evidence of treatment efficacy. ClinicalTrials.gov API v2 returned zero studies for `query.cond=Tourette OR tic disorder` with `AREA[LastUpdatePostDate]RANGE[2026-12-16,2026-12-17]`. A limited targeted FDA and MHRA search did not verify a new Tourette-specific safety notice. The day was still in progress and indexing may lag.

## Focused check: does reported readiness differ between screening and treatment?

**Prediction:** In the newly indexed survey, the share rating themselves as meeting competence for Tourette care would be lower for treatment than screening. The same survey's OCD responses offer context, not an external benchmark.

**Method:** Read Table 2 in the [full-text XML](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13872676/fullTextXML) for [Kolc et al.](https://doi.org/10.1080/00049530.2026.2757893). Compared the percentages in the “Meeting competency” rows across conditions. Differences below are simple subtraction in percentage points, not paired significance tests. The survey enrolled 200 public mental health clinicians in New South Wales, Australia. The sample total is not assumed to be the denominator for every item.

| Self-rated competency domain | Tourette syndrome | OCD | OCD minus Tourette |
| --- | ---: | ---: | ---: |
| Screening | 18.0% | 43.7% | 25.7 points |
| Cognitive and/or behavioral therapy | 7.5% | 18.0% | 10.5 points |
| Pharmacotherapy | 8.0% | 22.6% | 14.6 points |

**Result:** The Tourette share was 10.5 points lower for cognitive or behavioral therapy than screening, and 10 points lower for pharmacotherapy than screening. The between-condition gap was larger for screening than either treatment domain. Treatment confidence was also low for OCD. These comparisons do not say which individuals answered the same way across domains, or whether clinicians actually provided guideline-concordant care. The Tourette diagnosis column in the fetched XML shows 60%, 27%, and 18% across the three categories, summing to 105%. It is excluded from calculation pending clarification. Do not silently normalize or infer corrected values.

**Limitations and next decision:** This was self-report from one public-sector workforce with an unknown response rate. Different job roles and prescribing authority may affect interpretation, and the therapy item does not directly test CBIT proficiency. Do not extend these percentages to all clinicians, countries, children or adults with persistent severe tics. Look for independently documented referral or access outcomes, stratified by age, severity and clinician role, before inferring an actual care gap of a given size. Keep clinician confidence, demonstrated skill, access and patient outcomes separate.

**Displayed-link check, December 17:** The December 15 and 16 report links and Springer article returned 200. PubMed and PMC returned 203, and the Neurology publisher returned 403 to a scripted fetch, so these were not verified broken. Today's new report is checked after publication. The existing “Music or silence” option is optional, has no exertion target or health claim, and shared feedback remains disabled.
