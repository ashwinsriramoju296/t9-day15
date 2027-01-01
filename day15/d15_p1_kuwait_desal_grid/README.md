# Day 15 Piece 1 - Kuwait Desalination & Grid Observability Watch

Country: Kuwait. Currency: KWD (pricing below).

## 3-Industry Fusion (locked list, 3 domains)
- 58. Water / Desalination (Bio, Medical, Water)
- 9. Energy Storage / Transmission (Energy & Extractives)
- 46. Observability / Security (AI, Digital, Frontier)

## Live Readings (taken 2027-01-01, day 15 labelled 2027-01-02)
| Reading | Value | Unit | Source URL | Timestamp |
|---|---|---|---|---|
| Air temperature, Kuwait City | 16.9 | degC | https://api.open-meteo.com/v1/forecast?latitude=29.3759&longitude=47.9774&current=temperature_2m,wind_speed_10m&timezone=UTC | 2027-01-01T09:00Z |
| Wind speed, Kuwait City | 13.3 | km/h | (same Open-Meteo URL) | 2027-01-01T09:00Z |
| Access to electricity | 100 | % | https://api.worldbank.org/v2/country/KWT/indicator/EG.ELC.ACCS.ZS?format=json&date=2024 | 2024 (fetched 2027-01-01) |

## What it does
Reads temperature, wind and grid access. Scores desalination + grid stress (0-100).
Returns an observability action: NORMAL / WATCH / ALERT.

## Run
    cd day15/d15_p1_kuwait_desal_grid
    python3 core.py
    python3 test_core.py

## Pricing (KWD)
- Buyer: desalination plant operations lead, Kuwait.
- Channel: direct sales + LinkedIn.
- Price: KWD 1,500 setup + KWD 250 per month.
- Includes: stress scoring, 3 live feeds, alert rules, monthly report.
