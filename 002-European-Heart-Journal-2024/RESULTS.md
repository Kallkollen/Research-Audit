# Verification results

Audit: 002  
Auditor: Michael Berglund, Källkollen  
Verification date: 2027-01-01

## Publication

Xu Y, Li H, Santosa A, et al. Cardiovascular events following coronavirus disease 2019 vaccination in adults: a nationwide Swedish study.

European Heart Journal, first published online 30 September 2024.  
DOI: [10.1093/eurheartj/ehae639](https://doi.org/10.1093/eurheartj/ehae639)

## Source files

[Main article (XML)](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11704415/fullTextXML)  
SHA-256:

    5324dd666367c4e4d08ef66bfec2dbda1af43ac23c7546f154e3615f9f4431f6

[Supplementary material (ZIP)](https://pmc-oa-opendata.s3.amazonaws.com/PMC11704415.1/ehae639_supplementary_data.zip)  
SHA-256:

    952c4e4838025d93c88be58d695a874e9043a696d2ffcd5028f7a824a2a62a38

## 1. Combined outcome counts – Table S2

During unvaccinated person-time, the combined outcome labelled Myopericarditis exceeds the sum of the two component counts by 95.

| Period | Myocarditis | Pericarditis | Sum | Combined | Difference |
|---|---:|---:|---:|---:|---:|
| Unvaccinated person-time | 628 | 642 | 1,270 | 1,365 | +95 |
| Dose 1, weeks 1–6 | 112 | 138 | 250 | 265 | +15 |
| Dose 2, weeks 1–6 | 177 | 178 | 355 | 355 | 0 |
| Dose 3, weeks 1–6 | 109 | 128 | 237 | 238 | +1 |

The difference is the combined count minus the sum of the component counts. Unvaccinated person-time includes time before the first dose for individuals who later received a vaccine.

### Differences by interval

| Dose | Week 1 | Week 2 | Week 3 | Week 4 | Weeks 5–6 | Weeks 1–6 |
|---|---:|---:|---:|---:|---:|---:|
| 1 | −3 | +4 | +7 | +1 | +6 | +15 |
| 2 | −10 | 0 | +5 | 0 | +5 | 0 |
| 3 | +4 | −3 | −1 | −1 | +2 | +1 |

For dose two, the six-week difference is zero because the differences in the shorter intervals cancel out.

## 2. Percentages – Table 2

Three of 120 published percentages differed from direct rounding to one decimal place.

| Variable and group | Count | Denominator | Published | Recalculated |
|---|---:|---:|---:|---:|
| Unknown marital status, unvaccinated | 5,238 | 930,555 | 0.5% | 0.6% |
| Hypertension, entire cohort | 1,956,940 | 8,070,674 | 24.3% | 24.2% |
| Diabetes, at least one dose | 479,479 | 7,140,119 | 6.3% | 6.7% |

## 3. Numerical checks – Tables S2–S6

- All 39 six-week case totals matched the sums of their shorter intervals.
- Person-year totals matched exactly in 19 comparisons and differed by one person-year in 20, consistent with rounding.
- Of 247 incidence rates, 15 fell outside the specified rounding limits. Each absolute difference was below 0.056 cases per 100,000 person-years.
- All 468 hazard ratios and confidence intervals were compatible with logarithmic symmetry within the specified rounding limits.

These checks assess the published numbers. They cannot validate the fitted models.

## 4. Adjustment variables

The Methods section lists specialist outpatient visits and days of inpatient care during 2018–2019. The footnotes to Table 3 and Tables S2–S6 list specialist outpatient visits and primary care visits.

The published descriptions leave open which variables the researchers used in the models.

## 5. Illustrative calculation – Dose two

Both scenarios use 355 cases over 804,366 person-years after dose two and 4,753,813 person-years of unvaccinated follow-up.

| Reference scenario | Reference cases | Incidence rate ratio | Higher incidence after dose two |
|---|---:|---:|---:|
| Published counts | 1,365 | 1.5370 | 53.70% |
| Hypothetical sum of component counts | 1,270 | 1.6520 | 65.20% |

Changing only the reference count produces a difference of 11.50 percentage points in this example. The hypothetical count assumes no overlap. It is not a verified correction.

Table S2 reports a crude hazard ratio of 1.48 (95% CI 1.29–1.70) and an adjusted hazard ratio of 1.45 (95% CI 1.25–1.69). The simple incidence rate ratios above do not reproduce either Cox model.

## Conclusion

The difference of 95 is reproducible from Table S2. The study applies outcome-specific exclusions, and the reported person-years differ across the three analyses.

The published tables alone cannot establish why the counts differ, whether any cases were misclassified or whether the adjusted hazard ratios were affected.

## Independent verification

See [METHODOLOGY.md](METHODOLOGY.md) and [kallkollen_verifiering.py](kallkollen_verifiering.py).

All six automated tests passed.

---

Michael Berglund  
Källkollen – Sweden  
2027-01-01
