# GB18306 / CEA2019 椭圆衰减模型应用包

本包用于把 GB18306-2015 和 CEA2019 长短轴椭圆衰减关系应用到单次地震。
核心问题是模型需要宏观震中，而有限断层模型通常给出的是初始破裂点；二者可先
近似为同一点，也可以利用观测记录反演最优宏观震中。

当前发布版本：**v1.0**（2026-08-19）。

## 程序功能与 V1.0 版本更新

“功能”列说明各程序原本负责什么；“版本更新功能”列只说明 V1.0 相比原程序
新增或调整了什么。`[功能]` 表示运行逻辑变化，`[文档]` 表示仅补充说明，
`[Skill]` 表示可独立安装的 Codex skill；算法未变的条目会明确说明。

| 程序 | 功能 | **V1.0 版本更新功能** |
|---|---|---|
| `GB18306_class.py` | GB 18306-2015 基础模型类：按东部区、中部区、新疆区、青藏区及长/短轴，进行宏观烈度、PGA、PGV 的正算与距离反算，并返回中值及 ±1σ 范围。 | 本版本未改动；继续作为 GB18306 各预测、对比和反演程序的底层模型。 |
| `CEA2019_class.py` | CEA2019 基础模型类：从配套 Excel 读取分区、长/短轴及周期系数，支持周期系数插值，以及 PGA、PGV、0.04~6 s PSA 的正算、距离反算和 ±1σ 范围计算。 | 本版本未改动；继续作为 CEA2019 各预测、对比和反演程序的底层模型。 |
| `GB18306_Pre.py` | 以输入震中（可将初始破裂点近似作为宏观震中）、走向、分区和 Ms 构造椭圆衰减场；绘制宏观烈度圈、PGA/PGV 云图及衰减曲线，预测台站 PGA/PGV，并按 GB/T 17742-2020 换算仪器烈度和导出综合表。 | 本版本未改动；保留初始破裂点直接预测入口。 |
| `CEA2019_pre.py` | 以输入震中（可将初始破裂点近似作为宏观震中）、走向、分区和 Ms 构造椭圆衰减场；预测并绘制 PGA、PGV、0~6 s PSA 的云图、长短轴衰减曲线和分区反应谱，同时导出台站多周期预测表。 | 本版本未改动；保留初始破裂点直接预测入口。 |
| `GB18306_vs_Obs.py` | 在指定宏观震中下计算 GB18306 的 PGA、PGV、宏观烈度预测，并与逐台站观测进行对比和残差分析。 | `[功能]` PGA/PGV 改为 RotD50 四级优先；`plot_observations` 支持文件路径、原始 DataFrame 和已修正 DataFrame，`corrected` 自动调用 CB14，`raw` 恢复原始场地观测；第四排增加 N、μ、m、σ、RMS；每次出图自动导出同名逐台站 TXT；可额外输出 PGA、PGV、烈度残差组合评估图和配套 TXT。 |
| `CEA2019_vs_Obs.py` | 在指定宏观震中下计算 CEA2019 的 PGA、PGV、PSA 预测，并与逐台站观测进行对比和残差分析。 | `[功能]` PGA、PGV、PSA 改为 RotD50 优先；`plot_observations` 支持文件路径、原始 DataFrame 和已修正 DataFrame，并自动处理 CB14 场地修正；第四排增加 N、μ、m、σ、RMS；每次出图自动导出同名逐台站 TXT；可额外输出默认 17 参数点残差组合评估图和配套 TXT。 |
| `GB18306_epicenter_inversion.py` | 利用 PGA/PGV 观测、模型 sigma 加权 chi2 和断层投影范围约束，反演 GB18306 最优宏观震中，并在最优位置进行预测—观测残差分析。 | `[功能]` 反演观测列改为 RotD50 四级优先；可在最优宏观震中处输出 PGA、PGV、烈度残差组合评估图。sigma 加权 chi2、断层约束和返回结构未改。 |
| `CEA2019_epicenter_inversion.py` | 利用 PGA、PGV、PSA 中一个或多个参数的观测、模型 sigma 加权 chi2 和断层投影范围约束，联合反演 CEA2019 最优宏观震中，并在最优位置进行残差分析。 | `[功能]` 通过 `CEA2019_vs_Obs.load_obs_data` 继承新的 RotD50 优先级；可在最优宏观震中处输出默认 17 参数点残差组合评估图。多参数 chi2 反演算法未改。 |
| `Vs30_site_correction.py` | 为观测数据提供 Vs30 查询、CB14 场地响应反解及参考场地换算的公共接口。 | `[功能]` 新增中国 Vs30 大文件分块查询、CB14 非线性 A1100 反解、PGA/PGV/PSA 到参考 Vs30 的统一换算和逐台站审计表。 |
| `GB18306_epicenter_inversion_Vs30.py` | GB18306 场地修正版宏观震中反演与残差分析入口。 | `[功能]` 新增程序；反演固定使用修正到 Vs30=500 m/s 的观测，绘图可在 `corrected`/`raw` 间切换。 |
| `CEA2019_epicenter_inversion_Vs30.py` | CEA2019 多参数场地修正版宏观震中联合反演与残差分析入口。 | `[功能]` 新增程序；所有周期共用同一台站 A1100，反演固定使用修正到 Vs30=500 m/s 的观测，绘图开关不改变震中和 chi2。 |
| `CB14_site_correct.py`、`pynga/` | 计算 CB14 场地响应倍率；`pynga/` 提供其内部实现依赖。 | `[功能]` 纳入仓库，使克隆后可直接执行场地修正；应用程序统一调用 `CB14_site_correct.py`，不直接调用 `pynga`。 |
| `ellipse_fields.py` | 两模型共用的解析椭圆前向计算内核，供 Pre、vs_Obs 和 epicenter_inversion 使用。 | `[文档]` 补充构造参数、数组形状、单位和返回顺序；模型算法未改。 |
| `GB17742_class.py` | 按 GB/T 17742-2020 将 PGA、PGV 换算为仪器烈度。 | `[文档]` 补充接口输入单位、返回值和异常说明；换算公式未改。 |
| `Leonard2014_fitted_by_SMD_crust.py` | 依据 SMD 地壳事件修正的 Leonard (2014) 定标关系，由 Mw 估计断层长度、宽度、面积和平均位错。 | `[文档]` 明确函数类型、L/W/A/D 单位及不确定性返回格式；系数未改。 |
| `mesh_single_rectangular_finite_fault.py` | 根据震源位置、走向、倾角和断层长宽生成矩形有限断层网格。 | `[文档]` 说明既有 `dhypo=0.57W` 默认值和地表出露整体下移策略；网格算法未改。 |
| `fault_distance_azimuth_single_multi.py` | 计算台站相对单段或多段有限断层的 Rrup、Rjb、Rx 和方位角。 | `[文档]` 补充入口坐标单位、符号约定和返回结构；距离算法未改。 |
| `stat_violin.py` | 为预测—观测图提供共用的残差统计与半小提琴、箱线、散点绘图。 | `[功能]` 统计框由 N、μ、m 扩展为 N、μ、m、总体标准差 σ 和均方根 RMS；保留注释框自适应，避免新增两行被裁切。 |
| `residual_evaluation.py` | 汇总多个地震动参数的残差分布、距离和仪器类型，并输出综合评估图与逐台站数据。 | `[功能]` 新增程序；使用单一坐标轴绘制左半小提琴、中央箱线、右侧逐台站散点，支持长/短轴等效距和 EI/HN 筛选；散点按距离以 `Spectral_r` 填色，HN 为无边框圆点、EI 为无边框三角形；同步导出统计摘要和逐台站长表 TXT。 |
| `GB18306_Intensity_Compare.py` | 对比 GB18306 宏观烈度衰减结果与由 PGA/PGV 按 GB/T 17742-2020 换算的仪器烈度。 | `[文档]` 补充运行方式和输出文件说明；计算未改。 |
| `tests/test_models.py`、`tests/test_vs30_inversion.py`、`tests/test_release_contracts.py`、`tests/test_stat_violin.py` | 对基础模型、断层工具、观测列选择、场地修正、绘图接口和发布契约执行回归测试。 | `[测试]` 增加 RotD50 四级回退、模型正反算、断层网格、CB14/A1100、Vs30 换算、公共函数签名、`corrected`/`raw` 调用链及第四排 σ/RMS 数值测试。 |
| `skills/gb18306-cea2019-gb17742/` | 可独立安装、可转发的 Codex skill：统一封装 GB18306、CEA2019、GB/T 17742 的正反算、椭圆场、台站预测、观测对比、残差评估、宏观震中反演、四分区对比及可选 Vs30/CB14 场地修正工作流。 | `[Skill]` 新增完整 skill 目录、CEA2019 系数工作簿、CB14/pynga 运行依赖、公开定日示例数据、按需 references、安装说明和一键 smoke test；同时提供可直接下载的 ZIP。 |

