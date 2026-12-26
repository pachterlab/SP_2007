"""Extract the reference comparisons from the two cached pivot tables. Requires xlrd 2.x and the historical workbook."""
import csv
import gzip
import io
import struct
import sys
from hashlib import sha256
from pathlib import Path
from xlrd.compdoc import CompDoc

if not __debug__:
    raise SystemExit('Run without -O to enable assertions.')
if len(sys.argv) not in (2,3):
    raise SystemExit('Usage: python3 reproduction/extract.py SABmark_results.xls [output-directory]')
with open(sys.argv[1],'rb') as workbook:
    blob = workbook.read()
if sha256(blob).hexdigest() != 'b890947c8bb28265db2dff71b05ad96efe42493f055f2524386003178057174e':
    raise SystemExit('This parser targets the 2006 workbook listed in provenance/sources.csv.')
b = CompDoc(blob)


def fields(stream):
    """Read this workbook's specific BIFF8 pivot cache layout.

    The five indexed fields are stored in dictionaries. A row starts with
    the five indexes followed by one inline record per remaining field.
    """
    data = b.get_named_stream('_SX_DB_CUR/' + stream)
    names, dictionaries = [], {}
    i, row = 0, None
    while i + 4 <= len(data):
        kind, n = struct.unpack_from('<HH', data, i)
        i += 4
        payload = data[i:i+n]
        i += n
        if kind == 199:  # SXFDB, field definition
            name = payload[17:].decode('latin1')
            names.append(name)
            if payload[0] & 1:
                dictionaries[name] = []
        elif kind == 200:  # SXDBB, indexed data in a row
            if row is not None:
                yield row
            indices = struct.unpack('<BBHBB', payload)
            assert len(indices) == len(dictionaries)
            row = {key:dictionaries[key][index] for key,index in zip(dictionaries,indices)}
            inline = iter(key for key in names if key not in dictionaries)
        elif 201 <= kind <= 207:
            if kind == 201:
                value = struct.unpack('<d',payload)[0]
            elif kind == 205:
                value = payload[3:].decode('latin1')
            else:
                value = None  # other record types unused by the selected fields
            if row is None:
                dictionaries[name].append(value)
            else:
                row[next(inline)] = value
        elif kind == 10:
            break
    if row is not None:
        yield row



out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(__file__).resolve().parents[1]/'data'
out.mkdir(parents=True, exist_ok=True)
selected = 'align_m clustalw dialign-t muscle probcons t_coffee amap_maxstep_noreorder_c2_0 amap_tgf_0.5 amap_tgf_4'.split()
cols = 'set group program1 hH1 hH2 hH12 hID12 n+m'.split()

def read_cache(code):
    table, figure = [], {}
    for row in fields(code):
        if row['program2'] != 'reference':
            continue
        if row['program1'] in selected:
            table.append([int(row[k]) if isinstance(row[k],float) else row[k] for k in cols] + [row.get('run_time')])
        if row['class'] == 'nofp':
            key = tuple(row[k] for k in cols[:3])
            assert key not in figure
            counts = tuple(row[k] for k in cols[3:6])
            assert all(v == int(v) for v in counts)
            figure[key] = tuple(map(int, counts))
    return table, figure

rows, figure = read_cache('0004')
other_rows, other_figure = read_cache('0003')
assert len(rows) == len(other_rows) == 9 * 1268
assert sorted(a[:-1] for a in rows) == sorted(a[:-1] for a in other_rows)
assert figure == other_figure and len(figure) == 58 * 634

def save(file, header, records):
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(header)
    writer.writerows(records)
    (out/file).write_bytes(gzip.compress(buf.getvalue().encode(),mtime=0))

save('groups.csv.gz', cols+['seconds'], rows)
save('figure3-counts.csv.gz', cols[:6], (k + figure[k] for k in sorted(figure)))
print('Both caches agree on all 11,412 table records (excluding times) and 36,772 Figure 3 records.')
