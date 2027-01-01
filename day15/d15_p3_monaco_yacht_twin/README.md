# Day 15 Piece 3 - Monaco Yacht Inventory Twin

Country: Monaco. Currency: EUR (pricing below).

## 3-Industry Fusion (locked list, 2 domains)
- 11. Yacht / Car-Yacht Dealing (Marine, Luxury, Travel)
- 44. Spatial Digital Twins (AI, Digital, Frontier)
- 54. Growth / Revenue Analytics (AI, Digital, Frontier)

## Live Readings (taken 2027-01-01, day 15 labelled 2027-01-02)
| Reading | Value | Unit | Source URL | Timestamp |
|---|---|---|---|---|
| Air temperature, Monaco | 10.4 | degC | https://api.open-meteo.com/v1/forecast?latitude=43.7384&longitude=7.4246&current=temperature_2m,wind_speed_10m&timezone=UTC | 2027-01-01T09:00Z |
| Wind speed, Monaco | 16.6 | km/h | (same Open-Meteo URL) | 2027-01-01T09:00Z |
| EUR/USD rate | 1.0585 | USD per EUR | https://api.frankfurter.dev/v1/latest?base=EUR&symbols=USD | 2026-12-31 (fetched 2027-01-01) |

## What it does
Reads weather and FX. Returns a charter window (GO / MARGINAL / NO-GO),
a twin occupancy index (0-100) and USD revenue forecasts from EUR tickets.

## Run
    cd day15/d15_p3_monaco_yacht_twin
    python3 core.py
    python3 test_core.py

## Pricing (EUR)
- Buyer: yacht brokerage operations manager, Monaco.
- Channel: direct sales + LinkedIn.
- Price: EUR 4,000 setup + EUR 400 per month.
- Includes: charter window, twin occupancy index, USD/EUR revenue forecast, monthly report.
