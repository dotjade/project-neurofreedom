# January 2, 2027 | Can reduced repetitive movement identify a tic-specific mechanism?

## Evidence scan

Early-day scan, January 2 IST. PubMed ESearch (HTTP 200), exact query `(Tourette[tiab] OR "tic disorder"[tiab] OR "tic disorders"[tiab] OR "Tourette Syndrome"[mh]) AND ("2027/01/01"[edat] : "2027/01/02"[edat])`: one record, 43265158. Repeating with publication date [dp] returned nine records including that record; all nine had electronic publication dates before January 1. Screened EFetch titles and publication dates, and the new record's abstract. The other eight (43186470, 43103437, 43103436, 43051730, 43051727, 42956658, 42956657, 42902960) were already returned January 1; do not count them as fresh evidence. A bounded ClinicalTrials.gov API v2 search (query.cond Tourette OR tic disorder; filter.advanced AREA[LastUpdatePostDate]RANGE[01/01/2027,01/02/2027]; pageSize 100) returned zero studies, HTTP 200. Targeted FDA, EMA and MHRA web searches for tic/Tourette-related safety updates did not identify a qualifying notice; this is not exhaustive regulatory or worldwide registry surveillance.

Newly indexed primary observational study: [Parental heart disease and risk of psychiatric disorders in offspring](https://doi.org/10.1016/j.eclinm.2026.104428), PMID 43265158, online December 22, 2026. Abstract-only assessment: Danish linked-register cohort, 522,365 children aged 6–19; 44,023 exposed to maternal heart disease, 60,450 to paternal heart disease. Adjusted hazard ratio for hospital-diagnosed tic disorders associated with maternal heart disease was 1.83 (95% CI 1.53–2.20); the abstract did not report an association for paternal disease. This is diagnosis incidence, not tic severity, persistence or proven influence of parental stress; inherited, ascertainment, healthcare-use and other contextual mechanisms are unresolved. Maternal versus paternal estimates must be directly compared rather than inferring a difference from significance in only one. Full methods and outcome-specific counts remain for review. No inference about individual families.

## Bounded investigation

Source: Wu et al. 2026, [primary mouse study](https://doi.org/10.3389/fphar.2026.2028912), published December 16 and indexed January 1, PMID 43260112, PMCID PMC13920074. Read full article XML via Europe PMC (HTTP 200), sections on design, behavioral methods, statistics, Figures 1, 6 and 8 results and limitations. No full text retained in this repository. The mechanistic prediction under review is that a tic-specific effect should be distinguishable from nonspecific changes in movement, and that a targeted pathway or microbiota-mediated explanation requires evidence beyond jointly changing endpoints. This is not a prediction about any individual.

### Behavior and movement

Experiment 1 randomized 60 young male mice across six groups of ten. The IDPN model produces repetitive motor abnormalities after chemical exposure, not the full developmental, genetic or vocal/motor phenomenology of human Tourette. Two blinded raters scored stereotyped movement and activity separately on distinct 0–4 ordinal scales, on six occasions (same mice). Day 14 preceded treatment; all 50 exposed animals met the model threshold. Four treated groups (three icaritin groups and a tiapride reference) had lower averaged days 21–42 scores than the model on both endpoints (within-endpoint Holm-adjusted P ≤ 0.001051). Figure 1 reports different time patterns; middle icaritin group stereotypy difference appeared at day 28 and activity difference at day 35. Different significance timing is not itself a statistical comparison of the effects. Distance, speed, immobility and center activity also changed. General activity is not a direct tic measure.

Day 42 rounded means and SDs, from the Results:

| Group | Stereotypy | Activity |
|---|---:|---:|
| Model | 2.70 ± 0.48 | 2.30 ± 0.48 |
| Reference | 0.70 ± 0.48 | 0.60 ± 0.52 |
| ICT low | 1.50 ± 0.71 | 1.40 ± 0.52 |
| ICT middle | 0.90 ± 0.57 | 0.90 ± 0.32 |
| ICT high | 1.10 ± 0.74 | 1.00 ± 0.00 |

A deterministic check of the printed aggregate data asks whether the difference between group contrasts for the two scores can be estimated precisely without paired covariance. For each independent group, Var(S-A)=SD(S)^2+SD(A)^2-2Cov(S,A). Cauchy-Schwarz gives a conservative algebraic range from (SD(S)-SD(A))^2 to (SD(S)+SD(A))^2. Divide by n=10 for each group, sum across independent groups and take the square root. This is a mathematical sensitivity range for a nominal score-difference contrast, not an interval estimate, a reconstruction of individual mice, or a test of a mechanistic hypothesis.

```python
from math import sqrt
model=(2.7,.48,2.3,.48)
groups={"reference":(.7,.48,.6,.52),"low":(1.5,.71,1.4,.52),
        "middle":(.9,.57,.9,.32),"high":(1.1,.74,1.,0.)}
for name,(s,ss,a,sa) in groups.items():
    sm,sd,am,ad=model
    print(name,round((s-sm)-(a-am),3),
          round(sqrt(((ss-sa)**2+(sd-ad)**2)/10),4),
          round(sqrt(((ss+sa)**2+(sd+ad)**2)/10),4))
```

Executed January 2, deterministic, no seed:

| Contrast vs model | Nominal difference of differences | Algebraic SE lower–upper |
|---|---:|---:|
| Reference | -0.30 | 0.0126–0.4384 |
| Low | -0.30 | 0.0601–0.4934 |
| Middle | -0.40 | 0.0791–0.4140 |
| High | -0.30 | 0.2340–0.3833 |

The middle group at day 42 is 1.80 points lower in stereotypy and 1.40 lower in activity than model. The printed marginals cannot establish the actual paired covariance, and the two ordinal scales are not calibrated to a common biological unit. Bounds may be loose because discrete scores constrain possible correlations. Even a precise score contrast would not establish mediation or exclude sedation or other motor changes. A paired same-mouse trajectory and appropriately defined specificity endpoint would be needed; individual paired observations were not extracted, and there is no off-treatment durability outcome. The reference group also improves both measures, so this pattern is not unique to icaritin.

### Signaling: separate cohort, incomplete comparison

Experiment 2 randomized another 40 mice (four groups of ten); signaling/histology analyses used three biological replicates per group. Figure 6 protein NMDAR2B abundance was 0.991 ± 0.021 with co-administration versus 0.775 ± 0.018 with ICT alone (Tukey-adjusted P 0.000645). Several other marker contrasts also changed, but the TrkB protein contrast was not significant (P 0.12058); RNA and protein results are distinct. The challenge agent is not selective for GluN2B, and no post-treatment behavioral outcomes were recorded in this cohort.

The missing model-plus-NMDA-only cell makes a factorial interaction unidentified. Write the contrast as (Y11-Y10)-(Y01-Y00), where the indices indicate ICT and NMDA in IDPN-exposed mice. The first term equals 0.216 in the displayed normalized protein measure, while the second is unknown. If that second term were 0, 0.216 or 0.432, the interaction would be 0.216, 0 or -0.216, respectively. These are hypothetical arithmetic cases, not observed values or a proposed experiment. A docking prediction and protein abundance are not direct evidence of target engagement, channel activity, or a linear causal chain. No behavioral reversal or specific pharmacologic interaction established.

### Gut findings do not demonstrate restoration

The 16S analysis used five mice per group (control, model and middle ICT, total 15). Omnibus Bray-Curtis PERMANOVA R² 0.8981 (P 0.0001); no detected dispersion difference (P 0.7529). All three pairs differed, with pairwise R² 0.8575 model/control, 0.8204 ICT/model and 0.9022 ICT/control. Pairwise R² is not a geometric distance or clinical endpoint. The treated group was distinct from control rather than uniformly convergent. Mean Shannon diversity was 5.435 control, 5.211 model and 4.834 treated; no individual alpha-diversity contrast survived the published Holm procedure. For genus-level tests, abundance/prevalence filtering retained 102 of 439 bins, yielding 57 model/control and 46 ICT/model discoveries at q<0.05 in the 204-test family. With all 878 tests instead, none passed q<0.05 (minimum q 0.06765). The filtered results are exploratory and multiplicity-sensitive, not necessarily false. The study's cecal relative abundances, metabolite associations and tissue measures do not establish actual absolute bacterial loads or microbial mediation. A model-level co-change does not identify the human mechanism, especially across ages or severe persistent adult tics.

## Decision

Retain this primary preclinical study as a mechanistic lead, not a candidate clinical recommendation or validated therapy. It supports reductions in two distinct mouse motor scores during exposure but does not resolve specificity, mediation or durable response. The full-text limitations are consistent with that conclusion. No human or animal intervention, dosing recommendation, personal data, or new treatment claim.

Next: return to human trajectories and functional outcomes. Review the already identified sleep-onset/cognitive-control study (PMID 43186470) and determine whether the reported interaction can be separated from main effects, severity and co-occurring ADHD. For the January 6 checkpoint, continue a source/endpoint matrix including adult persistence, treatment status, independent tic ascertainment and functional outcomes; explicitly record missing inputs.

## Publication check

January 2: displayed DBS PubMed and Isaacs PMC HTTP 203, Pappert publisher 403, Ivanova publisher 200; no confirmed broken research link. Prior January 1, December 31 and December 30 raw reports HTTP 200. Existing optional activity remains rest or leave; no changes to the six approved options, no public voting or collection. 
