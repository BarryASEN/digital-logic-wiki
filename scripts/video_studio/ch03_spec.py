#!/usr/bin/env python3
"""第 3 章《组合逻辑电路》全章核心精讲视频内容规格（覆盖 PPT 全部 24 页 + 教材 3.4 功能冒险补充）。"""

from diagrams import (
    BLUE, BLUE_LIGHT, BORDER, CYAN, GREEN, MUTED, NAVY, ORANGE, ORANGE_LIGHT,
    PURPLE, RED, TEXT, WHITE,
    draw_flow_blocks, draw_kmap, draw_rounded_box, draw_table, draw_waveforms, get_font,
)


def _draw_ch03_arch(draw, box, step):
    blocks = [
        ("3.1-3.2 组合分析", "逻辑图 → 逐级写式\n→ 化简列真值表\n→ 概括电路功能", BLUE),
        ("3.3 组合设计", "需求 → 真值表\n→ 卡诺图最简化\n→ 门转换画电路图", CYAN),
        ("3.4 竞争冒险", "门延迟 + 互补变量\n→ 毛刺产生与识别\n→ 3+1 大消除法", ORANGE),
        ("3.5 PLD 与 VHDL", "ENTITY 实体接口\nARCHITECTURE 行为\nSIGNAL 与 PROCESS", GREEN),
    ]
    draw_flow_blocks(draw, box, blocks[: max(1, min(4, step))], direction="vertical", title="第 3 章四大知识模块全景（PPT 第 1—24 页）")


def _draw_ch03_analysis(draw, box, step):
    x0, y0, x1, y1 = box
    # Top: equation derivation box; bottom: truth table
    draw_rounded_box(draw, (x0, y0, x1, y0 + 132), radius=10, fill=BLUE_LIGHT, outline=BLUE)
    draw.text((x0 + 14, y0 + 10), "课件例题（PPT P3）：由多级与非/或非门逐级推导", font=get_font(17, bold=True), fill=NAVY)
    eqs = [
        "第1级：P1 = (A·B·C)'   （3输入与非门）",
        "第2级：P2 = A·P1， P3 = B·P1， P4 = C·P1",
        "输出：F = (P2 + P3 + P4)' = ((A + B + C)·(ABC)')' = ABC + A'B'C'",
    ]
    for i, eq in enumerate(eqs[: max(1, min(3, step))]):
        draw.text((x0 + 18, y0 + 42 + i * 28), eq, font=get_font(16, bold=(i == 2)), fill=ORANGE if i == 2 else TEXT)

    headers = ["A", "B", "C", "F = ABC + A'B'C'", "说明"]
    rows = [
        ["0", "0", "0", "1", "全 0 一致 → 输出 1"],
        ["0", "0", "1", "0", "不一致"],
        ["0", "1", "0", "0", "不一致"],
        ["0", "1", "1", "0", "不一致"],
        ["1", "0", "0", "0", "不一致"],
        ["1", "0", "1", "0", "不一致"],
        ["1", "1", "0", "0", "不一致"],
        ["1", "1", "1", "1", "全 1 一致 → 输出 1"],
    ]
    draw_table(draw, (x0, y0 + 146, x1, y1), headers, rows, col_widths=[1, 1, 1, 2.4, 2.6], highlight_rows=[0, 7], font_size=15)


def _draw_ch03_voter(draw, box, step):
    x0, y0, x1, y1 = box
    # Left truth table, right K-map
    headers = ["A", "B", "C", "F"]
    rows = [
        ["0", "0", "0", "0"], ["0", "0", "1", "0"],
        ["0", "1", "0", "0"], ["0", "1", "1", "1"],
        ["1", "0", "0", "0"], ["1", "0", "1", "1"],
        ["1", "1", "0", "1"], ["1", "1", "1", "1"],
    ]
    draw_table(draw, (x0, y0, x0 + 240, y1 - 80), headers, rows, highlight_rows=[3, 5, 6, 7], font_size=15, title="三人表决真值表")
    loops = [
        (0, 2, 1, 2, BLUE, "BC"),
        (1, 1, 1, 2, GREEN, "AC"),
        (1, 2, 1, 3, ORANGE, "AB"),
    ] if step >= 2 else []
    draw_kmap(
        draw, (x0 + 258, y0, x1, y0 + 260),
        "A\\BC", ["0", "1"], ["00", "01", "11", "10"],
        [["0", "0", "1", "0"], ["0", "1", "1", "1"]],
        loops=loops, title="卡诺图最简化（PPT P6）"
    )
    if step >= 2:
        draw_rounded_box(draw, (x0, y1 - 68, x1, y1), radius=10, fill=ORANGE_LIGHT, outline=ORANGE)
        draw.text((x0 + 14, y1 - 56), "最简与或式：F = AB + AC + BC", font=get_font(17, bold=True), fill=NAVY)
        draw.text((x0 + 14, y1 - 28), "纯与非门变换：F = ((AB)' · (AC)' · (BC)')'  （3个2输入 + 1个3输入与非门）", font=get_font(16, bold=True), fill=ORANGE)


