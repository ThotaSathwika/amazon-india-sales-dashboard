"""Read-only release checks. Does not launch or replace Microsoft Excel."""
from collections import Counter
from decimal import Decimal
from datetime import date, timedelta
from hashlib import sha256
from pathlib import Path, PurePosixPath
import posixpath
import re
import sys
from urllib.parse import unquote
from xml.etree import ElementTree as ET
from zipfile import ZipFile

ROOT = Path(sys.argv[1]).resolve() if len(sys.argv) == 2 else Path(__file__).resolve().parents[1]
X = 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'
R = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
ORIGINAL_SHA = '3a96bee1154336d797fbb78df4737a047c1827b1a13fb71798e71df63255a0f9'
FIELDS = {'Year', 'Month', 'Category', 'Product', 'Order_Status',
          'Payment_Method', 'Fulfillment', 'Ship_State'}
D = Decimal
CENT = D('0.01')

def require(condition, message):
    if not condition:
        raise ValueError(message)

def tag(namespace, local):
    return f'{{{namespace}}}{local}'

def local(element):
    return element.tag.rsplit('}', 1)[-1]

def part_for_relationship(rels_path, target):
    if target.startswith('/'):
        return unquote(target.lstrip('/'))
    if rels_path == '_rels/.rels':
        base = ''
    else:
        base = str(PurePosixPath(rels_path).parent.parent)
    return posixpath.normpath(posixpath.join(base, unquote(target)))

def inspect_package(path):
    with ZipFile(path) as archive:
        require(archive.testzip() is None, f'ZIP CRC failure: {path.name}')
        names = set(archive.namelist())
        parts = {name: ET.fromstring(archive.read(name)) for name in names
                 if name.endswith(('.xml', '.rels'))}
        for name, tree in parts.items():
            if not name.endswith('.rels'):
                continue
            for relationship in tree:
                if relationship.get('TargetMode') == 'External':
                    continue
                target = relationship.get('Target')
                if target:
                    resolved = part_for_relationship(name, target)
                    require(resolved in names, f'Missing relationship target {resolved}')
        return parts

def read_sheet_rows(parts, sheet_name):
    workbook = parts['xl/workbook.xml']
    relationships = parts['xl/_rels/workbook.xml.rels']
    sheets = {sheet.get('name'): sheet.get(tag(R, 'id'))
              for sheet in workbook.iter(tag(X, 'sheet'))}
    require(sheet_name in sheets, f'Missing worksheet: {sheet_name}')
    path = next(part_for_relationship('xl/_rels/workbook.xml.rels', rel.get('Target'))
                for rel in relationships if rel.get('Id') == sheets[sheet_name])
    shared = parts.get('xl/sharedStrings.xml')
    strings = ([''.join(t.text or '' for t in item.iter(tag(X, 't'))) for item in shared]
               if shared is not None else [])
    def value(cell):
        typ = cell.get('t')
        if typ == 'inlineStr':
            return ''.join(t.text or '' for t in cell.iter(tag(X, 't')))
        raw = cell.findtext(tag(X, 'v'), '')
        return strings[int(raw)] if typ == 's' and raw else raw
    rows = []
    for row in parts[path].iter(tag(X, 'row')):
        cells = {re.sub(r'\d+', '', c.get('r')): c for c in row.iter(tag(X, 'c'))}
        rows.append((row, {k: value(c) for k, c in cells.items()}, cells))
    return rows

def metrics(rows):
    return (len(rows), sum((D(r['H']) for r in rows), D(0)).quantize(CENT),
            sum((D(r['I']) for r in rows), D(0)).quantize(CENT),
            sum(int(D(r['E'])) for r in rows))

def normal_source(row):
    # Normalize Excel's date serials and decimal serialization noise, not data values.
    raw_date = row['B']
    if '-' in raw_date:
        order_date = date.fromisoformat(raw_date[:10])
    else:
        order_date = date(1899, 12, 30) + timedelta(days=int(D(raw_date)))
    return (
        row['A'], order_date.isoformat(), row['C'], row['D'],
        int(D(row['E'])), D(row['F']).quantize(CENT),
        D(row['G']).quantize(D('0.00000001')), D(row['H']).quantize(CENT),
        D(row['I']).quantize(CENT), row['J'], row['K'], row['L'], row['M'],
    )

def records_from(parts, sheet):
    rows = read_sheet_rows(parts, sheet)
    return [values for _, values, _ in rows[1:] if values.get('A')]

