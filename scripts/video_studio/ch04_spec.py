#!/usr/bin/env python3
"""第 4 章《常用组合逻辑功能器件》全章核心精讲视频内容规格（覆盖 PPT 全部 156 页：4.1—4.8）。"""

from diagrams import (
    BLUE, BLUE_LIGHT, BORDER, CYAN, GREEN, MUTED, NAVY, ORANGE, ORANGE_LIGHT,
    PURPLE, RED, TEXT, WHITE,
    draw_chip_block, draw_flow_blocks, draw_kmap, draw_rounded_box, draw_table, get_font,
)


def _draw_ch04_map(draw, box, step):
    blocks = [
        ("4.1—4.2 编码器", "自顶向下模块化设计\n普通 vs 优先编码器\n74148(8-3) / 74147(10-4)", BLUE),
        ("4.3 译码与显示", "74138(3-8) / 74154(4-16)\n数据分配器 DMUX\nLED/LCD 与 7448 译码", CYAN),
        ("4.4 数据选择器", "MUX 核心公式 Y=Σmi·Di\n74151(8选1) / 74153(双4选1)\n降维实现任意逻辑函数", GREEN),
        ("4.5—4.8 运算与扩展", "HA/FA/CLA 超前进位\n7483 加减与 BCD 校正(+6)\n7485 比较 / 74184 / ALU", ORANGE),
    ]
    draw_flow_blocks(draw, box, blocks[: max(1, min(4, step))], direction="vertical", title="第 4 章 MSI 常用组合器件全景（PPT 全部 156 页）")


def _draw_ch04_74148(draw, box, step):
    x0, y0, x1, y1 = box
    draw_chip_block(
        draw, (x0, y0, x1, y0 + 258),
        "74148 (HPRI)", "8线-3线 优先编码器（I7 优先级最高）",
        [("EI'", "选通(0有效)"), ("I0'~I3'", "低4路(0有效)"), ("I4'~I7'", "高4路(I7最高)")],
        [("Y2'Y1'Y0'", "3位反码输出"), ("GS'", "0=有请求"), ("EO'", "0=无请求")],
        bottom_note="级联铁律（两片→16-4线）：高位片Ⅱ的 EO2' 接低位片Ⅰ的 EI1'！",
        accent=BLUE,
    )
    headers = ["EI'", "I0'~I7' 状态", "Y2'Y1'Y0'", "GS'", "EO'", "芯片含义"]
    rows = [
        ["1", "×（任意）", "111", "1", "1", "禁止工作"],
        ["0", "全为 1（无输入）", "111", "1", "0", "工作但无请求"],
        ["0", "I7' = 0（其余×）", "000", "0", "1", "对 7 编码（反码000）"],
        ["0", "I7'=1, I6'=0", "001", "0", "1", "对 6 编码（反码001）"],
        ["0", "仅 I0' = 0", "111", "0", "1", "对 0 编码（靠GS'=0区分！）"],
    ]
    draw_table(draw, (x0, y0 + 270, x1, y1), headers, rows, col_widths=[0.8, 2.2, 1.3, 0.8, 0.8, 2.5], highlight_rows=[1, 2, 4] if step >= 2 else [0], font_size=14)


def _draw_ch04_74138(draw, box, step):
    x0, y0, x1, y1 = box
    draw_chip_block(
        draw, (x0, y0, x1, y0 + 245),
        "74LS138", "3线-8线二进制译码器（输出低电平有效）",
        [("G1", "高有效使能(=1)"), ("G2A'", "低有效使能(=0)"), ("G2B'", "低有效使能(=0)"), ("C B A", "3位地址输入(C高位)")],
        [("Y0' ~ Y3'", "m0' ~ m3' (低有效)"), ("Y4' ~ Y7'", "m4' ~ m7' (低有效)")],
        bottom_note="选通条件：G1 = 1 且 G2A' = G2B' = 0  →  Yi' = mi'（每次仅 1 路为 0）",
        accent=CYAN,
    )
    draw_rounded_box(draw, (x0, y0 + 258, x1, y1), radius=10, fill=ORANGE_LIGHT, outline=ORANGE)
    draw.text((x0 + 14, y0 + 268), "课件母题（PPT P62—66）：用 74138 实现 F(Q,X,P) = Σm(0,1,4,6,7) = ΠM(2,3,5)", font=get_font(16, bold=True), fill=NAVY)
    lines = [
        "做法①【低有效译码器 + 与非门】：F = (Y0' · Y1' · Y4' · Y6' · Y7')'   （5输入与非门）",
        "做法②【更省引脚！低有效 + 与门】：F = (m2+m3+m5)' = Y2' · Y3' · Y5'  （仅需3输入与门！）",
        "数据分配器（DMUX）用法：G1=1, G2B'=0，数据 D 接 G2A'，则选中的 Yi' = D！",
    ]
    for i, ln in enumerate(lines[: max(1, min(3, step))]):
        draw.text((x0 + 16, y0 + 302 + i * 34), ln, font=get_font(15, bold=(i < 2)), fill=RED if i == 1 else TEXT)