## 三条工作流

1. **初始破裂点直接预测**：把初始破裂点当作宏观震中，预测台站地震动参数。
2. **初始破裂点预测与观测对比**：直接计算预测值、观测值和残差，检查模型可靠度。
3. **反演宏观震中后对比**：用带模型 sigma 权重的 chi2 在断层投影范围内反演
   最优宏观震中，再以该位置预测并与观测对比。

GB18306 支持宏观烈度、PGA、PGV；CEA2019 支持 PGA、PGV、0~6 s PSA。
CEA2019 图中如选择 `Intensity`，它是由预测 PGA/PGV 按 GB/T 17742-2020
换算的仪器烈度，不是 CEA2019 自身的衰减参数。

## 程序结构

| 文件 | 作用 |
|---|---|
| `GB18306_class.py` | GB18306 烈度、PGA、PGV 正算和距离反算 |
| `CEA2019_class.py` | CEA2019 Excel 系数读取、PGA/PGV/PSA 正反算 |
| `GB17742_class.py` | PGA/PGV 到仪器烈度的换算 |
| `ellipse_fields.py` | 两模型共用的解析椭圆前向计算内核 |
| `Leonard2014_fitted_by_SMD_crust.py` | SMD 地壳事件修正的 L2014 断层长宽定标率 |
| `mesh_single_rectangular_finite_fault.py` | 根据震源位置、走向、倾角和 L/W 生成矩形断层网格 |
| `fault_distance_azimuth_single_multi.py` | 单/多断层 Rrup、Rjb、Rx 和方位角计算 |
| `GB18306_Pre.py` | GB18306 基于初始破裂点预测、绘图和表格 |
| `CEA2019_pre.py` | CEA2019 基于初始破裂点预测、绘图和表格 |
| `GB18306_vs_Obs.py` | GB18306 指定宏观震中的预测—观测残差分析 |
| `CEA2019_vs_Obs.py` | CEA2019 指定宏观震中的预测—观测残差分析 |
| `GB18306_epicenter_inversion.py` | GB18306 最优宏观震中反演，以及指定宏观震中的预测—观测残差分析 |
| `CEA2019_epicenter_inversion.py` | CEA2019 多参数联合宏观震中反演，以及指定宏观震中的预测—观测残差分析 |
| `GB18306_epicenter_inversion_Vs30.py` | 观测经 CB14 统一到 Vs30=500 m/s 后的 GB18306 宏观震中反演与残差分析 |
| `CEA2019_epicenter_inversion_Vs30.py` | 观测经 CB14 统一到 Vs30=500 m/s 后的 CEA2019 多参数联合宏观震中反演与残差分析 |
| `Vs30_site_correction.py` | 中国 Vs30 分块查询、CB14 非线性反解及参考场地换算共用模块 |
| `CB14_site_correct.py` | 用户成熟的 CB14 场地响应倍率接口；应用层统一通过本文件调用 |
| `stat_violin.py` | 预测—观测残差分布共用的半小提琴、箱线和散点绘图模块 |
| `residual_evaluation.py` | 跨参数残差半小提琴—箱线—距离着色散点单子图组合图与配套TXT模块 |
| `tests/` | 模型、反演、断层工具、观测优先级和 Vs30 修正回归测试 |
| `skills/gb18306-cea2019-gb17742/` | GB18306、CEA2019、GB/T 17742 综合 Codex skill；包含运行代码、系数、示例、文档和自检脚本 |

