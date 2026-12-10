"""Summarize football ticket availability from authorized CSV snapshots."""
import argparse
import csv
from collections import defaultdict
from pathlib import Path


def summarize(path):
    groups = defaultdict(lambda: [0, 0, 0.0])
    seen = set()
    with open(path, newline='', encoding='utf-8-sig') as source:
        for row in csv.DictReader(source):
            stand, block = row['stand'].strip(), row['block'].strip()
            if not stand or not block or (stand, block) in seen:
                raise ValueError('Missing or duplicate stand/block')
            seen.add((stand, block))
            capacity, available = int(row['commercial_capacity']), int(row['available'])
            price = float(row['price_eur'])
            if capacity < 0 or not 0 <= available <= capacity or not 0 <= price < float('inf'):
                raise ValueError(f'Invalid values for {stand}/{block}')
            g = groups[stand]
            g[0] += capacity
            g[1] += available
            g[2] += available * price
    output = []
    for stand, (capacity, available, weighted) in sorted(groups.items()):
        output.append({'stand': stand, 'commercial_capacity': capacity, 'available': available,
                       'not_available': capacity - available,
                       'unavailable_pct': round(100 * (capacity - available) / capacity, 2) if capacity else '',
                       'mean_available_price_eur': round(weighted / available, 2) if available else ''})
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    parser.add_argument('-o', '--output', type=Path, default=Path('summary.csv'))
    args = parser.parse_args()
    result = summarize(args.input)
    fields = ['stand', 'commercial_capacity', 'available', 'not_available', 'unavailable_pct', 'mean_available_price_eur']
    with args.output.open('w', newline='', encoding='utf-8') as dest:
        writer = csv.DictWriter(dest, fieldnames=fields)
        writer.writeheader()
        writer.writerows(result)
    print(f'{len(result)} stands summarized in {args.output}')


if __name__ == '__main__':
    main()