def _draw_ch04_display(draw, box, step):
    x0, y0, x1, y1 = box
    headers = ["对比维度", "LED 半导体数码管", "LCD 液晶显示器"]
    rows = [
        ["发光机制", "主动发光（发光二极管）", "被动控光（反射/背光环境光）"],
        ["驱动信号", "直流 1.5~3V，TTL/CMOS 可直驱", "低频交流方波（25~60 Hz，<1V 可工作）"],
        ["功耗特点", "电流大（约 10 mA / 段）", "功耗极低（< 1 μW / cm²），适合便携设备"],
        ["结构/芯片", "共阴（7448高有效）/ 共阳（7447低有效）", "常用 74HC4511 配合异或门交流驱动"],
    ]
    draw_table(draw, (x0, y0, x1, y0 + 225), headers, rows, col_widths=[1.5, 3.0, 3.2], highlight_rows=[1, 2], font_size=15, title="LED vs LCD 显示特性对比（PPT P46—51）")
    draw_rounded_box(draw, (x0, y0 + 240, x1, y1), radius=10, fill=BLUE_LIGHT, outline=BLUE)
    draw.text((x0 + 14, y0 + 252), "7448 七段显示译码器三大辅助控制引脚（PPT P57—60）", font=get_font(17, bold=True), fill=NAVY)
    pins = [
        "1) 试灯端 LT' = 0：强制七段全亮显示 '8'，用于检测数码管好坏（优先级高于译码）",
        "2) 灭灯端 BI'/RBO' = 0：强制全部熄灭（优先级最高！）",
        "3) 灭零输入 RBI' = 0：当输入 DCBA = 0000 时消去无效前导零，并输出 RBO' = 0 级联下一位",
    ]
    for i, p in enumerate(pins[: max(1, min(3, step))]):
        draw.text((x0 + 16, y0 + 286 + i * 38), p, font=get_font(15), fill=TEXT)


def _draw_ch04_mux_basic(draw, box, step):
    x0, y0, x1, y1 = box
    draw_chip_block(
        draw, (x0, y0, x1, y0 + 235),
        "74LS151 (8选1 MUX)", "Y = (Σ mi · Di) · ST'",
        [("ST'", "选通端(0有效)"), ("A2 A1 A0", "3位地址选择端"), ("D0 ~ D7", "8路数据输入端")],
        [("Y", "原码数据输出"), ("Y'", "反码数据输出")],
        bottom_note="常用家族：74150(16选1) · 74151(8选1) · 74153(双4选1) · 74157(四2选1)",
        accent=GREEN,
    )
    draw_rounded_box(draw, (x0, y0 + 248, x1, y1), radius=10, fill=BLUE_LIGHT, outline=BLUE)
    draw.text((x0 + 14, y0 + 260), "课件母题一（PPT P83）：用 8选1 74151 实现 F(A,B,C) = Σm(0, 2, 3, 5)", font=get_font(16, bold=True), fill=NAVY)
    lines = [
        "步骤① 选通使能：ST' = 0（必须接地选通，否则输出恒为 0！）",
        "步骤② 地址对齐：A2 = A， A1 = B， A0 = C（变量与地址高位到低位一一对应）",
        "步骤③ 数据端赋值：D0 = D2 = D3 = D5 = 1，其余 D1 = D4 = D6 = D7 = 0  →  Y = F！",
    ]
    for i, ln in enumerate(lines[: max(1, min(3, step))]):
        draw.text((x0 + 16, y0 + 294 + i * 34), ln, font=get_font(15, bold=(i == 2)), fill=ORANGE if i == 2 else TEXT)


def _draw_ch04_mux_reduce(draw, box, step):
    x0, y0, x1, y1 = box
    draw_kmap(
        draw, (x0, y0, x1, y0 + 270),
        "AB\\CD", ["00", "01", "11", "10"], ["00", "01", "11", "10"],
        [
            ["0", "1", "0", "1"],
            ["1", "0", "0", "0"],
            ["1", "0", "1", "1"],
            ["0", "1", "1", "1"],
        ],
        loops=[
            (0, 0, 0, 3, BLUE, "D0"),
            (1, 0, 1, 3, GREEN, "D1"),
            (3, 0, 3, 3, CYAN, "D2"),
            (2, 0, 2, 3, ORANGE, "D3"),
        ] if step >= 2 else [],
        title="课件压轴母题（PPT P87）：4选1 MUX 实现 4变量 F = Σm(1,2,4,9,10,11,12,14,15)"
    )
    draw_rounded_box(draw, (x0, y0 + 282, x1, y1), radius=10, fill=ORANGE_LIGHT, outline=ORANGE)
    draw.text((x0 + 14, y0 + 292), "令地址 A1A0 = AB，按卡诺图【每一行】分别读出关于 C、D 的最简表达式：", font=get_font(15, bold=True), fill=NAVY)
    eqs = [
        "AB = 00 行 (m1,m2)      → D0 = C'D + CD' = C ⊕ D",
        "AB = 01 行 (m4)         → D1 = C'D' = (C + D)'",
        "AB = 10 行 (m9,m10,m11) → D2 = C + D    |    AB = 11 行 (m12,m14,m15) → D3 = C + D'",
    ]
    for i, eq in enumerate(eqs[: max(1, min(3, step))]):
        draw.text((x0 + 16, y0 + 322 + i * 28), eq, font=get_font(15, bold=True), fill=RED if i == 2 else TEXT)