def _draw_ch03_comp2(draw, box, step):
    x0, y0, x1, y1 = box
    loops_f1 = [(1, 0, 2, 0, BLUE, ""), (2, 0, 3, 1, GREEN, "A1B1'"), (2, 3, 2, 3, ORANGE, "")] if step >= 2 else []
    draw_kmap(
        draw, (x0, y0, x0 + 340, y0 + 310),
        "A1A0\\B1B0", ["00", "01", "11", "10"], ["00", "01", "11", "10"],
        [
            ["0", "0", "0", "0"],
            ["1", "0", "0", "0"],
            ["1", "1", "0", "1"],
            ["1", "1", "0", "0"],
        ],
        loops=[(2, 0, 3, 1, BLUE, "A1B1'"), (1, 0, 2, 0, GREEN, "A0B1'B0'")] if step >= 2 else [],
        title="F1 (A > B) 卡诺图（PPT P10）"
    )
    draw_kmap(
        draw, (x0 + 356, y0, x1, y0 + 310),
        "A1A0\\B1B0", ["00", "01", "11", "10"], ["00", "01", "11", "10"],
        [
            ["1", "0", "0", "0"],
            ["0", "1", "0", "0"],
            ["0", "0", "1", "0"],
            ["0", "0", "0", "1"],
        ],
        loops=[(0, 0, 0, 0, CYAN, ""), (1, 1, 1, 1, CYAN, ""), (2, 2, 2, 2, CYAN, ""), (3, 3, 3, 3, CYAN, "")] if step >= 2 else [],
        title="F2 (A = B) 对角线分布"
    )
    draw_rounded_box(draw, (x0, y0 + 324, x1, y1), radius=10, fill=BLUE_LIGHT, outline=BLUE)
    draw.text((x0 + 14, y0 + 336), "F1(A>B) = A1B1' + A1A0B0' + A0B1'B0'", font=get_font(16, bold=True), fill=NAVY)
    draw.text((x0 + 14, y0 + 366), "F2(A=B) = (A1⊙B1)(A0⊙B0)   [已校勘PPT P10末项漏印A0上横杠!]", font=get_font(16, bold=True), fill=ORANGE)
    draw.text((x0 + 14, y0 + 396), "F3(A<B) = A1'B1 + A1'A0'B0 + A0'B1B0", font=get_font(16, bold=True), fill=NAVY)


def _draw_ch03_hazard_wave(draw, box, step):
    sigs = [
        ("A = 1", [1, 1, 1, 1, 1, 1, 1, 1]),
        ("B = 1", [1, 1, 1, 1, 1, 1, 1, 1]),
        ("C",     [0, 0, 1, 1, 1, 0, 0, 0]),
        ("C'(延)",[1, 1, 1, 0, 0, 0, 1, 1]),
        ("AC",    [0, 0, 1, 1, 1, 0, 0, 0]),
        ("BC'",   [1, 1, 1, 0, 0, 0, 1, 1]),
        ("F输出",  [1, 1, 1, 1, 1, 1, 1, 1]),
    ]
    glitches = [(6, 5.5, "0型负毛刺!")] if step >= 2 else []
    draw_waveforms(draw, box, sigs, title="课件例题（PPT P14）：F = AC + BC' 当 A=B=1 时产生 0 型冒险毛刺", glitch_markers=glitches)