Pre、vs_Obs 和 epicenter_inversion 均通过 `ellipse_fields.py` 使用同一解析场，
避免不同应用之间出现近场采样或插值差异。

## 观测列选择

PGA/PGV 使用以下优先级，只接受规范的 `RotD50` 列名：

```text
PGA_RotD50 / PGV_RotD50
→ PGA_H / PGV_H
→ EPA_RotD50 / EPV_RotD50
→ EPA_H / EPV_H
```

CEA2019 的 PSA 优先使用 `pSa(T=xx.xx s)_RotD50`，再回退
`pSa(T=xx.xx s)_H`。
联合反演只使用所有选定参数均为正有限值的台站；单参数反演不会因为其他参数缺测
而删除台站。

残差统一定义为：

```text
PGA/PGV/PSA: ln(预测值 / 观测值)
烈度:        预测值 - 观测值
```

反演目标使用模型原始 `log10 sigma` 归一化的 chi2。返回结果同时包含
`chi2`、`reduced_chi2`、自由度、有效台站数、实际观测列、优化器状态和边界标记。

## 基本调用

### 1. GB18306 初始破裂点预测

```python
from GB18306_Pre import export_all_table

table = export_all_table(
    lon=87.45, lat=28.50, strike=187, region="青藏区", Ms=6.8,
    sta_lon=[87.6, 88.0], sta_lat=[28.7, 29.0],
    output_file="GB18306_prediction.txt",
)
```

