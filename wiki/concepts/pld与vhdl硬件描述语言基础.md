---
id: concept-pld-and-vhdl
title: "PLD 与 VHDL 硬件描述语言基础"
type: concept
chapter: ch03
tags: [PLD, VHDL, ENTITY, ARCHITECTURE, SIGNAL, PROCESS, CASE]
sources:
  - src-video-ch03
exam_weight: medium
updated: 2026-12-13
---

# PLD 与 VHDL 硬件描述语言基础

## 1. 一句话定义与工程动机（3.5，PPT P17—24）

**PLD（Programmable Logic Device，可编程逻辑器件）**允许开发者通过软件编程定义芯片内部逻辑；**VHDL（VHSIC Hardware Description Language）**则是国际标准的硬件描述语言，用来以代码精确描述数字电路的端口接口与内部行为（涵盖本教材第 3~6 章全部建模示例）。

---

## 2. VHDL 程序的两大基本骨架

1. **实体（`ENTITY`）**：对应电路的**外部逻辑符号与引脚接口**，通过 `PORT` 声明各引脚名称、方向（`IN` / `OUT` / `INOUT`）与数据类型（`BIT`、`STD_LOGIC`、`STD_LOGIC_VECTOR`）。
2. **结构体（`ARCHITECTURE`）**：对应芯片的**内部电路实现与逻辑行为**，描述输出如何响应输入。

```vhdl
LIBRARY IEEE;
USE IEEE.STD_LOGIC_1164.ALL;       -- 引入标准九值逻辑包

ENTITY nand2 IS
  PORT(a, b : IN  STD_LOGIC;
       y    : OUT STD_LOGIC);
END nand2;

ARCHITECTURE rtl OF nand2 IS
BEGIN
  PROCESS(a, b)                    -- 敏感信号表
    VARIABLE tmp : STD_LOGIC_VECTOR(1 DOWNTO 0);
  BEGIN
    tmp := a & b;                  -- '&' 并置运算符，变量赋值用 ':='
    CASE tmp IS
      WHEN "11"   => y <= '0';     -- 信号赋值用 '<='
      WHEN OTHERS => y <= '1';
    END CASE;
  END PROCESS;
END rtl;
```

---

## 3. 核心语法考点速记

| 语法元素 | 声明位置 | 赋值符 | 物理含义与生效时机 |
| --- | :---: | :---: | --- |
| **`SIGNAL`（信号）** | `ARCHITECTURE` 声明区 | `<=` | 对应真实硬件连线 / 中间节点，在进程挂起或延时后更新 |
| **`VARIABLE`（变量）** | `PROCESS` 内部声明区 | `:=` | 仅作进程内局部临时计算值，立即生效 |
| **`COMPONENT` + `PORT MAP`** | 结构化层次设计 | — | 元件声明与例化，用于用小模块（如半加器）拼大模块（全加器） |
| **`GENERIC`** | `ENTITY` 内部 | — | 类属参数（如 `GENERIC(n: INTEGER := 8)`），定义可配置位宽 |
| **`clk'event AND clk='1'`** | 时序 `PROCESS` 内部 | — | 检测时钟 `clk` 的**上升沿**（第 5 章 FSM / 触发器标准写法） |

> [!WARNING] 高频易错点与避坑提示
> - 组合逻辑的 `PROCESS(敏感表)` 必须列出**所有参与判断的输入信号**，漏写会导致仿真与综合结果不一致（或意外综合出锁存器）！
> - 切勿混淆信号赋值 `<=` 与变量赋值 `:=`；并置拼接运算用 `&`（如 `indata <= c & b & a;`）。

---

## 4. 关联词条

- 所属章节：[第 3 章：组合逻辑电路](../chapters/ch03-组合逻辑电路.md)
- 进阶应用：[时序逻辑电路模型与 Mealy / Moore 分类](时序逻辑电路模型与mealy-moore分类.md)
