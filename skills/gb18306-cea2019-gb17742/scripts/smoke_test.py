"""Portable smoke checks for the bundled GB18306/CEA2019/GB17742 runtime."""

from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))


def _close(actual: float, expected: float, *, rtol: float = 1e-8) -> None:
    if not math.isclose(float(actual), float(expected), rel_tol=rtol, abs_tol=1e-8):
        raise AssertionError(f"round-trip mismatch: {actual} != {expected}")


def main() -> None:
    coefficient_file = HERE / "GB长短轴衰减关系系数--区划2019.xlsx"
    if not coefficient_file.is_file():
        raise FileNotFoundError(f"missing CEA2019 coefficient workbook: {coefficient_file}")

    from CEA2019_class import CEA2019
    from CEA2019_pre import regional_attenuation_vs_distance_data
    from GB17742_class import GB17742_2020_Cal_instrument_intensity as Intensity
    from GB18306_class import (
        GB18306_2015_IntensityCal,
        GB18306_2015_PGA_PGV_GMMs,
    )
    from Vs30_site_correction import solve_cb14_a1100

    gb_i = GB18306_2015_IntensityCal()
    i_result = gb_i.calculate(6.8, 50.0, "青藏区", "长轴")
    i_inverse = gb_i.invert_R(i_result["mean"], 6.8, "青藏区", "长轴")
    _close(i_inverse["mean"], 50.0)

    gb_gmm = GB18306_2015_PGA_PGV_GMMs()
    (pga, _, _), (pgv, _, _) = gb_gmm.calculate(6.8, 50.0, "青藏区", "长轴")
    _close(gb_gmm.invert_R_from_aE(pga, 6.8, "青藏区", "长轴")[0], 50.0)
    _close(gb_gmm.invert_R_from_vE(pgv, 6.8, "青藏区", "长轴")[0], 50.0)

    cea = CEA2019(region="青藏", axis="长轴")
    psa, _, _ = cea.calculate(T=0.3, magnitude=6.8, R=50.0)
    _close(cea.invert_R(T=0.3, magnitude=6.8, Y=psa)[0], 50.0)

    instrumental_i = Intensity.cal_Intensity(pga, pgv)
    if not 1.0 <= instrumental_i <= 12.0:
        raise AssertionError(f"GB17742 intensity outside [1, 12]: {instrumental_i}")

    comparison = regional_attenuation_vs_distance_data(
        Ms=6.5,
        periods=(-1,),
        regions=("新疆区", "青藏区"),
        axes=("长轴",),
        distance_range=(1.0, 20.0),
        n=5,
        baseline_region="青藏区",
    )
    baseline = comparison.loc[
        comparison["region_core"] == "青藏", "ln_ratio_to_baseline"
    ].to_numpy(float)
    if not np.array_equal(baseline, np.zeros_like(baseline)):
        raise AssertionError("CEA2019 baseline regional difference is not exactly zero")

    a1100, iterations, factors = solve_cb14_a1100(100.0, 450.0)
    if not (math.isfinite(a1100) and a1100 > 0 and iterations > 0 and not factors.empty):
        raise AssertionError("CB14 A1100 smoke check failed")

    print("PASS: GB18306, CEA2019, GB17742, regional comparison, and CB14 checks")


if __name__ == "__main__":
    main()
