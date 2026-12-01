# Project NeuroFreedom daily research | 1 December 2026

## Bounded evidence scan

Searched for Tourette syndrome and chronic tic disorders through 1 December, with a 30 November to 1 December entry-date and publication-date window. The planned official PubMed ESearch query was `("Tourette Syndrome"[Mesh] OR Tourette[tiab] OR "tic disorder"[tiab] OR "tic disorders"[tiab] OR "chronic tics"[tiab])`, separately filtered by EDAT and PDAT. The planned ClinicalTrials.gov v2 query was condition `Tourette OR tic disorder` with `AREA[LastUpdatePostDate]RANGE[11/30/2026,12/01/2026]`. Direct API requests were not retrievable in this environment, so neither query has a verified count. Date-focused PubMed-indexed and publisher searches resurfaced the already reviewed UK Op-TICS trial and US adaptive-stimulation correspondence; neither was counted as a new study. Targeted medRxiv/bioRxiv and FDA, EMA and UK regulator web searches did not verify a qualifying new paper or material safety notice. The December 1 date on a secondary search result for [NCT07137442](https://clinicaltrials.gov/study/NCT07137442) was an estimated start rather than evidence of a new result, and the official public page did not expose sufficient details in direct retrieval. No qualifying new primary finding was verified in the sources accessible today. This scan cannot rule out new publications, registry changes or safety notices.

## Reproducibility check: who reported an adverse event in both phases?

This is a shorter independent recomputation of the published margins already analyzed in the [November 29 weekly synthesis](../2026-11-29-weekly-synthesis.md#reproducible-audit-can-the-op-tics-adverse-event-margins-recover-a-paired-result). It adds neither new clinical evidence nor an independent cohort.

**Prediction.** The two counts in the [Op-TICS primary abstract](https://pubmed.ncbi.nlm.nih.gov/43103436/) cannot identify whether the same people reported an adverse event during masked stimulation-on and stimulation-off periods. A matched aggregate table would resolve that uncertainty.

**Method.** Use the 18 masked-phase completers as the common denominator, consistent with the abstract's phase counts and percentages. Count people with any reported event in a period, not events or attributed harms. With 5 on and 3 off, let k be the number reporting in both. Enumerate each integer from max(0, 5 + 3 − 18) through min(5, 3). In each row, on-only = 5 − k, off-only = 3 − k, neither = 18 − (5 + 3 − k). Check that both margins and the total are conserved. No patient-level data, simulation or random seed is used.

| Both | On only | Off only | Neither | At least one period |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 5 | 3 | 10 | 8 |
| 1 | 4 | 2 | 11 | 7 |
| 2 | 3 | 1 | 12 | 6 |
| 3 | 2 | 0 | 13 | 5 |

**Result.** Five to eight distinct people could have reported an event across the two periods. The observed period proportions differ by 2/18, or 11.1 percentage points, under the common-denominator assumption. That arithmetic contrast is fixed, but the number with different event status between periods could be 2, 4, 6 or 8. Summing 5 and 3 as eight distinct people silently assumes no overlap. These are logical limits conditional on the published margins, not confidence intervals, an estimate of long-term risk, or a causal safety claim. Even a matched table would not capture event type, repeat events, severity, sequence, attribution, or applicability outside the small selected group. The three people with serious adverse events reported separately across 20 implanted participants cannot be added to these masked-phase counts or assumed to overlap. The abstract describes those serious events as unrelated to surgery, which does not establish long-term safety.

**Decision.** Retain both denominators and distinct outcomes. Seek the aggregate matched-by-period table and phase-specific timing, severity and attribution before any paired safety inference. Do not combine the UK trial with the US series or recommend treatment based on these calculations.

## Homepage source checks

On 1 December checked three displayed primary-study links and the latest three dated journal records. The Ivanova Springer article was readable. The Pappert publisher returned HTTP 403 and its PubMed alternate rendered only a minimal page on this pass. The Isaacs PMC link was indexed but direct text retrieval was limited. No confirmed dead link and no replacement made. Preserved the existing optional activity catalog, selected the small drawing card for this edition, and left feedback disabled. No data collection, study contact or intervention.
