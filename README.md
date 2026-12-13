# Digital Logic Wiki（数字逻辑结构化知识库与交互实验台）

> 一个基于 **LLM-Wiki（只读原材料库 → AI 维护百科与题库 → 考前多端导出 + 交互式在线实验台）** 范式构建的《数字逻辑》实验室共享知识库与期末备考系统。  
> **主线教材**：《数字逻辑电路与系统设计（第 3 版）》（覆盖第 1 ~ 5 章全部 484 页课堂 PPT + 教材补充 + 3 处真实校勘，内置阎石《数电》跨教材映射）  
> **在线知识库与交互实验台**：https://barryasen.github.io/digital-logic-wiki/  
> **维护小组**：张增焱、宋承阳

---

## 核心超越亮点

- **91 篇高密度结构化词条，零空壳目录**：第 1 ~ 5 章全覆盖（5 章主干 + 19 概念 + 12 器件 + 11 算法 + 14 对比 + 6 资料溯源 + **14 篇压轴大题 SOP** + **24 条真实错题剖析** + **7 套完整含解析自测卷**），支持 GitHub / Obsidian / VS Code 无缝双向跳转。
- **5 集 ≤15 分钟精讲视频 + 可复用 AI 视频制作流水线**：累计 `41:19`（含 `scripts/video_studio/` 完整开源绘图/Edge-TTS/SRT/FFmpeg 流水线），所有视频均配精确 `[MM:SS]` 时间戳讲稿与逐帧核检。
- **考前实战成品开箱即用**：[`outputs/`](outputs/README.md) 完整落地 **2 套 A4 浓缩速记卡**、**2 套全章 Mermaid 思维导图**、**102 张 Anki 闪卡 CSV** 以及 **双人量化分工与交叉复核台账**。
- **自带交互式数字逻辑实验台 + 在线 Wiki 门户（[`docs/index.html`](docs/index.html)）**：纯前端零构建依赖（离线双击 & GitHub Pages 双兼容），内置 **8 大交互模块**：
  1. **全站 91 篇 Wiki 词条在线检索与阅读器**；
  2. **3/4 变量卡诺图交互式自动圈组实验台**（精确 Q-M 求解，一键载入例 1.33 / 第 3 章竞争冒险）；
  3. **数制与 BCD / 格雷码实时转换器**；
  4. **基本/复合逻辑门与正负逻辑切换模拟器**；
  5. **TTL / CMOS 反相器 SVG 导通演示 + 三态总线防冲突模拟器 + 扇出与混合接口诊断器**；
  6. **【新增】MSI 组合器件实验室（74LS138 3-8 译码器 + 74LS151 8 选 1 MUX + 8421 BCD 加 6 校正演示）**；
  7. **【新增】时序逻辑实验室（边沿 D/JK/T 触发器单步时钟与实时波形 + “111” 序列检测器 FSM 含无效态自启动单步仿真）**；
  8. **Anki 网页刷卡（102 张全考点闪卡，支持按第 1~5 章与易错雷区筛选）**！
- **自动化数学验算与全站断链 CI 质检**：[`scripts/verify_examples.py`](scripts/verify_examples.py) 用程序自动验算第 1~5 章全部数制、卡诺图、MSI、BCD 加法、触发器转换与 FSM 自启动母题，配合 [`scripts/lint_wiki.py`](scripts/lint_wiki.py) 与 GitHub Actions 确保 **0 算术错误、0 断链、0 孤儿页**。

---

## 快速导航

