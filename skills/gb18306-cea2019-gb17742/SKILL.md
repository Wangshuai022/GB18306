---
name: gb18306-cea2019-gb17742
description: Apply the bundled GB 18306-2015 and CEA2019 long/short-axis elliptical attenuation models and GB/T 17742-2020 instrumental-intensity conversion. Use for forward or inverse model calculations, intensity/PGA/PGV/PSA maps, station tables, regional comparisons, observation residuals, macro-epicenter inversion, or optional Vs30 correction; also match the common typo GB11742.
metadata:
  short-description: Chinese elliptical attenuation and intensity toolkit
---

# GB18306 / CEA2019 / GB17742 toolkit

Use the bundled runtime in `scripts/` to deliver reproducible calculations, figures, and
tables without depending on the original developer's repository path. The CEA2019 Excel
coefficient workbook and CB14/pynga runtime are included.

## Route the request

Choose the narrowest workflow that answers the request:

- Base forward/inverse formulas or instrumental intensity: read
  [references/model-contracts.md](references/model-contracts.md).
- Initial-point prediction, maps, station tables, response spectra, or CEA2019 regional
  comparisons: read [references/workflows.md](references/workflows.md).
- Observation comparison, residual evaluation, macro-epicenter inversion, or Vs30
  correction: read
  [references/observations-and-inversion.md](references/observations-and-inversion.md).

Do not load every reference when only one mode is relevant.

## Select the code copy

- For ordinary calculations, use the self-contained files in this skill's `scripts/`
  directory.
- If the user asks to change or review a repository that already contains these modules,
  inspect that checkout and its diff first. Use its code for repository work; do not
  overwrite it with the bundled snapshot.
- Do not edit the installed skill when the user only asks for a calculation or a project
  code change. Copy the needed runtime into the target project only when a standalone
  deliverable is requested.

Add the skill's `scripts/` directory to `sys.path` before imports, or run a driver script
with that directory on `PYTHONPATH`. Keep the bundled modules and
`GB长短轴衰减关系系数--区划2019.xlsx` together because imports and coefficient lookup are
directory-relative.

## Preserve the scientific contracts

- Distinguish an initial rupture point from a macro epicenter. Direct prediction may use
  the former as an explicit approximation; observation inversion estimates the latter.
- Keep the three standards separate: GB18306 supplies intensity/PGA/PGV attenuation,
  CEA2019 supplies PGA/PGV/PSA attenuation, and GB/T 17742 converts PGA/PGV to
  instrumental intensity. Never describe GB17742 intensity as a CEA2019 parameter.
- Preserve units, region/axis names, period sentinels, observation-column priorities,
  and residual definitions in the relevant references. Do not change coefficients or
  silently convert units.
- GB18306 and CEA2019 application programs share `ellipse_fields.py`; do not replace the
  analytic field with a separate interpolation implementation for station prediction.
- Align station data by station ID/coordinates, not file order. Reject non-finite or
  non-positive observations before logarithmic residuals or chi-square evaluation.
- Keep GB18306 and CEA2019 outputs separate unless the user explicitly requests a
  comparison.

## Environment and external data

Inspect the active Python environment before execution. The tested dependencies are in
`scripts/requirements.txt`; do not install or alter an environment without permission.

The 1.4 GB China Vs30 grid is intentionally not bundled. A Vs30 workflow can run without
it when the observation table already contains valid `Vs30(m/s)`. Otherwise require an
explicit `vs30_path`; never assume the original developer's `D:\...` path exists on a
recipient's machine.

The public Dingri observation sample is bundled as
`assets/sample_dingri_observations.txt` for examples and integration checks.
For redistribution or source auditing, read
[references/provenance.md](references/provenance.md).
Human installation steps are in [INSTALL.md](INSTALL.md).

## Validate and deliver

Run `python scripts/smoke_test.py` in the intended environment before first use or after
copying the skill. For numerical work, also run a targeted calculation with the user's
inputs. For figures, inspect the saved image; for tables, reopen the CSV/TXT and verify
station count, units, finite values, and output paths.

Report the model, region, axis, Ms/Mw, period set, epicenter assumption, site condition,
units, residual convention, and generated file paths. State explicitly when no Vs30
correction was applied or when the initial rupture point was used as the macro epicenter.
