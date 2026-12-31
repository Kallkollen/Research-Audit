# Reconstruction methodology

## 1. Source data

Publication DOI:
10.1038/s43587-023-00519-6

Source file:
43587_2023_519_MOESM11_ESM.xlsx

Worksheet:
Extended Data Fig 2c

Patient columns:
A–O

## 2. Pseudorandom number generator

Algorithm: MT19937 (Mersenne Twister)
Implementation: NumPy RandomState
Seed: 5489

The seed 5489 corresponds to the standard
initial seed used by MATLAB's default
Mersenne Twister configuration.

## 3. Sequence initialization

The main generator is initialized with
seed 5489.

The first ten generated numbers are discarded.

Columns A–E and G–O use successive segments
of this continuous pseudorandom sequence.

Column F uses a separate generator initialized
with the same seed, without discarding the
first ten numbers.

## 4. Interval reconstruction

For each patient column:

N = total number of numerical values.
K = number of published values <= 1000.

Generate N uniformly distributed
pseudorandom numbers, U.

Reconstruct the first K values using:

    round(U * 1000)

Reconstruct the remaining N-K values using:

    round(U * 99000 + 1000)

The rounding operation is implemented
using NumPy.

## 5. Comparison

Every reconstructed value is compared
with the corresponding published value
in its original sequence position.

The comparison uses exact numerical equality.

No numerical tolerance is applied.
No sorting is performed.
No individual values are manually adjusted.

## 6. Results

Values examined: 2,794,379
Exact matches: 2,794,379
Mismatches: 0

Agreement: 100%

## 7. Interpretation

The published individual numerical values
are exactly reproducible using the documented
pseudorandom generation procedure.

This finding is limited to the examined
worksheet.

The interval counts are obtained from
the published dataset and are not
independently reconstructed.

The verification does not determine
the origin or validity of those counts,
the reason for the generated values,
or whether research misconduct occurred.

## 8. Reproducibility

The complete verification script is
available in this directory.

The SHA-256 checksum of the examined
source file is documented in RESULTS.md.

Independent replication is encouraged.

---

Michael Berglund
Källkollen – Sweden
2026-12-31
