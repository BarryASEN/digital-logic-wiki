# 数字逻辑知识库 · 全局导航地图（Index）

> **课程主线**：《数字逻辑电路与系统设计（第 3 版）》（融合课堂 PPT、小组自制复习视频与教材补充知识点）  
> **维护团队**：张增焱（第 1 章主责 / 第 2 章互审）、宋承阳（第 2 章主责 / 第 1 章互审）  
> **规则手册**：[AGENTS.md](../AGENTS.md) | **操作日志**：[log.md](log.md) | **在线交互实验台**：[`docs/index.html`](../docs/index.html)

---

## 1. 全书 8 章覆盖进度与跨教材映射

| 本库主线章节 | 章节主干页 | 对应阎石《数电》参考 | 现有原始资料 | 入库状态 |
| --- | --- | --- | --- | :---: |
| **第 1 章** 数字逻辑基础 | [第 1 章：数字逻辑基础](chapters/ch01-数字逻辑基础.md) | 第 1 章 数制码制 + 第 2 章 逻辑代数 | 精讲视频 1 集（09:21，15 页，覆盖 PPT 全部 113 页）+ 6 专题完整内容稿 | 🟢 **已完整入库** |
| **第 2 章** 逻辑门电路 | [第 2 章：逻辑门电路](chapters/ch02-逻辑门电路.md) | 第 3 章 门电路 | 精讲视频 1 集（10:33，26 页，覆盖 PPT 全部 67 页 + 教材 2.2/2.4/2.5.6 补充）+ 5 专题完整内容稿 | 🟢 **已完整入库** |
| **第 3 章** 组合逻辑电路 | 规划中 (`ch03`) | 第 4 章 组合逻辑电路 | 待补充 | ⚪ 待入库 |
| **第 4 章** 触发器 | 规划中 (`ch04`) | 第 5 章 半导体存储电路 | 待补充 | ⚪ 待入库 |
| **第 5 章** 时序逻辑电路 | 规划中 (`ch05`) | 第 6 章 时序逻辑电路 | 待补充 | ⚪ 待入库 |
| **第 6 章** 脉冲波形产生与整形 | 规划中 (`ch06`) | 第 10 章 脉冲波形 | 待补充 | ⚪ 待入库 |
| **第 7 章** 存储器与可编程逻辑器件 | 规划中 (`ch07`) | 第 7~8 章 存储器与 PLD | 待补充 | ⚪ 待入库 |
| **第 8 章** DAC 与 ADC 转换 | 规划中 (`ch08`) | 第 11 章 数/模与模/数转换 | 待补充 | ⚪ 待入库 |

---

## 2. 原始资料台账（`raw/` Inventory — 100% 已消化入库 ✅）

| 章节 | 原始文件路径 | 规格 / 时长 | 主责 / 互审 | 状态 | 对应摘要页 |
| :---: | --- | --- | :---: | :---: | --- |
| 第 1 章 | `raw/videos/ch01_数字逻辑基础_A01-A06精讲.mp4` + `raw/transcripts/video_ch01_2424811a.md` | `09:21` / 15 页精讲 / 10.5 MB | 张增焱 / 宋承阳 | ✅ 已入库 | [src-video-ch01](sources/src-video-ch01-数字逻辑基础全章精讲.md) |
| 第 2 章 | `raw/videos/ch02_逻辑门电路_B01-B05精讲.mp4` + `raw/transcripts/video_ch02_3fa365b3.md` | `10:33` / 26 页精讲 / 13.8 MB | 宋承阳 / 张增焱 | ✅ 已入库 | [src-video-ch02](sources/src-video-ch02-逻辑门电路全章精讲.md) |
| 第 1~2 章 | `raw/scripts/数字逻辑第1章第2章视频制作分工与内容稿.md` | 757 行 / 55.3 KB（11 专题脚本与分镜） | 双人协同 | ✅ 已入库 | [src-script-ch01-ch02](sources/src-script-ch01-ch02-视频制作分工与内容稿.md) |

- 完整视频资产登记表见 [`raw/videos/video_links.md`](../raw/videos/video_links.md)。

---

## 3. 知识库词条总览（共 49 篇高质量成品词条，零断链、零空壳）

