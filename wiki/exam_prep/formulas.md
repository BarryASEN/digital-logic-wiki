---
id: exam-formulas
title: "数字逻辑 · 全书核心公式、编码表与关键参数速查手册"
type: exam_prep
chapter: all
tags: [公式速查, 逻辑定律, BCD编码表, TTL参数, CMOS参数]
sources:
  - src-video-ch01
  - src-video-ch02
exam_weight: must-know
updated: 2026-12-07
---

# 数字逻辑 · 全书核心公式、编码表与关键参数速查手册

> 覆盖当前已完整入库的**第 1 章《数字逻辑基础》**与**第 2 章《逻辑门电路》**全部必背公式、编码映射与电气参数，持续随第 3~8 章同步扩充。

---

## 一、第 1 章：数制、编码与布尔代数核心公式

### 1.1 数制按权展开与格雷码转换
- **按权展开通式**：$(N)_r = \sum_{i=-m}^{n-1} K_i \cdot r^i$
- **二 → 八（3 位一组）/ 二 → 十六（4 位一组）**：以**小数点**为界，整数向左、小数向右，不足补 `0`。
- **自然二进制 $B \to$ 格雷码 $R$**：$R_{n-1} = B_{n-1},\quad R_i = B_{i+1} \oplus B_i$
- **格雷码 $R \to$ 自然二进制 $B$**：$B_{n-1} = R_{n-1},\quad B_i = B_{i+1} \oplus R_i$
- **余 3 码**：$\text{余 3 码} = \text{8421 码} + (0011)_2$
- **$n$ 位补码表示范围**：$[-2^{n-1},\ 2^{n-1}-1]$（例：5 位补码为 $-16 \sim +15$）；$[A+B]_{\text{补}} = [A]_{\text{补}} + [B]_{\text{补}} \pmod{2^n}$。

### 1.2 逻辑代数必背定律与变形公式
| 类别 | 公式 1 | 对偶公式 2 |
| --- | --- | --- |
| 0-1 律与重迭律 | $A+0=A,\ A+1=1,\ A+A=A$ | $A\cdot 1=A,\ A\cdot 0=0,\ A\cdot A=A$ |
| 互补律与还原律 | $A+\overline{A}=1,\ \overline{\overline{A}}=A$ | $A\cdot\overline{A}=0$ |
| **分配律** | $A(B+C)=AB+AC$ | **$A+BC=(A+B)(A+C)$** |
| **德·摩根定理** | $\overline{A+B}=\overline{A}\cdot\overline{B}$ | $\overline{A\cdot B}=\overline{A}+\overline{B}$ |
| **吸收律** | $A+AB=A$ | $A(A+B)=A$ |
| **消去律** | $A+\overline{A}B=A+B$ | $A(\overline{A}+B)=AB$ |
| **多余项定律** | $AB+\overline{A}C+BC=AB+\overline{A}C$ | $(A+B)(\overline{A}+C)(B+C)=(A+B)(\overline{A}+C)$ |
| 异或 / 同或展开 | $A\oplus B = \overline{A}B + A\overline{B}$ | $A\odot B = AB + \overline{A}\overline{B} = \overline{A\oplus B}$ |

### 1.3 标准形式与门电路转换
- **最小项与最大项互补**：$\overline{m_i} = M_i$；$F = \sum m(S) = \prod M(U \setminus S)$。
- **与或 → 纯与非（NAND-NAND）**：$F = AB + CD = \overline{\overline{AB}\cdot\overline{CD}}$。
- **或与 → 纯或非（NOR-NOR）**：$F = (A+B)(C+D) = \overline{\overline{A+B}+\overline{C+D}}$。

---

## 二、第 2 章：半导体开关、TTL 与 CMOS 核心公式及典型参数

### 2.1 半导体开关判据（课件/教材口径）
- **硅二极管近似判据**：$V_i > 0.7\text{V}$ 导通（压降 `0.7V`）；$V_i < 0.5\text{V}$ 截止。
- **NPN 三极管饱和判据**：
  $$I_B \ge I_{BS} = \frac{I_{CS}}{\beta} = \frac{V_{CC} - V_{CES}}{\beta R_C} \quad (V_{BE}\approx 0.7\text{V},\ V_{CES}\approx 0.1\sim 0.3\text{V})$$
- **NPN 三极管可靠截止**：硅管 $V_{BE} < 0.5\text{V} \implies I_B \approx I_C \approx 0$；开关时间 $t_{off} > t_{on}$。
- **增强型 NMOS 开关区**：截止区（$V_{GS} < V_{TN}$）+ **非饱和/可变电阻区**（$V_{GS} > V_{TN} + V_{DS}$）。

### 2.2 TTL 关键电气公式与典型值
- **标准 TTL 输出电平与阈值**：$V_{OH}\approx 3.6\text{V}$，$V_{OL}\approx 0.1\text{V}$，阈值电压近似值 **$V_{TH}\approx 1.4\text{V}$**。
- **输入端对地电阻界限**：$R_i < R_{\text{off}} (0.9\text{k}\Omega) \to$ 低电平；$R_i > R_{\text{on}} (3\text{k}\Omega)$ 或悬空 $\to$ 高电平。
- **噪声容限**：
  $$V_{NH} = V_{OH\min} - V_{IH\min}, \qquad V_{NL} = V_{IL\max} - V_{OL\max}$$
- **扇出系数**：
  $$N_{OL} = \left\lfloor \frac{I_{OL\max}}{I_{IS}} \right\rfloor, \qquad N_{OH} = \left\lfloor \frac{I_{OH\max}}{I_{IH}} \right\rfloor, \qquad N = \min(N_{OL},\ N_{OH})$$
- **平均传输延迟**：$t_{pd} = \dfrac{t_{PHL} + t_{PLH}}{2}$（一般 $t_{PLH} > t_{PHL}$）。
- **时延功耗积（品质因数）**：$P \cdot t_{pd}$（单位 `pJ` = `mW × ns`），越小越优（`74ALS00` 最小仅 `4pJ`；`74AS00` 最快仅 `1.5ns`；`74LS00` 最常用 `2mW/10ns/20pJ`）。

### 2.3 CMOS 与混合接口关键公式与参数
- **CMOS 正常工作电源条件**：$V_{DD} > |V_{GS(th)P}| + V_{GS(th)N}$；对称翻转阈值 **$V_{TH} \approx \dfrac{1}{2}V_{DD}$**。
- **CMOS 动态功耗组成**：$P_D = P_T\text{（瞬时导通功耗）} + P_C\text{（负载电容充放电功耗）}$。
- **TTL / CMOS 互联四项判据**：
  1. $V_{OH\min}(\text{前}) \ge V_{IH\min}(\text{后})$；
  2. $V_{OL\max}(\text{前}) \le V_{IL\max}(\text{后})$；
  3. $|I_{OH\max}(\text{前})| \ge N \cdot |I_{IH}(\text{后})|$；
  4. $|I_{OL\max}(\text{前})| \ge N \cdot |I_{IL}(\text{后})|$（普通 CMOS 灌电流仅约 `0.4mA` vs TTL 输入低电平需 `>1mA`）。

---

## 关联导航
- [全局导航地图](../index.md) | [高频考点押题清单](predictions.md) | [错题本](mistake_book.md)
