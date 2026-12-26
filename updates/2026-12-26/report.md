# Fewer tics do not always mean less impairment

December 26, 2026. Published aggregate evidence and reproducible arithmetic, not a clinical intervention.

## Prediction and study

**Prediction:** Tic severity and tic-attributed impairment generally move together, but there can be participants with improved tic ratings and worse impairment at the same follow-up. A positive average association does not prove that the two outcomes are interchangeable. We also predict that published age and outcome margins alone cannot identify the adult-specific discordance.

**Primary source:** [Camilla Groth's Danish thesis, Table 7 and accompanying narrative, page 11](https://content.ugeskriftet.dk/sites/default/files/scientific_article_files/2018-08/b5465.pdf#page=11). The PDF was retrieved directly and the table re-extracted on December 26. The cohort had 314 baseline participants and 227 followed up; 204 had paired Yale Global Tic Severity Scale (YGTSS) measurements for this analysis. The historical [October 9 harmonization](../../analyses/remission/2026-10-09-harmonization.md) already recorded the overall impairment margin; this report examines the *joint* tic-change and impairment-change distribution and the age subgroup limitation.

| Tic score change group | N | Mean tic improvement (points) | Mean impairment improvement (points) | Worse impairment | Stable | Improved |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Improved | 107 | 15.1 | 3.64 | 19.6% | 53.3% | 27.1% |
| Stable | 62 | 0.8 | −3.87 | 37.1% | 56.5% | 6.4% |
| Worse | 35 | −10.5 | −7.43 | 40.0% | 54.3% | 5.7% |
| All paired | 204 | 6.4 | −0.54 | 28.4% | 54.4% | 17.2% |

Positive change means improvement (T1 minus T2); negative means worsening. Use the study's row labels: the narrative describes an improvement greater than five points while the printed row abbreviates this threshold, and the impairment-worsening header is ambiguous. Do not reinterpret the category boundary. The main result is directly paired: **19.6% of those in the improved tic-score subgroup had worse tic-related impairment**, despite both mean scores improving in that subgroup. This refutes the claim that tic-score improvement guarantees improved impairment. It does not show that tic reduction causes worsening, that this is a treatment effect, or that these ratings measure independent pain, sleep or quality of life.

## Adult intersection: how much can the published table identify?

The separate age rows give N=112 aged at least 18 at T2 (26.8% worse, 59.8% stable, 13.4% improved impairment), and N=92 younger than 18 at T2 (30.4%, 47.8%, 21.7%). The study does not publish age crossed with tic change and impairment change. To test identification, reconstruct integer margins compatible with rounded percentages. The tic-change rows yield [21,57,29], [23,35,4], [14,19,2] in the worse/stable/improved impairment columns. The adult impairment margins are [30,67,15]. The younger margins are [28,44,20]. These are rounding-compatible reconstructions, not separately printed count cells.

Enumerate every nonnegative integer adult allocation to the three tic-change rows within each impairment column, requiring column totals to equal the adult margins and each cell not to exceed its all-age count; the complementary cells are younger participants. This reproduces every admissible joint table under these margins. There are 2,862,825 admissible tables. Adult participants who are tic improvers and have worse impairment can number anywhere from 0 to 21. As an additional conditional identification result, **the fraction of adult tic improvers with worse impairment can range from 0/22 to 21/43 (48.8%)** across admissible allocations. The minimum example is one of many possible zero fractions; the maximum requires 21 worse, 13 stable and 9 improved impairment cases in the adult tic-improver row. These are sharp arithmetic bounds conditional on the reconstructed margins, not a confidence interval, an observed adult rate or a population estimate. No person-level data were accessed.

Reproduction (Python 3, no dependencies, no random seed needed):

```python
from itertools import product
all_age = [[21,57,29], [23,35,4], [14,19,2]]
adult = [30,67,15]
options = []
for j, n in enumerate(adult):
    valid = []
    for a in range(all_age[0][j] + 1):
        for b in range(all_age[1][j] + 1):
            c = n - a - b
            if 0 <= c <= all_age[2][j]:
                valid.append((a,b,c))
    options.append(valid)
lo, hi, n_tables = 1, 0, 0
cells = []
for worse, stable, better in product(*options):
    total = worse[0] + stable[0] + better[0]
    if total:
        n_tables += 1
        rate = worse[0] / total
        lo, hi = min(lo, rate), max(hi, rate)
        cells.append(worse[0])
print(n_tables, min(cells), max(cells), lo, hi)
# 2862825 0 21 0.0 0.4883720930232558
```

## Counterevidence and adult complement

- [Davenport et al., 2026](https://movementdisorders.onlinelibrary.wiley.com/doi/10.1002/mds.70342), PMID 42076920, reports a positive average relationship: approximately 0.71 additional impairment points per one-point higher total tic score (SE 0.05) in the longitudinal mixed model. Baseline N=496 across tic disorders, of whom 420 had Tourette syndrome and 111 were adults across diagnoses; the longitudinal subset was 229 people with 566 assessments. The random-intercept model did not report a participant-mean decomposition; this is not a pure within-person change estimate. Both measures are components of the same YGTSS and the tic score itself includes interference. A positive average association is consistent with individual discordance. Neither this model nor Groth's paired table supplies an estimate for persistent severe adult symptoms independently of treatment or comorbidity. Publisher text and the primary abstract were accessible; previously checked full-methods PDF was not directly retrieved through PMC in today's pass.
- [Lowe, Capriotti and McBurnett, 2019](https://onlinelibrary.wiley.com/doi/10.1002/mdc3.12696), PMID 30746414, followed 45 survey respondents aged 29–82, 25–32 years after clinic intake (150 surveys sent). The previously verified primary PDF pages 2–3 yield 37 reporting some or greater overall improvement, while 18 reported current tic-related difficulty with self-esteem or self-consciousness. The latter total is used rather than adding internally inconsistent severity subcounts. With a universe of 45 respondents, at least 37+18−45=10 respondents must overlap if these two reported counts are taken as stated. This is an overlap bound for remaining difficulty, not a measured longitudinal impairment worsening or an exact joint cell. Baseline chart review, retrospective self-report, pairwise valid responses, and 30% survey return limit inference. Full-text automated access was unsuccessful today; the primary abstract remained indexed and corroborated 45 respondents and 82% improvement. No adult-specific severe subgroup is available.

**Decision:** Assess tic change alongside participant-reported pain, sleep, participation and function, with repeated ascertainment and independent measures where possible. A successful symptom outcome can matter, without implying all other difficulties resolve or that remission is durable. The next bounded question is whether the adult/older-adolescent behavioral treatment trial and its secondary functional analysis report matched changes in independent daily-function outcomes for responders and nonresponders, or whether selected follow-up and missing joint data prevent that inference. Distinguish improvement, continuing burden, and worsening; never treat a nonsignificant correlation as equivalence.

## Daily scan and link verification

- PubMed ESearch: `(Tourette[tiab] OR "tic disorder"[tiab] OR "tic disorders"[tiab] OR "Tourette Syndrome"[mh])` for December 25–26 inclusive, zero entry-date and zero publication-date hits during this early-day scan.
- ClinicalTrials.gov v2: `Tourette OR "tic disorder" OR "tic disorders"` and `AREA[LastUpdatePostDate]RANGE[12/25/2026,12/26/2026]` returned zero records. Targeted indexed FDA/MHRA searches did not identify a qualifying new Tourette-specific safety notice in the interval. This is bounded, not exhaustive, and indexing may lag.
- December 23–25 public dated research files returned HTTP 200 anonymously. Current displayed primary-study links: PubMed DBS registry HTTP 203; PMC adult qualitative paper HTTP 203; Neurology Pappert publisher HTTP 403; Springer Ivanova HTTP 503. These are automated-access limitations or transient errors, not proof of broken links. Groth's primary thesis returned the full PDF; the earlier primary Lowe and Davenport source extracts remain usable with today's retrieval limitations noted above.

Today's optional activity is an existing small playful mark or sentence, including imagining or skipping it. The approved catalog and disabled feedback remain unchanged. No new cure or therapeutic intervention is established.
