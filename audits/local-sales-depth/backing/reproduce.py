"""Reproduce the A13 district/property-type count audit. Python 3.9+, stdlib.

Code MIT. Contains HMLR-derived data under OGL v3.0. See LICENSE.txt.
Missing property-type keys remain missing. Counts are not usable comparables.
"""
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP
import csv
import json

ROOT = Path(__file__).resolve().parent
TYPES = {'D': 'Detached', 'S': 'Semi-detached', 'T': 'Terraced', 'F': 'Flats/maisonettes'}


def percent(numerator, denominator):
    return str((Decimal(numerator) * 100 / Decimal(denominator)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)) if denominator else ''


def write_csv(name, rows):
    with (ROOT / name).open('w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def generate():
    inputs = json.loads((ROOT / 'district-inputs.json').read_text())
    districts = inputs['districts']
    assert len({d['district_label'] for d in districts}) == len(districts)
    for d in districts:
        assert isinstance(d['recorded_sales_all_types'], int) and d['recorded_sales_all_types'] >= 0
        assert all(t in TYPES and isinstance(n, int) and n > 0 for t, n in d['property_type_counts'].items())
        assert sum(d['property_type_counts'].values()) == d['recorded_sales_all_types']
    assert sum(d['recorded_sales_all_types'] for d in districts) == inputs['national_retained_records'] == 61717
    positive = [d for d in districts if d['recorded_sales_all_types'] > 0]
    audit = []
    for d in districts:
        row = {'district_label': d['district_label'], 'period': inputs['period'], 'recorded_sales_all_types': d['recorded_sales_all_types']}
        for t in TYPES:
            count = d['property_type_counts'].get(t)
            row[t + '_count'] = count if count is not None else ''
            row[t + '_field_present'] = count is not None
        count = d['property_type_counts'].get('F')
        row['flat_count_band'] = 'not_present' if count is None else '1_to_19' if count < 20 else '20_plus'
        audit.append(row)
    summary, sensitivity = [], []
    for t, name in TYPES.items():
        values = [d['property_type_counts'][t] for d in positive if t in d['property_type_counts']]
        flagged = sum(1 <= n < 20 for n in values)
        summary.append({'property_type_code': t, 'property_type': name, 'positive_all_type_district_labels': len(positive), 'explicit_positive_type_count_cells': len(values), 'type_key_absent_among_positive_districts': len(positive)-len(values), 'cells_with_1_to_19_records': flagged, 'share_of_explicit_positive_cells_pct': percent(flagged, len(values))})
        for cutoff in [10, 20, 50]:
            flagged_here = sum(1 <= n < cutoff for n in values)
            sensitivity.append({'property_type_code': t, 'exclusive_count_cutoff': cutoff, 'explicit_positive_type_count_cells': len(values), 'positive_cells_below_cutoff': flagged_here, 'share_of_explicit_positive_cells_pct': percent(flagged_here, len(values))})
    examples = [{'district_label': d['district_label'], 'recorded_sales_all_types': d['recorded_sales_all_types'], 'recorded_flat_maisonette_sales': d['property_type_counts']['F']} for d in positive if d['recorded_sales_all_types'] >= 100 and 1 <= d['property_type_counts'].get('F', 0) < 20]
    examples.sort(key=lambda d: (-d['recorded_sales_all_types'], d['district_label']))
    results = {'district_labels_in_export': len(districts), 'positive_all_type_district_labels': len(positive), 'zero_all_type_district_labels': len(districts)-len(positive), 'retained_records_reconciled': sum(d['recorded_sales_all_types'] for d in districts), 'explicit_positive_flat_cells': summary[-1]['explicit_positive_type_count_cells'], 'flat_cells_with_1_to_19_records': summary[-1]['cells_with_1_to_19_records'], 'flat_share_of_explicit_positive_cells_pct': summary[-1]['share_of_explicit_positive_cells_pct'], 'flat_key_absent_among_positive_districts': summary[-1]['type_key_absent_among_positive_districts'], 'district_labels_with_at_least_100_all_type_records_and_1_to_19_flat_records': len(examples), 'summary_rows': 4, 'sensitivity_rows': 12}
    assert results == {'district_labels_in_export':335, 'positive_all_type_district_labels':317, 'zero_all_type_district_labels':18, 'retained_records_reconciled':61717, 'explicit_positive_flat_cells':312, 'flat_cells_with_1_to_19_records':156, 'flat_share_of_explicit_positive_cells_pct':'50.0', 'flat_key_absent_among_positive_districts':5, 'district_labels_with_at_least_100_all_type_records_and_1_to_19_flat_records':122, 'summary_rows':4, 'sensitivity_rows':12}
    assert sum(d['cells_with_1_to_19_records'] for d in summary) == 273
    write_csv('district-count-audit.csv', audit)
    write_csv('property-type-summary.csv', summary)
    write_csv('flag-sensitivity.csv', sensitivity)
    write_csv('thin-flat-examples.csv', examples[:8])
    (ROOT / 'results.json').write_text(json.dumps(results, indent=2)+'\n')
    return results


if __name__ == '__main__':
    print(json.dumps(generate(), indent=2))