### 2. 使用初始破裂点直接做预测—观测对比

```python
from CEA2019_vs_Obs import plot_cea2019_vs_obs

plot_cea2019_vs_obs(
    data="20250107_China_Dingri_total_info_Bandpass_0.05_20Hz.txt",
    macro_epicenter=(87.45, 28.50),
    Ms=6.8, region="青藏区", strike=187,
    params=[-1, -2, 0.3, 1, 3, 6],
    plot_observations="corrected",  # 文件路径会自动查询Vs30并修正到500 m/s
    outpath="CEA2019_initial_vs_obs.png",
)
```

上述调用会同时生成 `CEA2019_initial_vs_obs.png` 和
`CEA2019_initial_vs_obs.txt`。TXT采用UTF-8 BOM、制表符分隔，逐台站保存观测、
预测、长轴距、短轴距和残差，可用
`pandas.read_csv("CEA2019_initial_vs_obs.txt", sep="\t")` 直接读取。需要自定义
表格路径时传入 `table_outpath="自定义路径.txt"`。GB18306接口行为相同。
``data``既可以传文件路径，也可以直接传原始或已修正的DataFrame。需要覆盖
默认Vs30路径或参考场地时，可传
`site_correction_kwargs={"vs30_path": "...", "reference_vs30": 500}`。

### 跨参数残差单子图组合评估图

`CEA2019_vs_Obs.py` 默认按以下顺序评估17个参数点：

```text
PGA, PGV, PSA(0.10s), PSA(0.15s), PSA(0.20s), PSA(0.25s),
PSA(0.30s), PSA(0.40s), PSA(0.50s), PSA(0.75s), PSA(1.00s),
PSA(1.50s), PSA(2.00s), PSA(3.00s), PSA(4.00s), PSA(5.00s), PSA(6.00s)
```

GB18306没有PSA，默认只评估PGA、PGV和宏观烈度三个参数，不会伪造PSA结果。
PGA/PGV残差定义为`ln(预测/观测)`，烈度残差定义为`预测烈度-观测烈度`。
整张评估图只有一个
坐标轴；每个参数位置同时绘制左半小提琴、中央箱线和右侧逐台站抖动散点。
小提琴和箱线使用固定纯色；散点按所选长轴/短轴等效椭圆距离使用`Spectral_r`
映射，强震仪HN为无轮廓圆点，烈度计EI为无轮廓三角形。每个参数上方明确
标注中位数`m`、平均值`μ`、总体标准差`σ`和`RMS`；样本量`N`只在图的
副标题中给出，不在数据区重复标注。

