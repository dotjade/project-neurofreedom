# Project NeuroFreedom weekly synthesis | December 6, 2026

## What changed

This week's reviewed reports distinguish clinician-rated tics from quality of life, work interference, actual attendance, and injury. The [December 3 adult survey audit](2026-12-03/report.md) illustrates how a person can attend work and still have difficulty there. It is not a treatment comparison. The [December 4 pediatric trial audit](2026-12-04/report.md) preserves the favorable youth quality-of-life signals where observed, without turning a short-term clinician tic contrast into a claim about attendance or functioning. Neither provides a severe-persistent-adult treatment effect.

For the older adult-and-older-adolescent CBIT cohort, retain the [previous maintenance audit](../analyses/cbit_maintenance/2026-10-15/report.md) and [same-cohort functioning audit](../analyses/cbit_functioning/2026-10-16/report.md). The [December 2 note](2026-12-02/report.md) and prior audit do not agree on the work interaction p-value. Do not reuse a specific work p-value from these notes until the primary manuscript's correct row and comparison can be checked together. Neither value supports a statistically established benefit on work interference. That is not evidence of equivalence.

A targeted PubMed-indexed search for adult Tourette or tic reports dated December 2026 resurfaced the already documented [Op-TICS primary abstract](https://pubmed.ncbi.nlm.nih.gov/43103436/) (November 27) and the [US adaptive-stimulation correspondence](https://pubmed.ncbi.nlm.nih.gov/43084793/) (November 26), plus earlier observational and secondary work. No new December primary clinical result was verified in that bounded pass. It was not a complete database, safety, or registry update sweep. The [December 4 registry check](2026-12-04/report.md) verified an observational record update, not posted results.

## New aggregate check: improvement and reported worsening are not opposites

**Question and criterion set before calculation.** Does the observed short-term responder advantage survive every possible overlap with reported tic worsening? Test the weakest compatible contrast against zero. Separately, do the marginal worsening data rule out a difference beyond an illustrative ±5 percentage points? A two-sided 95% interval contained within that range would contradict the imprecision prediction. Five points is a sensitivity threshold, not a clinically agreed margin, and this is not a formal equivalence test. This is a different computation from the earlier six-month attrition and Op-TICS period-matching work.

**Input.** [Wilhelm et al. (2012), trial body and adverse-event table](https://jamanetwork.com/journals/jamapsychiatry/fullarticle/1307556), [NIH author manuscript](https://pmc.ncbi.nlm.nih.gov/articles/PMC3772729/), [registry NCT00231985](https://clinicaltrials.gov/study/NCT00231985). At ten weeks the body gives 24/63 CGI-I responders with comprehensive behavioral intervention for tics (CBIT) and 4/59 with psychoeducation and supportive therapy (PST). The abstract's conflicting 4/63 is not used; 59 is the reported randomized PST allocation. The adverse-events prose identifies four people per arm reporting greater-than-usual tic worsening. This is a report at some point during the treatment window, not the endpoint response score or necessarily treatment-attributed. The trial age range was 16–69. Source retrieval used indexed primary-report text and table extracts, not a new participant-data download. No patient records or simulations were used.

**Result.** The worsening risk difference was −0.43 percentage points (CBIT minus PST). Its approximate Newcombe Wilson-score 95% interval runs from −10.59 to +9.35 points. Four reports in each arm do not establish equal risk. Response without a recorded worsening report could include 20–24 of 63 in CBIT and 0–4 of 59 in PST. Across the 25 exact pairings the descriptive difference was +24.97 to +38.10 points. The lowest compatible value is positive, but these are logical limits in this sample conditional on the reported margins, **not** a confidence interval or a validated clinical endpoint. No unidentified report is interpreted as proof that no worsening occurred. The check does not establish either treatment's overall safety, pain effect, long-term outcomes, or severe-adult effects. Do not reuse the muscle/joint adverse-event table values as pain-interference outcomes or as counts of treatment-attributed injuries.

**Reproduce** with JavaScript or Node. No seed required. Enumeration and closed-form extrema agreed to 1e−15 in absolute proportions.

```js
const a = {n:63, r:24, w:4}, b = {n:59, r:4, w:4};
const z = 1.959963984540054;
function wilson(k,n) {
  const p = k/n, q = z*z/n;
  const h = z*Math.sqrt(p*(1-p)/n+q/(4*n))/(1+q);
  const c = (p+q/2)/(1+q);
  return [c-h,c+h];
}
function diff(i,m,j,n) {
  const p=i/m, q=j/n, [l,h]=wilson(i,m), [L,H]=wilson(j,n), d=p-q;
  return [d,d-Math.hypot(p-l,H-q),d+Math.hypot(h-p,q-L)];
}
function rows({n,r,w}) {
  return Array.from({length:n+1},(_,k)=>[k,r-k,w-k,n-r-w+k])
    .filter(row=>row.every(x=>x>=0)); // both, response only, worsening only, neither
}
const values=rows(a).flatMap(x=>rows(b).map(y=>x[1]/a.n-y[1]/b.n));
const exact=[Math.min(...values),Math.max(...values)];
const crossCheck=[
  Math.max(0,a.r-a.w)/a.n-Math.min(b.r,b.n-b.w)/b.n,
  Math.min(a.r,a.n-a.w)/a.n-Math.max(0,b.r-b.w)/b.n
];
if(values.length!==25 || exact.some((x,i)=>Math.abs(x-crossCheck[i])>1e-15))
  throw Error("enumeration check failed");
console.log(exact.map(x=>100*x)); // 24.966..., 38.095...
console.log(diff(a.w,a.n,b.w,b.n).map(x=>100*x)); // -0.430..., -10.585..., 9.346...
```

## Next discriminating check

Audit one independent adult trial's public protocol and results for same-window, arm-specific counts of symptom response, directly reported pain interference or participation, and worsening, including missingness. If the joint counts are published, extract them. If only marginals are published, record exactly which questions cannot be answered and avoid repeating generic simulations. A future prospective collection would require a clinical/institutional partner, agreed patient-important outcomes, and ethics and privacy approval before any participant involvement. None is needed for the next public-source check. No owner action or personal observation is requested.
