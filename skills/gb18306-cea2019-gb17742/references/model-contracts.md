# Model contracts and API map

Read this reference for base formulas, units, supported inputs, or when choosing a module.

## Model boundaries

| Standard/model | Supported output | Primary module |
|---|---|---|
| GB 18306-2015 | Macro-intensity, PGA, PGV; forward calculation and distance inversion | `GB18306_class.py` |
| CEA2019 | PGA, PGV, PSA from 0.04 to 6 s; forward calculation and distance inversion | `CEA2019_class.py` plus the bundled coefficient workbook |
| GB/T 17742-2020 | Instrumental intensity converted from PGA and PGV | `GB17742_class.py` |

GB/T 17742 is a conversion standard, not an attenuation model. CEA2019 `Intensity`
plots call the GB17742 conversion on predicted PGA/PGV.

## Units and names

- Magnitude input: surface-wave magnitude `Ms`; fault-scaling inversion also accepts
  moment magnitude `Mw`.
- PGA and PSA: gal (`cm/s²`). PGV: `cm/s`. Distance: km. Depth: km. Vs30: `m/s`.
- Coordinates: WGS84 longitude/latitude in degrees.
- Strike: clockwise from north; `0°` north, `90°` east. Axes are `长轴` and `短轴`.
- GB18306 regions: `东部区`, `中部区`, `新疆区`, `青藏区`.
- CEA2019 application functions accept names with or without `区`; regional comparison
  aliases include `东部强震区` and `中强地震区`.

## Base interfaces

```python
from GB18306_class import (
    GB18306_2015_IntensityCal,
    GB18306_2015_PGA_PGV_GMMs,
)

intensity = GB18306_2015_IntensityCal()
i = intensity.calculate(M=7.0, R=50.0, region="青藏区", axis_type="长轴")
r_i = intensity.invert_R(intensity=i["mean"], M=7.0,
                         region="青藏区", axis_type="长轴")

gmm = GB18306_2015_PGA_PGV_GMMs()
(pga, pga_lo, pga_hi), (pgv, pgv_lo, pgv_hi) = \
    gmm.calculate(7.0, 50.0, "青藏区", "长轴")
r_pga = gmm.invert_R_from_aE(pga, 7.0, "青藏区", "长轴")
```

```python
from CEA2019_class import CEA2019

cea = CEA2019(region="青藏", axis="长轴")
y, lo, hi = cea.calculate(T=0.3, magnitude=7.0, R=50.0)
r, r_lo, r_hi = cea.invert_R(T=0.3, magnitude=7.0, Y=y)
```

CEA2019 period sentinels are `-1=PGA`, `-2=PGV`, and positive seconds for PSA.
`CEA2019_pre.py` additionally treats `0` as PGA and interpolates between PGA at 0 s and
PSA at 0.04 s. Do not extrapolate beyond 6 s; application functions return/skip `NaN`
there, while the base class clamps to a boundary coefficient and therefore should not be
used alone for an out-of-range request.

```python
from GB17742_class import GB17742_2020_Cal_instrument_intensity as Cal

i_scalar = Cal.cal_Intensity(PGA0=100.0, PGV0=10.0)
i_array = Cal.cal_Intensity_matrix([100.0, 200.0], [10.0, 20.0])
i_pgv = Cal.cal_Intensity_matrix_PGV([10.0, 20.0])
```

Inputs to GB17742 must be positive and already expressed in gal and cm/s. Outputs are
limited to intensity 1--12 and rounded to one decimal place.

## File map

| Module | Responsibility |
|---|---|
| `ellipse_fields.py` | Shared analytic long/short-axis field and station prediction |
| `GB18306_Pre.py`, `CEA2019_pre.py` | Direct prediction, fields, curves, station tables |
| `GB18306_vs_Obs.py`, `CEA2019_vs_Obs.py` | Prediction-observation comparison and residual output |
| `GB18306_epicenter_inversion.py`, `CEA2019_epicenter_inversion.py` | Fault-constrained macro-epicenter inversion |
| `*_epicenter_inversion_Vs30.py`, `Vs30_site_correction.py` | CB14 reference-site correction and inversion |
| `residual_evaluation.py`, `stat_violin.py` | Cross-parameter residual summaries and plots |
| `Leonard2014_fitted_by_SMD_crust.py`, `mesh_single_rectangular_finite_fault.py` | Default fault dimensions and candidate mesh |
| `fault_distance_azimuth_single_multi.py` | Rrup/Rjb/Rx and azimuth utilities |
