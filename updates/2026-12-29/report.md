# 29 December 2026: Does childhood adversity precede the worst tic period?

## New-evidence scan

PubMed ESearch, early December 29 UTC: `(Tourette[tiab] OR "tic disorder"[tiab] OR "tic disorders"[tiab] OR "Tourette Syndrome"[mh])`, December 28–29 inclusive. Entry date returned one record (PMID 43249684); publication date returned zero. Both HTTP 200. Deduplicated against the repository checkout at 1c43c9825d0a958139765f95c273cffe52db336c.

**Newly indexed, earlier published primary paper:** [Li et al., Frontiers in Pediatrics, December 14, 2026](https://doi.org/10.3389/fped.2026.1980477), [PMID 43249684](https://pubmed.ncbi.nlm.nih.gov/43249684/). Case-control study of 99 children with tic disorders and 103 controls, with inflammatory markers measured in the larger sample and fecal sequencing in only eight children per group. The abstract reports higher IgE and eosinophils and positive associations with tic severity. The between-group Blautia abundance comparison did not survive false-discovery correction. Within the eight tic-disorder sequencing participants, associations with IgE and tic severity survived the reported correction across 36 tests; the authors note IgE and severity correlated approximately .99, so the two associations are not independent. These are cross-sectional associations, not proof of causation, a treatment target, or evidence for probiotics or dietary intervention. Metabolites were predicted rather than measured. Abstract indexed metadata and the original publisher abstract checked; detailed model extraction is pending. Adult persistence was not established.

ClinicalTrials.gov v2 `query.cond=Tourette OR "tic disorder" OR "tic disorders"` and `AREA[LastUpdatePostDate]RANGE[12/28/2026,12/29/2026]` returned three records, all posted December 28, all without posted results:

- [NCT07093541](https://clinicaltrials.gov/study/NCT07093541): US ecopipam expanded-access record, ages 6–50, status no longer available. No new efficacy or safety result. The status was already indexed in earlier October listings; the precise December changed fields cannot be verified because direct historical API retrieval returned 403. Do not infer a new closure, a safety reason, FDA approval, or that current participants stopped treatment.
- [NCT07137442](https://clinicaltrials.gov/study/NCT07137442): previously tracked prospective physiology cohort differentiating motor tics and functional tics, estimated 75 adults ages 18–80, estimated start December 30, primary cortical beta power during two-day assessment. Current registry status recruiting. Not a newly demonstrated biomarker.
- [NCT06909656](https://clinicaltrials.gov/study/NCT06909656): BioTic, estimated ten participants aged 16 or older with disabling drug-resistant Tourette syndrome receiving implanted DBS as part of medical care; recruiting. Pallidal spectral power around tics and voluntary movements at inclusion, plus clinical ratings. No posted data, no evidence of a therapeutic effect or durability; not a test of the hypothesis below.

Targeted indexed FDA, MHRA and EMA searches did not identify a new qualifying safety notice in the interval. The FDA orphan listing for ecopipam continues to distinguish designation from approval. These partial-day searches are bounded, not comprehensive surveillance. Past registry snapshots for exact field changes were unavailable.

## Bounded question

Yesterday's [review](../2026-12-28/report.md) distinguished retrospective lifetime exposures from concurrent adult tics and quality-of-life difficulty. Today: can the adjusted association between childhood adversity and worst-ever symptoms establish that the exposures occurred before the worst tic period?

**Prediction:** if the timing sensitivity analysis excluded all exposure categories occurring after peak tics, its exposure count would consist only of adversity types preceding that peak. I checked the published definitions, age reporting counts and model-specific denominators rather than assuming adult survey respondents had their worst symptoms as adults.

Primary source: [Yang et al., 2022, Journal of Psychiatric Research 155:252–259](https://pubmed.ncbi.nlm.nih.gov/36113395/), DOI 10.1016/j.jpsychires.2022.08.024, [publisher](https://www.sciencedirect.com/science/article/pii/S0022395622004770), [author-hosted paper and supplementary tables](https://static1.squarespace.com/static/66d867279de48c7e7fd44ad2/t/66db10969bbb2912529f1ef8/1725632671521/2022_Relationship%2Bbetween%2Badverse%2Bchildhood%2Bexperiences%2Band%2Bsymptom%2Bseverity%2Bin%2Badult%2Bmen%2Bwith%2BTourette%2BSyndrome.pdf). Peer-reviewed retrospective survey, not a prospective experiment. 351 of 647 eligible adult men from prior Tourette genetic studies responded (54.25%). Table 1 and Methods/Results sections 2.5 and 3.7, supplementary Tables S3 and S8, reviewed. Exposure is a count of eight distinct categories of experiences before age 18, not frequency, severity, or number of categories preceding worst tics. 210 reported at least one exposure and age at first adversity; 338 reported age of worst tics. Worst-tic age averaged 17.6 years, range 5 to 60. The text reports 29% with worst tics in adulthood, 43% at ages 12–18, 28% before 12; age 18 overlaps the stated categories and exact counts are unavailable here. Adult respondents are not necessarily people with adult-onset or adult-peak tics.

| Outcome | Main adjusted model S3 per additional adversity type | Timing sensitivity S8 |
| --- | --- | --- |
| Recalled lifetime worst tic severity | +1.1 points (95% CI 0.5–1.7), N326 | +1.1 (0.5–1.7), N314 |
| Recalled lifetime worst impairment | +1.9 points (0.9–2.9), N343 | +2.1 (1.1–3.1), N330 |

The timing sensitivity excluded 19 respondents who reported worst tics before their *first* adversity. Model counts differ because of missingness; they do not each decrease by exactly 19. The impairment covariate list differs across S3 and S8 (race/ethnicity in S3, omitted in S8). The association persists in the reported sensitivity analysis but the estimates do not identify a cause. The difference between model coefficients cannot be attributed solely to exclusions.

### New aggregate-count check

Under the reported common survey total, the number with both first-adversity age and worst-tic age available is necessarily between max(0, 210 + 338 − 351) = 197 and min(210, 338) = 210. Thus the 19 explicitly reversed histories comprise approximately 9.05–9.64% of this joint age-report subset, conditional on the reported marginals referring to the same 351 respondents and those 19 belonging to it.

Reproduction (deterministic Python; no seed or participant data):

```python
n, first_age, worst_age, reversed_age = 351, 210, 338, 19
lo = max(0, first_age + worst_age - n)
hi = min(first_age, worst_age)
print(lo, hi)
print(100 * reversed_age / hi, 100 * reversed_age / lo)
# 197 210
# 9.047619047619047 9.644670050761421
```

The numerator is the explicitly reported reversed ordering, not a count of all post-peak adversity types, not a prevalence estimate in all adults, and not an attributable fraction.

A hypothetical history illustrates the unresolved issue: first adversity type at seven, worst tic period at ten, another adversity type at fifteen. The individual passes the first-adversity timing restriction, yet the total category count includes the later exposure. This example is fictional, not a recovered participant. The prediction therefore fails: exclusion of subjects with a reversed first exposure cannot establish that every retained exposure precedes the outcome. Same-age ordering, retrospective recall, separate impairment-peak timing, unmeasured confounding and selection remain unresolved. For adults whose worst tics occurred at age 18 or later, the pre-18 exposure definition provides coarse temporal ordering by definition; no adjusted adult-peak-only model or persistent severe adult subgroup result was verified. No estimates pooled with yesterday's Vanderbilt preliminary current-tic analysis. A preliminary 2018 conference report is not counted as independent replication because overlap and model definitions have not been verified.

One supplementary consistency check: the article narrative gives the category-specific coefficient for household incarceration as +5.8, CI −1.1 to 12.6, yet reports p < .001. Table S5 gives the same coefficient and interval, SE 3.5 and p = .1. The rounded coefficient divided by SE is about 1.66, consistent with a two-sided p near .10 with the listed 310 residual degrees of freedom. The printed values conflict; do not interpret this category as significant based on the narrative or assume which original statistic was correct. This does not resolve the main model's timing limitation.

## Decision and next step

The study supports an association, not a demonstration that adversity caused more severe tics, nor does it imply blame for tics. Future prospective work needs category-specific event timing within pre-specified intervals, measured tic burden and functional outcomes before and after, within-person versus between-person analysis, treatment changes and repeated measurements including persistent severe adult cases. Historical timing cannot be reconstructed from these published marginal counts. The next bounded question is the newly indexed Li study: extract the independently measured inflammatory and tic outcomes and the multiplicity and collinearity limitations in the tiny sequencing subgroup; test whether published aggregate relations can distinguish independent microbial association from shared inflammatory signal. No treatment recommendation, recruitment or participant collection.

Displayed links checked today: DBS registry PubMed and Isaacs PMC returned HTTP 203; Pappert publisher 403, Ivanova publisher 503. These are access limitations, not confirmed broken links. Raw December 26–28 reports returned HTTP 200. Yang PubMed direct HTTP 203 but indexed metadata and publisher verified; supplementary extraction from the author-hosted paper independently checked during preparation. Optional activity remains rest or leave the page, with no performance or treatment target. Feedback off.