def main():
    required = [
        'README.md', 'LICENSE', 'NOTICE.md', '.gitignore', '.gitattributes',
        'CITATION.cff', 'CONTRIBUTING.md', 'CHANGELOG.md',
        'GITHUB_SUBMISSION_CHECKLIST.md', 'data/README.md',
        'data/Amazon_Sales_Data_India.xlsx', 'data/cleaned_data.xlsx',
        'dashboard/Amazon_India_Management_Dashboard.xlsx', 'screenshots/dashboard.png',
        'screenshots/dashboard.pdf', 'screenshots/dashboard-2025.png', 'screenshots/insights.png', 'screenshots/slicers.png',
        'scripts/publish.sh', 'docs/PUBLISH.md', 'docs/DYNAMIC_FILTER_GUIDE.md',
        '.github/workflows/validate.yml', 'docs/CHART_GUIDE.md', 'docs/VALIDATION_REPORT.md',
    ]
    for relative in required:
        p = ROOT / relative
        require(p.is_file() and p.stat().st_size > 0, f'Missing or empty: {relative}')
        require(p.stat().st_size < 25_000_000, f'File exceeds 25 MB: {relative}')
    for page in ROOT.rglob('*.md'):
        if '.git' in page.parts:
            continue
        for link in re.findall(r'\]\(([^)]+)\)', page.read_text(encoding='utf-8')):
            if link.startswith(('https:', 'http:', '#', 'mailto:')):
                continue
            require((page.parent/unquote(link.split('#')[0])).is_file(), f'Broken link in {page.name}: {link}')
    print('PASS: required repository files and file sizes')
    for rel, magic in [('screenshots/dashboard.png', b'\x89PNG\r\n\x1a\n'),
                       ('screenshots/dashboard.pdf', b'%PDF-')]:
        require((ROOT / rel).read_bytes().startswith(magic), f'Invalid preview: {rel}')
    raw = ROOT / 'data/Amazon_Sales_Data_India.xlsx'
    require(sha256(raw.read_bytes()).hexdigest() == ORIGINAL_SHA, 'Original dataset checksum changed')
    original = records_from(inspect_package(raw), 'Sheet1')
    cleaned = records_from(inspect_package(ROOT / 'data/cleaned_data.xlsx'), 'Sheet1')
    require(len(original) == len(cleaned) == 10000, 'Source/cleaned data record count mismatch')
    original_by_id = {r['A']: normal_source(r) for r in original}
    require(len(original_by_id) == 10000, 'Original dataset contains repeated order IDs')
    require({r['A']: normal_source(r) for r in cleaned} == original_by_id,
            'Cleaned dataset differs from original recorded values or calendar dates')
    print('PASS: source checksum and 10,000 matching source/cleaned records')
    parts = inspect_package(ROOT / 'dashboard/Amazon_India_Management_Dashboard.xlsx')
    wb = parts['xl/workbook.xml']
    ordered = [s.get('name') for s in wb.iter(tag(X, 'sheet'))]
    require(ordered == ['Dashboard', 'Slicers', 'Insights', 'Performance', 'Data_Cleaning',
                        'Checks', 'Cleaned_Data', 'Raw_Data', 'Analysis', 'START.HERE'],
            'Unexpected sheet list or order')
    sheet_names = set(ordered)
    require({r['A']: normal_source(r) for r in records_from(parts, 'Raw_Data')} == original_by_id,
            'Raw_Data and original input disagree')
    require({'Dashboard', 'Cleaned_Data', 'Insights', 'Analysis', 'START.HERE'} <= sheet_names,
            'Expected dashboard worksheets missing')
    charts = [name for name in parts if re.search(r'/charts/chart\d+\.xml$', name)]
    require(len(charts) == 16, f'Expected 16 charts; found {len(charts)}')
    table = next((root for name, root in parts.items()
                  if re.search(r'/tables/table\d+\.xml$', name)
                  and root.get('name') == 'AmazonData'), None)
    require(table is not None, 'AmazonData table missing')
    require(table.get('ref') == 'A1:Q10001', 'Unexpected data table extent')
    require(not any('slicer' in name.lower() for name in parts), 'Unexpected native slicer parts')
    def cells_for(name):
        return {c.get('r'): c for _, _, cells in read_sheet_rows(parts, name) for c in cells.values()}
    def tab(name):
        rid = next(e.get(tag(R,'id')) for e in wb.iter(tag(X,'sheet')) if e.get('name') == name)
        link = next(e for e in parts['xl/_rels/workbook.xml.rels'] if e.get('Id') == rid)
        return parts[part_for_relationship('xl/_rels/workbook.xml.rels',link.get('Target'))]
    def vals(sheet):
        return {e.get('sqref'): e.findtext(tag(X,'formula1'), '') for e in tab(sheet).iter(tag(X,'dataValidation'))}
    def value(cell):
        return cell.findtext(tag(X,'v'), '')
    def formula(cell):
        return cell.findtext(tag(X,'f'), '')
    slicers, dashboard = cells_for('Slicers'), cells_for('Dashboard')
    dash = {k: value(c) for k,c in dashboard.items()}
    mapping = dict(zip(['B6','H6','N6','T6','B8','H8','N8','T8'],
                       ['B8','D8','F8','H8','B11','D11','F11','H11']))
    lists = vals('Slicers')
    require(set(lists) == set(mapping.values()) | {'B5'} and set(vals('Insights')) == {'B7'},
            'Check the Slicers and ranking controls')
    require('Show all orders' in lists['B5'] and value(slicers['B5']) == 'Apply filters',
            'Unexpected comparison mode')
    require('$F$8' in lists['H8'] and 'INDIRECT' in lists['H8'], 'Product dropdown must depend on Category')
    links = {c.get('ref'):c.get('location','') for c in tab('Dashboard').iter(tag(X,'hyperlink'))}
    for key, address in mapping.items():
        require(dash[key] == value(slicers[address]) == 'All', f'Filter not reset at {address}')
        require('Slicers!'+address in formula(dashboard[key]) and 'Slicers!$B$5' in formula(dashboard[key]),
                f'Filter or mode link missing at {key}')
        require(links.get(key) == "'Slicers'!" + address, f'Navigation missing at {key}')
    for j in range(5):
        category = value(slicers['AD'+str(2+j)])
        products = {value(slicers['AI'+str(i)]) for i in range(30+6*j,36+6*j)}
        require(products == {'All'} | {r['D'] for r in original if r['C']==category},
                f'Product list mismatch for {category}')
    for key, expected in zip(['B17','D17','F17','H17'],['155789893.89','33167008.49','10000','24926']):
        require(formula(slicers[key]).startswith('Analysis!') and abs(D(value(slicers[key]))-D(expected))<CENT,
                f'Slicer total mismatch at {key}')
    checks = cells_for('Checks')
    require(all(value(checks['G'+str(j)]) == 'Pass' for j in [*range(7,18),*range(21,29)]),
            'One or more of 19 reconciliations failed')
    print('PASS: 10 sheets, 8 connected dropdowns, view mode, product lists, ranking and 19 checks')
    data_rows = read_sheet_rows(parts, 'Cleaned_Data')
    header = data_rows[0][1]
    require(header['A'] == 'Order_ID' and header['Q'] == 'Included', 'Unexpected data columns')
    records = []
    formula_count = 0
    for row, vals, cells in data_rows[1:]:
        if not vals.get('A'):
            continue
        require(vals.get('Q') == '1', 'Included flag not reset for all records')
        require(row.get('hidden', '0') in ('0', 'false'), 'Hidden data record in release workbook')
        f = cells['Q'].find(tag(X, 'f'))
        # Excel may optimize repeated formulas into shared formulas when saving.
        if f is not None and f.text:
            require('SUBTOTAL' not in f.text.upper() and all('Dashboard!$'+a[0]+'$'+a[1:] in f.text for a in ['B6','H6','N6','T6','B8','H8','N8','T8']),
                    'Included formula does not reference all eight filters')
            formula_count += 1
        elif f is not None and f.get('t') == 'shared':
            formula_count += 1
        else:
            raise ValueError('Missing Included formula')
        records.append(vals)
    require(len(records) == 10_000 and len({r['A'] for r in records}) == 10_000,
            'Order record count or unique ID mismatch')
    require(formula_count == 10_000, 'Expected 10,000 Included formulas')
    require({r['A']: normal_source(r) for r in records} == original_by_id,
            'Dashboard data differs from original recorded values or calendar dates')
    for r in records:
        parsed = date.fromisoformat(normal_source(r)[1])
        require(r['O'] == str(parsed.year) and r['N'] == parsed.strftime('%b')
                and r['P'] == parsed.strftime('%Y-%m'), 'Derived date field mismatch')
    require(Counter(r['L'] for r in records) ==
            {'Delivered': 8147, 'Shipped': 868, 'Returned': 485, 'Cancelled': 500},
            'Order status mismatch')
    scenarios = [
        ('All', lambda r: True, (10000, '155789893.89', '33167008.49', 24926)),
        ('Year 2025', lambda r: r['O'] == '2025', (3744, '57426873.03', '12202423.41', 9372)),
        ('Month Jan', lambda r: r['N'] == 'Jan', (937, '13954653.34', '3030811.90', 2259)),
        ('Electronics', lambda r: r['C'] == 'Electronics & Mobiles', (3045, '123569507.07', '26310257.24', 7579)),
        ('Product', lambda r: r['D'] == '5G Smartphone', (596, '24330766.23', '5109132.92', 1478)),
        ('Returned', lambda r: r['L'] == 'Returned', (485, '7960583.45', '0.00', 1226)),
        ('UPI', lambda r: r['J'] == 'UPI', (4972, '78515436.26', '16653494.14', 12391)),
        ('FBA', lambda r: r['K'] == 'Amazon (FBA)', (7054, '107528288.07', '22882414.52', 17540)),
        ('Maharashtra', lambda r: r['M'] == 'Maharashtra', (1840, '29554237.21', '6301731.56', 4585)),
        ('2025 + UPI + Delivered', lambda r: r['O'] == '2025' and r['J'] == 'UPI' and r['L'] == 'Delivered',
         (1540, '23606405.86', '5604241.00', 3844)),
        ('No match', lambda r: r['C'] == 'Apparel & Fashion' and r['D'] == '5G Smartphone',
         (0, '0.00', '0.00', 0)),
    ]
    for label, predicate, (count, sales, profit, units) in scenarios:
        require(metrics([r for r in records if predicate(r)]) == (count, D(sales), D(profit), units),
                f'Incorrect expected results for {label}')
    # Dashboard formula caches are expressed in crore for the first two metrics.
    def approx(address, expected):
        require(abs(D(dash[address]) - D(expected)) < D('0.000001'), f'Incorrect cached KPI: {address}')
    for address, expected in [
        ('B12', '15.578989389'), ('F12', '3.316700849'), ('J12', '10000'),
        ('N12', '24926'), ('R12', '15578.989389'), ('V12', '0.212895764'),
        ('B76', '8147'), ('F76', '868'), ('J76', '485'), ('N76', '500'),
        ('R76', '0.0485'), ('V76', '0.05'), ('B80', '79.6058345'),
        ('J80', '76.8815919'), ('R80', '156.4874264')]:
        require(formula(dashboard[address]), f'Hardcoded KPI at {address}')
        approx(address, expected)
    require(not any(c.get('t') == 'e' for name, root in parts.items()
                    if re.search(r'/worksheets/sheet\d+\.xml$', name)
                    for c in root.iter(tag(X, 'c'))), 'Cached worksheet error found')
    analysis_rows = read_sheet_rows(parts, 'Analysis')
    analysis = {cell.get('r'): vals[key] for _, vals, cells in analysis_rows for key, cell in cells.items()}
    observed_bins = [int(D(analysis['D'+str(r)])) for r in range(127, 141)]
    expected_bins = [sum(1 for r in records if D(str(j*10000)) <= D(r['H']) < D(str((j+1)*10000))) for j in range(14)]
    require(observed_bins == expected_bins and sum(observed_bins) == 10000, 'Histogram frequencies do not match source order values')
    require(observed_bins[0] == 6603 and sum(observed_bins[5:]) == 997, 'Histogram interpretation mismatch')
    require(sum(int(D(analysis['P'+str(r)])) for r in range(127, 132)) == 10000, 'Payment count mismatch')
    require(sum(int(D(analysis['F'+str(r)])) for r in range(145, 148)) == 10000, 'Fulfillment count mismatch')
    require(analysis['L127'] == 'Electronics & Mobiles' and analysis['K145'] == 'Maharashtra', 'Rankings mismatch')
    C = 'http://schemas.openxmlformats.org/drawingml/2006/chart'
    chart_types = {}
    for name in charts:
        root = parts[name]
        types = [local(e) for e in root.iter() if local(e) in ('barChart','lineChart','pieChart','doughnutChart')]
        for t in types: chart_types[t] = chart_types.get(t,0)+1
        refs = [e for e in root.iter() if local(e) in ('numRef','strRef')]
        require(refs and all(any(local(x)=='ptCount' and int(x.get('val','0')) > 0 for x in e.iter()) for e in refs), f'Empty chart cache {name}')
    require(chart_types == {'barChart': 13, 'lineChart': 1, 'pieChart': 1, 'doughnutChart': 1}, f'Unexpected chart types: {chart_types}')
    require(any(e.get('val') == '0' for name in charts for e in parts[name].iter(tag(C,'gapWidth'))), 'Missing contiguous-bin histogram')
    for address in ['B32','B51','J51','R51','B71','B98','N98','B116','N116','B136','N136','B154','N154','B177','N177']:
        require(dash.get(address), f'Missing interpretation: {address}')
    print('PASS: all 14 histogram bins, 10,000 histogram / payment / fulfillment records, chart types and 15 interpretation annotations')
    print('PASS: all filters reset, 10,000 inclusion formulas, 15 cached metrics and 11 numerical scenarios')
    print('Formula recalculation was tested separately in the workbook build runtime; Microsoft Excel desktop interaction is not simulated by this script.')

if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError, KeyError, StopIteration, ET.ParseError) as exc:
        print(f'FAIL: {exc}', file=sys.stderr)
        sys.exit(1)
