# A trial keyword is not an eligibility rule

December 22, 2026. Morning evidence scan through approximately 03:13 UTC. Research record review only.

## Bounded check: does the registry hit study Tourette syndrome?

**Prediction:** If the new search hit supplies a Tourette-specific intervention study, the current record should identify Tourette syndrome as a qualifying condition or a prespecified subgroup, with an interpretable tic outcome. A hit containing only the keyword would not pass. A known older Tourette-specific record was checked as a positive comparison for scope, not for efficacy.

**Method:** Read the public ClinicalTrials.gov API fields for conditions and keywords, inclusion criteria, primary outcomes, latest posting date, and `hasResults`. Compared the newly updated hit with one historical record. The filter is an editorial rule for this two-record check, not a validated registry classifier.

| Record | Population and primary outcome check | Interpretation |
| --- | --- | --- |
| [NCT02119611](https://clinicaltrials.gov/study/NCT02119611), NIH movement-disorder stimulation study | Tourette syndrome appears among keywords. The listed qualifying diagnoses are Parkinson’s disease, primary dystonia and essential tremor. The primary outcome descriptions concern these disorders or broader care and data collection. No Tourette-specific subgroup or primary tic outcome was confirmed. | The December 21 registry posting has no results. Exclude it as new Tourette-specific evidence; inclusion of a keyword is not eligibility. We did not compare historical versions or verify what fields changed. |
| [NCT02619084](https://clinicaltrials.gov/study/NCT02619084), older subthalamic stimulation study | Tourette syndrome is named in the condition field and required by the posted eligibility criteria. The primary measure is change in the Yale Global Tic Severity Scale. | Passes the scope check, not the evidence-of-effect check. The API reported no posted results and no December update for this record. Do not infer present recruitment, individual benefit or absence of a separate publication. |

**Result:** The date-filtered search returned one match, but zero passed this specific Tourette-evidence screen. The historical positive comparison passed on scope only. Two records cannot establish how often indexed keywords overcount or miss studies. A useful mixed-cohort study could still contribute if a relevant, clearly defined subgroup and outcome can be verified. This comparison does not argue for or against stimulation, or for any change in care.

**Next decision:** Continue checking eligibility, outcomes and result availability before counting registry hits. For the separate care access question, seek public adult stage-linked datasets or service reports that distinguish referral, evaluation, therapy offer/start and completion, with severity and follow-up described. Neither registry record supplies that access denominator.

## Daily scan and link status

- PubMed ESearch used `(Tourette[tiab] OR "tic disorder"[tiab] OR "tic disorders"[tiab] OR "Tourette Syndrome"[mh])` over December 21–22 inclusive. Zero entry-date and zero publication-date hits at check time.
- ClinicalTrials.gov API v2 used `Tourette OR "tic disorder" OR "tic disorders"` and `AREA[LastUpdatePostDate]RANGE[12/21/2026,12/22/2026]`. One hit with no posted results, screened above. Targeted indexed U.S. FDA and UK MHRA checks did not identify a new relevant safety notice. This is not exhaustive safety surveillance, and results can change during the day.
- Anonymous raw GitHub links for the December 19–21 reports returned HTTP 200. The two registry APIs returned readable records. No finding from a search snippet was substituted for posted results.

The optional activity uses the existing approved music-or-silence entry. Rest and silence are equally valid. No treatment claim or completion target. Feedback remains disabled.
