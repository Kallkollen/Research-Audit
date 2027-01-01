# Verification methodology

## 1. Source data

Audit 002 examines published aggregate data from Xu et al., European Heart Journal, [DOI 10.1093/eurheartj/ehae639](https://doi.org/10.1093/eurheartj/ehae639).

- [Main article (XML)](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11704415/fullTextXML)
- [Supplementary material (ZIP)](https://pmc-oa-opendata.s3.amazonaws.com/PMC11704415.1/ehae639_supplementary_data.zip)

The script checks both files against the SHA-256 values recorded in [RESULTS.md](RESULTS.md). It stops if either file differs from the version used for this audit.

## 2. Combined outcome counts

For each period in Supplementary Table S2, the script reads the Cases column for myocarditis, pericarditis and the combined outcome labelled Myopericarditis.

    Difference = combined count − (myocarditis count + pericarditis count)

The comparison covers unvaccinated person-time and six rows per dose for three doses. Each dose has one six-week total and five shorter intervals.

Individuals could contribute unvaccinated person-time before receiving their first dose.

With identical eligibility rules, observation periods and component definitions, the number of people with either diagnosis cannot exceed the sum of the two counts. Overlap can reduce the combined count.

The study applies outcome-specific exclusions, and reported person-years differ across the three analyses. A positive difference requires clarification. It does not identify which count, if any, is incorrect.

## 3. Percentages in Table 2

For each of 120 entries, the denominator is the population size in the corresponding column heading.

    Percentage = 100 × count / population size

The script rounds directly to one decimal place using decimal half-up rounding and compares the result with the published percentage. Median values are excluded.

## 4. Incidence rates and weekly totals

For 247 rows in Supplementary Tables S2–S6:

    Incidence rate = 100,000 × cases / person-years

The check allows ±0.5 person-years and ±0.05 cases per 100,000 person-years for rounding. A row is flagged if the resulting intervals do not overlap.

For each of 39 outcome and dose combinations, the script adds weeks 1, 2, 3, 4 and the combined interval for weeks 5–6. It compares cases and person-years separately with the published six-week totals.

## 5. Hazard ratios and confidence intervals

The script checks 468 hazard ratios and their 95% confidence intervals from the crude and fully adjusted models in Tables S2–S6.

For an interval symmetric on the logarithmic scale:

    HR² = lower limit × upper limit

The check requires positive, ordered values and allows ±0.005 for each reported number, assuming two-decimal precision. It tests whether the equality is possible within those rounding limits.

This check cannot validate the underlying regression model or its standard errors.

## 6. Adjustment variables

The script extracts the description of healthcare use from the Methods section and the full-model footnotes in Table 3 and Tables S2–S6.

Readers can compare the seven passages in resultat/metod.csv. The published descriptions alone cannot establish which variables entered the fitted models.

## 7. Illustrative calculation for dose two

The script compares the incidence of the combined outcome during weeks 1–6 after dose two with incidence during unvaccinated person-time.

    Published counts: (355 / 804366) / (1365 / 4753813)
    Hypothetical:     (355 / 804366) / (1270 / 4753813)

    Percentage difference = 100 × (incidence rate ratio − 1)

The second calculation substitutes the sum of the component counts without deducting any overlap. It holds both person-time denominators and the 355 events after dose two fixed.

The value 1,270 is hypothetical. Neither calculation reproduces the study's time-varying Cox regression or establishes a corrected hazard ratio.

## 8. Reproducibility

Use Python 3.10 or later. The script requires only the standard library.

    python3 kallkollen_verifiering.py
    python3 kallkollen_verifiering.py --test

The first command downloads missing source files and writes a summary and seven CSV files to resultat/. The second runs six automated tests.

To retrieve both sources again and write results to a separate directory:

    python3 kallkollen_verifiering.py --online --out repeat

Independent replication and constructive criticism are encouraged.

---

Michael Berglund  
Källkollen – Sweden  
2027-01-01