| 入口分类 | 直达链接 | 说明 |
| --- | --- | --- |
| **全局导航与台账** | [wiki/index.md](wiki/index.md) | 全书 9 章路线图 + 全部 91 篇词条索引 |
| **在线交互实验台** | https://barryasen.github.io/digital-logic-wiki/ | 浏览器直达：查词条、画卡诺图、仿真 74138/FSM、刷 102 张闪卡 |
| **AI 维护手册** | [AGENTS.md](AGENTS.md) | 唯一规则真源（兼容 `CLAUDE.md`） |
| **公式与参数速查** | [wiki/exam_prep/formulas.md](wiki/exam_prep/formulas.md) | 第 1~5 章定律、编码、TTL/CMOS、MSI 与触发器全表 |
| **高频押题与错题** | [predictions.md](wiki/exam_prep/predictions.md) / [mistake_book.md](wiki/exam_prep/mistake_book.md) | 热度押题榜 + 24 条失分雷区剖析 |
| **7 套实战自测卷** | [Ch1](wiki/exam_prep/quizzes/quiz-ch01-数字逻辑基础自测卷.md) / [Ch2](wiki/exam_prep/quizzes/quiz-ch02-逻辑门电路自测卷.md) / [1-2综合](wiki/exam_prep/quizzes/quiz-ch01-ch02-综合模拟卷.md) / [Ch3](wiki/exam_prep/quizzes/quiz-ch03-组合逻辑电路自测卷.md) / [Ch4](wiki/exam_prep/quizzes/quiz-ch04-常用组合逻辑功能器件自测卷.md) / [Ch5](wiki/exam_prep/quizzes/quiz-ch05-时序逻辑电路自测卷.md) / [3-5综合](wiki/exam_prep/quizzes/quiz-ch03-ch05-综合模拟卷.md) | 均配折叠参考答案与逐题解析 |
| **考前冲刺成品** | [1-2章A4卡](outputs/cheatsheets/ch01-ch02-考前A4浓缩速记卡.md) / [3-5章A4卡](outputs/cheatsheets/ch03-ch05-考前A4浓缩速记卡.md) / [102张Anki闪卡](outputs/anki/digital-logic-ch01-ch05.csv) | 打印、导图、刷卡一站式配齐 |
| **视频资产与分工台账** | [video_links.md](raw/videos/video_links.md) / [分工与复核台账](outputs/video_production/双人分工量化与交叉复核台账.md) | 5 集量化时长、3 处勘误与可复用视频引擎 |

---

## 当前章节覆盖与视频交付进度（5 / 9 章已完成）

| 主线章节（第 3 版） | 主责 / 互审 | 配套精讲视频（≤15 min） | 状态 | 章节主干入口 |
| --- | :---: | :---: | :---: | --- |
| **第 1 章** 数字逻辑基础 | 张增焱 / 宋承阳 | `09:21`（覆盖 PPT 113 页） | 🟢 **已完成** | [ch01-数字逻辑基础.md](wiki/chapters/ch01-数字逻辑基础.md) |
| **第 2 章** 逻辑门电路 | 宋承阳 / 张增焱 | `10:33`（覆盖 PPT 67 页 + 教材补充） | 🟢 **已完成** | [ch02-逻辑门电路.md](wiki/chapters/ch02-逻辑门电路.md) |
| **第 3 章** 组合逻辑电路 | 张增焱 / 宋承阳 | `05:54` HD（覆盖 PPT 24 页 + 教材 3.4） | 🟢 **已完成** | [ch03-组合逻辑电路.md](wiki/chapters/ch03-组合逻辑电路.md) |
| **第 4 章** 常用组合逻辑功能器件 | 张增焱 / 宋承阳 | `07:51` HD（覆盖 PPT 156 页） | 🟢 **已完成** | [ch04-常用组合逻辑功能器件.md](wiki/chapters/ch04-常用组合逻辑功能器件.md) |
| **第 5 章** 时序逻辑电路 | 宋承阳 / 张增焱 | `07:40` HD（覆盖 PPT 124 页 + 教材 5.7） | 🟢 **已完成** | [ch05-时序逻辑电路.md](wiki/chapters/ch05-时序逻辑电路.md) |
| **第 6 章** 常用时序逻辑功能器件 | 组队协同 | 下阶段规划（74290/74160/74163/74194） | ⚪ 待补充 | — |
| **第 7~9 章** 存储器与 PLD / 脉冲 / AD-DA | 组队协同 | 规划中 | ⚪ 待补充 | — |

---

## 本地维护与自动化校验

```bash
# 1. 自动验算全库第 1~5 章全部母题（数制/卡诺图/MSI/BCD/触发器/FSM自启动）
python scripts/verify_examples.py

# 2. 同步刷新交互网页的全站 Wiki 与 102 张闪卡索引
python scripts/build_docs_manifest.py

# 3. 执行全站断链、孤儿页与 Frontmatter 规范体检
python scripts/lint_wiki.py

# 4. 一键重渲染第 3~5 章 HD 精讲视频、SRT 字幕与时间戳讲稿
python scripts/video_studio/build_all.py
```

> **知识产权与内部流转说明**：本知识库及配套视频为实验室数字逻辑小组原创整理成果，引用教材与课件均保留出处，原则上仅限实验室内部集团学习与交流使用。
