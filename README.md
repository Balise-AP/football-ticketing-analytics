# Football Ticketing Analytics

An early-stage, dependency-free Python tool for exploring football ticket availability snapshots. It groups blocks by stand and calculates commercial capacity, available and unavailable inventory, the unavailable share, and the availability-weighted mean ticket price.

## Quick start

Requires Python 3.9 or newer. From the project directory:

```sh
python analytics.py data/example.csv -o summary.csv
python -m unittest discover -s tests
```

The included example is entirely synthetic and does not describe any real club or stadium.

## Input format

One CSV row per block, for a single snapshot. Columns: `stand`, `block`, `commercial_capacity`, `available`, `price_eur`. Include only inventory in the intended commercial scope. `price_eur` should represent the price of available seats in that block; split differently priced inventory into uniquely identified sub-blocks if needed.

## Interpretation

Unavailable inventory is not necessarily sold: it can include reserved or blocked seats. The unavailable share is not verified attendance, and the price is not the average price paid. Actual attendance and sales require independently verified data. Do not mix snapshots or count excluded inventory as sold.

## Roadmap

- Compare dated snapshots and calculate inventory changes.
- Support multiple pricing categories per block.
- Add charts, a simple dashboard and additional data-quality tests.

## Responsible use

Use data you have permission to publish or process. Do not include personal data, credentials, internal club information, or confidential exports. This tool does not collect data from ticketing websites and is not affiliated with any football club.

## Status and contributions

Initial prototype; no adoption or usage statistics are claimed. Feedback, bug reports and improvements are welcome. Released under the MIT license.
