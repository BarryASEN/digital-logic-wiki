# Digital Logic Wiki（数字逻辑结构化知识库与交互实验台）

> 一个基于 **LLM-Wiki（只读原材料库 → AI 维护百科与题库 → 考前多端导出 + 交互式在线实验台）** 范式构建的《数字逻辑》实验室共享知识库与期末备考系统。  
> **主线教材**：《数字逻辑电路与系统设计（第 3 版）》（内置课堂 PPT 差异对照、勘误记录与阎石《数电》跨教材章节映射）  
> **维护小组**：张增焱（第 1 章主责 / 第 2 章交叉复核）& 宋承阳（第 2 章主责 / 第 1 章交叉复核）

---

## 核心超越亮点

- **全量高密度词条，零空壳目录**：第 1~2 章即沉淀 **49 篇**强关联结构化词条（章节主干、原理百科、器件模型、化简算法、高频对比、资料溯源、8 篇压轴大题 SOP、**12 条真实错题剖析**与 **3 套完整含解析自测卷**），支持 GitHub / Obsidian / VS Code 无缝双向跳转。
- **考前实战成品开箱即用**：[`outputs/`](outputs/README.md) 完整落地 **A4 浓缩速记卡**、**全章 Mermaid 思维导图**、**52 张 Anki 闪卡 CSV** 以及 **双人量化分工与交叉复核台账**。
- **自带交互式数字逻辑实验台 + 在线 Wiki 门户（[`docs/index.html`](docs/index.html)）**：纯前端零构建依赖（双击即可离线运行，开启 GitHub Pages 秒变在线课程网站），内置：
  1. **数制与编码实时转换器**（含小数按权展开、8421/5421/2421/余 3 码、格雷码、奇偶校验）；
  2. **3/4 变量卡诺图交互式自动圈组实验台**（点击切换 `0 / 1 / ×` 无关项，实时求解最简与或式与彩色圈组，一键载入教材例 1.33）；
  3. **基本/复合逻辑门与正负逻辑切换模拟器**（点击电平开关实时联动真值表与门输出）；
  4. **CMOS 反相器 / 三态门 / TTL 扇出与混合接口诊断器**；
  5. **全站 49 篇 Wiki 词条在线检索与阅读器**。
- **自动化数学验算与全站断链 CI 质检**：内置 [`scripts/verify_examples.py`](scripts/verify_examples.py) 用程序自动复算全部进制、补码、格雷码、卡诺图、多输出共享、三极管饱和与 TTL 扇出母题，配合 [`scripts/lint_wiki.py`](scripts/lint_wiki.py) 与 GitHub Actions 确保 **0 算术错误、0 断链、0 孤儿页**。
- **全链路可溯源与勘误透明**：两集 ≤15 分钟精讲视频均配有逐帧 `[MM:SS]` 时间戳讲稿，并显式区分教材补充（`2.2 / 2.4 / 2.5.6`）与原 PPT 印刷勘误（第 2 章 PPT 第 56 页 CMOS 三态非门 $\overline{A}$ 横杠校勘）。

---

## 快速导航

| 入口分类 | 直达链接 | 说明 |
| --- | --- | --- |
| **全局导航与台账** | [wiki/index.md](wiki/index.md) | 8 章总路线图 + 全部 49 篇词条索引 |
| **AI 维护手册** | [AGENTS.md](AGENTS.md) | 唯一规则真源（兼容 `CLAUDE.md`） |
| **公式与参数速查** | [wiki/exam_prep/formulas.md](wiki/exam_prep/formulas.md) | 定律、编码表、TTL/CMOS 全参数速查 |
| **高频押题与错题** | [predictions.md](wiki/exam_prep/predictions.md) / [mistake_book.md](wiki/exam_prep/mistake_book.md) | 热度押题榜 + 12 条失分雷区剖析 |
| **实战自测卷** | [第 1 章](wiki/exam_prep/quizzes/quiz-ch01-数字逻辑基础自测卷.md) / [第 2 章](wiki/exam_prep/quizzes/quiz-ch02-逻辑门电路自测卷.md) / [综合卷](wiki/exam_prep/quizzes/quiz-ch01-ch02-综合模拟卷.md) | 含折叠参考答案与逐题解析 |
| **考前冲刺成品** | [A4 速记卡](outputs/cheatsheets/ch01-ch02-考前A4浓缩速记卡.md) / [思维导图](outputs/mindmaps/ch01-ch02-全章知识思维导图.md) / [Anki 闪卡](outputs/anki/digital-logic-ch01-ch02.csv) | 打印、导图、刷卡一站式配齐 |
| **视频资产与分工台账** | [video_links.md](raw/videos/video_links.md) / [分工与复核台账](outputs/video_production/双人分工量化与交叉复核台账.md) | 量化时长、主责/互审记录、知识产权声明 |
| **交互式网页实验台** | [docs/index.html](docs/index.html) | 离线双击打开或经 GitHub Pages 在线访问 |

