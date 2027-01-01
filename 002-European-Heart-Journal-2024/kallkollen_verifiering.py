"""Audit 002 | Michael Berglund, Källkollen | 2027-01-01
Verify the tables in Xu et al., DOI 10.1093/eurheartj/ehae639."""
import argparse
import csv
import hashlib
import io
import sys
import unittest
import urllib.request
import xml.etree.ElementTree as ET
from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
URLS = {
    'data/article.xml': 'https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11704415/fullTextXML',
    'data/supplement.zip': 'https://pmc-oa-opendata.s3.amazonaws.com/PMC11704415.1/ehae639_supplementary_data.zip',
}
WINDOWS = ['Week1', 'Week2', 'Week3', 'Week4', 'Week5-6']
TOTAL = 'Week1-6'


def sources(online=False):
    hashes = {'data/article.xml': '5324dd666367c4e4d08ef66bfec2dbda1af43ac23c7546f154e3615f9f4431f6', 'data/supplement.zip': '952c4e4838025d93c88be58d695a874e9043a696d2ffcd5028f7a824a2a62a38'}
    files = []
    for path, url in URLS.items():
        if online or not (ROOT / path).is_file():
            with urllib.request.urlopen(url, timeout=60) as response:
                raw = response.read()
        else:
            raw = (ROOT / path).read_bytes()
        if hashlib.sha256(raw).hexdigest() != hashes[path]:
            raise ValueError(f'SHA-256 mismatch for {path}. Check the source version before continuing.')
        if not (ROOT / path).exists():
            (ROOT / path).parent.mkdir(exist_ok=True)
            (ROOT / path).write_bytes(raw)
        files.append(raw)
    return files


def table2(article):
    t = article.find(".//table-wrap[@id='ehae639-T2']")
    headers = [''.join(c.itertext()).strip() for c in t.findall('.//thead/tr')[-1]]
    sizes = [int(h.split('n = ')[1].strip(')').replace(' ', '')) for h in headers]
    result = []
    for row_id, row in enumerate(t.findall('.//tbody/tr'), 1):
        label, *values = [''.join(c.itertext()).strip() for c in row]
        if not any(values) or 'median' in label:
            continue
        if len(values) != 5:
            raise ValueError(label)
        for group, n, value in zip(headers, sizes, values):
            count, pct = value.replace(' ', '').rstrip(')').split('(')
            exact = D(count)*100/n
            rounded = exact.quantize(D('0.1'), rounding=ROUND_HALF_UP)
            result.append([row_id, label, group, n, int(count), D(pct),
                           f'{exact:.6f}', rounded, int(rounded != D(pct))])
    return result


def docx(raw):
    with ZipFile(io.BytesIO(raw)) as z:
        name, = [n for n in z.namelist() if n.endswith('.docx')]
        with ZipFile(io.BytesIO(z.read(name))) as word:
            return ET.fromstring(word.read('word/document.xml'))


def wordtext(node):
    return ''.join(t.text or '' for t in node.findall('.//{*}t')).strip()


def compatible(hr, low, high):
    # A log-symmetric interval satisfies HR squared = lower limit times upper limit.
    delta = D('0.005')
    return (0 < low <= hr <= high and
            (hr+delta)**2 >= (low-delta)*(high-delta) and
            (hr-delta)**2 <= (low+delta)*(high+delta))


def extract(doc):
    values, rates, cis = {}, [], []
    for i, t in enumerate(doc.findall('.//{*}tbl')[1:], 2):
        for j, row in enumerate(t.findall('{*}tr')[1:], 2):
            label, years, count, rate, crude, full = map(wordtext, row.findall('{*}tc'))
            if not label:
                continue
            if label.startswith('Dose'):
                dose = int(label[-1])
                continue
            if not years:
                outcome, dose = label, 0
                continue
            window = label.replace(' ', '')
            key = (f'S{i}', outcome, dose, window)
            if key in values:
                raise ValueError(key)
            years, count = int(years), int(count)
            values[key] = (years, count)
            # Allow for rounded person-years and rates reported to one decimal place.
            lower = count*100000/(years+0.5)
            upper = count*100000/(years-0.5)
            fail = float(rate)+0.05 < lower or float(rate)-0.05 > upper
            rates.append([*key, j, years, count, rate, f'{count*100000/years:.6f}', int(fail)])
            if dose:
                for kind, entry in [('Crude', crude), ('Full', full)]:
                    hr, lo, hi = map(D, entry.replace('(', ' ').replace(')', '')
                                     .replace(',', ' ').split())
                    cis.append([*key, j, kind, hr, lo, hi, int(not compatible(hr, lo, hi))])
    return values, rates, cis


