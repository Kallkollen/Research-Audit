# Audit 002 – European Heart Journal (2024)

## Publication

Xu Y, Li H, Santosa A, et al. Cardiovascular events following coronavirus disease 2019 vaccination in adults: a nationwide Swedish study.

Journal: European Heart Journal  
First published online: 30 September 2024  
Journal issue: 7 January 2025, Volume 46, Issue 2, pages 147–157  
DOI: [10.1093/eurheartj/ehae639](https://doi.org/10.1093/eurheartj/ehae639)

## Scope

This audit examines the internal consistency of published tables from a Swedish register-based study of 8,070,674 adults.

The main question concerns Supplementary Table S2. During unvaccinated person-time, the table reports 628 cases of myocarditis, 642 cases of pericarditis and 1,365 cases for the combined outcome. The combined count exceeds the sum of the two individual counts by 95.

The audit also covers percentages in Table 2, descriptions of model covariates in the Methods and Table 3, and numerical checks of Supplementary Tables S2–S6.

Original source files:

- [Article, including Tables 1–3 (XML)](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11704415/fullTextXML)
- [Supplementary material, including Tables S1–S6 (ZIP)](https://pmc-oa-opendata.s3.amazonaws.com/PMC11704415.1/ehae639_supplementary_data.zip)

## Method

The Python script verifies the SHA-256 checksums of both source files before extracting the published values. It compares outcome counts, recomputes percentages and incidence rates, checks weekly totals and tests whether reported confidence intervals are consistent with symmetry on the logarithmic scale.

It also extracts the published descriptions of healthcare use so readers can compare the adjustment variables listed in the Methods and table footnotes.

## Independent verification

Requirements:

- Python 3.10 or later
- Internet access for the first run, unless both source files are already available locally

The script uses only the Python standard library. Run the following commands from the directory containing the script.

Run the verification:

    python3 kallkollen_verifiering.py

Run the six automated tests:

    python3 kallkollen_verifiering.py --test

On Windows, use `py -3` in place of `python3`.

The first run saves verified copies of the sources in `data/`. Subsequent runs can use these copies offline. The script writes a summary and seven CSV files to `resultat/`.

## Methodological limitations

The study applies outcome-specific exclusions based on prior diagnoses. The reported person-years differ across the three analyses in Table S2. Individuals who later received a vaccine could contribute unvaccinated person-time before their first dose.

The difference of 95 does not establish that 95 cases were incorrectly counted. The published tables alone do not identify the cause of the difference or establish whether it affected the adjusted hazard ratios.

The illustrative calculation for dose two changes one reference count while holding person-time fixed. It does not reproduce the study's Cox regression or establish a corrected risk estimate.

## Documentation

- [METHODOLOGY.md](METHODOLOGY.md) – source data, calculations and limitations
- [RESULTS.md](RESULTS.md) – checksums, numerical results and interpretation
- [kallkollen_verifiering.py](kallkollen_verifiering.py) – verification script and automated tests

## Auditor

Michael Berglund  
Källkollen – Sweden

Initial investigation: January 2027.

Independent verification and constructive criticism are encouraged.
