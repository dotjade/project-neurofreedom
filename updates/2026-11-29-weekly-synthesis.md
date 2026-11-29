# NeuroFreedom weekly synthesis | 29 November 2026

**Decision:** Keep tic change, daily-life benefit, and procedural or stimulation harms on separate evidence tracks. A new masked trial adds evidence for short-term tic reduction in selected adults. It does not establish long-term benefit, daily functioning improvement, or comparative safety. This synthesis covers the 23–29 November research updates, not an exhaustive systematic review.

## What changed

- **Adult treatment:** [UK Op-TICS](2026-11-29/report.md), a randomized crossover study published 27 November, measured 5.7 points lower on the 0–50 tic scale with stimulation on than off (95% CI 0.7–10.8 in the improvement direction). Twenty adults were implanted, 18 completed the masked phase; the two conditions lasted two weeks each after open optimization. The protocol's 10-point planning assumption is not an individual clinical threshold. This is a separate trial from the [US adaptive stimulation correspondence and likely matching registry](2026-11-28/report.md). Their headline responder count could not substantiate a tic-only response rate because registry score labels and values conflict. Do not pool the short-term UK mean with the US nine-month count or infer a new net-benefit estimate. The [cohort accounting](2026-11-27/report.md) keeps reports from reusing the same people as independent samples; the two US trial enrollments admit a conditional 14–18 combined unique people using the published 14-person anchor, not a verified denominator for treatment.
- **Burden and participation:** [Participation and feeling present](2026-11-25/report.md) can overlap even when presence is reduced; the published margins permit conditional overlap bounds, not a known cross-tab. [Work avoidance](2026-11-26/report.md) and employment status are not interchangeable, and missingness and non-applicability cannot be silently combined into a known eligible denominator. [Injury reports](2026-11-24/report.md) differ in attribution and time windows, and do not establish short-term incidence in adults with verified active severe symptoms. Keep all three outcomes separate from tic severity. The [newly indexed Beijing study](2026-11-29/report.md) supports asking about internal urges separately from tic symptoms; it does not measure external sensory distress or actual participation.
- **Candidate markers:** [Pediatric serum markers](2026-11-23/report.md) reproduced the combined apparent accuracy arithmetic in one selected sample, but a reported specificity for one marker cannot be recovered from its stated control denominator. Similar direction elsewhere is not replicated diagnostic accuracy. The [blood expression comparison](2026-11-27/report.md) did not produce shared genes at its adjusted cutoff. Neither is a usable clinical test or a validated mechanism. The [Tang correction](https://link.springer.com/article/10.1186/s13034-026-01219-w) concerns cross-sectional associations, not new recruitment, later risk or independent causal predictors.

## Reproducible check: can the Op-TICS adverse-event margins recover a paired result?

**Prediction and disconfirmation.** We expected the public abstract's two adverse-event margins not to determine how many participants experienced an event in both periods. A unique compatible joint table, or a verified published cross-tabulation, would disconfirm that claim about the available inputs.

**Inputs and conditions.** The [primary abstract](https://pubmed.ncbi.nlm.nih.gov/43103436/) reports any adverse event for five participants during on-stimulation and three during off-stimulation, with percentages consistent with 18 per period. The [registry](https://clinicaltrials.gov/study/NCT06388291) and [protocol](https://njl-admin.nihr.ac.uk/document/download/2042934) identify the crossover trial. We condition on both margins being drawn from the same 18 people with complete paired event reporting. Individual overlaps, severity, timing, attribution, treatment order and reasons for missingness are not available from the abstract. The full text was not accessible in the daily check. This is exhaustive enumeration under that assumption, not participant-data reanalysis, imputation, a modeled patient outcome, or the trial's own safety test.

**Result.** If b is the number with an event in both phases, b can be any integer from zero through three. On-only is 5−b, off-only is 3−b and neither is 10+b. The observed marginal difference is fixed at 2/18 (11.1 percentage points); discordant participants can number two through eight. The paired direction therefore cannot be translated into one paired precision estimate. For illustration only, an exact two-sided sign calculation on discordances under equal direction probability yields the following conditional possibilities. It ignores sequence, period, duration, carryover and endpoint multiplicity; it is not an inferential safety result from the trial.

| Both | On only | Off only | Neither | Exact illustrative p |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 5 | 3 | 10 | .7265625 |
| 1 | 4 | 2 | 11 | .6875 |
| 2 | 3 | 1 | 12 | .625 |
| 3 | 2 | 0 | 13 | .5 |

```python
from math import comb

n, on, off = 18, 5, 3
for both in range(max(0, on + off - n), min(on, off) + 1):
    a, b = on - both, off - both
    neither = n - both - a - b
    d = a + b
    p = min(1, 2 * sum(comb(d, k) for k in range(min(a, b) + 1)) / 2**d)
    assert both + a + b + neither == n and a - b == 2
    print(both, a, b, neither, round(p, 8))
```

**Interpretation.** Reject the shortcut of treating the two period counts as independent samples or using the non-significant illustrative cases as evidence of safety. The abstract separately reports three people with serious adverse events in the implanted group of 20, which it describes as unrelated to surgery; that is not shown to be a known subset of the paired period counts. This check does not recover comparative event attribution or quantify procedure risk. Leave adverse events unpooled with the nonrandomized US registry, which uses a different population and observation window.

## Next informative safe test

Retrieve lawful full text or an author/institutional supplement and extract aggregate crossover safety by phase and sequence, withdrawals/reasons, and function at the prespecified time points. Confirm whether quality of life was compared under masking or only before versus after open optimization. Request nothing from researchers and use no individual-level records. If published tables do not support the pairing or comparable function contrast, preserve that missingness and stop short of pooling. A genuinely prospective study of severe adults would require clinical and institutional sponsorship, ethics approval and consent, prespecified functional and injury endpoints, and safeguards for early stopping and missingness. None is being arranged. No help from the owner is needed for the next public-source pass.
