---
id: algo-decoder-mux-synthesis
title: "译码器与 MUX 降维实现组合逻辑函数流程"
type: algorithm
chapter: ch04
tags: [74138实现函数, 74151, 4选1降维法, 卡诺图按行读数, MSI综合]
sources:
  - src-video-ch04
exam_weight: must-know
updated: 2026-12-13
---

# 译码器与 MUX 降维实现组合逻辑函数流程

## 1. 74138（低有效 3-8 译码器）实现 3 变量函数（PPT P62—66）

已知目标函数 $F(Q,X,P) = \sum m(0,1,4,6,7) = \prod M(2,3,5)$：
1. **必接使能端**：令 $G_1=1,\ \overline{G_{2A}}=\overline{G_{2B}}=0$；地址端 $CBA = QXP$，使 $\overline{Y_i} = \overline{m_i}$。
2. **两种最优门接法选更省引脚的**：
   - **与非门法（连 `F=1` 项）**：$F = \overline{\overline{m_0}\cdot\overline{m_1}\cdot\overline{m_4}\cdot\overline{m_6}\cdot\overline{m_7}} = \overline{\overline{Y_0}\cdot\overline{Y_1}\cdot\overline{Y_4}\cdot\overline{Y_6}\cdot\overline{Y_7}}$（需 5 输入与非门）；
   - **与门法（连 `F=0` 项，更省！）**：$F = \overline{m_2+m_3+m_5} = \overline{m_2}\cdot\overline{m_3}\cdot\overline{m_5} = \overline{Y_2}\cdot\overline{Y_3}\cdot\overline{Y_5}$（**仅需 1 个 3 输入与门！**）。

---

## 2. MUX 直接实现与卡诺图按行降维法（PPT P83—88）

### 2.1 变量数 = 地址线数（直接法，PPT P83）
用 8 选 1 `74151` 实现 $F(A,B,C) = \sum m(0,2,3,5)$：
- 令 $\overline{ST}=0$，$A_2A_1A_0 = ABC$；
- 函数包含的最小项接 `1`（$D_0=D_2=D_3=D_5=1$），其余接 `0`（$D_1=D_4=D_6=D_7=0$），直接输出 $Y = F$。

### 2.2 变量数 > 地址线数（卡诺图按行降维法，PPT P87 压轴母题！）
用 **4 选 1 MUX** 实现 4 变量函数 $F(A,B,C,D) = \sum m(1,2,4,9,10,11,12,14,15)$：
1. 选定 2 个变量作为地址输入（如 $A_1A_0 = AB$），把 `AB` 放卡诺图**行头**、`CD` 放**列头**填入 16 格；
2. 将每一行视为一个关于 `(C, D)` 的独立小卡诺图，分别化简读出数据输入端 $D_0 \sim D_3$：
   - `AB = 00` 行（$m_1, m_2$）：$D_0 = \overline{C}D + C\overline{D} = C \oplus D$
   - `AB = 01` 行（$m_4$）：$D_1 = \overline{C}\overline{D} = \overline{C+D}$
   - `AB = 10` 行（$m_9, m_{10}, m_{11}$）：$D_2 = C + D$
   - `AB = 11` 行（$m_{12}, m_{14}, m_{15}$）：$D_3 = C + \overline{D}$
3. 令 $\overline{EN}=0$，按上述表达式连线即得最简电路！

---

## 3. 关联词条

- 所属章节：[第 4 章：常用组合逻辑功能器件](../chapters/ch04-常用组合逻辑功能器件.md)
- 对应大题模板：[74138 与 74148 模板](../exam_prep/problem_patterns/74138译码器与74148编码器级联模板.md) | [MUX 降维模板](../exam_prep/problem_patterns/数据选择器mux降维实现多变量函数模板.md)