### 3.1 章节主干（`wiki/chapters/`，2 篇）
- [第 1 章：数字逻辑基础](chapters/ch01-数字逻辑基础.md)
- [第 2 章：逻辑门电路](chapters/ch02-逻辑门电路.md)

### 3.2 核心概念与电路原理百科（`wiki/concepts/`，10 篇）
- `[ch01]` [数制与按权展开](concepts/数制与按权展开.md)
- `[ch01]` [常用编码：BCD 码、格雷码、奇偶校验与 ASCII](concepts/常用编码-bcd-格雷码与校验码.md)
- `[ch01]` [基本与复合逻辑运算及正负逻辑](concepts/基本与复合逻辑运算及正负逻辑.md)
- `[ch01]` [逻辑代数基本定律与三条规则](concepts/逻辑代数基本定律与三条规则.md)
- `[ch01]` [逻辑函数标准形式与真值表互转](concepts/逻辑函数标准形式与真值表互转.md)
- `[ch02]` [半导体开关特性与分立元件门电路](concepts/半导体开关特性与分立元件门电路.md)
- `[ch02]` [TTL 与非门工作原理与电压传输特性](concepts/ttl与非门工作原理与电压传输特性.md)
- `[ch02]` [TTL 静态输入输出特性与动态特性](concepts/ttl静态输入输出特性与动态特性.md)
- `[ch02]` [CMOS 反相器工作原理与静动态特性](concepts/cmos反相器工作原理与静动态特性.md)
- `[ch02]` [其他 MOS、Bi-CMOS 与 TTL-CMOS 接口设计](concepts/其他mos-bicmos与ttl-cmos接口设计.md)

### 3.3 器件模型与门电路百科（`wiki/components/`，6 篇）
- `[ch02]` [二极管、三极管与 MOS 管开关模型](components/二极管三极管与mos管开关模型.md)
- `[ch02]` [TTL 标准与非门与 74 系列器件](components/ttl标准与非门与74系列器件.md)
- `[ch02]` [OC 门与三态门（TSL）总线应用](components/oc门与三态门tsl总线应用.md)
- `[ch02]` [CMOS 与非门、或非门与 OD 门](components/cmos与非门或非门与od门.md)
- `[ch02]` [CMOS 传输门（TG）与三态非门（含 PPT 第 56 页勘误）](components/cmos传输门与三态非门.md)
- `[ch02]` [ECL、I²L 与 Bi-CMOS 拓展器件](components/ecl-i2l与bicmos拓展器件.md)

### 3.4 手算流程与工程化简算法（`wiki/algorithms/`，6 篇）
- `[ch01]` [数制转换与二进制八十六进制分组法](algorithms/数制转换与二进制八十六进制分组法.md)
- `[ch01]` [二进制与格雷码互转及补码加减运算](algorithms/二进制格雷码互转与补码加减运算.md)
- `[ch01]` [逻辑函数公式化简法与门电路形式转换](algorithms/逻辑函数公式化简法与门电路形式转换.md)
- `[ch01]` [卡诺图化简法与无关项处理](algorithms/卡诺图化简法与无关项处理.md)
- `[ch01]` [奎恩-麦克拉斯基（Q-M）列表法与多输出函数化简](algorithms/奎恩麦克拉斯基qm列表法与多输出化简.md)
- `[ch02]` [TTL 扇出系数计算与混合接口匹配流程](algorithms/ttl扇出系数计算与混合接口匹配流程.md)

### 3.5 高频对比辨析（`wiki/comparisons/`，8 篇）
- `[ch01]` [常用 BCD 码与格雷码全面对比](comparisons/常用bcd码与格雷码全面对比.md)
- `[ch01]` [正逻辑 vs 负逻辑对比](comparisons/正逻辑-vs-负逻辑对比.md)
- `[ch01]` [反演规则 vs 对偶规则对比](comparisons/反演规则-vs-对偶规则对比.md)
- `[ch01]` [最小项 vs 最大项对比](comparisons/最小项-vs-最大项对比.md)
- `[ch01]` [公式法 vs 卡诺图 vs Q-M 列表法对比](comparisons/公式法-vs-卡诺图-vs-qm列表法对比.md)
- `[ch02]` [二极管 vs 三极管 vs MOS 管开关特性对比](comparisons/二极管-vs-三极管-vs-mos管开关特性对比.md)
- `[ch02]` [TTL vs CMOS 全面对比](comparisons/ttl-vs-cmos全面对比.md)
- `[ch02]` [OC 门 vs OD 门 vs 三态门 vs 传输门对比](comparisons/oc门-vs-od门-vs-三态门-vs-传输门对比.md)

