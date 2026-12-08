# Weather Observation Analytics | METAR / SPECI

A reproducible Python workflow for exploring aviation weather observations, focusing on surface wind and gusts. It illustrates how to turn normalized observation records into interpretable summaries for weather-sensitive mobility.

**Status:** educational data-analysis starter. The included CSV is **synthetic**, not real METAR/SPECI. The repository does not claim published research findings.

## Question

How can analysts check the quality and coverage of weather observations, then summarize wind patterns by station and month?

## Features

- Read an already normalized CSV with UTC timestamps, station identifiers, wind speed, and gusts.
- Detect missing required columns, invalid timestamps and negative wind speeds.
- Retain missing gusts as missing values (not zero).
- Produce station-level counts, average and 95th-percentile wind speeds, and maximum reported gust.
- Export monthly observed wind summaries and a PNG chart.

## Quick start

```bash
python -m pip install -r requirements.txt
python analyze_metar.py data/example_synthetic.csv --output outputs
```

Generated files in `outputs/`: `station_summary.csv`, `monthly_wind.csv`, `monthly_wind.png`.

## Input schema

| Column | Description |
| --- | --- |
| `timestamp` | UTC date-time, ISO 8601 |
| `station` | Station identifier |
| `wind_speed_kt` | Reported wind speed (knots) |
| `gust_kt` | Gust speed (knots) or missing |

The script operates on a **normalized CSV**; it does **not** decode raw ICAO METAR messages.

## Analytical limitations

METAR/SPECI observations may occur at irregular intervals, so observation-level averages are **not time-weighted climatology**. Gusts are conditionally reported, and missing gusts should not be interpreted as zero. Station provenance, observation coverage and quality controls are necessary before applying results operationally.

## Next steps

Connect provenance-verified observations with station metadata, a validated METAR/SPECI parser, sampling-completeness checks and clearly defined operational research questions.

**Skills demonstrated:** Python, pandas, data quality, time-series summaries, statistical indicators, data visualization.

**Author:** Mírian Kelly Miranda Drago