---

## 当前章节覆盖与视频交付进度

| 主线章节 | 主责 / 互审 | 配套精讲视频（≤15 min） | 状态 | 章节主干入口 |
| --- | :---: | :---: | :---: | --- |
| **第 1 章** 数字逻辑基础 | 张增焱 / 宋承阳 | `09:21`（15 页，覆盖 PPT 113 页） | 🟢 **已完成** | [ch01-数字逻辑基础.md](wiki/chapters/ch01-数字逻辑基础.md) |
| **第 2 章** 逻辑门电路 | 宋承阳 / 张增焱 | `10:33`（26 页，覆盖 PPT 67 页+教材补充） | 🟢 **已完成** | [ch02-逻辑门电路.md](wiki/chapters/ch02-逻辑门电路.md) |
| **第 3 章** 组合逻辑电路 | 组队协同 | 规划中 | ⚪ 待补充 | — |
| **第 4~8 章** 触发器 / 时序 / 脉冲 / PLD / AD-DA | 组队协同 | 规划中 | ⚪ 待补充 | — |

### 8 篇高频压轴大题解题模板

1. [数制与常用编码综合转换模板](wiki/exam_prep/problem_patterns/数制与常用编码综合转换模板.md)
2. [补码有符号数加减与溢出检验模板](wiki/exam_prep/problem_patterns/补码有符号数加减与溢出检验模板.md)
3. [逻辑代数化简证明与对偶反演模板](wiki/exam_prep/problem_patterns/逻辑代数化简证明与对偶反演模板.md)
4. [真值表与最小项最大项标准式互转模板](wiki/exam_prep/problem_patterns/真值表与最小项最大项标准式互转模板.md)
5. [卡诺图含无关项化简与纯与非门实现模板](wiki/exam_prep/problem_patterns/卡诺图含无关项化简与纯与非门实现模板.md)
6. [Q-M 列表法与多输出共享项化简模板](wiki/exam_prep/problem_patterns/qm列表法与多输出共享项化简模板.md)
7. [半导体开关状态与三极管非门验算模板](wiki/exam_prep/problem_patterns/半导体开关状态与三极管非门验算模板.md)
8. [TTL 扇出计算与 TTL-CMOS 接口设计模板](wiki/exam_prep/problem_patterns/ttl扇出计算与ttl-cmos接口设计模板.md)

---

## 仓库目录结构

```text
digital-logic-wiki/
├── README.md                  # 仓库门面与快速入口
├── AGENTS.md / CLAUDE.md      # AI 维护工作手册（唯一规则真源）
├── .github/workflows/         # GitHub Actions 自动数学验算与断链质检
├── raw/                       # 只读原材料区（视频、分工稿、带时间戳逐帧讲稿）
├── wiki/                      # 49 篇结构化知识成品区 + 7 套模板 + 索引与日志
│   ├── chapters/              # 章节知识主干与 Mermaid 地图
│   ├── concepts/              # 核心概念与电路原理百科
│   ├── components/            # 器件模型与门电路百科
│   ├── algorithms/            # 手算转换、卡诺图/Q-M 化简与接口流程
│   ├── comparisons/           # 高频对比辨析
│   ├── sources/               # 资料溯源摘要与勘误台账
│   └── exam_prep/             # 公式手册、押题榜、错题本、8 大题模板、3 套自测卷
├── outputs/                   # 考前 A4 速记卡、思维导图、52 张 Anki CSV、团队量化台账
├── docs/                      # 交互式数字逻辑实验台 + 在线 Wiki 阅读器（GitHub Pages）
└── scripts/                   # 自动数学验算、断链质检、前端索引构建脚本
```

---

## 本地维护与自动化校验

```bash
# 1. 自动验算全库进制、补码、卡诺图、多输出、三极管与扇出母题
python scripts/verify_examples.py

# 2. 同步刷新交互网页的全站 Wiki 索引
python scripts/build_docs_manifest.py

# 3. 执行全站断链、孤儿页与 Frontmatter 规范体检
python scripts/lint_wiki.py
```

> **知识产权与内部流转说明**：本知识库及配套视频为实验室数字逻辑小组原创整理成果，引用教材与课件均保留出处，原则上仅限实验室内部集团学习与交流使用。
