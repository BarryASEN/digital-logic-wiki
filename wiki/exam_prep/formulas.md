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

> 覆盖当前已完整入库的**第 1 ~ 5 章**全部必背公式、编码映射、电气参数、MSI 选通规则与触发器特性方程/激励表，持续随第 6~9 章同步扩充。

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

## 三、第 3 章：组合逻辑分析、设计与竞争冒险

- **竞争冒险判据**：$F \to A+\overline{A}$ 产生 **`0` 型负毛刺**；$F \to A\cdot\overline{A}$ 产生 **`1` 型正毛刺**。
- **卡诺图消除法**：凡出现**相切不交叠两圈**，补加跨越边界的**冗余乘积项**（如 $F=AC+B\overline{C} \to AC+B\overline{C}+AB$）；低速输出并联滤波电容 **`4 ~ 20 pF`**。
- **VHDL 核心符号**：`SIGNAL` 赋值 `<=`；`VARIABLE` 赋值 `:=`；并置连接 `&`。

---

## 四、第 4 章：常用 MSI 组合逻辑功能器件核心公式

- **74148（8-3 优先编码器，输入低有效、输出反码）**：$\overline{EI}=0$ 工作；$\overline{GS}=0$（工作且有请求），$\overline{EO}=0$（工作无请求）；两片级联：**高位片 $\overline{EO_2} \to$ 低位片 $\overline{EI_1}$**。
- **74138（3-8 译码器，输出低有效）**：选通条件 **$G_1=1,\ \overline{G_{2A}}=\overline{G_{2B}}=0$**，$\overline{Y_i}=\overline{m_i}$；实现函数接**与非门**连 `1` 项，或接**与门**连 `0` 项。
- **数据选择器 MUX**：$Y = \sum_{i=0}^{2^k-1} m_i D_i$（务必置选通端 $\overline{ST}=0$ / $\overline{EN}=0$）。
- **半加器 / 全加器 / 超前进位 CLA**：
  - 半加：$S=A\oplus B,\ C=AB$；全加：$S_i=A_i\oplus B_i\oplus C_{i-1},\ C_i = G_i + P_i C_{i-1}$
  - 进位生成与传递：$G_i = A_i B_i$，$P_i = A_i \oplus B_i$（或 $A_i+B_i$）
- **7483 构成 8421 BCD 加法器加 6 校正判据**：
  $$K_4 = C_4 + S_4 S_3 + S_4 S_2 \quad (\text{为 } 1 \text{ 时第二片 7483 加 } 0110)$$
- **7485 比较器**：单片或最低位片须置 $I_{(A=B)}=1,\ I_{(A>B)}=I_{(A<B)}=0$。
- **8 功能 ALU 算术预处理（PPT P155）**：$y_i = S_0 \oplus (\overline{S_1} b_i)$，$C_{-1} = S_1 \oplus S_0$。

---

## 五、第 5 章：触发器特性方程、激励表与时序 FSM

| 触发器 | 特性方程 $Q^{n+1}$ | 约束 | 0→0 | 0→1 | 1→0 | 1→1 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **D** | $Q^{n+1} = D$ | 无 | `0` | `1` | `0` | `1` |
| **JK** | $Q^{n+1} = J\overline{Q^n} + \overline{K}Q^n$ | 无 | `0 ×` | `1 ×` | `× 1` | `× 0` |
| **T** | $Q^{n+1} = T \oplus Q^n$ | 无 | `0` | `1` | `1` | `0` |
| **RS** | $Q^{n+1} = S + \overline{R}Q^n$ | $SR=0$ | `0 ×` | `1 0` | `0 1` | `× 0` |

- **常用功能转换**：JK→D（$J=D,K=\overline{D}$）、JK→T（$J=K=T$）、RS→JK（$S=J\overline{Q^n}, R=KQ^n$）。
- **动态时序约束**：$T_{\text{clk}} \ge t_{pd} + t_{\text{comb}} + t_{su}$（$t_{su}$ 沿前稳定，$t_h$ 沿后保持）。
- **FSM 区分**：Mealy $Z=F(X,Q)$（箭上标 `X/Z`）；Moore $Z=F(Q)$（圈内标 `S/Z`）。
- **异步时序修正特性方程**：$Q_i^{n+1} = (J_i\overline{Q_i^n}+\overline{K_i}Q_i^n)\cdot \text{CLK}_i + Q_i^n\cdot\overline{\text{CLK}_i}$。

---

## 关联导航
- [全局导航地图](../index.md) | [高频考点押题清单](predictions.md) | [错题本](mistake_book.md)