```python
from CEA2019_vs_Obs import plot_cea2019_residual_evaluation

result = plot_cea2019_residual_evaluation(
    data="20250107_China_Dingri_total_info_Bandpass_0.05_20Hz.txt",
    macro_epicenter=(87.5597, 28.8978),
    Ms=6.8, region="青藏", strike=187,
    distance_range=(None, 200),  # <200 km；(200, None)表示>=200 km
    station_type="all",         # all/EI/HN，或全部/烈度台/强震仪
    axis="长轴",
    plot_observations="corrected",
    outpath="CEA2019_residual_evaluation.png",
)
```

该调用同时生成同名TXT，包含筛选条件、颜色/符号定义、各参数的N、均值、
中位数、总体标准差、RMS和四分位数，以及所有绘图台站的观测值、预测值、
残差、距离、仪器类型和实际采用的观测列。综合图接口也可以直接传
`evaluation_path="...png"`；反演接口同样支持该参数，并用最优宏观震中评估。
CEA2019默认使用20 cm × 12 cm，纵轴以0为中心对称，并把观测到的最大绝对
残差向上取到0.5的整数倍（例如2.1取±2.5）；GB18306默认按三个参数自动
确定图宽。需要固定版面时可传
`evaluation_figsize_cm=(宽cm, 高cm)`手动覆盖。

### 3. 反演宏观震中并自动绘制残差图

```python
from CEA2019_epicenter_inversion import invert_epicenter_cea2019

result = invert_epicenter_cea2019(
    data="20250107_China_Dingri_total_info_Bandpass_0.05_20Hz.txt",
    Ms=6.8, Mw=7.0, region="青藏区",
    hypo=(87.45, 28.50, 10.0),
    strike=187, dip=49, rake=-78,
    invert_GMIMs=(-1, -2),
    plot_GMIMs=(-1, -2, 0.3, 1, 3, 6),
    outpath="CEA2019_inversion_stats.txt",
    plot_path="CEA2019_inversion_vs_obs.png",
)
print(result["epicenter"], result["reduced_chi2"])
```

若不提供外部 `fault_lon_mat/fault_lat_mat`，反演会直接调用同目录内的 L14 修正
定标率和矩形有限断层网格模块。默认 `shypo=0`、`dhypo=0.57W`；若断层顶部
高于地表，当前网格模块会整体下移断层并同步调整返回的震源深度。

### 4. 将实际台站观测统一到 Vs30=500 m/s 后反演

两个带 `_Vs30` 后缀的程序默认读取：
`D:\Ubuntu_share\0.Simulate_plat\Database\8.Vs30_data\China_area_Vs30.csv`。
大型 CSV 按台站包围盒分块筛选，不会一次性载入内存。场地修正只调用项目内
成熟的 `CB14_site_correct.py`，不直接调用底层 `pynga`。程序先通过该接口由
实际场地观测 PGA 反解 A1100（Vs30=1100 m/s 参考岩石 PGA），再用同一个
A1100 计算实际场地相对 Vs30=500 m/s 的 PGA、PGV 和 PSA 修正倍率：

```text
A1100 = PGA_observed / F_PGA(Vs30_actual / 1100, A1100)
F_T = CB14_site_correct(Vs30_actual / 500, A1100, period=T)
Y_Vs30=500(T) = Y_observed(T) / F_T
```

其中 `T=-1` 直接读取 PGA 倍率，`T=-2` 直接读取 PGV 倍率，正周期读取对应
PSA 倍率；不存在 PGA 与 PGV 之间的周期插值。

默认不启用盆地项，因为当前输入只有 Vs30、没有台站实测 Z2.5。**震中反演、
chi2 目标函数和导出的反演表始终使用修正到 500 m/s 的观测值**。绘图由
`plot_observations` 单独控制：