def _draw_ch03_hazard_fix(draw, box, step):
    x0, y0, x1, y1 = box
    loops = [
        (1, 2, 1, 3, BLUE, "AC"),
        (0, 1, 1, 1, GREEN, "BC'"),
    ]
    if step >= 2:
        loops.append((1, 1, 1, 2, RED, "冗余项 AB"))
    draw_kmap(
        draw, (x0, y0, x1, y0 + 275),
        "A\\BC", ["0", "1"], ["00", "01", "11", "10"],
        [["0", "1", "0", "0"], ["0", "1", "1", "1"]],
        loops=loops, title="卡诺图判别与加冗余圈消除逻辑冒险（PPT P15—16）"
    )
    draw_rounded_box(draw, (x0, y0 + 292, x1, y1), radius=10, fill=ORANGE_LIGHT, outline=ORANGE)
    draw.text((x0 + 14, y0 + 306), "原式：F = AC + BC'  →  两圈相切无交叠，A=B=1 时化作 C + C' 产生毛刺", font=get_font(16, bold=True), fill=NAVY)
    draw.text((x0 + 14, y0 + 340), "加冗余项后：F = AC + BC' + AB  →  A=B=1 时 AB=1 锁死输出恒为 1！", font=get_font(16, bold=True), fill=RED)
    draw.text((x0 + 14, y0 + 374), "物理滤波法：低速电路输出端并联 4~20 pF 电容构成 RC 低通平滑窄脉冲", font=get_font(15), fill=TEXT)


def _draw_ch03_vhdl(draw, box, step):
    x0, y0, x1, y1 = box
    draw.text((x0 + 4, y0), "VHDL 基本结构与 PROCESS 进程示例（PPT P19—24）", font=get_font(18, bold=True), fill=NAVY)
    code1 = [
        "LIBRARY IEEE;",
        "USE IEEE.STD_LOGIC_1164.ALL;",
        "",
        "ENTITY nand2 IS                 -- 实体：描述外部引脚接口",
        "  PORT(a, b : IN  STD_LOGIC;",
        "       y    : OUT STD_LOGIC);",
        "END nand2;",
        "",
        "ARCHITECTURE rtl OF nand2 IS    -- 结构体：描述内部逻辑行为",
        "BEGIN",
        "  PROCESS(a, b)                 -- 敏感信号表",
        "    VARIABLE tmp : STD_LOGIC_VECTOR(1 DOWNTO 0);",
        "  BEGIN",
        "    tmp := a & b;               -- 变量赋值用 ':='",
        "    CASE tmp IS",
        "      WHEN \"11\" => y <= '0';   -- 信号赋值用 '<='",
        "      WHEN OTHERS => y <= '1';",
        "    END CASE;",
        "  END PROCESS;",
        "END rtl;",
    ]
    draw_rounded_box(draw, (x0, y0 + 32, x1, y1), radius=10, fill=(20, 32, 56), outline=BLUE)
    shown = 10 if step == 1 else len(code1)
    for i, ln in enumerate(code1[:shown]):
        col = (125, 211, 252) if "--" in ln else ((253, 186, 116) if any(k in ln for k in ("ENTITY", "ARCHITECTURE", "PROCESS", "CASE")) else (235, 242, 255))
        draw.text((x0 + 18, y0 + 44 + i * 21), ln, font=get_font(14, bold=False, mono=False), fill=col)


