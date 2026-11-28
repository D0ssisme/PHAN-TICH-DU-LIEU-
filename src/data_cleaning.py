
"""Quy tắc làm sạch cố định cho BRFSS 2024, không học từ phân phối mẫu."""

import re
from pathlib import Path

import pandas as pd
from bs4 import BeautifulSoup

SURVEY_FIELDS = ('_STATE', 'SEQNO', '_LLCPWT', '_STSTR', '_PSU')
TARGET_FIELDS = ('DIABETE4', 'Diabetes_binary')
KEY = ['_STATE', 'SEQNO']

UNKNOWN = 'Không biết hoặc không chắc'
REFUSED = 'Từ chối'
YES_NO_MISSING = {7: UNKNOWN, 9: REFUSED}
DAY_MISSING = {77: UNKNOWN, 99: REFUSED}

# Mỗi dòng xác định miền nguyên thông thường, mã hợp lệ bổ sung và mã thiếu.
RULES = {
    '_BMI5': (1, 9999, {}, {}),
    'GENHLTH': (1, 5, {}, YES_NO_MISSING),
    'PHYSHLTH': (1, 30, {88: 0}, DAY_MISSING),
    'MENTHLTH': (1, 30, {88: 0}, DAY_MISSING),
    'CHCKDNY2': (1, 2, {}, YES_NO_MISSING),
    'CVDINFR4': (1, 2, {}, YES_NO_MISSING),
    'EXERANY2': (1, 2, {}, YES_NO_MISSING),
    'SMOKE100': (1, 2, {}, YES_NO_MISSING),
    'DRNKANY6': (1, 2, {}, {7: UNKNOWN, 9: 'Từ chối hoặc thiếu'}),
    '_AGEG5YR': (1, 13, {}, {14: 'Không biết, từ chối hoặc thiếu'}),
    '_SEX': (1, 2, {}, {}),
    'EDUCA': (1, 6, {}, {9: REFUSED}),
    'INCOME3': (1, 11, {}, DAY_MISSING),
    'PRIMINS2': (1, 10, {88: 88}, DAY_MISSING),
    'MEDCOST1': (1, 2, {}, YES_NO_MISSING),
    'CHECKUP1': (1, 4, {8: 8}, YES_NO_MISSING),
}
RENAME = {'_BMI5': 'BMI'}
RAW_FEATURES = list(RULES)
CLEAN_FEATURES = [RENAME.get(name, name) for name in RAW_FEATURES]

# Gợi ý để nhóm duyệt và đánh giá trên tập huấn luyện ở giai đoạn sau.
MISSING_PROPOSALS = {
    '_BMI5': 'Kiểm tra nguyên nhân thiếu chiều cao/cân nặng; thử median và chỉ báo thiếu.',
    'GENHLTH': 'Thử nhóm Không rõ hoặc điền mức phổ biến.',
    'PHYSHLTH': 'Thử median và chỉ báo thiếu; 0 ngày là câu trả lời hợp lệ.',
    'MENTHLTH': 'Thử median và chỉ báo thiếu; 0 ngày là câu trả lời hợp lệ.',
    'CHCKDNY2': 'Thử nhóm Không rõ; bệnh sử thiếu không suy thành Không.',
    'CVDINFR4': 'Thử nhóm Không rõ; bệnh sử thiếu không suy thành Không.',
    'EXERANY2': 'Thử nhóm Không rõ hoặc điền mức phổ biến.',
    'SMOKE100': 'Xem thiếu theo mức hoàn tất bảng hỏi; thử nhóm Không rõ.',
    'DRNKANY6': 'Thử nhóm Không rõ; không gộp với không uống.',
    '_AGEG5YR': 'Thử nhóm tuổi Không rõ; giữ các nhóm tuổi có thứ tự.',
    '_SEX': 'Nếu phát sinh thiếu, dùng nhóm Không rõ và kiểm tra ảnh hưởng theo nhóm.',
    'EDUCA': 'Thử nhóm Không rõ hoặc điền mức phổ biến, giữ thứ tự các mức xác định.',
    'INCOME3': 'Ưu tiên thử nhóm Không rõ vì từ chối thu nhập có thể mang tính chọn lọc.',
    'PRIMINS2': 'Thử nhóm Không rõ; giữ 88 là không có bảo hiểm.',
    'MEDCOST1': 'Thử nhóm Không rõ; không suy ô trống thành không có rào cản.',
    'CHECKUP1': 'Thử nhóm Không rõ; giữ 8 là chưa từng khám.',
}

