# Day 15 Piece 2 - Bahrain Coastal Vision Watch

Country: Bahrain. Currency: BHD (pricing below).

## 3-Industry Fusion (locked list, 3 domains)
- 10. Marine / Cruise (Marine, Luxury, Travel)
- 34. Earth Observation / GIS (Aerospace, Defence, Space)
- 47. Computer Vision (AI, Digital, Frontier)

## Live Readings (taken 2027-01-01, day 15 labelled 2027-01-02)
| Reading | Value | Unit | Source URL | Timestamp |
|---|---|---|---|---|
| Wave height, Bahrain coast | 0.62 | m | https://marine-api.open-meteo.com/v1/marine?latitude=26.0667&longitude=50.5577&current=wave_height,sea_surface_temperature&timezone=UTC | 2027-01-01T09:00Z |
| Sea surface temperature | 18.4 | degC | (same Open-Meteo Marine URL) | 2027-01-01T09:00Z |

## What it does
Reads wave height and sea temperature. Scores optical computer-vision confidence
for coastal monitoring and returns SURVEY / REDUCED / HOLD.

## Run
    cd day15/d15_p2_bahrain_coastal_vision
    python3 core.py
    python3 test_core.py

## Pricing (BHD)
- Buyer: port and coastal security operations lead, Bahrain.
- Channel: direct sales + LinkedIn.
- Price: BHD 1,200 setup + BHD 200 per month.
- Includes: vision confidence score, 2 live marine feeds, thermal flag, monthly report.