CH03_SPEC = {
    "id": "ch03",
    "owner": "张增焱",
    "reviewer": "宋承阳",
    "coverage": "《数字逻辑电路与系统设计（第3版）》第 3 章 PPT 全部 24 页 + 教材 3.4 冒险分类补充",
    "footer": "数字逻辑课程复习系列 | 第 3 章 组合逻辑电路 · 全章核心精讲",
    "slides": [
        {
            "kind": "cover",
            "title": "第 3 章：组合逻辑电路",
            "chapter_badge": "数字逻辑课程复习系列 · 第 3 章",
            "subtitle": "分析与设计闭环 · 竞争冒险消除 · VHDL 硬件描述入门",
            "coverage": "依据教材：《数字逻辑电路与系统设计（第3版）》 | 覆盖第 3 章 PPT 全部 24 页（3.1—3.5）",
            "bullets": [
                "C-01 组合逻辑电路特点与分析三步法（3 变量一致电路母题）",
                "C-02 组合逻辑电路设计四步法（三人表决器 & 2 位数值比较器）",
                "C-03 竞争与冒险成因、卡诺图相切判别与三大消除措施",
                "C-04 可编程逻辑器件（PLD）与 VHDL 实体/结构体/进程入门",
            ],
            "steps": [
                {
                    "speech": "大家好，欢迎回到数字逻辑课程复习系列。今天我们一站式吃透第三章：组合逻辑电路。这一章是从门电路走向复杂数字系统的第一道关键桥梁，内容非常凝练，但每一节都是期末必考大题的根基。",
                    "subtitle": "第三章核心精讲：组合逻辑分析设计、竞争冒险与 VHDL 入门",
                }
            ],
            "transcript_notes": ["封面与全章四大模块概览（C-01 ~ C-04）。"],
        },
        {
            "kind": "content",
            "tag": "全局框架",
            "title": "第 3 章四大模块导航（3.1 — 3.5）",
            "badges": [("全章导航", BLUE)],
            "layout": "split",
            "draw_fn": _draw_ch03_arch,
            "cards": [
                {"heading": "组合电路本质特征", "pill": "3.1 概述", "color": BLUE,
                 "body": "任意时刻的输出状态仅由该时刻的输入信号决定，与电路此前状态无关；内部无反馈、无记忆元件。"},
                {"heading": "分析与设计互为逆过程", "pill": "3.2—3.3", "color": CYAN,
                 "body": "分析是从电路图求逻辑功能；设计是从文字需求出发，经真值表与卡诺图化简画出最简门电路图。"},
                {"heading": "工程可靠性与现代工具", "pill": "3.4—3.5", "color": ORANGE,
                 "body": "考虑真实门延迟引入的竞争冒险毛刺，并引入现代工程主流的 PLD 与 VHDL 硬件描述方法。"},
            ],
            "steps": [
                {"reveal": 1, "speech": "先记住组合逻辑电路的根本定义：任意时刻的输出只取决于当前输入，与历史状态无关，电路中不含记忆单元和反馈回路。", "subtitle": "组合电路输出仅取决于当前输入，无记忆无反馈"},
                {"reveal": 2, "speech": "三点二和三点三是互逆的两条主线：分析是看图识功能，设计是按需求画电路。", "subtitle": "3.2 分析与 3.3 设计互为逆过程"},
                {"reveal": 3, "speech": "最后三点四解决真实门电路延迟引发的竞争冒险毛刺，三点五则带大家入门现代芯片设计必备的 VHDL 语言。", "subtitle": "3.4 消除竞争冒险，3.5 入门 PLD 与 VHDL"},
            ],
            "transcript_notes": ["明确组合逻辑电路无记忆无反馈的根本特征。"],
        },
        {
            "kind": "content",
            "tag": "C-01",
            "title": "组合逻辑电路分析三步法与课件母题",
            "badges": [("3.2 分析", BLUE)],
            "layout": "split",
            "draw_fn": _draw_ch03_analysis,
            "cards": [
                {"heading": "第一步：由图逐级写式", "pill": "核心步骤", "color": BLUE,
                 "body": "从输入到输出逐级标出中间节点 P1、P2、P3、P4，避免直接跨越式书写出错。"},
                {"heading": "第二步：德·摩根化简与列真值表", "pill": "代数变换", "color": CYAN,
                 "body": "利用德·摩根定理展开得 F 等于 A B C 逻辑乘加上 A非 B非 C非，逐行代入列出 8 行真值表。"},
                {"heading": "第三步：提炼物理功能", "pill": "最终结论", "color": ORANGE,
                 "body": "仅当三输入全为 0 或全为 1 时输出 1，因此该电路实现三变量一致判别功能（一致电路）。"},
            ],
            "steps": [
                {"reveal": 1, "speech": "来看课件第三页的经典分析例题。组合分析严格分三步：第一步先从输入往输出逐级写出中间表达式，第一级与非门得到 P1 等于 A B C 整体取反，第二级三个与门分别得到 A、B、C 与 P1 的乘积。", "subtitle": "分析第一步：逐级标出中间节点表达式"},
                {"reveal": 2, "speech": "第二步，把输出或非门展开，先提出公因子 P1，再套用德摩根定理，立刻化简成 A B C 加上 A非 B非 C非，代入全部八种输入组合列出真值表。", "subtitle": "分析第二步：德·摩根化简为 ABC + A'B'C' 并列真值表"},
                {"reveal": 3, "speech": "第三步最容易被忽略：一定要用一句话概括电路功能！观察真值表发现，只有三输入全 0 或全 1 时输出才为 1，所以它是一个三变量一致电路。", "subtitle": "分析第三步：概括为三变量一致判别电路"},
            ],
            "transcript_notes": ["课件 P3 母题：$F = \\overline{(A+B+C)\\overline{ABC}} = ABC + \\overline{A}\\overline{B}\\overline{C}$（一致电路）。"],
        },
        {
            "kind": "content",
            "tag": "C-02",
            "title": "组合设计母题一：三变量少数服从多数表决器",
            "badges": [("3.3 设计", BLUE), ("高频必考", ORANGE)],
            "layout": "split",
            "draw_fn": _draw_ch03_voter,
            "cards": [
                {"heading": "设计四步标准流程", "pill": "SOP", "color": BLUE,
                 "body": "1) 明确变量含义列真值表；2) 写表达式；3) 卡诺图化简并按指定门型变换；4) 规范画逻辑图。"},
                {"heading": "表决器卡诺图化简", "pill": "PPT P5—7", "color": GREEN,
                 "body": "三人中至少两人赞成（两个及以上 1）即通过，得 F = Σm(3,5,6,7)，画三个两格圈得 AB + AC + BC。"},
                {"heading": "限定全与非门变换", "pill": "扣分关键", "color": ORANGE,
                 "body": "题目要求用与非门实现，对最简与或式连续两次求反并展开内层，仅需 4 个与非门，无需反相器！"},
            ],
            "steps": [
                {"reveal": 1, "speech": "组合逻辑设计牢记四步：定变量列真值表、写表达式、卡诺图化简和门型转换、最后画电路图。来看课件第五页的三人表决电路，少数服从多数。", "subtitle": "设计四步法：真值表 → 表达式 → 化简变换 → 逻辑图"},
                {"reveal": 2, "speech": "设 A、B、C 为 1 表示赞成，至少两人赞成时输出 F 为 1，对应最小项 3、5、6、7。填入三变量卡诺图画三个两格圈，得到最简与或式 F 等于 AB 加 AC 加 BC。", "subtitle": "卡诺图圈出三组得最简与或式 F = AB + AC + BC"},
                {"reveal": 3, "speech": "注意审题！题目限定用与非门实现，对最简与或式两次求反再展开内层，立刻变成三组两输入与非门再接一个三输入与非门，总共只需要四个与非门。", "subtitle": "两次求反转为 4 个与非门实现"},
            ],
            "transcript_notes": ["课件 P5-P7 母题：三变量表决器 $F=AB+AC+BC=\\overline{\\overline{AB}\\cdot\\overline{AC}\\cdot\\overline{BC}}$。"],
        },
        {
            "kind": "content",
            "tag": "C-02",
            "title": "组合设计母题二：两位二进制数值比较器",
            "badges": [("3.3 多输出", CYAN), ("含PPT勘误", ORANGE)],
            "layout": "split",
            "draw_fn": _draw_ch03_comp2,
            "cards": [
                {"heading": "多输出真值表构建", "pill": "4变量16行", "color": BLUE,
                 "body": "输入为 A1A0 与 B1B0，三个互斥输出 F1(A>B)、F2(A=B)、F3(A<B)，任意一行恰有一个输出为 1。"},
                {"heading": "卡诺图化简与同或技巧", "pill": "PPT P10—11", "color": CYAN,
                 "body": "F1 和 F3 各得 3 项最简与或式；F2 的四个 1 分布在主对角线无法相邻合并，但可用同或简洁写成 (A1⊙B1)(A0⊙B0)。"},
                {"heading": "原 PPT 第 10 页校勘", "pill": "重要勘误", "color": ORANGE,
                 "body": "原课件第 10 页 F2 末项漏印 A0 上方横杠，对照卡诺图 10/10 格应为 A1·A0'·B1·B0'，复习务必注意！"},
            ],
            "steps": [
                {"reveal": 1, "speech": "再看课件第八页的两位二进制比较器。输入是两个两位数 A1 A0 和 B1 B0，输出有三个互斥信号：大于 F1、等于 F2 和小于 F3，共十六行真值表。", "subtitle": "两位比较器共 4 输入 16 行、3 个互斥输出"},
                {"reveal": 2, "speech": "分别填入四变量卡诺图，F1 大于号化简为三项，F3 小于号对称也是三项。而等于号 F2 刚好落在对角线上相邻没法圈，直接写成高位同或乘以低位同或最简洁。", "subtitle": "F2 位于对角线，可用 (A1⊙B1)(A0⊙B0) 简洁表达"},
                {"reveal": 3, "speech": "这里特别帮大家纠一个原课件的印刷笔误：课件第十页 F2 表达式最后一项漏印了 A0 上方的非号横杠，对照卡诺图一零一零那一格，正确应该是 A1 乘 A0 非乘 B1 乘 B0 非。", "subtitle": "已校勘原 PPT 第 10 页 F2 末项漏印 A0 上横杠"},
            ],
            "transcript_notes": ["课件 P8-P11 两位比较器母题；显式校勘原 PPT 第 10 页 F2 末项漏印 $\\overline{A_0}$ 横杠。"],
        },
        {
            "kind": "content",
            "tag": "C-03",
            "title": "竞争与冒险的成因与波形识别",
            "badges": [("3.4 竞争冒险", RED), ("高频简答", ORANGE)],
            "layout": "split",
            "draw_fn": _draw_ch03_hazard_wave,
            "cards": [
                {"heading": "什么是竞争与冒险？", "pill": "概念区分", "color": BLUE,
                 "body": "输入信号经不同路径（门级数/延迟不同）先后到达同一门称为【竞争】；竞争引起输出出现错误窄脉冲（毛刺）称为【冒险】。"},
                {"heading": "逻辑冒险两大判据", "pill": "必考公式", "color": RED,
                 "body": "当其他变量取固定值使表达式退化为 A + A' 时，可能产生 0 型（负脉冲）冒险；退化为 A · A' 时，可能产生 1 型（正脉冲）冒险。"},
                {"heading": "逻辑冒险 vs 功能冒险", "pill": "教材3.4补充", "color": ORANGE,
                 "body": "单个变量变化引发的是【逻辑冒险】（可通过修改电路消除）；多个变量同时变化引发的是【功能冒险】（改组合逻辑消不掉，只能加选通/滤波）。"},
            ],
            "steps": [
                {"reveal": 1, "speech": "进入第三章最爱考的难点：竞争与冒险。真实逻辑门存在传输延迟，同一个信号走不同支路先后到达同一个门叫竞争；如果竞争导致输出瞬间冒出本不该有的错误窄脉冲毛刺，就叫冒险。", "subtitle": "竞争是到达时间差，冒险是由竞争引发的错误毛刺"},
                {"reveal": 2, "speech": "看左图课件第十四页的经典电路，F 等于 A C 加 B C非。当 A 和 B 都为 1 时，函数退化成 C 加 C非，理论上恒为 1；但由于非门延迟，C 变 0 后 C非 还没来得及变 1，输出瞬间跌出一条 0 型负毛刺！", "subtitle": "退化为 C + C' 出现 0 型负毛刺，退化为 C·C' 出现 1 型正毛刺"},
                {"reveal": 3, "speech": "按教材三点四补充区分两类冒险：单变量变化引起的是逻辑冒险，能通过改写表达式消除；多变量同时翻转引起的是功能冒险，单靠改组合逻辑消除不了，需要加选通脉冲或同步锁存。", "subtitle": "教材补充：单变量引发逻辑冒险，多变量同时变引发功能冒险"},
            ],
            "transcript_notes": ["课件 P12-P14 毛刺波形分析；补充教材 3.4.1 功能冒险与 3.4.2 逻辑冒险区别。"],
        },
        {
            "kind": "content",
            "tag": "C-03",
            "title": "消除竞争冒险的三大核心方法",
            "badges": [("3.4 消除法", GREEN), ("卡诺图绝招", BLUE)],
            "layout": "split",
            "draw_fn": _draw_ch03_hazard_fix,
            "cards": [
                {"heading": "方法 1：修改设计消去互补项", "pill": "PPT P15", "color": BLUE,
                 "body": "如 F = (A+B)(A'+C) 在 B=C=0 时退化为 A·A' 有 1 型冒险；展开为 AC + A'B + BC 消去 A·A' 后即消除。"},
                {"heading": "方法 2：增加冗余乘积项（最常考！）", "pill": "卡诺图相切", "color": RED,
                 "body": "卡诺图上两个【相切但无交叠】的圈边界易生冒险！为 F = AC + BC' 补加跨接冗余项 AB，在 A=B=1 时锁死输出为 1。"},
                {"heading": "方法 3：输出并接滤波电容 / 加选通脉冲", "pill": "工程兜底", "color": GREEN,
                 "body": "低速电路可在输出端并接 4~20 pF 小电容构成 RC 低通滤波平掉窄毛刺；高速系统采用时钟选通避开过渡期。"},
            ],
            "steps": [
                {"reveal": 1, "speech": "怎么消除冒险？记住课件总结的三大法宝。第一招，修改逻辑表达式直接消去互补变量，比如把乘积和展开，去掉 A 乘 A非 这种危险结构。", "subtitle": "方法一：变换表达式消去互补变量"},
                {"reveal": 2, "speech": "第二招是期末画图最爱考的：卡诺图增加冗余项！看左图，A C 和 B C非 两个圈紧挨着却没有公共格子，只要沿着相切边界补画一个红色的跨接圈 A B，把表达式改成 A C 加 B C非 加 A B，就彻底锁死了毛刺！", "subtitle": "方法二：卡诺图相切圈边界补画冗余项（最常考！）"},
                {"reveal": 3, "speech": "第三招是硬件滤波，在低速电路输出端并联四到二十皮法的小电容，利用 R C 低通特性把尖峰毛刺抹平；高速系统里则用选通脉冲等信号稳定后再采样。", "subtitle": "方法三：输出端并接 4~20 pF 滤波电容或加选通脉冲"},
            ],
            "transcript_notes": ["卡诺图相切判别与补加冗余项 $AB$；滤波电容参数 `4~20 pF`。"],
        },
        {
            "kind": "content",
            "tag": "C-04",
            "title": "可编程逻辑器件与 VHDL 描述基础",
            "badges": [("3.5 VHDL", CYAN)],
            "layout": "split",
            "draw_fn": _draw_ch03_vhdl,
            "cards": [
                {"heading": "ENTITY 实体与 ARCHITECTURE 结构体", "pill": "两大骨架", "color": BLUE,
                 "body": "ENTITY 相当于芯片封装引脚图，声明端口名、方向（IN/OUT）与类型（BIT / STD_LOGIC）；ARCHITECTURE 负责内部逻辑实现。"},
                {"heading": "SIGNAL 信号 vs VARIABLE 变量", "pill": "语法考点", "color": ORANGE,
                 "body": "SIGNAL 定义电路连线和中间节点，赋值用 '<='（延迟生效）；VARIABLE 仅限 PROCESS 内部使用，赋值用 ':='（立即生效）。"},
                {"heading": "PROCESS 进程语句", "pill": "行为建模", "color": GREEN,
                 "body": "组合逻辑的 PROCESS 敏感表须列出全部输入信号，内部支持 IF / CASE 顺序语句描述真值表。"},
            ],
            "steps": [
                {"reveal": 1, "speech": "最后看三点五节的 V H D L 基础。每个 V H D L 文件都有两大骨架：实体 Entity 定义芯片的外部输入输出引脚，结构体 Architecture 描述内部电路怎么工作。", "subtitle": "VHDL 两大骨架：ENTITY 管接口，ARCHITECTURE 管功能"},
                {"reveal": 2, "speech": "写代码时特别分清信号和变量：电路内部中间连线用 Signal 声明，赋值符号是小于等于号；而进程里的临时变量用 Variable，赋值符号是冒号等于号。另外组合进程敏感表必须把所有输入写全。", "subtitle": "区分 SIGNAL('<=') 与 VARIABLE(':=')，敏感表须写全输入"},
            ],
            "transcript_notes": ["涵盖 PPT P17-P24 的 VHDL 基础语法：ENTITY、ARCHITECTURE、SIGNAL、PROCESS、CASE。"],
        },
        {
            "kind": "content",
            "tag": "考前避坑",
            "title": "第 3 章五大高频易错点排查",
            "badges": [("考前避坑清单", ORANGE)],
            "layout": "pitfalls",
            "banner": "【重点提醒】避开这 5 个第 3 章最高频失分点，组合分析设计题稳拿满分：",
            "cards": [
                {"heading": "易错 1：组合逻辑分析写完表达式就结束，忘总结功能", "pill": "C-01", "color": RED,
                 "body": "× 只化简出 ABC+A'B'C' 就不写了。 √ 纠正：必须列出真值表并用自然语言概括功能（如“三变量一致电路”）。"},
                {"heading": "易错 2：忽略题目限定的门电路类型（全与非 / 全或非）", "pill": "C-02", "color": ORANGE,
                 "body": "× 画出与门+或门后忘转换。 √ 纠正：审清是否限用与非门，及时做两次求反并用德·摩根定理转化。"},
                {"heading": "易错 3：混淆竞争与冒险，或混淆 0 型与 1 型冒险", "pill": "C-03", "color": BLUE,
                 "body": "× 认为有竞争就必然有冒险。 √ 纠正：竞争不一定生毛刺；A+A' 生 0 型负毛刺，A·A' 生 1 型正毛刺。"},
                {"heading": "易错 4：为消除逻辑冒险而漏查卡诺图“相切不交叠”的圈", "pill": "C-03", "color": CYAN,
                 "body": "× 以为最简表达式就没有冒险。 √ 纠正：最简式往往恰恰缺少跨接冗余项，必须检查相切边界并补加冗余圈！"},
                {"heading": "易错 5：误以为加冗余项能消除所有冒险（含功能冒险）", "pill": "C-03", "color": PURPLE,
                 "body": "× 试图改表达式消除多变量同时变化毛刺。 √ 纠正：改表达式仅消逻辑冒险，功能冒险需靠选通脉冲或滤波电容。"},
            ],
            "steps": [
                {"reveal": 1, "speech": "考前最后扫一遍第三章五大易错坑。第一，分析题写完表达式一定要总结出电路功能名称。", "subtitle": "易错 1：分析题务必概括逻辑功能"},
                {"reveal": 2, "speech": "第二，设计题看清有没有限定全与非门；第三，记住 A 加 A非 对应零型负毛刺，A 乘 A非 对应一型正毛刺。", "subtitle": "易错 2—3：审清门型要求，区分 0 型与 1 型冒险"},
                {"reveal": 4, "speech": "第四，最简与或式往往最容易在卡诺图相切处产生冒险，加冗余项是为了消冒险而不是没化简完。", "subtitle": "易错 4：卡诺图相切圈边界须补冗余项"},
                {"reveal": 5, "speech": "第五，加冗余项只消单变量逻辑冒险，多变量同时翻转的功能冒险必须靠选通脉冲或硬件滤波解决。", "subtitle": "易错 5：冗余项仅消逻辑冒险，不消功能冒险"},
            ],
            "transcript_notes": ["汇总第 3 章 5 大期末高频易错雷区。"],
        },
        {
            "kind": "outro",
            "title": "全章总结与下章衔接",
            "chapter_title": "第 3 章 组合逻辑电路（C-01 ~ C-04 完整精讲）",
            "takeaways": [
                "全章主线：无记忆组合本质 → 分析三步法 / 设计四步法 → 竞争冒险消除 → VHDL 建模",
                "必背母题：三变量一致电路、三人表决全与非实现、2 位比较器、F=AC+BC'+AB 消冒险",
                "配套资源：GitHub 知识库已同步更新第 3 章词条、大题模板、自测卷与 Anki 闪卡",
            ],
            "next_hint": "下章衔接：第 4 章《常用组合逻辑功能器件》（编码器 / 译码器 / MUX / 加法器 / 比较器）",
            "steps": [
                {
                    "speech": "好啦，数字逻辑第三章组合逻辑电路就全部精讲完毕！记得结合知识库里的卡诺图实验台和第三章自测卷巩固练习。下一集我们进入干货爆棚的第四章：常用组合逻辑功能器件，不见不散！",
                    "subtitle": "第 3 章精讲完结，下章衔接第 4 章常用组合逻辑功能器件",
                }
            ],
            "transcript_notes": ["第 3 章收束与第 4 章预告。"],
        },
    ],
}