def _draw_ch04_adder(draw, box, step):
    x0, y0, x1, y1 = box
    headers = ["电路类型", "本位和 S", "进位输出 C", "核心特点"]
    rows = [
        ["半加器 HA", "A ⊕ B", "A · B", "不考虑低位进位"],
        ["全加器 FA", "Ai ⊕ Bi ⊕ Ci-1", "Gi + Pi·Ci-1", "Gi=AiBi 生成，Pi=Ai⊕Bi 传递"],
        ["串行进位", "逐级相加", "低位传高位", "结构简单，进位延迟与位数成正比"],
        ["超前进位 CLA", "同步计算", "两级门直出", "高速！常用 4 位模块 7483"],
    ]
    draw_table(draw, (x0, y0, x1, y0 + 215), headers, rows, col_widths=[1.6, 1.9, 1.9, 2.9], highlight_rows=[1, 3], font_size=13, title="加法器演进与超前进位 CLA（PPT P95—107）")
    draw_rounded_box(draw, (x0, y0 + 230, x1, y1), radius=10, fill=BLUE_LIGHT, outline=BLUE)
    draw.text((x0 + 14, y0 + 242), "7483（4位加法器）两大必考工程应用（PPT P108—116）", font=get_font(17, bold=True), fill=NAVY)
    apps = [
        "应用① 4位补码加/减法器：74157选通 B 或 B'，减法时令低位进位 CI = 1 实现 A + B' + 1！",
        "应用② 8421 BCD 码加法器：当二进制和 > 9（即 C4=1 或 S4S3=1 或 S4S2=1）时必须【加 6 (0110) 校正】！",
        "校正进位判据（必背）：K4 = C4 + S4·S3 + S4·S2  （K4=1 时用第二片 7483 加 0110）",
    ]
    for i, a in enumerate(apps[: max(1, min(3, step))]):
        draw.text((x0 + 16, y0 + 276 + i * 38), a, font=get_font(15, bold=(i == 2)), fill=ORANGE if i == 2 else TEXT)


def _draw_ch04_comp_alu(draw, box, step):
    x0, y0, x1, y1 = box
    draw_chip_block(
        draw, (x0, y0, x1, y0 + 230),
        "74HC85 / 74LS85", "带级联输入端的 4 位数值比较器",
        [("A3~A0, B3~B0", "4位待比较数"), ("I(>), I(<)", "低位级联输入"), ("I(A=B)", "单片时接 1")],
        [("Y(A>B)", "A > B 输出"), ("Y(A=B)", "A = B 输出"), ("Y(A<B)", "A < B 输出")],
        bottom_note="多位扩展：串行级联电路简单但慢；并行级联电路复杂但快（PPT P130—132）",
        accent=PURPLE,
    )
    draw_rounded_box(draw, (x0, y0 + 244, x1, y1), radius=10, fill=ORANGE_LIGHT, outline=ORANGE)
    draw.text((x0 + 14, y0 + 256), "4.7 代码转换器与 4.8 算术逻辑单元 ALU（PPT P137—156）", font=get_font(16, bold=True), fill=NAVY)
    notes = [
        "• BCD↔二进制：74184(BCD→BIN) / 74185(BIN→BCD)，两位 BCD 按权相加",
        "• 8 功能 ALU（74LS382）：由【逻辑 LU + 算术 AU + 2选1 MUX】按 S2S1S0 切换",
        "• AU 统一补码运算（P155）：yi = S0 ⊕ (S1'·bi)，C-1 = S1 ⊕ S0（加/减/加1/减1）",
    ]
    for i, n in enumerate(notes[: max(1, min(3, step))]):
        draw.text((x0 + 16, y0 + 290 + i * 36), n, font=get_font(14), fill=TEXT)


