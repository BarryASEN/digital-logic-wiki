---
id: algo-fanout-and-interface
title: "TTL 扇出系数计算与混合接口匹配流程"
type: algorithm
chapter: ch02
tags: [扇出系数, 拉电流, 灌电流, TTL驱动CMOS, CMOS驱动TTL, 接口决策]
sources:
  - src-video-ch02
  - src-script-ch01-ch02
exam_weight: must-know
updated: 2026-12-07
---

# TTL 扇出系数计算与混合接口匹配流程

## 1. TTL 扇出系数标准计算流程（来源：视频 `ch02` `[04:38]`）

1. **提取驱动门最大输出电流**：低电平最大灌电流 $I_{OL\max}$、高电平最大拉电流 $I_{OH\max}$；
2. **提取单个负载门所需输入电流**：输入低电平电流幅值 $I_{IS}$（即 $|I_{IL}|$）、输入高电平电流 $I_{IH}$；
3. **分别计算两种电平下的最大带载个数（向下取整！）**：
   $$N_{OL} = \left\lfloor \frac{I_{OL\max}}{I_{IS}} \right\rfloor, \qquad N_{OH} = \left\lfloor \frac{I_{OH\max}}{I_{IH}} \right\rfloor$$
4. **取较小值作为最终扇出系数**：
   $$N = \min(N_{OL},\ N_{OH})$$

### 课件母题演练
已知 $I_{OL\max}=16\text{mA},\ I_{IS}=1.1\text{mA},\ I_{OH\max}=400\mu\text{A},\ I_{IH}=40\mu\text{A}$：
- $N_{OL} = \lfloor 16 / 1.1 \rfloor = \lfloor 14.54 \rfloor = 14$
- $N_{OH} = \lfloor 400 / 40 \rfloor = 10$
- $N = \min(14, 10) = \mathbf{10}$。

---

## 2. TTL ↔ CMOS 混合接口选型决策流（来源：视频 `ch02` `[09:03 - 09:38]`）

```mermaid
flowchart TD
  START{"明确驱动方向"} --> T2C["TTL 驱动 CMOS<br/>核心矛盾：高电平偏低 / 电压不等"]
  START --> C2T["CMOS 驱动 TTL<br/>核心矛盾：CMOS 灌电流 0.4mA << TTL 需 >1mA"]

  T2C --> V5{"双方电源是否均为 5V？"}
  V5 -- 是 --> SOL1["TTL 输出端外接上拉电阻 R 至 +5V<br/>（或选用 74HCT 兼容后级）"]
  V5 -- "否 (V_DD ≠ 5V)" --> SOL2["改用 TTL OC 门 + 上拉电阻接 V_DD<br/>或使用专用电平转换芯片"]

  C2T --> SOL3["方案 1（推荐）：加接 CMOS 缓冲/转换器"]
  C2T --> SOL4["方案 2：同封装内多个 CMOS 门输出并联增大灌电流"]
  C2T --> SOL5["方案 3：加接三极管射极跟随器增大驱动电流"]
```

### 四项电气核验不等式（万能判据）
任意前级驱动后级时，可靠互联必须同时满足以下四式：
1. 高电平电压：$V_{OH\min}(\text{前}) \ge V_{IH\min}(\text{后})$
2. 低电平电压：$V_{OL\max}(\text{前}) \le V_{IL\max}(\text{后})$
3. 高电平拉电流：$|I_{OH\max}(\text{前})| \ge N \cdot |I_{IH}(\text{后})|$
4. 低电平灌电流：$|I_{OL\max}(\text{前})| \ge N \cdot |I_{IL}(\text{后})|$

> [!WARNING] 手算高频扣分点
> - $N_{OL}$ 与 $N_{OH}$ 出现小数时必须**向下取整**（如 `14.54` 只能带 `14` 个而不能四舍五入成 `15` 个），并牢记单位统一（`mA` 与 `μA` 换算：$1\text{mA} = 1000\mu\text{A}$）！

---

## 3. 关联词条

- 所属章节：[第 2 章：逻辑门电路](../chapters/ch02-逻辑门电路.md)
- 相关概念：[TTL 静态输入输出特性与动态特性](../concepts/ttl静态输入输出特性与动态特性.md) / [其他 MOS、Bi-CMOS 与 TTL-CMOS 接口设计](../concepts/其他mos-bicmos与ttl-cmos接口设计.md)
- 对应大题模板：[TTL 扇出计算与 TTL-CMOS 接口设计模板](../exam_prep/problem_patterns/ttl扇出计算与ttl-cmos接口设计模板.md)
