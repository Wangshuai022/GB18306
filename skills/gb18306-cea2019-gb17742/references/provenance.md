# Snapshot provenance

- Skill snapshot date: 2026-08-23.
- Upstream repository: `https://github.com/Wangshuai022/GB18306-CEA2019-GB17742`.
- Repository base commit: `51b50c8c89481a92f9990bbf09c0da55de9873d8`.
- The bundled `CEA2019_pre.py` additionally contains the current local four-region
  distance/magnitude comparison functions and their exact-zero Qingzang baseline logic.
- The CEA2019 coefficient workbook, CB14 adapter, pynga runtime, and the public Dingri
  observation example are included so recipients do not depend on the original machine's
  repository layout.
- The China Vs30 grid is not redistributed because it is approximately 1.4 GB; recipients
  must provide a `Vs30(m/s)` observation column or an explicit grid path.

The packaged source remains plain Python so recipients can inspect coefficients, formulas,
units, and plotting behavior. Before redistributing modified code, update this note and run
both `scripts/smoke_test.py` and the relevant project regression tests.