CH04_SPEC = {
    "id": "ch04",
    "owner": "张增焱",
    "reviewer": "宋承阳",
    "coverage": "《数字逻辑电路与系统设计（第3版）》第 4 章 PPT 全部 156 页（4.1—4.8）",
    "footer": "数字逻辑课程复习系列 | 第 4 章 常用组合逻辑功能器件 · 全章核心精讲",
    "slides": [
        {
            "kind": "cover",
            "title": "第 4 章：常用组合逻辑功能器件",
            "chapter_badge": "数字逻辑课程复习系列 · 第 4 章",
            "subtitle": "编码器 · 译码器 · 数据选择器 · 加法器 · 比较器与 ALU",
            "coverage": "依据教材：《数字逻辑电路与系统设计（第3版）》 | 覆盖第 4 章 PPT 全部 156 页（4.1—4.8）",
            "bullets": [
                "D-01 自顶向下模块化设计与优先编码器（74148 级联 / 74147）",
                "D-02 译码器 74138 实现函数、数据分配器与显示译码器（LED/LCD/7448）",
                "D-03 数据选择器 MUX（74151/74153）降维法实现任意逻辑函数",
                "D-04 超前进位加法器 CLA、7483 BCD 校正、7485 比较器与 ALU",
            ],
            "steps": [
                {
                    "speech": "大家好，这一集我们拿下期末分值极高、芯片型号最密集的第四章：常用组合逻辑功能器件。全章一百五十六页课件，我将帮大家提炼成五大核心中规模集成器件和三套必考大题模板，保证听完就能直接上手接线！",
                    "subtitle": "第 4 章精讲：吃透 5 类核心 MSI 组合器件与 3 大必考接线题",
                }
            ],
            "transcript_notes": ["封面与第 4 章四大板块导航（D-01 ~ D-04）。"],
        },
        {
            "kind": "content",
            "tag": "全局框架",
            "title": "自顶向下模块化设计与全章器件地图",
            "badges": [("4.1—4.8 全览", BLUE)],
            "layout": "split",
            "draw_fn": _draw_ch04_map,
            "cards": [
                {"heading": "4.1 自顶向下模块化思想", "pill": "设计哲学", "color": BLUE,
                 "body": "面对复杂系统不再用零散小门硬拼，而是把系统逐层分解为编码、译码、选择、运算等标准 MSI 功能模块。"},
                {"heading": "本章节三大考试绝对主力", "pill": "压轴必考", "color": ORANGE,
                 "body": "① 74138 译码器 + 门电路实现组合函数；② 74151 / 74153 数据选择器降维实现函数；③ 7483 构成加减法器与 8421 BCD 加法器。"},
                {"heading": "通用芯片记忆秘诀", "pill": "避坑指南", "color": GREEN,
                 "body": "记芯片绝不死背引脚号，而是抓准三件事：【有效电平（高/低）】【使能端条件】【扩展级联引脚】。"},
            ],
            "steps": [
                {"reveal": 1, "speech": "第四章开篇先确立自顶向下的模块化设计思想：做大系统不要一颗颗拼与非门，而是先拆成子系统，再直接选用标准的中规模集成芯片 M S I。", "subtitle": "4.1 自顶向下模块化：把系统分解为标准 MSI 模块"},
                {"reveal": 2, "speech": "整章一百五十六页里，期末最爱出压轴大题的就是三块：七四一三八译码器实现函数、数据选择器降维实现函数，以及七四八三实现 B C D 加法器。", "subtitle": "三大压轴主力：74138、MUX 降维、7483 BCD 加法"},
                {"reveal": 3, "speech": "记这么多芯片号别慌，每颗芯片只要盯紧三个要点：输入输出是高有效还是低有效、使能端怎么接才能工作、以及多片扩展怎么级联。", "subtitle": "芯片速记三要素：有效电平、使能条件、级联扩展"},
            ],
            "transcript_notes": ["梳理第 4 章 4.1-4.8 四大模块与 MSI 芯片记忆框架。"],
        },
        {
            "kind": "content",
            "tag": "D-01",
            "title": "优先编码器 74148 与 16线-4线级联扩展",
            "badges": [("4.2 编码器", BLUE), ("低有效反码", ORANGE)],
            "layout": "split",
            "draw_fn": _draw_ch04_74148,
            "cards": [
                {"heading": "普通 vs 优先编码器", "pill": "核心概念", "color": BLUE,
                 "body": "普通编码器要求各输入互斥；优先编码器允许同时多个请求，仅对优先级最高的信号编码（74148 中 I7' 最高）。"},
                {"heading": "74148 易混双状态端：GS' 与 EO'", "pill": "必考区分", "color": RED,
                 "body": "当 EI'=0 工作时，I0' 有效和无任何输入都会输出 Y2'Y1'Y0'=111！靠 GS'=0（有输入）和 EO'=0（无输入）精准区分！"},
                {"heading": "两片 74148 扩展为 16-4 线", "pill": "PPT P18", "color": GREEN,
                 "body": "高 8 位片Ⅱ优先权高，其选通输出 EO2' 接低 8 位片Ⅰ的 EI1'；高位有输入时 EO2'=1 自动封锁低位片！"},
            ],
            "steps": [
                {"reveal": 1, "speech": "来看四点二节编码器。普通编码器要求每次只能有一个有效输入，而优先编码器可以同时接收多个请求，只给最高优先级的信号编码。代表芯片是八线三线优先编码器七四一四八，输入低电平有效，输出是三位二进制反码。", "subtitle": "74148 为 8 线-3 线优先编码器：低有效输入，反码输出"},
                {"reveal": 2, "speech": "考试最爱考 G S 非和 E O 非的区别！注意看表：当零号输入有效时输出一一一，没有任何输入时输出也是一一一，全靠 G S 非等于 0 代表有输入、E O 非等于 0 代表工作但无输入来区分！", "subtitle": "GS'=0 表示工作且有请求，EO'=0 表示工作但无请求"},
                {"reveal": 3, "speech": "用两片七四一四八扩展成十六线四线编码器时，只要把高位片的 E O 非接到低位片的 E I 非，一旦高位片有输入，E O 非变 1 自动屏蔽低位片，非常巧妙。另外十线四线优先编码器代表是七四一四七。", "subtitle": "两片级联：高位片 EO' 接低位片 EI' 自动屏蔽低位"},
            ],
            "transcript_notes": ["74148 真值表、GS'/EO' 区分、PPT P18 两片级联与 74147。"],
        },
        {
            "kind": "content",
            "tag": "D-02",
            "title": "3-8 译码器 74138、函数实现与数据分配器",
            "badges": [("4.3 译码器", CYAN), ("期末必考", RED)],
            "layout": "split",
            "draw_fn": _draw_ch04_74138,
            "cards": [
                {"heading": "译码器本质 = 最小项发生器", "pill": "核心原理", "color": BLUE,
                 "body": "n 位输入产生全部 2^n 个最小项；74138 输出低电平有效，满足 G1=1 且 G2A'=G2B'=0 时，Yi' = mi'。"},
                {"heading": "用 74138 实现组合逻辑函数", "pill": "PPT P62—66", "color": RED,
                 "body": "低有效输出接【与非门】即实现最小项之和 Σm；若 0 的个数比 1 少（如仅 3 个 0），改接【与门】连 0 对应输出更省门！"},
                {"heading": "一芯两用：数据分配器 DMUX", "pill": "4.3.4", "color": GREEN,
                 "body": "把地址 C B A 当通道选择，数据 D 送入低有效使能端 G2A'（同时 G1=1, G2B'=0），被选中的通道即原样输出 D。"},
            ],
            "steps": [
                {"reveal": 1, "speech": "译码是编码的逆过程，本质上二进制译码器就是一台全套最小项发生器！最核心的芯片是七四一三八，必须牢记它的三个使能端：G1 接 1，G2A 非和 G2B 非同时接 0 才能正常工作，输出低电平有效，也就是最小项取反。", "subtitle": "74138 选通条件：G1=1 且 G2A'=G2B'=0，输出 Yi' = mi'"},
                {"reveal": 2, "speech": "看课件第六十二页必考大题：用七四一三八实现最小项之和 0、1、4、6、7。最直接的做法是把对应的五个低有效输出接到一个五输入与非门；但如果观察到最大项只有 2、3、5 三个，把 Y2 非、Y3 非、Y5 非直接相与，一个三输入与门就搞定了！", "subtitle": "74138 接与非门连 1 项，或接与门连 0 项更省输入端"},
                {"reveal": 3, "speech": "此外，带使能端的译码器天生就是数据分配器：把输入数据接到 G2A 非，地址线 C B A 选通哪一路，数据就原样分配到哪一路输出。", "subtitle": "74138 将数据从 G2A' 输入即变身 1 路-8 路数据分配器"},
            ],
            "transcript_notes": ["74138 选通条件、PPT P62-66 母题两种最优门接法、DMUX 原理。"],
        },
        {
            "kind": "content",
            "tag": "D-02",
            "title": "显示译码器（LED / LCD 与 7448 控制端）",
            "badges": [("4.3.5 显示译码", BLUE)],
            "layout": "split",
            "draw_fn": _draw_ch04_display,
            "cards": [
                {"heading": "LED 共阴极 vs 共阳极", "pill": "选型必辨", "color": BLUE,
                 "body": "共阴极所有阴极接地，需【高电平】点亮，配 7448；共阳极所有阳极接电源，需【低电平】点亮，配 7447。"},
                {"heading": "LCD 交流驱动特性", "pill": "高频选择", "color": CYAN,
                 "body": "液晶不能加直流电（会老化），必须用 25~60 Hz 低频交流方波驱动，最大优势是微瓦级超低功耗。"},
                {"heading": "7448 灭零级联机制", "pill": "PPT P60", "color": ORANGE,
                 "body": "多位数字显示如 0035，通过把高位的 RBO' 接到次高位的 RBI'，即可自动消去前导无效零，显示清爽的 35！"},
            ],
            "steps": [
                {"reveal": 1, "speech": "显示译码器把 8421 B C D 码翻译成七段数码管字形。先分清两种数码管：L E D 靠发光二极管主动发光，亮度高但每段耗电约十毫安，共阴极高电平亮配七四四八，共阳极低电平亮配七四四七。", "subtitle": "LED 共阴配 7448（高有效），共阳配 7447（低有效）"},
                {"reveal": 2, "speech": "而 L C D 液晶显示器靠控光工作，功耗不到一微瓦每平方厘米，但切记它必须用二十五到六十赫兹的低频交流方波驱动。", "subtitle": "LCD 须用 25~60Hz 低频交流驱动，功耗极低"},
                {"reveal": 3, "speech": "关于七四四八的三个控制脚：L T 非等于 0 强制全亮试灯显示 8；B I 非等于 0 优先级最高强制灭灯；R B I 非配合 R B O 非级联，可以实现多位数码管自动消去前导无效零。", "subtitle": "7448 三控制脚：LT' 试灯、BI' 灭灯、RBI'/RBO' 灭前导零"},
            ],
            "transcript_notes": ["LED vs LCD 参数对比；7448 试灯/灭灯/灭零引脚。"],
        },
        {
            "kind": "content",
            "tag": "D-03",
            "title": "数据选择器 MUX（74151）与函数直接实现",
            "badges": [("4.4 MUX", GREEN), ("必考模板", ORANGE)],
            "layout": "split",
            "draw_fn": _draw_ch04_mux_basic,
            "cards": [
                {"heading": "MUX 本质与核心方程", "pill": "万能公式", "color": GREEN,
                 "body": "根据 n 位地址码从 2^n 路数据中选 1 路输出：Y = Σ mi · Di。相当于自带“最小项 + 或门”的可编程通用逻辑块！"},
                {"heading": "通道扩展思路", "pill": "PPT P77/81", "color": BLUE,
                 "body": "可用两级树形结构（如 5 片 4选1 构 16选1），或用高位地址译码控制各片使能端 EN' 再将输出合并。"},
                {"heading": "两大防扣分提醒", "pill": "PPT P85", "color": ORANGE,
                 "body": "① 选通控制端 ST' 必须接地置 0；② 逻辑变量与地址端 A2 A1 A0 的高位低位顺序绝不能接反！"},
            ],
            "steps": [
                {"reveal": 1, "speech": "四点四节的数据选择器 M U X 是数字逻辑里的万能芯片！它的输出表达式就是最小项乘对应数据端再求和。代表型号有八选一七四一五一、双四选一七四一五三和十六选一七四一五零。", "subtitle": "MUX 核心公式 Y = Σmi·Di，自带最小项与或门"},
                {"reveal": 2, "speech": "当待实现函数的变量数刚好等于 M U X 地址线数时，直接一一对应接入地址端，函数包含的最小项数据端接 1，其余接 0。看课件第八十三页，F 等于最小项 0、2、3、5，就把 D0、D2、D3、D5 接 1，其余接地。", "subtitle": "变量数 = 地址数：包含的最小项数据端接 1，其余接 0"},
                {"reveal": 3, "speech": "画图千万别忘两点：第一，低有效选通端 S T 非必须接地置 0；第二，核对好 A2、A1、A0 与 A、B、C 的高低位对齐！", "subtitle": "必查两细节：ST'=0 选通，地址高低位一一对应"},
            ],
            "transcript_notes": ["74151 引脚结构与 PPT P83 直接实现母题。"],
        },
        {
            "kind": "content",
            "tag": "D-03",
            "title": "MUX 压轴绝招：降维法实现多变量逻辑函数",
            "badges": [("4.4 降维法", RED), ("压轴大题", ORANGE)],
            "layout": "split",
            "draw_fn": _draw_ch04_mux_reduce,
            "cards": [
                {"heading": "何时用降维法？", "pill": "n > k 必考", "color": BLUE,
                 "body": "当函数变量数 n 大于 MUX 地址线数 k（如 4选1 实现 3 变量或 4 变量函数）时，选 k 个变量接地址端，其余变量送数据端！"},
                {"heading": "卡诺图按行读数大法", "pill": "秒杀技巧", "color": GREEN,
                 "body": "把地址变量 AB 放行头、其余变量 CD 放列头画卡诺图；每一行就是一个独立的子卡诺图，直接读出 D0、D1、D2、D3！"},
                {"heading": "PPT P87 压轴例题结论", "pill": "已验算", "color": ORANGE,
                 "body": "D0 = C⊕D，D1 = (C+D)'，D2 = C+D，D3 = C+D'；另注：选不同地址变量会得到不同但同样正确的最简接法。"},
            ],
            "steps": [
                {"reveal": 1, "speech": "考试更常考的是降维法：比如课件第八十七页，让你只用一个四选一数据选择器，实现四变量逻辑函数！四选一只有两位地址线，怎么搞定四个变量呢？", "subtitle": "变量数大于地址数时，用卡诺图按行降维"},
                {"reveal": 2, "speech": "教大家一招零失误的卡诺图按行读数法：令地址 A1 A0 等于 A B，把 A B 画在行头、C D 画在列头填入最小项，然后把每一行当成一个二变量小卡诺图分别圈组！", "subtitle": "地址变量放行头，每行独立化简即得对应 Di"},
                {"reveal": 3, "speech": "你看，A B 等于 00 行有 m1 和 m2，直接读出 D0 等于 C 异或 D；01 行只有 m4，D1 等于 C非 D非；10 行得 D2 等于 C 加 D；11 行得 D3 等于 C 加 D非，又快又准绝不出错！此外 M U X 还能用于多位数码管动态分时显示。", "subtitle": "四行直接读出 D0=C⊕D, D1=C'D', D2=C+D, D3=C+D'"},
            ],
            "transcript_notes": ["PPT P87 四选一实现 4 变量母题卡诺图按行降维法完整演练。"],
        },
        {
            "kind": "content",
            "tag": "D-04",
            "title": "算术运算电路：半加/全加、超前进位与 7483",
            "badges": [("4.5 加法器", BLUE), ("BCD校正必考", ORANGE)],
            "layout": "split",
            "draw_fn": _draw_ch04_adder,
            "cards": [
                {"heading": "超前进位 CLA 加速本质", "pill": "PPT P101", "color": BLUE,
                 "body": "串行加法器进位要逐级等待；CLA 定义生成项 Gi=AiBi、传递项 Pi=Ai⊕Bi，展开进位式仅经两级门同步算出所有进位！"},
                {"heading": "7483 + 74157 构 4 位加减法器", "pill": "补码减法", "color": CYAN,
                 "body": "利用补码 A - B = A + B' + 1：做加法选通 B 且 CI=0；做减法选通 B' 且 CI=1，一套硬件搞定加减运算。"},
                {"heading": "8421 BCD 加法器为何加 6？", "pill": "高频压轴", "color": ORANGE,
                 "body": "4 位二进制逢 16 进 1，而十进制逢 10 进 1，中间跳过 6 个伪码！故当和 > 9 或 C4=1（即 K4=C4+S4S3+S4S2=1）时必须加 0110 校正！"},
            ],
            "steps": [
                {"reveal": 1, "speech": "四点五节算术运算电路核心是加法器。半加器不考虑低位进位，全加器把低位进位也算上。普通串行进位加法器要等前一位算完进位才能算下一位，速度太慢；超前进位加法器通过定义进位生成项 G i 和传递项 P i，直接用两级门并行算出全部进位！", "subtitle": "CLA 通过 Gi=AiBi 和 Pi=Ai⊕Bi 两级门并行生成进位"},
                {"reveal": 2, "speech": "常用芯片是四位超前进位加法器七四八三或七四二八三。配合数据选择器七四一五七，减法时把 B 取反并令最低位进位输入 C I 等于 1，就能直接利用补码完成四位加减法。", "subtitle": "7483 配合反码与 CI=1 实现补码减法 A - B = A + B' + 1"},
                {"reveal": 3, "speech": "另一个超高频大题是用七四八三做 8421 B C D 加法器：二进制逢十六进一，十进制逢十进一，差了六个伪码，所以只要结果大于 9 或者产生了进位 C4，也就是 K4 等于 C4 加 S4 S3 加 S4 S2 为 1 时，就必须加 6，也就是 0110 校正！", "subtitle": "BCD 校正判据 K4 = C4 + S4S3 + S4S2，为 1 时加 0110"},
            ],
            "transcript_notes": ["HA/FA/CLA 原理；7483 加减法器与 8421 BCD 加 6 校正公式 $K_4=C_4+S_4S_3+S_4S_2$。"],
        },
        {
            "kind": "content",
            "tag": "D-04",
            "title": "数值比较器 7485、代码转换与 ALU 结构",
            "badges": [("4.6—4.8", PURPLE)],
            "layout": "split",
            "draw_fn": _draw_ch04_comp_alu,
            "cards": [
                {"heading": "4 位比较器 74HC85 / 74LS85", "pill": "由高到低比", "color": PURPLE,
                 "body": "先比最高位，相等时才依次看低位与级联输入端；单片工作时级联输入须接 I(A=B)=1、I(A>B)=I(A<B)=0！"},
                {"heading": "比较器串行 vs 并行扩展", "pill": "PPT P130—132", "color": BLUE,
                 "body": "串行扩展把低位片输出直接连高位片级联输入，电路简洁但延迟大；并行扩展多片同级比较再汇总，速度快但耗芯片多。"},
                {"heading": "代码转换与 8 功能 ALU", "pill": "PPT P137—156", "color": ORANGE,
                 "body": "74184/74185 实现 BCD 与二进制互转；ALU（如 74LS382）由逻辑单元 LU、算术单元 AU 和 MUX 拼成，通过控制码切换 8 种运算。"},
            ],
            "steps": [
                {"reveal": 1, "speech": "最后快速掌握四点六到四点八节三大拓展模块。多位数值比较器七四八五永远从最高位开始比，高位相等才看低位；单片使用时别忘把级联输入 I 等于端接 1，大于和小于端接 0。", "subtitle": "7485 从高位向低位逐位比较，单片时 I(A=B)=1"},
                {"reveal": 2, "speech": "扩展成八位比较器时，串行接法直接把低位片输出接到高位片级联端，电路简单但速度慢；并行接法多片并行再汇总，速度快但硬件复杂。", "subtitle": "8 位比较器：串行接法简单慢，并行接法复杂快"},
                {"reveal": 3, "speech": "代码转换芯片七四一八四负责 B C D 转二进制，七四一八五负责二进制转 B C D。而整个第四章的集大成者是算术逻辑单元 A L U，把逻辑单元、算术单元和数据选择器组合在一起，用三位选择码就能切换八种算术和逻辑运算！", "subtitle": "74184/74185 代码转换；ALU = LU + AU + MUX"},
            ],
            "transcript_notes": ["7485 级联接法与串并行对比；74184/74185；PPT P155 ALU 表达式 $y_i=S_0\\oplus(\\overline{S_1}b_i), C_{-1}=S_1\\oplus S_0$。"],
        },
        {
            "kind": "content",
            "tag": "考前避坑",
            "title": "第 4 章五大高频易错点排查",
            "badges": [("考前避坑清单", ORANGE)],
            "layout": "pitfalls",
            "banner": "【重点提醒】第 4 章芯片多、极性杂，这 5 个高频扣分坑考前务必牢记：",
            "cards": [
                {"heading": "易错 1：74148 输出误当原码，或分不清 GS' 与 EO'", "pill": "D-01", "color": RED,
                 "body": "× 以为输入 I7'=0 输出 111。 √ 纠正：74148 输出为 3 位二进制【反码】（I7' 有效输出 000），且 GS'=0 代表有输入，EO'=0 代表无输入。"},
                {"heading": "易错 2：74138 实现函数误接或门，或漏画使能端", "pill": "D-02", "color": ORANGE,
                 "body": "× 把低有效输出接或门。 √ 纠正：74138 低有效必须接【与非门】实现 Σm（或接与门连 0 项），且必须标明 G1=1, G2A'=G2B'=0！"},
                {"heading": "易错 3：MUX 接线忘记把 ST' 置 0，或接反地址高低位", "pill": "D-03", "color": BLUE,
                 "body": "× ST' 悬空或把 A2A1A0 接成 CBA。 √ 纠正：必须标清 ST'=0，且确保地址位 A2(高位)→A0(低位)与真值表变量顺序完全一致。"},
                {"heading": "易错 4：8421 BCD 加法器遗漏进位项 C4，只判 S4S3+S4S2", "pill": "D-04", "color": CYAN,
                 "body": "× 结果为 16~19 时 S4S3+S4S2=0 导致漏加 6！ √ 纠正：完整校正判据必含 C4，即 K4 = C4 + S4·S3 + S4·S2。"},
                {"heading": "易错 5：7485 单片使用或最低位片未给级联输入置初态", "pill": "D-04", "color": PURPLE,
                 "body": "× 三个级联端全接地或全悬空。 √ 纠正：单片或最低位片必须置 I(A=B)=1、I(A>B)=I(A<B)=0！"},
            ],
            "steps": [
                {"reveal": 1, "speech": "总结第四章五大高频丢分坑。第一，七四一四八输入低有效、输出是反码，别把 G S 非和 E O 非弄反。", "subtitle": "易错 1：74148 输出反码，区分 GS' 与 EO'"},
                {"reveal": 2, "speech": "第二，七四一三八输出低有效，接与非门连 1 项或者接与门连 0 项，三个使能端一定要画全。", "subtitle": "易错 2：74138 低有效配与非门，使能端勿漏画"},
                {"reveal": 3, "speech": "第三，数据选择器接线务必接地选通 S T 非，地址高低位顺序核对清楚。", "subtitle": "易错 3：MUX 选通 ST'=0，对齐地址高低位"},
                {"reveal": 5, "speech": "第四，B C D 加法器校正判据绝对不能丢掉 C4，完整式是 C4 加 S4 S3 加 S4 S2；第五，七四八五比较器最低位片别忘把 I 等于端接 1！", "subtitle": "易错 4—5：BCD 校正莫漏 C4，7485 级联端接 I(A=B)=1"},
            ],
            "transcript_notes": ["第 4 章 5 大易错雷区汇总。"],
        },
        {
            "kind": "outro",
            "title": "全章总结与下章衔接",
            "chapter_title": "第 4 章 常用组合逻辑功能器件（D-01 ~ D-04 完整精讲）",
            "takeaways": [
                "全章核心芯片：74148 / 74138 / 7448 / 74151 / 74153 / 7483 / 7485 / 74382",
                "三大必拿满分模板：74138 实现函数、MUX 卡诺图按行降维、7483 加 6 校正 BCD 加法",
                "配套实践：打开在线实验台，可交互体验 74138 译码器与 8 选 1 MUX 实时仿真！",
            ],
            "next_hint": "下章衔接：第 5 章《时序逻辑电路》（锁存器 / 触发器 / 时序分析与 FSM 设计）",
            "steps": [
                {
                    "speech": "第四章常用组合逻辑功能器件就全部精讲完成啦！现在知识库里的在线实验台已经新增了七四一三八译码器和数据选择器仿真器，大家看完视频一定要亲手点一点、再刷一遍第四章自测卷。下一集我们进入全书最硬核的第五章：时序逻辑电路！",
                    "subtitle": "第 4 章精讲完结，下章衔接第 5 章时序逻辑电路",
                }
            ],
            "transcript_notes": ["第 4 章收束与第 5 章预告。"],
        },
    ],
}