- `"corrected"`（默认）：图中的实测点、残差和残差分布均使用 Vs30=500 m/s
  的观测值，与经验模型及反演目标完全一致；
- `"raw"`：只把图中的实测点和绘图残差恢复为台站原始场地观测，用于直观看
  场地修正的影响；不会重新反演，也不会改变最优宏观震中、chi2 或导出表。

两种模式都会在图题中明确标注。原始值、修正系数、反解的 A1100、迭代次数和
修正值同时写入导出统计表，便于逐台站复核。

```python
from CEA2019_epicenter_inversion_Vs30 import invert_epicenter_cea2019_vs30

result = invert_epicenter_cea2019_vs30(
    data="20250107_China_Dingri_total_info_Bandpass_0.05_20Hz.txt",
    Ms=6.8, Mw=7.0, region="青藏区",
    hypo=(87.45, 28.50, 10.0),
    strike=187, dip=49, rake=-78,
    invert_GMIMs=(-1, -2),
    plot_GMIMs=(-1, -2, 0.3, 1, 3, 6),
    plot_observations="corrected",  # 默认；改成 "raw" 仅切换图中观测值
    outpath="CEA2019_inversion_Vs30_500.txt",
    plot_path="CEA2019_inversion_Vs30_500.png",
)
```

GB18306 的用法相同：

```python
from GB18306_epicenter_inversion_Vs30 import invert_epicenter_gb18306_vs30

result = invert_epicenter_gb18306_vs30(
    data="20250107_China_Dingri_total_info_Bandpass_0.05_20Hz.txt",
    Ms=6.8, Mw=7.0, region="青藏区",
    hypo=(87.45, 28.50, 10.0),
    strike=187, dip=49, rake=-78,
    mode="pga_pgv",
    plot_GMIMs=(-1, -2, "Intensity"),
    plot_observations="raw",  # 仅图中使用原始场地观测
    plot_path="GB18306_inversion_raw_observations.png",
)
```

## Codex Skill：安装与分享

仓库已提供完整 skill 目录：
[`skills/gb18306-cea2019-gb17742/`](skills/gb18306-cea2019-gb17742/)，
也可直接下载
[`gb18306-cea2019-gb17742-skill.zip`](skills/gb18306-cea2019-gb17742-skill.zip)。

### 使用 `$skill-installer` 从 GitHub 安装

```powershell
python "$env:USERPROFILE\.codex\skills\.system\skill-installer\scripts\install-skill-from-github.py" `
  --repo Wangshuai022/GB18306-CEA2019-GB17742 `
  --path skills/gb18306-cea2019-gb17742
```

也可以直接告诉 Codex：

```text
使用 $skill-installer 从
https://github.com/Wangshuai022/GB18306-CEA2019-GB17742/tree/main/skills/gb18306-cea2019-gb17742
安装 skill。
```

安装完成后开启新任务，并通过 `$gb18306-cea2019-gb17742` 调用：

```text
Use $gb18306-cea2019-gb17742 to calculate CEA2019 PGA, PGV and PSA station predictions.
```

首次使用或复制到新机器后，可在选定的 Python 环境中执行：

```powershell
python "$env:USERPROFILE\.codex\skills\gb18306-cea2019-gb17742\scripts\smoke_test.py"
```

skill 已包含运行代码、CEA2019 Excel 系数、CB14/pynga 和公开定日示例数据。
约 1.4 GB 的中国 Vs30 网格未打包；场地修正时可在观测表提供有效的
`Vs30(m/s)`，或显式传入自己的 `vs30_path`。

## 环境与测试

当前回归环境：`D:\Software\Miniconda\envs\python310\python.exe`，Python 3.10。

```powershell
D:\Software\Miniconda\envs\python310\python.exe -m pip install -r requirements.txt
D:\Software\Miniconda\envs\python310\python.exe -m unittest discover -s tests -v
```

测试覆盖两模型正反算闭合、共享椭圆场的一致性、正确系数、RotD50/H/EPA/EPV
回退优先级、Vs30 修正与绘图开关、缺测参数和 GB/T 17742 调用方式。
