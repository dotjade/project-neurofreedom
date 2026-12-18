# Daily evidence check | December 18, 2026

## Scan

PubMed ESearch for `(Tourette OR "tic disorder" OR "tic disorders")` on December 17–18 inclusive returned two entry-date hits and zero publication-date hits at the time of the scan. The MRI [paper, PMID 43202317](https://pubmed.ncbi.nlm.nih.gov/43202317/) was online October 7 and entered PubMed December 17. [PMID 43202652](https://pubmed.ncbi.nlm.nih.gov/43202652/) is a December publication without an exact online date verified here, entered December 17. Based on its abstract it reports rat and cell observations, not evidence of benefits or safety in people. Both abstracts were retrieved through NCBI EFetch. Indexing can lag and the window was still open.

ClinicalTrials.gov API v2 returned one record with `query.cond=Tourette OR tic disorder` and `AREA[LastUpdatePostDate]RANGE[2026-12-17,2026-12-18]`. [NCT06613126](https://clinicaltrials.gov/study/NCT06613126), posted December 17, is active, not recruiting, and has no posted results. Its primary outcomes address parents' care needs and reported parent-child relationship quality, not remission of children's tics. The scope and timing of the trial do not establish effects. A bounded FDA and MHRA web search did not verify a new Tourette-specific notice.

## Focused check: what happens to a positive MRI result outside a balanced comparison?

**Prediction.** Even if the reported operating characteristics transferred unchanged, a positive result would be much less informative in a group where relatively few people have Tourette syndrome.

**Method.** The MRI abstract describes 68 scans, 34 Tourette and 34 controls, five-fold cross-validation and several architectures and segmentation choices. Use reported sensitivity 0.80 and specificity 0.83 as fixed inputs, not as validated performance. For hypothetical fraction p with the condition, compute expected positives from true cases as 0.80 × p and from others as 0.17 × (1 - p). The fraction of positive tests that are true is the first quantity divided by their sum. Illustrative group of 1,000 each:

| Assumed fraction with Tourette | True positives | False positives | True among positive results |
| --- | ---: | ---: | ---: |
| 50% | 400 | 85 | 82.5% |
| 10% | 80 | 153 | 34.3% |
| 5% | 40 | 161.5 | 19.9% |

**Result.** At the illustrative 10% frequency there would be nearly two false positives per true positive, even holding sensitivity and specificity constant. These frequencies are examples, not estimates for a community or clinic. Fractional counts are expected values, not people observed. This computes positive predictive value, not the paper's 82.4% accuracy. The abstract does not provide fold confusion matrices sufficient to reconstruct those metrics, and gives no independent test cohort. The model-selection and augmentation split details were not audited in full text. Performance may change with referral spectrum, scanning site, age or comorbidity. This is not a clinical screening recommendation, proof of diagnostic usefulness, or an estimate for an individual.

**Next decision.** Before interpreting any clinical screening value, look for patient-level split and preprocessing documentation, a prospectively locked external test, calibration, and a cohort resembling its intended referral population, including people with similar presentations rather than only healthy controls. This analysis does not answer the outstanding care-access question from December 17.

## Publication and activity check

The December 17 report returned HTTP 200 via anonymous raw GitHub. Direct PMC for the separate care-access evidence search returned HTTP 203 in a scripted check, which is not a confirmed broken link. The two new PubMed abstracts and current trial data were retrievable via the official APIs. No assumptions about access to the complete literature are made. The approved optional “Notice one comfortable thing” activity has no required movement or therapeutic claim. Public feedback remains disabled.