def read_codebook(path: Path):
    """Đọc các mục dùng cho làm sạch và giữ nhãn mã để truy vết."""
    soup = BeautifulSoup(path.read_text(encoding='utf-8'), 'lxml')
    book = {}
    for header in soup.select('td.linecontent'):
        fields = {}
        for text in header.stripped_strings:
            text = text.replace('ï¿½', '�').replace('�t know', '’t know').replace('�', ' — ')
            key, separator, value = ' '.join(text.split()).partition(':')
            if separator:
                fields[key] = value.strip()
        name = fields.get('SAS Variable Name')
        if name not in {*RAW_FEATURES, 'SEQNO', 'DIABETE4'}:
            continue
        codes = {}
        for row in header.find_parent('table').select('tbody tr'):
            cells = [' '.join(c.get_text(' ', strip=True).split())
                     .replace('ï¿½', '�').replace('�t know', '’t know').replace('�', ' — ') for c in row.find_all('td')]
            if len(cells) == 5:
                codes[cells[0]] = cells[1]
        book[name] = {'fields': fields, 'codes': codes}
    return book

def validate_codebook(book):
    """Đối chiếu tập mã và ý nghĩa của các trường được đổi mã."""
    for name, (lo, hi, extra, missing) in RULES.items():
        codes = book[name]['codes']
        documented = set()
        for key in codes.keys() - {'BLANK'}:
            parts = re.fullmatch(r'(\d+)(?:\s*-\s*(\d+))?', key)
            if not parts:
                raise ValueError(f'Miền Codebook chưa xác minh: {name}: {key}')
            start, end = parts.groups()
            documented.update(range(int(start), int(end or start) + 1))
        expected = set(range(lo, hi + 1)) | extra.keys() | missing.keys()
        if documented != expected:
            raise ValueError(f'Miền cấu hình khác Codebook: {name}')
        for key, reason in missing.items():
            label = codes[str(key)].split('Notes:')[0]
            needs_unknown = 'Không biết' in reason
            needs_refused = 'từ chối' in reason.lower()
            needs_missing = 'thiếu' in reason
            if ((needs_unknown and not re.search(r'don.t know|not sure', label, re.I))
                or (needs_refused and 'refused' not in label.lower())
                or (needs_missing and 'missing' not in label.lower())):
                raise ValueError(f'Ý nghĩa mã khác Codebook: {name}: {key}')
    expected_text = {
        ('PHYSHLTH', '88'): 'None', ('MENTHLTH', '88'): 'None',
        ('PRIMINS2', '88'): 'No coverage', ('CHECKUP1', '8'): 'Never',
        ('_BMI5', '1 - 9999'): '2 implied decimal places',
        ('DIABETE4', '1'): 'Yes', ('DIABETE4', '3'): 'No',
    }
    for (name, key), phrase in expected_text.items():
        if not book[name]['codes'][key].startswith(phrase) and phrase not in book[name]['codes'][key]:
            raise ValueError(f'Không xác minh được mã {key} của {name}')
    if book['SEQNO']['fields']['Type of Variable'] != 'Char':
        raise ValueError('SEQNO không khớp kiểu ký tự trong Codebook.')

def cleaning_rules_table(book):
    """Tạo bảng quy tắc từ cấu hình thực thi và Codebook."""
    rows = []
    for name, (lo, hi, extra, missing) in RULES.items():
        fields = book[name]['fields']
        codes = book[name]['codes']
        valid = [f'{lo}–{hi}', *map(str, extra)]
        after = [f'{lo}–{hi}', *map(str, extra.values())]
        fixed = [f'{k}→{v}' if k != v else f'giữ {k}' for k, v in extra.items()]
        special = [f'{k}→NaN ({reason})' for k, reason in missing.items()]
        if name == '_BMI5':
            fixed.append('chia 100 và đổi tên BMI')
            after = ['0,01–99,99 kg/m², bước 0,01']
        link = f"Codebook 2024, {fields['Section Name']}, cột {fields['Column']}"
        rows.append({
            'variable_before': name, 'variable_after': RENAME.get(name, name),
            'raw_sas_type': fields['Type of Variable'],
            'dtype_after': 'Float64' if name == '_BMI5' else 'Int64',
            'valid_domain_before': '; '.join(valid), 'valid_domain_after': '; '.join(after),
            'special_codes': '; '.join(f'{k} = {codes[str(k)]}' for k in [*extra, *missing]),
            'codebook_values': '; '.join(f'{k} = {label}' for k, label in codes.items()),
            'blank_meaning': codes.get('BLANK', 'Không có mục BLANK riêng trong Codebook'),
            'rule': '; '.join([*fixed, *special, 'giữ ô trống', 'ngoài miền đã xác minh → NaN']),
            'reason': 'Quy đổi đơn vị đo ghi trong Codebook' if name == '_BMI5' else
                      'Bảo toàn câu trả lời hợp lệ và biểu diễn riêng giá trị thiếu',
            'codebook_ref': link, 'missing_preprocessing_proposal': MISSING_PROPOSALS[name],
        })
    return pd.DataFrame(rows)

