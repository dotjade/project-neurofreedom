# Stress and daily burden in adult Tourette syndrome: two associations are not one outcome

December 28, 2026. Historical conference evidence, registry audit and conditional aggregate mathematical check. No participant data, experimental treatment or new patient observations.

## Question and prediction

The December 27 audit separated tic severity from broader functioning. The October 11 [adult resource audit](../../analyses/data_feasibility/2026-10-11-adult-audit.md) already established that Vanderbilt's adult stress study cannot directly answer a day/week antecedent question. Today's different question: do the publicly reported baseline associations in that research program identify whether tic severity and quality-of-life difficulty track each other, much less whether stress predicts subsequent changes in both? Prediction: even combining the reported associations will not identify the sign of the tic–quality-of-life association. Check the actual outcomes, not just the study title.

## Evidence and timing

[ClinicalTrials.gov NCT04851678](https://clinicaltrials.gov/study/NCT04851678), [v2 study API](https://clinicaltrials.gov/api/v2/studies/NCT04851678), Vanderbilt LISA-TS, accessed December 28: prospective observational cohort, actual start September 30, 2021; last posted update May 5, 2026; registry lists recruiting, estimated 140 enrollment (older narrative describes 70), estimated primary completion March 1, 2027 and completion June 30, 2027. No posted results (API hasResults=false). These are registry states, not completed sample counts or a guarantee of publication. Adults with Tourette or other chronic tic disorders are eligible, with English and consent requirements and specified serious co-occurring diagnoses excluded. No defined persistent-severe stratum or completed follow-up denominator was available. The individual-data sharing plan is undecided.

The registered two-year primary outcomes are clinician-rated tic score, depression symptoms and disease-specific quality of life. The first two aims specify baseline acute/chronic lifetime stressor **counts** and subsequent tic/depression outcomes, adjusting for baseline outcomes and selected confounds; the tic aim includes follow-up tic medication. The third aim uses positive childhood experiences to examine later quality of life, not the same exposure or analysis as the first two. Retrospective lifetime exposure at baseline is not time-stamped day-to-day stress. Adjusting for follow-up medication may also change the estimand if medication follows the exposure; a prognostic model does not establish an intervention effect.

An [investigator presentation, 2023 TIC-CON](https://vepimg.b8cdn.com/uploads/vjfnew/8840/content/images/1684348067david-isaacs-2023-tic-con-presentation-pdf1684348067.pdf#page=12) describes matching Vanderbilt recruitment, instruments and two-year visits, but does not print the NCT identifier. Treat this as preliminary related-program evidence, not a registry result or separately replicated cohort. The demographic table (PDF page 14) represents 38 participants, median age 31 (interquartile range 23–41). Endpoint-specific paired counts and confidence intervals are not printed in the plots; do not equate 38 with every analytic sample. The presenter notes specialist-clinic selection toward more severe tics, lack of diversity and unmeasured physical health outcomes. There is no severe-persistence subgroup estimate.

The following are printed baseline Spearman rank correlations (PDF pages 19–21; [stress and tics](https://vepimg.b8cdn.com/uploads/vjfnew/8840/content/images/1684348067david-isaacs-2023-tic-con-presentation-pdf1684348067.pdf#page=20), [stress and quality of life](https://vepimg.b8cdn.com/uploads/vjfnew/8840/content/images/1684348067david-isaacs-2023-tic-con-presentation-pdf1684348067.pdf#page=21)). Higher GTS-QOL raw score means more difficulty.

| Variables | Printed rank correlation | Nominal p |
| --- | ---: | ---: |
| Lifetime STRAIN total severity, childhood adversity score (ACE) | .58 | .0001 |
| STRAIN severity, total tic severity | .41 | .01 |
| ACE, total tic severity | .03 | >.05 |
| STRAIN severity, GTS-QOL raw score | .57 | .0002 |
| ACE, GTS-QOL raw score | .26 | >.05 |

Lifetime stress severity differs from the acute/chronic stressor counts targeted in the registry. These are concurrent associations with retrospectively reported exposure. No adjustment, multiplicity correction, formal comparison between correlations or subsequent outcome estimate is established by the plots. A significant association and a nonsignificant one do not demonstrate that the effects differ. The nonsignificant ACE associations do not establish no effect.

## New computation: what can five correlations tell us about the missing sixth?

Spearman correlations are Pearson correlations of rank-transformed values. **Only if all five estimates used the same complete cases, same ranks and exact printed values** would they be entries of one positive semidefinite correlation matrix. These assumptions are not established. In that conditional mathematical model, let A be the 2-by-2 correlation matrix for STRAIN and ACE; x and y are their respective correlations with tic severity and GTS-QOL. If c is the missing tic–GTS-QOL correlation, the Schur complement imposes:

`x' A^-1 y - sqrt((1-x' A^-1 x)(1-y' A^-1 y)) <= c <= x' A^-1 y + sqrt((1-x' A^-1 x)(1-y' A^-1 y))`.

The result is approximately **−0.460 to +0.971** at the printed precision. With STRAIN alone the necessary range is about −0.516 to +0.983. Adding the reported ACE correlations narrows but does not resolve the sign. Examples with c = −0.25, 0 and +0.75 have positive eigenvalues (minimum about 0.102, 0.190 and 0.215). These are hypothetical admissible correlation matrices, not reconstructed participant ranks or evidence that every matrix corresponds to an actual finite sample with ties. This is neither a confidence interval nor an observed subgroup range. Rounding, pair-specific missingness and differing ranks may change or invalidate the bound. It does not tell us whether tics and quality-of-life difficulty change together within individuals over time. Do not digitize the plotted points.

Reproduction (Python 3, NumPy; deterministic, no seed):

```python
import numpy as np
A = np.array([[1., .58], [.58, 1.]])
x, y = np.array([.41,.03]), np.array([.57,.26])
i = np.linalg.inv(A)
m = x @ i @ y
v, w = 1-x@i@x, 1-y@i@y
print(m - np.sqrt(v*w), m + np.sqrt(v*w))
for c in [-.25, 0, .75]:
    B = np.column_stack((x,y))
    M = np.block([[A, B], [B.T, np.array([[1,c],[c,1]])]])
    print(c, np.linalg.eigvalsh(M), np.linalg.det(M))
```

## Counterevidence and decision

[Yang et al., 2022](https://pubmed.ncbi.nlm.nih.gov/36113395/), DOI 10.1016/j.jpsychires.2022.08.024, peer-reviewed retrospective survey, 351 of 647 eligible men in a prior genetic-study cohort, reported covariate-adjusted associations of childhood adversity with remembered lifetime worst tic severity and impairment. This does not directly contradict the preliminary current-tic baseline association: outcome window, cohort, methods and adjustment differ. Nor does it identify whether exposures preceded the worst tic period. No common effect estimate was pooled. The 2023 Vanderbilt [dimensional depression/anxiety paper](https://pubmed.ncbi.nlm.nih.gov/37089074/) is a chart review, not the two-year LISA result. Targeted exact identifier/name and investigator searches did not identify a two-year LISA report.

We now have a specific missing outcome, not a reason to infer an adult's biology from stress scores. The adult cohort is promising because it distinguishes psychiatric symptoms and quality of life from tics; it cannot yet establish a repeated joint trajectory, treatment-free durability, or whether changing exposure changes the course. Requesting data or recruiting anyone is outside this review. Future published analyses should show joint baseline and follow-up denominators, severity strata, treatment changes, separate functional endpoints, and missingness, including non-improvers. **Next distinct question:** inspect the time ordering and covariate-adjusted worst-ever outcomes in Yang's adult survey, including selection and whether childhood exposure was verified to precede the outcome; compare the earlier conference and final peer-reviewed estimates only if their cohort overlap and model definitions can be established. Preserve conflicting or null evidence.

## Daily scan and displayed links

PubMed ESearch `(Tourette[tiab] OR "tic disorder"[tiab] OR "tic disorders"[tiab] OR "Tourette Syndrome"[mh])` with December 27–28 inclusive entry-date and publication-date limits: zero on both (HTTP 200). ClinicalTrials.gov API v2 condition `Tourette OR "tic disorder" OR "tic disorders"` and `AREA[LastUpdatePostDate]RANGE[12/27/2026,12/28/2026]`: zero (HTTP 200). Targeted date-limited FDA, MHRA and EMA indexed searches did not establish a new qualifying safety notice. FDA substance identifier records are not approval or safety notices. This is a partial-day, bounded scan, not comprehensive surveillance; indexing can lag. Historical presentation and registry source checks are not newly published research. No patient information collected or stored.

Anonymous raw report links for December 25–27: HTTP 200. Displayed findings: DBS registry PubMed HTTP 203, Isaacs PMC HTTP 203 (limited automated access), Pappert publisher HTTP 403, Ivanova publisher HTTP 503. None is verified broken. The public presentation and official registry were accessible today. No unlicensed full paper copied.

Optional activity: rest or leave the page, from the existing approved catalog. No therapeutic or performance target. Feedback remains disabled.
