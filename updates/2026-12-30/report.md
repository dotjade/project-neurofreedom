# 30 December 2026: Can the pediatric microbiome association be separated from inflammation?

## New evidence and registry scan

PubMed ESearch `(Tourette[tiab] OR "tic disorder"[tiab] OR "tic disorders"[tiab] OR "Tourette Syndrome"[mh])`, December 29–30 inclusive: entry date one (PMID 43252006), publication date zero (first attempt HTTP 502, retry successful). [Palmer et al.](https://pubmed.ncbi.nlm.nih.gov/43252006/), DOI 10.3389/fpsyt.2026.1968424, was published December 14 and newly indexed; narrative review of brain-computer interfaces across psychiatric indications, not new primary Tourette treatment data. Its distinction between responsive, biomarker-informed and open-loop stimulation is relevant to future research but does not establish durability.

ClinicalTrials.gov v2 `query.cond=Tourette OR "tic disorder" OR "tic disorders"`, `AREA[LastUpdatePostDate]RANGE[12/29/2026,12/30/2026]`: HTTP 200, two records, neither with posted results.

- [NCT08018543, TOUDOUL](https://clinicaltrials.gov/study/NCT08018543), newly registered December 29: University Hospital Toulouse, estimated 150 participants, children aged at least six, adolescents and adults with Tourette syndrome who already report pain intensity at least 3 on the visual analog scale in the last month. Not yet recruiting; estimated start February 1, 2027. Observational case-only design, pain intensity and quality of life, anxiety and functional consequences measured around inclusion. Important because pain warrants direct measurement alongside tic scores. The selected pain-positive sample cannot estimate pain prevalence in all people with Tourette, nor does this single assessment establish within-person trajectories, treatment effect or durability. Excludes autism and intellectual disability. No outcome data.
- [NCT07137442](https://clinicaltrials.gov/study/NCT07137442), repeat record reviewed yesterday. Current estimated start changed from December 30 to January 3, 2027, and update posted December 29; recruiting, estimated 75. No result. No full record-history comparison claimed.

Targeted FDA/MHRA/EMA queries for Tourette/ecopipam/tic-treatment safety did not identify a qualifying new safety notice in this interval. FDA's AEMS landing page is not itself a new Tourette-specific signal. This early partial-day check is not comprehensive and indexing may lag.

## Falsifiable bounded question

On [December 29](../2026-12-29/report.md) we flagged the freshly indexed [Li et al. pediatric study](https://doi.org/10.3389/fped.2026.1980477), PMID 43249684. Today I examined the [publisher full text](https://www.frontiersin.org/journals/pediatrics/articles/10.3389/fped.2026.1980477/full), §§2.3, 2.5–2.6, 3.1–3.3, 4.1, Tables 1–2. The working question: do the published data distinguish a microbiome signal specific to tics from an association shared with inflammation? A minimum prediction for a defensible adjusted comparison is some overlap in observed inflammatory-marker values between sequenced groups, and distinguishable variation in tic severity and inflammation within cases. This is an evidence/identifiability audit, not a patient-data reanalysis.

### 1. Follow the denominators

Full clinical set: 99 cases, 103 controls. Among the cases, 44 had Tourette and 55 persistent (chronic) tic disorder; not all have Tourette. Only 40 had YGTSS ratings. In those 40, reported Spearman correlations of tic severity with IgE and eosinophils were 0.728 and 0.801, respectively. A separate 40 case guardians consented to fecal sampling; these two groups of 40 are not necessarily identical. All eight analyzed cases belong to both, so their overlap is at least eight and at most 40; the exact intersection is not reported.

Clarification to yesterday's brief abstract-based review: 28 samples (14 cases and 14 controls) were initially collected and sent for sequencing, not only 16. Twelve excluded before main analysis for reported practical quality or incomplete marker data, with no preregistered exclusion rule or systematic documentation. The authors explicitly state exclusions preceded statistical/bioinformatic analysis; no claim of outcome-driven exclusion. Final subgroup 16 (8+8). The exclusion fraction is 12/28 = 42.86%; final coverage 8/99 = 8.08% of all cases and 8/103 = 7.77% of controls.

| Result | Initial 28 samples (article limitations, citing S8) | Retained 16 samples (Results §3.2) |
| --- | ---: | ---: |
| Community comparison, PERMANOVA R² | .032 | .168 |
| Nominal p | .705 | .002 |
| Blautia between-group nominal p | .352 | .0019 (did not pass FDR correction) |

The authors report dispersion p=.311 in the retained group, which is not proof of equal dispersion. The 28-sample values come from the article text referring to Supplementary Table S8; the stand-alone supplement was not independently verified. These are nested analysis sets, not independent replications, and do not establish that exclusions caused the observed change. No confirmed taxon-level abundance difference after multiplicity correction.

Selection starts before sequencing. Case eosinophil medians (×10⁹/L) were .331 in all 99, .640 in the 40 consenting and .71 in the final eight. Controls: .187 in all 103 and .09 in the final eight. These are different subsets, not changes within a person. The authors' simulation drew eight from the 40 consenting cases; a median ≥.71 appeared around 30% of iterations. That conditional calculation cannot establish representativeness of the 40 relative to all 99, nor reproduce the preceding consent mechanism. Allergy history/dietary exposures were incompletely measured or matched; clinically apparent comorbid ADHD, OCD and anxiety were excluded using clinical interviews rather than structured instruments. Direct metabolites and cytokines were not measured. Generalization to all children, comorbidity groups or adults with severe persistent symptoms is not justified.

### 2. Original aggregate overlap check

Table 1 gives a Mann–Whitney U of 64 for both IgE and eosinophils in the final 8+8 subgroup, with higher observed case medians on each. Using the usual pairwise form for U directed from cases to controls:

`U = sum over all case-control pairs [1 if case > control; 0.5 if equal; 0 otherwise]`.

There are precisely 8 × 8 = 64 pairs. If the reported U and direction are correct, every comparison must contribute one, with no cross-group ties. Therefore all cases exceed all controls on *each* measured marker in this subset. No same-level empirical case-control comparison on either marker is available. An adjusted group contrast at a common marker level would depend on extrapolation or extra model assumptions. This is not a statement about the complete clinical group, other biomarker dimensions, future samples or causation. It cannot establish that inflammation mediates the microbial signal.

Reproducible count check using synthetic integer orderings solely to demonstrate the identity (deterministic Python, no seed or clinical measurements):

```python
from itertools import product
def u(a,b):
    return sum((x>y)+0.5*(x==y) for x,y in product(a,b))
controls = range(1,9)
assert u(range(9,17),controls)==64
assert u([8,*range(10,17)],controls)==63.5
print(8*8,12/28,8/99,8/103)
# 64 0.42857142857142855 0.08080808080808081 0.07766990291262135
```

This illustrates why high statistical separation does not provide same-level comparison support. It is distinct from the within-case correlation question.

### 3. Within the eight cases, the two clinical outcomes are nearly redundant

The paper reports a Spearman correlation between Blautia relative abundance and IgE of −.833 (q=.031), and an association with tic severity of approximately −.855 (reported within-case false-discovery correction across 36 correlations). IgE and YGTSS correlated approximately .99 in those same eight; the article denotes this value as r, not explicitly the same rank metric. Do not reconstruct an exact adjusted estimate from rounded/mixed correlation types. The genus was chosen in the same data used for correlations, so reported multiplicity adjustment is not independent validation of the data-driven choice. The inverse Blautia–IgE association was also reported in the eight controls (Spearman −.952, q=.005). This supports caution about specificity but is not a between-group interaction estimate.

Leave-one-out analysis retained nominal significance for Blautia–YGTSS in eight of eight fits, whereas four of eight Blautia–IgE fits lost nominal significance. These overlapping fits are not independent replications. No marker-adjusted microbial effect on tics was identified. The very strong observed correlation limits separation but does not prove inflammation explains the tic association away.

Counterevidence: [Wang et al., 2022](https://doi.org/10.3389/fped.2022.831944), [publisher, genus-level results](https://www.frontiersin.org/journals/pediatrics/articles/10.3389/fped.2022.831944/full), earlier 28-case/21-control study, descriptive Blautia relative abundance 3.87% in cases versus 3.33% in controls (opposite direction to Li's nominal case-control finding); it is not listed among significantly different genera. Different cohorts and methods, dietary and standardized tic-score limitations. This does not test the same within-case correlations and is not a formal contradiction or independent replication of their magnitude. No pooling.

The predicted minimum support for separating the signals is not demonstrated in the current sequencing data. A useful independent study would deliberately recruit overlapping measured inflammatory-marker ranges (with adequate control and case sample sizes), record allergy and dietary exposures, collect directly measured metabolites, preregister exclusion and analyses, and repeatedly assess tic severity, pain and daily-life outcomes. Longitudinal change and experimental evidence would be needed to distinguish cause, consequence and shared confounding. Pediatric findings alone do not establish a mechanism of severe persistent adult tics. **No treatment, dietary change, biomarker-guided action or cure warranted by this audit.**

## Next bounded decision

Return to adult-inclusive durability evidence. [Kaido et al., PMID 43110817](https://pubmed.ncbi.nlm.nih.gov/43110817/), DOI 10.1016/j.jocn.2026.112432, online November 30, is a retrospective 103-person cohort (58 adults, 45 children). It reports immediate and subsequent responses and high loss of follow-up. Repository exact identifier/author search at f8bcb361e060f2c9ff28c3a6a20e5cf4f5285cad found no prior report. Next: distinguish last-visit response from fixed-horizon and off-practice durability, check adult-specific denominators, recurrence, impairment and possible cohort overlap with prior reports. No proposed personal experiment.

## Publication link checks

December 30: prior December 27–29 raw reports HTTP 200. Displayed DBS PubMed and Isaacs PMC automated HTTP 203; Pappert publisher 403; Ivanova publisher now HTTP 200; Li publisher HTTP 200. Access limitations are not verified broken links. Existing optional activity rest or leave the page remains safe and voluntary, feedback disabled. Research methods progress only: this check narrows an interpretation, not evidence of clinical cure progress.