def invalid_mask(values, lo, hi, extra_codes):
    """Mã khảo sát hợp lệ phải nằm trong miền nguyên hoặc tập mã bổ sung."""
    in_range = values.between(lo, hi) & values.mod(1).eq(0)
    return values.notna() & ~(in_range | values.isin(extra_codes)).fillna(False)

def clean_brfss(source: pd.DataFrame, book):
    """Trả dữ liệu sạch và bảng kiểm toán; không sửa DataFrame đầu vào."""
    validate_codebook(book)
    expected = set(SURVEY_FIELDS + TARGET_FIELDS) | RULES.keys()
    if not source.columns.is_unique or set(source) != expected:
        raise ValueError('Các cột đầu vào khác cấu trúc Data Selection.')
    clean = source.copy()
    events, domains = [], []
    for name, (lo, hi, extra, missing) in RULES.items():
        raw = source[name]
        values = pd.to_numeric(raw, errors='coerce')
        bad_text = raw.notna() & values.isna()
        bad = bad_text | invalid_mask(values, lo, hi, [*extra, *missing])
        out_name = RENAME.get(name, name)
        labels = book[name]['codes']

        def event(code, reason, action, mask, changed, label=''):
            events.append({'variable_before': name, 'variable_after': out_name,
                           'raw_code': code, 'reason': reason, 'action': action,
                           'count': int(mask.sum()), 'changed': changed, 'codebook_label': label})

        event('BLANK', 'Ô trống nguồn', 'Giữ NaN', raw.isna(), False, labels.get('BLANK', ''))
        for key, reason in missing.items():
            event(key, reason, 'Chuyển NaN', values.eq(key), True, labels[str(key)])
        for key, value in extra.items():
            event(key, 'Mã trả lời hợp lệ', f'Giữ {key}' if key == value else f'Chuyển {value}',
                  values.eq(key), key != value, labels[str(key)])
        event('Ngoài miền', 'Không hợp lệ theo miền đã xác minh', 'Chuyển NaN', bad, True)
        result = values.mask(bad | values.isin(missing)).replace(extra)
        if name == '_BMI5':
            event('1–9999', 'Hai chữ số thập phân ngầm định', 'Chia 100', result.notna(),
                  True, labels['1 - 9999'])
            result = result.div(100).astype('Float64')
            # Kiểm tra miền 0,01–99,99 và độ phân giải 0,01.
            scaled = result.mul(100)
            after_bad = result.notna() & (~result.between(.01, 99.99) |
                                          scaled.sub(scaled.round()).abs().gt(1e-9))
        else:
            result = result.astype('Int64')
            after_bad = invalid_mask(result, lo, hi, extra.values())
        clean[name] = result
        domains.append({'variable_before': name, 'variable_after': out_name,
                        'invalid_before': int(bad.sum()), 'invalid_after': int(after_bad.sum()),
                        'invalid_values_observed': '; '.join(
                            f'{value} ({count})' for value, count in raw[bad].value_counts().items()),
                        'observed_min_before': values.min(), 'observed_max_before': values.max(),
                        'observed_min_after': result.min(), 'observed_max_after': result.max()})

    seq = clean['SEQNO'].astype('string')
    # Chỉ bóc lớp biểu diễn literal bytes khi nội dung hoàn toàn là chữ số.
    wrapped = seq.str.fullmatch(r"""b(['"])[0-9]+\1""", na=False)
    clean['SEQNO'] = seq.mask(wrapped, seq.str.slice(2, -1))
    clean = clean.rename(columns=RENAME)
    events.append({'variable_before': 'SEQNO', 'variable_after': 'SEQNO',
                   'raw_code': "b'…'", 'reason': 'Biểu diễn literal bytes của mã ký tự',
                   'action': 'Bóc lớp bao, giữ nguyên chữ số', 'count': int(wrapped.sum()),
                   'changed': True, 'codebook_label': book['SEQNO']['fields']['Label']})
    return clean, pd.DataFrame(events), pd.DataFrame(domains)

