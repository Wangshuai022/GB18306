# Direct prediction and regional-comparison workflows

Read this reference for maps, tables, response spectra, or CEA2019 four-region analysis.
All examples assume the skill's `scripts/` directory is already on `sys.path`.

## GB18306 direct prediction

Use `GB18306_Pre.py` when an initial rupture point is explicitly approximated as the
macro epicenter, or when a known macro epicenter is provided.

```python
from GB18306_Pre import export_all_table, plot_gb18306_all

common = dict(lon=87.45, lat=28.50, strike=187.0,
              region="青藏区", Ms=6.8)

table = export_all_table(
    **common,
    sta_lon=[87.60, 88.00], sta_lat=[28.70, 29.00],
    sta_id=["S01", "S02"],
    output_file="GB18306_station_prediction.txt",
)

fig, axes = plot_gb18306_all(
    **common,
    intensities=[4.5, 5.5, 6.5, 7.5, 8.5, 9.5],
    extent=400,
    output_file="GB18306_all.png",
)
```

The table contains epicentral distance, the equivalent long/short axes for intensity,
PGA and PGV, predicted PGA/PGV, direct GB18306 macro-intensity, and GB17742
instrumental intensity. Keep the two intensity columns distinct.

## CEA2019 direct prediction

```python
from CEA2019_pre import export_period_table, plot_period_fields

periods = [-1, -2, 0.3, 1.0, 3.0, 6.0]
table = export_period_table(
    lon=87.45, lat=28.50, strike=187.0,
    region="青藏区", Ms=6.8, periods=periods,
    sta_lon=[87.60, 88.00], sta_lat=[28.70, 29.00],
    sta_id=["S01", "S02"],
    output_file="CEA2019_station_prediction.txt",
)

fig, axes = plot_period_fields(
    lon=87.45, lat=28.50, strike=187.0,
    region="青藏区", Ms=6.8, periods=periods,
    extent=400, output_file="CEA2019_fields.png",
)
```

## CEA2019 response spectra and regional comparisons

`CEA2019_pre.py` includes four-region comparisons for `东部强震区`, `中强地震区`,
`新疆区`, and `青藏区`, with both long and short axes. Default parameters are PGA,
PGV, PSA(0.3 s), PSA(1 s), and PSA(3 s).

```python
from CEA2019_pre import (
    plot_response_spectra,
    plot_regional_attenuation_vs_distance_grid,
    plot_regional_attenuation_vs_distance_difference,
    plot_regional_scaling_vs_magnitude_grid,
    plot_regional_scaling_vs_magnitude_difference,
)

plot_response_spectra(
    regions=["东部区", "中部区", "新疆区", "青藏区"],
    Ms=6.5, R=30.0, axes=["长轴", "短轴"],
    periods=(0.04, 6.0), output_file="CEA2019_response_spectra.png",
)

plot_regional_attenuation_vs_distance_grid(
    Ms=6.5, distance_range=(1.0, 200.0),
    output_file="CEA2019_regional_distance",
)
plot_regional_attenuation_vs_distance_difference(
    period=-1, Ms=6.5, baseline_region="青藏区",
    output_file="CEA2019_PGA_distance_difference",
)
plot_regional_scaling_vs_magnitude_grid(
    R=30.0, magnitude_range=(4.5, 7.5),
    output_file="CEA2019_regional_magnitude",
)
plot_regional_scaling_vs_magnitude_difference(
    period=1.0, R=30.0, baseline_region="青藏区",
    output_file="CEA2019_PSA1s_magnitude_difference",
)
```

Regional functions write PNG, SVG, and pointwise CSV. Differences are
`ln(Y_region / Y_baseline)`; the baseline curve must be exactly zero. A difference in
absolute PSA is not automatically a spectral-shape difference. For shape claims,
normalize the spectrum, for example with `Sa(T)/PGA`, before comparing regions.

## Output checks

- Confirm the requested station IDs and periods are present in the table.
- Check that distances are km, PGA/PSA are gal, and PGV is cm/s.
- Verify out-of-domain stations or periods are represented as `NaN`, not fabricated.
- Inspect map orientation: strike is the long-axis azimuth clockwise from north.
- Inspect each final PNG and retain its CSV/TXT companion for reproducibility.