def compare(values):
    totals, combined = [], []
    for (table, name, dose, window), (py, cases) in values.items():
        if window == TOTAL:
            periods = [values[table, name, dose, w] for w in WINDOWS]
            sy, sc = map(sum, zip(*periods))
            totals.append([table, name, dose, cases, sc, sc-cases, py, sy, sy-py])
        if name == 'Myopericarditis':
            myo, peri = [values[table, part, dose, window][1]
                         for part in ('Myocarditis', 'Pericarditis')]
            combined.append([dose, window, myo, peri, myo+peri, cases, cases-myo-peri])
    return totals, combined


def scenario(values, combined):
    ref = combined[0]
    if ref[:2] != [0, 'Unvaccinated']:
        raise ValueError('Missing reference row')
    ref_py, original = values['S2', 'Myopericarditis', 0, 'Unvaccinated']
    py, cases = values['S2', 'Myopericarditis', 2, TOTAL]
    rows = []
    for label, base in [('Published counts', original), ('Hypothetical sum without overlap', ref[4])]:
        ratio = (cases / py) / (base / ref_py)
        rows.append([label, base, ref_py, cases, py, f'{ratio:.8f}', f'{100*(ratio-1):.5f}'])
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__, epilog='Use --test alone to run the six automated tests.')
    parser.add_argument('--online', action='store_true', help='Download both source files again and verify their checksums')
    parser.add_argument('--out', type=Path, default=ROOT / 'resultat')
    args = parser.parse_args()
    xml, archive = sources(args.online)
    article, doc = ET.fromstring(xml), docx(archive)
    pct = table2(article)
    values, rates, cis = extract(doc)
    totals, combined = compare(values)
    examples = scenario(values, combined)
    texts = [' '.join(''.join(p.itertext()).split()) for p in article.findall('.//p')]
    notes = [['Methods', next(s for s in texts if 'days of inpatient stay' in s and 'covariates' in s)],
             ['Table 3', next(s for s in texts if 'primary care visits' in s and 'Full model' in s)]]
    for p in doc.findall('.//{*}body/{*}p'):
        s = wordtext(p)
        if 'Full model included' in s:
            notes.append([f'S{len(notes)}', s])
    if list(map(len, [pct, rates, cis, totals, combined, notes])) != [120,247,468,39,19,7]:
        raise ValueError('Unexpected number of rows. Check the source tables.')
    args.out.mkdir(parents=True, exist_ok=True)

    def save(name, header, rows):
        with (args.out / (name+'.csv')).open('w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f, lineterminator='\n')
            writer.writerow(header.split())
            writer.writerows(rows)

    save('tabell2', 'row variable group denominator count published_pct calculated_pct rounded_pct flag', pct)
    prefix = 'table outcome dose period row '
    save('incidens', prefix+'person_years cases published_rate calculated_rate flag', rates)
    save('intervall', prefix+'model HR lower upper flag', cis)
    save('veckosummor', 'table outcome dose cases sum_cases delta_cases person_years sum_years delta_years', totals)
    save('s2', 'dose period myocarditis pericarditis sum combined difference', combined)
    save('exempel', 'scenario reference_cases reference_years dose2_cases dose2_years rate_ratio percent_higher', examples)
    save('metod', 'source original_text', notes)
    summary = ['Källkollen | Xu et al. | DOI 10.1093/eurheartj/ehae639', '']
    for row in combined:
        if row[1] in (TOTAL, 'Unvaccinated'):
            dose, _, a, b, total, reported, diff = row
            group = f'Dose {dose}, weeks 1-6' if dose else 'Unvaccinated person-time'
            summary.append(f'{group}: {a} + {b} = {total}. Combined: {reported}. Difference: {diff:+d}.')
    summary += ['', 'Dose two: simple incidence rate comparisons. The Cox model was not refitted.']
    for label, *_, change in examples:
        summary.append(f'{label}: {change}% higher incidence.')
    summary += ['', 'The differences do not establish which count, if any, is incorrect.',
                'Their impact on the adjusted hazard ratios is unknown.', '']
    for label, rows in [('Percentages',pct), ('Incidence rates',rates), ('Log symmetry',cis)]:
        summary.append(f'{label}: {sum(r[-1] for r in rows)} flags out of {len(rows)}.')
    summary.append(f'Cases: {sum(r[5]!=0 for r in totals)} differences in {len(totals)} six-week totals.')
    summary.append(f'Person-years: {sum(r[8]==0 for r in totals)} exact matches, '
                   f'{sum(abs(r[8])==1 for r in totals)} differences of one year.')
    summary.append(f'Difference between scenarios: {float(examples[1][-1])-float(examples[0][-1]):.2f} percentage points.')
    summary.extend(['', 'Table 2: published vs recalculated percentages'])
    for row_id, label, group, n, count, published, exact, rounded, flag in pct:
        if flag:
            summary.append(f'Row {row_id}, {label}, {group}: {count}/{n}, {published}% vs {rounded}%.')
    summary.append('See metod.csv for the original descriptions of adjustment variables.')
    report = '\n'.join(summary)+'\n'
    (args.out / 'kontroll.txt').write_bytes(report.encode())
    print(report)


class AuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        xml, z = sources()
        cls.pct = table2(ET.fromstring(xml))
        cls.v, cls.rates, cls.cis = extract(docx(z))

    def test_s2(self):
        _, rows = compare(self.v)
        self.assertEqual([r[-1] for r in rows if r[1] in ('Unvaccinated', TOTAL)], [95,15,0,1])
        self.assertEqual(rows[0][2:6], [628,642,1270,1365])

    def test_scenario(self):
        _, rows = compare(self.v)
        low, high = scenario(self.v, rows)
        self.assertEqual(low[3:5], high[3:5])
        self.assertAlmostEqual(float(low[-1]), 53.70362)
        self.assertAlmostEqual(float(high[-1]), 65.20113)

    def test_totals(self):
        totals, _ = compare(self.v)
        self.assertEqual(len(totals), 39)
        self.assertTrue(all(r[5] == 0 for r in totals))
        self.assertEqual(sum(r[8] == 0 for r in totals), 19)
        self.assertEqual(sum(abs(r[8]) == 1 for r in totals), 20)
        # Inject a one-case difference into a copy to test the detector.
        changed = self.v.copy()
        changed['S2','Myopericarditis',1,'Week1'] = (136583,55)
        self.assertEqual(compare(changed)[0][0][5], 1)

    def test_percentages(self):
        row, = [r for r in self.pct if r[4] == 479479]
        self.assertEqual((row[5],row[7]), (D('6.3'),D('6.7')))
        self.assertEqual(sum(r[-1] for r in self.pct), 3)

    def test_intervals(self):
        self.assertTrue(compatible(D('1'),D('0.5'),D('2')))
        self.assertFalse(compatible(D('1'),D('0.5'),D('1.5')))
        self.assertEqual(len(self.cis),468)
        self.assertEqual(sum(r[-1] for r in self.cis),0)

    def test_incidence(self):
        self.assertEqual(len(self.rates),247)
        self.assertEqual(sum(r[-1] for r in self.rates),15)


if __name__ == '__main__':
    if sys.argv[1:] == ['--test']:
        unittest.main(argv=[sys.argv[0]], verbosity=2)
    else:
        main()
