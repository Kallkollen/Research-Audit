# Verification results

Audit: 001
Auditor: Michael Berglund, Källkollen
Verification date: 2026-12-31

## Publication

DOI: 10.1038/s43587-023-00519-6
Scope: Extended Data Figure 2c

## Source file

43587_2023_519_MOESM11_ESM.xlsx

SHA-256:
0b9cb71e16816c6c96b688a811b0467dca09992544391fbef05eeda1dcc175da

## Verification parameters

- Generator: MT19937
- Implementation: NumPy RandomState
- Seed: 5489
- Initial sequence offset: 10
- Column F: Separate sequence, same seed
- Lower interval: 0–1000
- Upper interval: 1000–100000

## Results

| Column | Values | Exact matches | Deviations |
|---|---:|---:|---:|
| A | 216329 | 216329 | 0 |
| B | 180236 | 180236 | 0 |
| C | 153542 | 153542 | 0 |
| D | 236687 | 236687 | 0 |
| E | 192879 | 192879 | 0 |
| F | 202275 | 202275 | 0 |
| G | 310775 | 310775 | 0 |
| H | 104991 | 104991 | 0 |
| I | 133901 | 133901 | 0 |
| J | 150718 | 150718 | 0 |
| K | 224470 | 224470 | 0 |
| L | 223122 | 223122 | 0 |
| M | 139311 | 139311 | 0 |
| N | 191409 | 191409 | 0 |
| O | 133734 | 133734 | 0 |
| TOTAL | 2794379 | 2794379 | 0 |

## Summary

- Values examined: 2,794,379
- Exact matches: 2,794,379
- Deviations: 0
- Agreement: 100.000000000%

## Conclusion

All examined numerical values were reproduced
exactly and in their published order using
the documented pseudorandom number generator
and reconstruction procedure.

## Methodological limitations

The reconstruction uses interval counts
obtained from the original dataset.

The origin and validity of these counts
have not been established by this verification.

The result does not establish intent,
responsibility or the validity of other
experiments in the publication.

## Independent verification

The verification script and source file
checksum are provided to enable independent
reproduction of the reported results.

---

Michael Berglund
Källkollen
2026-12-31