### 3.6 单篇资料溯源摘要（`wiki/sources/`，3 篇）
- `[ch01]` [第 1 章《数字逻辑基础》全章精讲视频摘要](sources/src-video-ch01-数字逻辑基础全章精讲.md)
- `[ch02]` [第 2 章《逻辑门电路》全章精讲视频摘要](sources/src-video-ch02-逻辑门电路全章精讲.md)
- `[ch01-02]` [第 1、2 章视频制作分工与内容稿摘要](sources/src-script-ch01-ch02-视频制作分工与内容稿.md)

---

## 4. 专属备考区（`wiki/exam_prep/`，14 篇全部充实）

- [全书核心公式、编码表与关键参数速查手册](exam_prep/formulas.md)
- [期末高频考点热度榜与押题清单](exam_prep/predictions.md)
- [高频错题本与十大雷区剖析（已收录 12 条）](exam_prep/mistake_book.md)
- **8 篇高频压轴大题解题模板（`wiki/exam_prep/problem_patterns/`）**：
  - `[ch01]` [数制与常用编码综合转换模板](exam_prep/problem_patterns/数制与常用编码综合转换模板.md)
  - `[ch01]` [补码有符号数加减与溢出检验模板](exam_prep/problem_patterns/补码有符号数加减与溢出检验模板.md)
  - `[ch01]` [逻辑代数化简证明与对偶反演模板](exam_prep/problem_patterns/逻辑代数化简证明与对偶反演模板.md)
  - `[ch01]` [真值表与最小项最大项标准式互转模板](exam_prep/problem_patterns/真值表与最小项最大项标准式互转模板.md)
  - `[ch01]` [卡诺图含无关项化简与纯与非门实现模板](exam_prep/problem_patterns/卡诺图含无关项化简与纯与非门实现模板.md)
  - `[ch01]` [Q-M 列表法与多输出共享项化简模板](exam_prep/problem_patterns/qm列表法与多输出共享项化简模板.md)
  - `[ch02]` [半导体开关状态与三极管非门验算模板](exam_prep/problem_patterns/半导体开关状态与三极管非门验算模板.md)
  - `[ch02]` [TTL 扇出计算与 TTL-CMOS 接口设计模板](exam_prep/problem_patterns/ttl扇出计算与ttl-cmos接口设计模板.md)
- **3 套实战自测卷（`wiki/exam_prep/quizzes/`，均含折叠参考答案与解析）**：
  - `[ch01]` [第 1 章《数字逻辑基础》自测卷](exam_prep/quizzes/quiz-ch01-数字逻辑基础自测卷.md)
  - `[ch02]` [第 2 章《逻辑门电路》自测卷](exam_prep/quizzes/quiz-ch02-逻辑门电路自测卷.md)
  - `[ch01-02]` [第 1 ~ 2 章阶段综合模拟卷](exam_prep/quizzes/quiz-ch01-ch02-综合模拟卷.md)

---

## 5. 考前冲刺成品区（`outputs/`，4 类实战交付物）

- **A4 浓缩速记卡**：[`outputs/cheatsheets/ch01-ch02-考前A4浓缩速记卡.md`](../outputs/cheatsheets/ch01-ch02-考前A4浓缩速记卡.md)
- **全章知识思维导图**：[`outputs/mindmaps/ch01-ch02-全章知识思维导图.md`](../outputs/mindmaps/ch01-ch02-全章知识思维导图.md)
- **Anki 记忆闪卡（52 张 CSV）**：[`outputs/anki/digital-logic-ch01-ch02.csv`](../outputs/anki/digital-logic-ch01-ch02.csv)
- **团队分工量化与交叉复核台账**：[`outputs/video_production/双人分工量化与交叉复核台账.md`](../outputs/video_production/双人分工量化与交叉复核台账.md)
