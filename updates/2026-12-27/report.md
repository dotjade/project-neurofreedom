# A large trial can have a much smaller functional-outcome sample

December 27, 2026. Bounded audit of published summaries and rounded aggregate statistics. No participant-level data or intervention.

## Question and prediction

The December 26 paired-outcome audit showed that improving tic scores need not mean improved impairment. The adult/older-adolescent CBIT trial has already been reviewed in the [October 15 response-conditioned maintenance analysis](../../analyses/cbit_maintenance/2026-10-15/report.md) and the [October 16 functioning audit](../../analyses/cbit_functioning/2026-10-16/report.md). Today's new question is narrower: **does a large reported parenting-role effect actually have the statistical information of a 122-person trial?** Predict that the rounded statistics are incompatible with a conventional complete-case analysis using all 122, even though the trial enrolled that many. This is a check on denominator interpretation, not an attempt to estimate anyone's response.

## Three comparisons, one trial

[Wilhelm et al., 2012, final publisher Results and Tables 2 and 4](https://jamanetwork.com/journals/jamapsychiatry/fullarticle/1307556), PMID 22868933, DOI 10.1001/archgenpsychiatry.2011.1528, NCT00231985: 122 randomized (63 comprehensive behavioral intervention for tics, CBIT; 59 psychoeducation and supportive therapy, PST); ages 16–69; 103 with Tourette syndrome and 19 with other chronic tic disorders. Week-10 adjusted benefit compared with PST was 3.3 tic severity points (95% CI 1.4–5.2) and 3.9 tic-attributed impairment points (0.5–7.2). The latter is a secondary, unadjusted comparison, not independent pain, sleep or participation. The final full Results give 24/63 versus 4/59 global responders; the abstract prints the wrong control denominator. Use the final article's group-score declines, 25.8% versus 11.5% in tics and 38.2% versus 23.3% in impairment, rather than the differing author-manuscript impairment percentages. None is a percentage of people who recovered.

[McGuire et al., 2020](https://doi.org/10.1017/S0033291719002150), PMID 31451122, [author manuscript](https://pmc.ncbi.nlm.nih.gov/articles/PMC7190082/), examined self-reported disability and social adjustment in the *same* cohort. The earlier October 16 audit verified all 12 acute randomized functional contrasts were nonsignificant. This is not equivalence, absence of any benefit, or independent replication.

| Comparison | What could be supported | Important qualifier |
| --- | --- | --- |
| Week-10 randomized | Tic severity and tic-attributed impairment improved more under CBIT; no established broader self-reported functional superiority | Active supportive comparator and incomplete outcome-specific reporting |
| Week-10 pooled global responders vs nonresponders | Exploratory differences for family disability and parenting adjustment, nominal p=.02 each | 28 vs 94 are headline group totals, not valid counts for each role; response is measured after treatment |
| Six-month follow-up | Work disability improved in selected CBIT returnees; social disability p=.06 | 15 of 24 initial CBIT responders returned at both visits; 12 of 15 remained responders. Boosters offered; nonresponders did not complete these follow-ups. The parenting-role row had only one person with complete data and no inferential test. No individual values are reproduced. |

Six participants screened above 30 of 50 on the tic score, of whom only three were enrolled. This is a study-specific threshold, not a definition of severe burden. No separate estimate for persistent severe adult tics was identified. Pooled responder associations cannot establish that changing a tic score causes a change in daily life. The authors did not adjust across exploratory hypotheses; corrected pairwise follow-up comparisons are a different issue. The October audit already conducted the restricted multiple-testing sensitivity; we did not repeat it. The December 2 summary reported a work-item interaction p=.08 whereas the October 16 extraction gives F=2.04 and p=.16 for the randomized work comparison. The present indexed excerpts did not resolve that numerical inconsistency; neither supports established acute randomized work benefit, and we do not reuse the disputed value.

## New calculation: rounded effect sizes constrain the model degrees of freedom

The indexed primary manuscript Table 1 and Table 2 excerpts corroborate the F and partial eta-squared entries in the October 16 source extraction. The indexed Table 3 footnote confirms only one participant had complete parenting-role data. Today direct PMC returned a browser-check page (HTTP 203), Europe PMC XML returned 500 and NCBI BioC returned 429. The following is a conditional mathematical consistency check on the published rounded aggregate values, not a participant count extracted from the paper.

In a conventional ANOVA with one numerator degree of freedom (two visits by two groups), partial eta-squared equals F/(F + residual df). Assume F and eta-squared were rounded to the nearest 0.01. Then the most liberal residual-df interval compatible with rounding is:

`[(F-.005)(1-eta-.005)/(eta+.005), (F+.005)(1-eta+.005)/(eta-.005)]`.

| Published contrast | F | Partial eta-squared | Compatible integer residual df | Printed p |
| --- | ---: | ---: | --- | ---: |
| Randomized parenting role (Table 1) | 0.82 | .06 | 12, 13, 14 | .38 |
| Pooled responder parenting role (Table 2) | 6.94 | .37 | 12 | .02 |
| Pooled responder family disability (Table 2) | 5.67 | .05 | 98 to 120 | .02 |

Reproduced using Python 3 and scipy.stats.f; no random seed or individual data. The F-tail p-values across the compatible df/F ranges were approximately .3791–.3844, .02176–.02184, and .01878–.01924, respectively, consistent with the respective printed p-values to two decimal places. The formulas assume conventional partial eta-squared and a one-df interaction, without covariates or nonstandard df. In a simple complete-case two-group design, residual df=12 would correspond to 14 complete participants, whereas all 122 would give 120; this is a conditional illustrative implication, **not a verified endpoint sample size**, group split, or inferred patient data. The actual statistical model degrees of freedom and applicable-role denominators are not explicitly reported in the accessible text. Do not treat a p-value or effect magnitude as a count. No assumption about unknown or inapplicable answers has been made.

```python
from scipy.stats import f
rows = [('randomized parenting', .82, .06),
        ('responder parenting', 6.94, .37),
        ('responder family disability', 5.67, .05)]
for name, F, eta in rows:
    lo = (F-.005)*(1-eta-.005)/(eta+.005)
    hi = (F+.005)*(1-eta+.005)/(eta-.005)
    ds = [d for d in range(1, 121) if lo <= d <= hi]
    print(name, ds, f.sf(F+.005, 1, max(ds)),
          f.sf(F-.005, 1, min(ds)))
```

**Decision.** This new consistency test strengthens the previous warning: the impressive-looking parenting effect cannot be interpreted as having the same information as the trial's headline enrollment. The correct request for future studies is outcome-specific applicable, assessed and analyzed counts; prespecified meaningful changes; separate respondent-reported social, family and work outcomes; a joint tic and functioning table; and repeated follow-up regardless of initial response, including stable and severe adult symptoms. The study gives genuine acute evidence of tic benefit, but does not establish functional equivalence, durable unsupported remission, or universal recovery. The next distinct question is whether the [LISA-TS longitudinal adult study record, NCT04851678](https://clinicaltrials.gov/study/NCT04851678), and any linked results can actually separate repeated tic and quality-of-life changes from lifetime stress exposure, including attrition and severity-specific coverage. Confirm the record and prior analyses before reopening this branch.

## Daily new-evidence scan and source checks

PubMed ESearch term `(Tourette[tiab] OR "tic disorder"[tiab] OR "tic disorders"[tiab] OR "Tourette Syndrome"[mh])` with December 26–27 inclusive entry date and publication date, zero on both. ClinicalTrials.gov v2 condition `Tourette OR "tic disorder" OR "tic disorders"` with `AREA[LastUpdatePostDate]RANGE[12/26/2026,12/27/2026]`, zero records. Targeted indexed FDA/MHRA safety searches did not establish a new qualifying tic-specific notice. These are limited early-day searches; indexing can lag. Existing evidence records are retained without duplicating these historical trial reports.

Anonymous raw December 24–26 dated reports returned HTTP 200. Displayed research links: PubMed DBS registry HTTP 203, PMC adult qualitative paper HTTP 203 (browser checks), Pappert publisher HTTP 403, Ivanova Springer HTTP 503. These do not verify broken links. The final Wilhelm publisher text was accessed in the December 26 preparation, and McGuire's PubMed abstract and indexed author-manuscript table excerpts were checked. The prior October 16 full extraction remains the source for all acute functional contrasts. No unlicensed full text or personal data were saved in the repository.

Optional activity: rest or leave the page, an unchanged approved card. Feedback remains disabled. No new efficacy result, cure, or treatment recommendation is claimed.
