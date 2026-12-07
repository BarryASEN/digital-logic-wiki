---
id: comp-cmos-tg-and-tsl
title: "CMOS 传输门（TG）与三态非门"
type: component
chapter: ch02
component_kind: special_gate
tags: [CMOS传输门, TG, 双向开关, CMOS三态门, 高阻态, 课件勘误]
sources:
  - src-video-ch02
  - src-script-ch01-ch02
exam_weight: high
updated: 2026-12-07
---

# CMOS 传输门（TG）与三态非门

## 1. CMOS 传输门（Transmission Gate，TG，来源：视频 `ch02` `[07:55]`）

- **内部结构**：由一个 PMOS 管（栅极接 $\overline{C}$）与一个 NMOS 管（栅极接 $C$）源漏**并联互补**组成。
- **控制真值与工作原理**：
  - 当 $C = 0,\ \overline{C} = 1$：PMOS 与 NMOS **全截止**，输入输出之间呈高阻断开状态；
  - 当 $C = 1,\ \overline{C} = 0$：两管**互补导通**（输入低电平时 NMOS 强导通、高电平时 PMOS 强导通，消除单管阈值损失），实现低阻畅通传输。
- **核心特性（高频考点！）**：
  1. **对称双向传输**：因为 MOS 管的源极与漏极结构高度对称，传输门的输入端和输出端可以互换；
  2. **双向模拟开关（SW）**：将一个传输门与一个非门（用于从单一控制端 $C$ 产生 $\overline{C}$）组合，即可用单控制端控制双向通断，**既可传输数字信号，也可无失真传输连续模拟信号**。

---

## 2. CMOS 三态非门（教材图 2.54）

- **结构原理**：在标准 CMOS 反相器的电源端与接地端分别串联受使能信号 $\overline{\text{EN}}$（及其反相信号 $\text{EN}$）控制的 PMOS 与 NMOS 开关管。
- **逻辑功能（低电平使能型，教材图 2.54）**：
  - $\overline{\text{EN}} = 0$：上下控制管均导通，电路工作为正常反相器，输出 $F = \overline{A}$；
  - $\overline{\text{EN}} = 1$：上下控制管均截止，输出端对外呈**高阻态 `Z`**，便于挂接公共总线。

> [!NOTE] 教材与课件勘误记录（已核验）
> 原第 2 章 PPT 第 56 页“CMOS 三态非门”标注处**漏印了输出变量 $A$ 上方的非号横杠**（错印成 `A`）。经回查教材图 2.54 核实，本知识库与复习视频均已统一校正为 **$F = \overline{A}$**（$\overline{\text{EN}}=0$ 时）。

---

## 3. 关联词条

- 所属章节：[第 2 章：逻辑门电路](../chapters/ch02-逻辑门电路.md)
- 相关器件：[OC 门与三态门（TSL）总线应用](oc门与三态门tsl总线应用.md)
- 高频对比：[OC 门 vs OD 门 vs 三态门 vs 传输门对比](../comparisons/oc门-vs-od门-vs-三态门-vs-传输门对比.md)
