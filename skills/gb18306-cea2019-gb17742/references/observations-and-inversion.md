# Observation, residual, inversion, and Vs30 workflows

Read this reference whenever measured station data enter the workflow.

## Observation contract

Required identity/geometry fields are station ID plus longitude and latitude. Existing
loaders recognize the repository's documented aliases; prefer explicit `Sta_ID`,
`Sta_longi`, and `Sta_lati` in new files.

PGA/PGV selection priority is:

```text
PGA_RotD50 / PGV_RotD50
-> PGA_H / PGV_H
-> EPA_RotD50 / EPV_RotD50
-> EPA_H / EPV_H
```

CEA2019 PSA uses `pSa(T=xx.xx s)_RotD50`, then `pSa(T=xx.xx s)_H`. Never silently
substitute vertical or arbitrarily named components. Use only positive finite values.

Residuals are:

```text
PGA/PGV/PSA: ln(prediction / observation)
Intensity:   prediction - observation
```

## Prediction-observation comparison

```python
from CEA2019_vs_Obs import plot_cea2019_vs_obs

output_path = plot_cea2019_vs_obs(
    data="observations.txt",
    macro_epicenter=(87.45, 28.50),
    Ms=6.8, region="青藏区", strike=187.0,
    params=[-1, -2, 0.3, 1.0, 3.0, 6.0],
    plot_observations=None,
    outpath="CEA2019_vs_obs.png",
)
```

Use `plot_gb18306_vs_obs` for GB18306 with parameters `[-1, -2, "Intensity"]`.
Both functions export a same-stem station TXT unless a custom `table_outpath` is given.
Pass `evaluation_path` when a cross-parameter residual figure is also requested.

`plot_observations="corrected"` activates CB14 reference-site correction;
`plot_observations="raw"` uses original site observations in the figure. Do not use
either string without providing valid Vs30 values or an explicit grid path.

## Fault-constrained macro-epicenter inversion

```python
from CEA2019_epicenter_inversion import invert_epicenter_cea2019

result = invert_epicenter_cea2019(
    data="observations.txt",
    Ms=6.8, Mw=7.0, region="青藏区",
    hypo=(87.45, 28.50, 10.0),
    strike=187.0, dip=49.0, rake=-78.0,
    invert_GMIMs=(-1, -2),
    plot_GMIMs=(-1, -2, 0.3, 1.0, 3.0, 6.0),
    outpath="CEA2019_inversion.txt",
    plot_path="CEA2019_inversion.png",
)
```

Use `invert_epicenter_gb18306` with `mode="pga_pgv"`, `"pga"`, `"pgv"`, or
`"intensity"`. The objective is weighted by the model's original log10 sigma. If an
external `fault_lon_mat`/`fault_lat_mat` is supplied, it overrides the default
Leonard2014 plus rectangular-fault mesh. Otherwise report the L/W scaling assumptions,
`shypo`, `dhypo`, grid spacing, boundary flag, station count, chi2, and reduced chi2.

Prefilter valid stations once relative to the reference geometry. Do not filter anew for
each candidate point because that changes the sample and biases the objective.

## Vs30 correction

Preferred portable input: include a positive `Vs30(m/s)` column in the observation
table. If it is absent, pass an explicit grid:

```python
from Vs30_site_correction import correct_observations_to_reference_vs30

corrected, audit = correct_observations_to_reference_vs30(
    data="observations_with_vs30.txt",
    periods=(-1, -2, 0.3, 1.0),
    reference_vs30=500.0,
)
```

For direct site-corrected inversion, call `invert_epicenter_gb18306_vs30` or
`invert_epicenter_cea2019_vs30`. In both programs:

- Inversion and chi2 always use observations corrected to the requested reference Vs30.
- `plot_observations="corrected"` or `"raw"` changes only plotted observations and
  plotting residuals; it must not change the optimum epicenter or chi2.
- The nonlinear solution first recovers CB14 `A1100` from observed PGA, then uses that
  same `A1100` for PGA, PGV, and PSA factors. Conversion to the reference site divides
  by `Y_actual / Y_reference`.
- Basin correction is off by default because Vs30 alone does not provide measured Z2.5.
- Preserve the audit table containing actual/reference Vs30, PGA driver column, A1100,
  iteration count, factors, and corrected values.

## Residual evaluation

Use `plot_gb18306_residual_evaluation` for PGA/PGV/intensity and
`plot_cea2019_residual_evaluation` for the default 17-parameter PGA/PGV/PSA set. The
combined figure uses half violin, box, and station scatter with N, mean, median,
population standard deviation, and RMS. Keep the companion TXT containing the filters,
statistics, distance, instrument type, observation column, prediction, and residual.
