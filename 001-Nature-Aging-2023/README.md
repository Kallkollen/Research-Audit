# Audit 001 – Nature Aging (2023)

## Publication

Senolytic therapy alleviates physiological human brain aging and COVID-19 neuropathology.

Journal: Nature Aging
DOI: 10.1038/s43587-023-00519-6

https://doi.org/10.1038/s43587-023-00519-6

## Scope

Extended Data Figure 2c.

Original source file:

[43587_2023_519_MOESM11_ESM.xlsx](https://static-content.springer.com/esm/art%3A10.1038%2Fs43587-023-00519-6/MediaObjects/43587_2023_519_MOESM11_ESM.xlsx)

The investigation concerns individual fluorescence intensity values distributed across 15 patient columns.

## Method

The verification uses the MT19937 pseudorandom number generator with seed 5489.

The Python script reconstructs individual numerical values and compares them with the published source data in their original order.

## Independent verification

Requirements:

- Python 3
- NumPy
- openpyxl
- Original source data file

Install dependencies:

    pip install numpy openpyxl

Run the verification:

    python kallkollen_verifiering.py 43587_2023_519_MOESM11_ESM.xlsx

## Methodological limitations

The number of values within each intensity interval is obtained from the published dataset.

The verification does not establish how these counts were originally determined.

The investigation does not establish intent, responsibility or the validity of unrelated experiments in the publication.

## Documentation

- Original source reference
- Python verification script
- SHA-256 checksum
- Verification results

## Auditor

Michael Berglund
Källkollen – Sweden

Initial investigation: December 2026.

Independent verification and constructive criticism are encouraged.
