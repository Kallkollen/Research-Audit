"""Reconstructed verification, 2026-12-31. Python 3, numpy, openpyxl.
Usage: python kallkollen_verifiering.py 43587_2023_519_MOESM11_ESM.xlsx
"""
import sys
import hashlib
from pathlib import Path
import numpy as np
import openpyxl

path = Path(sys.argv[1])
print('SHA256:', hashlib.sha256(path.read_bytes()).hexdigest())
wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
ws = wb['Extended Data Fig 2c']
columns = [[] for _ in range(15)]
for row in ws.iter_rows(min_row=2, max_col=15, values_only=True):
    for col, value in zip(columns, row):
        if value is not None:
            if not isinstance(value, (int, float)):
                raise ValueError(f'Unexpected value: {value!r}')
            col.append(value)
wb.close()
main = np.random.RandomState(5489)
main.rand(10)
total = matches = 0
for i, col in enumerate(columns):
    observed = np.asarray(col)
    n = len(observed)
    k = int(np.count_nonzero(observed <= 1000))
    rng = np.random.RandomState(5489) if i == 5 else main
    u = rng.rand(n)
    predicted = np.concatenate((np.round(u[:k]*1000),
                                np.round(u[k:]*99000+1000)))
    hit = int(np.count_nonzero(observed == predicted))
    print(f'{chr(65+i)}: {hit}/{n}, mismatches={n-hit}')
    total += n
    matches += hit
print(f'TOTAL: {matches}/{total}; mismatches={total-matches}; agreement={100*matches/total:.9f}%')
