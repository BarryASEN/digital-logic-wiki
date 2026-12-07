---
id: pattern-fanout-and-interface
title: "高频大题模板：TTL 扇出计算与 TTL-CMOS 接口设计"
type: problem_pattern
chapter: ch02
tags: [扇出系数, 噪声容限, TTL驱动CMOS, CMOS驱动TTL, OC门, 大题模板]
sources:
  - src-video-ch02
  - src-script-ch01-ch02
exam_weight: must-know
updated: 2026-12-07
---

# 高频大题模板：TTL 扇出计算与 TTL-CMOS 接口设计

## 1. 题型识别特征
题干给出门电路的 $V_{OH\min}, V_{OL\max}, V_{IH\min}, V_{IL\max}, I_{OH\max}, I_{OL\max}, I_{IH}, I_{IL}$ 参数，要求计算**噪声容限**、**扇出系数**，或判定 TTL 与 CMOS 能否直连并画出正确的**混合接口电路**。

## 2. 标准解题 4 步法（SOP）
1. **统一单位**：先将所有电流统一换算为 `mA` 或 `μA`（$1\text{mA} = 1000\mu\text{A}$）。
2. **算噪声容限与扇出系数**：
   - $V_{NH} = V_{OH\min} - V_{IH\min}$，$V_{NL} = V_{IL\max} - V_{OL\max}$；
   - $N_{OL} = \lfloor I_{OL\max} / I_{IS} \rfloor$，$N_{OH} = \lfloor I_{OH\max} / I_{IH} \rfloor$，$N = \min(N_{OL}, N_{OH})$（务必**向下取整**！）。
3. **查混合接口四项判据（电压双式 + 电流双式）**：
   - 找出是“高电平电压偏低 / 电源不等”（TTL → CMOS），还是“灌电流能力严重不足”（CMOS → TTL）。
4. **对症下药画接口方案**：
   - **TTL → CMOS**：同 5V 加输出端上拉电阻 $R$；异电源用 **TTL OC 门 + 上拉电阻接 $V_{DD}$** 或专用电平转换芯片；
   - **CMOS → TTL**：加 **CMOS 缓冲器**（首选）、**同封装多门输出并联**，或加**三极管射极跟随器**。

## 3. 考前防扣分检查清单
- [ ] 扇出系数小数是否**向下取整**而非四舍五入？
- [ ] 是否分别算了高、低电平两个方向的带载数再取 `min`？
- [ ] CMOS 驱动 TTL 时是否明确指出“CMOS 灌电流（约 `0.4mA`）远小于 TTL 输入低电平所需电流（`>1mA`）”？

## 4. 课程母题精讲
- **来源**：第 2 章课件示例（视频 `ch02` `[04:38]` & `[09:03]`）
- **题干**：① 某 TTL 门 $I_{OL\max}=16\text{mA},\ I_{IS}=1.1\text{mA},\ I_{OH\max}=400\mu\text{A},\ I_{IH}=40\mu\text{A}$，求扇出系数 $N$；② 若用工作在 `5V` 的 4000 系列 CMOS 驱动标准 5V TTL，能否直接相连？若不能，给出三种改进办法。
- **标准解答**：
  1. $N_{OL} = \lfloor 16 / 1.1 \rfloor = 14$，$N_{OH} = \lfloor 400 / 40 \rfloor = 10$ $\implies N = \min(14, 10) = \mathbf{10}$。
  2. **不能直接相连**！虽然供电电压同为 5V，但普通 CMOS 最大灌电流仅约 `0.4mA`，远小于标准 TTL 输入低电平所需灌电流（`>1mA`），低电平会被抬高导致逻辑误判。改进办法：① 加接 CMOS 缓冲/转换器；② 将同一封装内多个 CMOS 门输入输出分别并联增大灌电流；③ 加接三极管射极跟随器。

## 5. 关联词条
- 所属章节：[第 2 章：逻辑门电路](../../chapters/ch02-逻辑门电路.md)
- 对应算法：[TTL 扇出系数计算与混合接口匹配流程](../../algorithms/ttl扇出系数计算与混合接口匹配流程.md)
- 相关概念：[其他 MOS、Bi-CMOS 与 TTL-CMOS 接口设计](../../concepts/其他mos-bicmos与ttl-cmos接口设计.md)
