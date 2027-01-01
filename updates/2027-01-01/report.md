# January 1, 2027: Does pain burden look different depending on how we measure it?

## Daily evidence scan

At 02:41 UTC, PubMed ESearch with `(Tourette[tiab] OR "tic disorder"[tiab] OR "tic disorders"[tiab] OR "Tourette Syndrome"[mh])` and December 31, 2026–January 1, 2027 inclusive dates: HTTP 200. One entry-date record, eight publication-date records. EFetch confirmed these dates and identifiers.

- Newly indexed primary preclinical study: [Wu et al., PMID 43260112](https://pubmed.ncbi.nlm.nih.gov/43260112/), [DOI 10.3389/fphar.2026.2028912](https://doi.org/10.3389/fphar.2026.2028912), actually published December 16, 2026. In a chemically induced mouse model of tic-like behavior, icaritin exposure was associated with fewer stereotyped movements and less hyperactivity, alongside changes in signaling markers and gut microbial/metabolite measures. The abstract explicitly notes missing NMDA-only control and no post-treatment behavioral assessment in the separate NMDA experiment. It does not establish a specific pharmacological interaction, reversal of behavior through that pathway, or mediation by gut bacteria. Not evidence of human benefit, safety, disease modification, or a reason to use an herbal product.
- New to this repository's exact PMID search but not newly published: [Li et al., PMID 43186470](https://pubmed.ncbi.nlm.nih.gov/43186470/) (online December 14, 2026, January issue). In 101 children aged 6–14 with tic disorders, a reported association between tic severity and two cognitive-control measures varied with sleep-onset delay, including after accounting for ADHD symptoms, age and sex; the total sleep questionnaire score did not show the same moderation. Abstract only; neither causation nor treatment response established. Candidate for a future independent audit.
- Six other January issue records had already appeared online earlier. Op-TICS DBS trial [43103436](https://pubmed.ncbi.nlm.nih.gov/43103436/) and commentary 43103437 (November 27) are already recorded in November 29/30 reports; 42956658 executive-function review, 42956657 exploratory histamine transcriptomic study and 42902960 autism/tics cohort were previously logged in October. Two earlier secondary reviews 43051730 (tic treatment, October 14) and 43051727 (pediatric anxiety/OCD, September 3) are not new primary data. No new human primary paper in the date window.
- ClinicalTrials.gov v2, `query.cond=Tourette OR "tic disorder" OR "tic disorders"` and `AREA[LastUpdatePostDate]RANGE[12/31/2026,01/01/2027]`, HTTP 200, no matching updated records. Targeted FDA/MHRA/EMA web search found no qualifying new tic-treatment safety notice in the window; broad surveillance pages/older warnings are not new signals. Early partial-day scan, indexing can lag; not an exhaustive global search.

## Bounded investigation: the denominator matters

Following the December 31 durability review and the December 29 registration of TOUDOUL, today's prediction was that people with persistent tics may have substantial pain burden in adulthood, even when a relative contrast with their same-age comparison group is smaller; and that claims-based pain and direct patient/parent reports are not interchangeable. We tested the first statement using published group rates, and the second using a count-based identifiability check. No clinical or individual data collected.

### 1. Health-record pain burden across ages

[Ogunsola et al., 2025](https://doi.org/10.1002/mdc3.70151), PMID 40485368, [PMC12625153](https://pmc.ncbi.nlm.nih.gov/articles/PMC12625153/). Previously recorded in the [October 26 screening ledger](../2026-10-26/pubmed-screening.jsonl); new work is a same-stratum comparison, not a discovery of a new study. US MarketScan administrative data, 2016–2021 with follow-up into 2023; age 6–64. The two insurance cohorts contained 27,262 commercial and 19,980 Medicaid enrollees with tic-disorder diagnoses, respectively. Not all had Tourette syndrome, and severity or ongoing clinical tics cannot be identified from the codes. Cases and comparisons have different index-encounter definitions (tic diagnosis versus a random office visit), which can introduce differences in healthcare use and ascertainment.

Chronic pain was operationalized as repeated qualifying coded encounters in the same pain category, first within a year of index and second at least 90 days and less than one year later; not necessarily both within the first year. This differs from patient-reported pain severity, lifetime pain, attribution to tics, incident pain, or interference with activities. The study stratified by age, sex and insurance, not a multivariable adjusted causal estimate.

I visually verified the reported "any" pain percentages from the published charts on December 31 ([ages 6–17](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/493a/12625153/437f98e210d0/MDC3-12-1831-g002.jpg), [18–34](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/493a/12625153/e42ae9ca6bd2/MDC3-12-1831-g001.jpg), [35–64](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/493a/12625153/e7999a09b6ec/MDC3-12-1831-g006.jpg)). The actual printed pairs and calculated absolute (percentage-point) and relative contrasts are:

| Insurance and recorded sex | 6–17 (tic vs comparison; gap; ratio) | 18–34 | 35–64 |
| --- | --- | --- | --- |
| Commercial males | 13.9 vs 8.2%; +5.7; 1.695 | 21.7 vs 12.7%; +9.0; 1.709 | 39.8 vs 23.9%; +15.9; 1.665 |
| Commercial females | 22.3 vs 10.9%; +11.4; 2.046 | 36.8 vs 17.9%; +18.9; 2.056 | 58.4 vs 31.9%; +26.5; 1.831 |
| Medicaid males | 15.8 vs 8.3%; +7.5; 1.904 | 27.6 vs 18.7%; +8.9; 1.476 | 55.7 vs 40.8%; +14.9; 1.365 |
| Medicaid females | 25.9 vs 11.6%; +14.3; 2.233 | 46.0 vs 23.5%; +22.5; 1.957 | 63.5 vs 46.2%; +17.3; 1.374 |

The Medicaid female example distinguishes three questions. The pediatric group had the largest relative contrast (about 2.23 times), the younger adult group the largest absolute difference (22.5 points), and the older adult group the greatest recorded case-group burden (63.5%). In all four strata the gap was larger in ages 35–64 than 6–17, yet the ratio was lower. No claim that the same children worsen as they age: these are different age groups from one insurance-based study.

A rounding-only sensitivity check used each printed percentage ±0.05 points. The three Medicaid female gap intervals were 14.2–14.4, 22.4–22.6, 17.2–17.4; ratio intervals 2.219–2.247, 1.951–1.964, 1.372–1.377. Thus the ordering is robust to ordinary display rounding alone. Commercial male and female younger-versus-middle age ratio intervals overlap; precise relative rankings for those two bands should not be inferred. These are not statistical confidence intervals or a formal interaction test.

Reproducible deterministic Python, using the printed pairs:

```python
series = {
 "commercial males": [(13.9,8.2),(21.7,12.7),(39.8,23.9)],
 "commercial females": [(22.3,10.9),(36.8,17.9),(58.4,31.9)],
 "Medicaid males": [(15.8,8.3),(27.6,18.7),(55.7,40.8)],
 "Medicaid females": [(25.9,11.6),(46,23.5),(63.5,46.2)]
}
for group, pairs in series.items():
    print(group, [(round(a-b,1), round(a/b,3),
                   round((a-.05)/(b+.05),3),
                   round((a+.05)/(b-.05),3)) for a,b in pairs])
```

Executed January 1, no random seed or individual data. Chart labels independently verified December 31. The publisher abstract is available; direct PMC full-text request January 1 returned 203 rather than the article. December 31 full-text review noted a commercial overall-rate discrepancy (abstract 21.4%, Results 21.1%); the supplement S3 could not be retrieved as a valid spreadsheet (PMC returned HTML, publisher 403, Europe PMC 500 on December 31; PMC HTML again today). Do not adopt an overall commercial estimate or reconstruct confidence intervals without the exact joint-stratum counts. The table above uses independently readable figures rather than the disputed pooled number.

### 2. Directly reported pain is a different quantity

[Müller-Vahl et al., 2010](https://doi.org/10.1002/mds.22900), PMID 20063404, 200 adults from three German outpatient departments. Abstract: 47.5% reported pain/discomfort on the generic EQ-5D measure, which is not a tic-specific pain diagnosis. Its EQ-VAS average of 65.4 represents general health, not pain intensity. Do not compare this percentage directly against the insurance claims or infer a prevalence of tic-caused pain.

[Małek, 2022](https://www.mdpi.com/2077-0383/11/2/460), DOI 10.3390/jcm11020460, full Methods and Results 3.1 checked. Polish study conducted August–September 2021; 40 children ages 6–18, 57 respondent parents (35 mothers and 22 fathers). Twenty-four children (60%) reported present or past pain; 41 parents (72% of 57) reported pain in their children. The reported Mann–Whitney comparison of present and worst pain scores did not find significant differences. An unpaired group-score test with unequal and potentially clustered respondent counts does not test individual agreement or equivalence, and the two percentages use distinct units.

A new aggregate bound illustrates the issue. **Conditional scenario, not observed family data:** suppose each child had exactly one or two participating parents, distinct respondents, each reporting for only that child. Then 17 children have two and 23 have one. Collapse parent response to positive if at least one parent reports pain. Of the two-parent children, let b have two positive reports, m have mixed reports, and let s be positive single-parent reports. The 41 positive reports require 2b+m+s=41. The number p of children with at least one positive parent is b+m+s. If 24 children themselves report pain, the number q of positive children also positive by parent must satisfy max(0,p+24−40) ≤ q ≤ min(p,24).

```python
out = []
for b in range(18):
    for m in range(18-b):
        s=41-2*b-m
        if 0 <= s <= 23:
            p=b+m+s
            for q in range(max(0,p+24-40),min(p,24)+1):
                out.append((p,q,q+40-p-24+q))
print(len(out), [(min(x[i] for x in out),max(x[i] for x in out))
                 for i in range(3)])
# 729 [(24,40),(8,24),(8,40)]
```

Executed, deterministic, no participant records. Under these additional assumptions, the same published marginals could permit 24–40 parent-positive children, 8–24 joint positive children and 8–40/40 matching classifications. This is a range of hypothetical compatible aggregate tables, neither observed agreement nor confidence intervals. The assumption about parent linkage is not established by the public article. Actual agreement needs matching child-proxy cross-tabulation, a rule for discrepant parental reports, valid paired counts, and for pain-intensity agreement paired score differences. Do not conclude that parents necessarily overestimate or underestimate pain.

Separate from these pain-frequency measures, [Taylor et al., 2022](https://doi.org/10.3389/fpsyt.2022.914044) surveyed respondents age 16+ with current tics and pain attributed to tics. As our [October 18 audit](../../analyses/pain_interference/2026-10-18/report.md) found, past-week pain and tic interference were measured separately, with item-specific applicability and incomplete age detail. This is valuable evidence of burden for those affected, not a prevalence estimate for all people with tics, and not an adult-only paired effect. Do not duplicate that audit or pool its scores into claims data.

### 3. What the newly registered pain study can answer

[TOUDOUL, NCT08018543](https://clinicaltrials.gov/study/NCT08018543), official v2 record HTTP 200 today: still not yet recruiting, estimated start February 1, 2027, no posted results. Eligible participants aged six and older already report pain at least 3/10 in the past month; ASD and intellectual disability excluded. Pain intensity, characteristics, anxiety and quality of life measured around inclusion rather than longitudinal repeated observations. This can characterize pain in an eligible symptomatic group, not estimate frequency in all people with Tourette, establish an age trajectory, or test whether relieving tics reduces pain.

## Conclusion and next decision

The descriptive prediction was supported: absolute burden and a relative comparison can rank ages differently. The ability to infer individual parent–child agreement from group summaries was not established. Pain prevalence, attribution, injury, intensity, and interference should be distinct outcomes in an inclusive age-stratified prospective study, with a pain-unselected denominator and validated child/adult self-report plus explicitly linked proxy reports. These observational studies do not identify a cause or demonstrate benefit from any intervention. No patient experiments, personal observations or treatment changes.

Next: examine the new primary mouse study's causal claim limits, especially whether motor activity changes can be separated from reductions in tic-like behavior and whether peripheral alterations provide evidence of mediation. Check independent evidence, sample allocation and controls before mechanistic claims; no animal or human experiment proposed. Separately retain the human sleep/cognition lead for later review.

## Publication checks

January 1: DBS PubMed and Isaacs PMC HTTP 203, Pappert publisher 403, Ivanova publisher 200; no confirmed broken research link. Prior December 29–31 raw reports HTTP 200. The public optional activity remains rest or leave, all six approved alternatives unchanged, feedback disabled. Evidence audit only, no validated cure.
