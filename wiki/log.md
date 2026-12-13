# AI 操作日志（Operation Log）

> 按时间倒序记录《数字逻辑知识库》的每一次建库、视频入库、修订勘误、出题、自动验算与全站体检。

---

## [2026-12-13] W10 大规模迭代：新增第 3~5 章 3 集 HD 精讲视频 + 42 篇知识库词条 + 102 张 Anki 闪卡 + 交互实验台升级

- **操作类型**：`video-prod` / `ingest` / `export` / `upgrade` / `verify` / `lint`
- **自研可复用视频制作流水线落地（`scripts/video_studio/`）**：
  - 搭建完全对齐第 1~2 章现代工科蓝白视觉模板的 Python 自动化生成引擎（`diagrams.py` + `engine.py` + `ch03/04/05_spec.py` + `build_all.py`），输出 1280×720 HD MP4 + 同步 SRT 字幕 + 精确 `[MM:SS]` 时间戳讲稿，并完成逐帧视觉 QA 复检修复 4 处细节排版。
  - 本周产出 **3 集精讲视频（累计时长 `21:25`，单集均 ≤ 15:00）**：
    - `ch03_组合逻辑电路_全章精讲.mp4`（`05:54`，7.24 MB，覆盖 PPT 24 页 + 教材 3.4 补充）
    - `ch04_常用组合逻辑功能器件_全章精讲.mp4`（`07:51`，9.98 MB，覆盖 PPT 156 页）
    - `ch05_时序逻辑电路_全章精讲.mp4`（`07:40`，9.99 MB，覆盖 PPT 124 页 + 教材 5.7 补充）
- **新增知识库词条（+42 篇，全站正文词条跃升至 91 篇）**：
  - `chapters/`（+3）：`ch03`、`ch04`、`ch05`；同时修正 `AGENTS.md` / `wiki/index.md` 全书 9 章目录映射严格对齐《数字逻辑电路与系统设计（第 3 版）》原版目录；
  - `concepts/`（+9）、`components/`（+6）、`algorithms/`（+5）、`comparisons/`（+6）、`sources/`（+3）；
  - `exam_prep/`：扩充 `formulas.md`、`predictions.md`、`mistake_book.md`（至 24 条雷区），新增 6 篇大题 SOP 模板（共 14 篇）与 4 套含详尽解析自测卷（共 7 套）；
  - 发现并校勘第 3 章 PPT 第 10 页两位比较器 $F_2$ 末项漏印 $\overline{A_0}$ 横杠印刷笔误。
- **考前冲刺成品与交互实验台升级**：
  - 新增 `outputs/cheatsheets/ch03-ch05-考前A4浓缩速记卡.md`、`outputs/mindmaps/ch03-ch05-全章知识思维导图.md`、`outputs/anki/digital-logic-ch01-ch05.csv`（102 张全套闪卡），更新双人分工量化台账；
  - 升级 `docs/index.html` 在线实验台，新增 **74LS138 + 8 选 1 MUX 仿真器**与 **边沿触发器实时波形 + “111” 序列检测器 FSM 单步模拟器**；
  - 扩充 `scripts/verify_examples.py` 自动验算第 3~5 章全部母题（一致电路、三人表决、2 位比较器、74138、4 选 1 降维、8421 BCD 加 6 校正、RS→JK 转换、“111”检测器含无效态自启动、模 4 可逆计数器）。

---

## [2026-12-07] 建库初始化 + 第 1~2 章双人复习视频完整入库 + 交互式实验台与自动化质检上线

- **操作类型**：`init` / `ingest` / `export` / `verify` / `lint`
- **团队分工归档**：
  - 无损归档张增焱主责的第 1 章精讲视频（`09:21`，15 页，`10.5 MB`）至 `raw/videos/ch01_数字逻辑基础_A01-A06精讲.mp4`；
  - 无损归档宋承阳主责的第 2 章精讲视频（`10:33`，26 页，`13.8 MB`）至 `raw/videos/ch02_逻辑门电路_B01-B05精讲.mp4`；
  - 无损归档 11 专题分工与内容稿至 `raw/scripts/数字逻辑第1章第2章视频制作分工与内容稿.md`；
  - 提取两集视频全部 58 个关键场景帧并逐页视觉核对，生成带精确 `[MM:SS]` 时间戳的逐帧笔记 `raw/transcripts/video_ch01_2424811a.md` 与 `raw/transcripts/video_ch02_3fa365b3.md`。
- **知识库沉淀（新建 49 篇成品词条 + 7 套标准模板）**：
  - `chapters/`（2 篇）：`ch01-数字逻辑基础.md`、`ch02-逻辑门电路.md`；
  - `concepts/`（10 篇）：完整覆盖第 1 章数制/编码/逻辑运算/布尔定律/标准形式与第 2 章半导体开关/TTL/CMOS/混合接口；
  - `components/`（6 篇）：三类开关模型、TTL 74 八大系列、OC/TSL 总线、CMOS NAND/NOR/OD、CMOS TG/三态非门（含原 PPT 第 56 页勘误）、ECL/I²L/Bi-CMOS；
  - `algorithms/`（6 篇）：数制分组法、格雷码与补码加法、公式法与门转换、卡诺图与无关项（教材例 1.33）、Q-M 与多输出共享项（教材例 1.35）、扇出计算与混合接口决策；
  - `comparisons/`（8 篇）：BCD/格雷码、正负逻辑、反演/对偶、最小项/最大项、三大化简法、三类开关管、TTL vs CMOS、OC/OD/TSL/TG；
  - `sources/`（3 篇）：两集视频 + 分工脚本全量溯源摘要；
  - `exam_prep/`（14 篇）：公式参数速查手册、热度押题榜、12 条错题雷区剖析、8 篇大题 SOP 模板、3 套自测与综合模拟卷（均含折叠详尽解析）。
- **考前冲刺成品区（`outputs/`，4 类真实交付物）**：
  - A4 浓缩速记卡、Mermaid 全章思维导图、52 张可直接导入的 Anki CSV 闪卡、双人分工量化与交叉复核台账。
- **工程化超越特性**：
  - 构建 `docs/index.html` 在线交互式数字逻辑实验台 + 全站 Wiki 实时搜索阅读器（内置数制/编码转换器、3/4 变量卡诺图交互自动圈组实验台、正负逻辑门真值表模拟器、CMOS/三态门/TTL 扇出与接口诊断器）；
  - 配备 `scripts/verify_examples.py`（自动数学与逻辑验算）、`scripts/lint_wiki.py`（全站断链/孤儿页/Frontmatter 体检）、`scripts/build_docs_manifest.py` 与 `.github/workflows/wiki-lint.yml` CI 工作流。
