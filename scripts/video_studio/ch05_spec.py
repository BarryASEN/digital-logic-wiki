#!/usr/bin/env python3
"""第 5 章《时序逻辑电路》全章核心精讲视频内容规格（覆盖 PPT 全部 124 页 + 教材 5.7 时序冒险补充）。"""

from diagrams import (
    BLUE, BLUE_LIGHT, BORDER, CYAN, GREEN, MUTED, NAVY, ORANGE, ORANGE_LIGHT,
    PURPLE, RED, TEXT, WHITE,
    draw_flow_blocks, draw_kmap, draw_rounded_box, draw_state_diagram, draw_table, draw_waveforms, get_font,
)


def _draw_ch05_model(draw, box, step):
    blocks = [
        ("5.1 结构与分类", "组合电路 + 存储电路（反馈）\n同步 vs 异步\nMealy(Z=F(X,Q)) vs Moore(Z=F(Q))", BLUE),
        ("5.2—5.3 锁存与触发", "电平敏感锁存器（RS/D）\n主从触发器（消空翻但抗扰弱）\n边沿触发器（维持阻塞 / CMOS TG）", CYAN),
        ("5.4—5.5 转换与参数", "代数法 & 图表法功能互转\n建立时间 tsu / 保持时间 th / fmax\n消颤开关 & 单脉冲发生器", GREEN),
        ("5.6—5.7 分析设计与冒险", "同步分析5步 / 异步时钟方程\n同步设计6步（111检测 / 模4可逆）\n必查自启动 + 教材5.7时序冒险", ORANGE),
    ]
    draw_flow_blocks(draw, box, blocks[: max(1, min(4, step))], direction="vertical", title="第 5 章时序逻辑电路知识全景（PPT 124 页 + 教材 5.7）")


def _draw_ch05_latches_ff(draw, box, step):
    x0, y0, x1, y1 = box
    headers = ["器件类型", "触发方式", "特性方程 Q^(n+1)", "约束条件", "抗干扰能力"]
    rows = [
        ["基本 RS 锁存器", "无时钟电平", "SD + RD'·Qn", "SD·RD = 0", "低（无控制）"],
        ["门控 D 锁存器", "C=1 电平透明", "D （C=1 时）", "无约束", "低（易空翻）"],
        ["主从 JK 触发器", "脉冲触发", "J·Qn' + K'·Qn", "无约束", "中（一次变化）"],
        ["边沿 D 触发器", "上升/下降沿", "D", "无约束", "高（仅采边沿）"],
        ["边沿 T / T' 触发器", "边沿触发", "T ⊕ Qn  (T=1翻转)", "无约束", "高（计数核心）"],
    ]
    draw_table(draw, (x0, y0, x1, y0 + 235), headers, rows, col_widths=[2.0, 1.5, 2.2, 1.3, 1.8], highlight_rows=[2, 3, 4] if step >= 2 else [0, 1], font_size=14, title="锁存器与四大触发器核心特性总表（PPT P11—65）")
    draw_rounded_box(draw, (x0, y0 + 248, x1, y1), radius=10, fill=BLUE_LIGHT, outline=BLUE)
    draw.text((x0 + 14, y0 + 260), "结构演进三大里程碑：解决什么痛点？", font=get_font(17, bold=True), fill=NAVY)
    notes = [
        "1) 门控锁存器 → 主从触发器：消除【空翻】（时钟高电平期间输出最多变一次，不振荡）",
        "2) 主从触发器 → 边沿触发器（维持阻塞 / CMOS传输门 TG1~TG4）：消除一次变化，抗干扰极强！",
        "3) 异步清零 RD' / 置1 SD'：低有效且优先级高于时钟 CLK，随时生效（如维持阻塞 D 触发器 PPT P58）",
    ]
    for i, n in enumerate(notes[: max(1, min(3, step))]):
        draw.text((x0 + 16, y0 + 294 + i * 36), n, font=get_font(15, bold=(i == 2)), fill=ORANGE if i == 2 else TEXT)


def _draw_ch05_edge_wave(draw, box, step):
    # Maintaining-blocking D-FF waveform with async RD' (PPT P58)
    sigs = [
        ("CLK(↑)", [0, 1, 0, 1, 0, 1, 0, 1, 0, 1]),
        ("RD'(异)", [1, 0, 1, 1, 1, 1, 1, 1, 1, 1]),
        ("D输入",   [1, 1, 1, 1, 0, 0, 1, 0, 1, 1]),
        ("Q输出",   [0, 0, 0, 1, 1, 0, 0, 0, 0, 1]),
    ]
    draw_waveforms(draw, (box[0], box[1], box[2], box[1] + 280), sigs, title="正边沿 D 触发器工作波形（含异步清零 RD'，PPT P58）", clock_edges=[1, 3, 5, 7, 9])
    draw_rounded_box(draw, (box[0], box[1] + 294, box[2], box[3]), radius=10, fill=ORANGE_LIGHT, outline=ORANGE)
    draw.text((box[0] + 14, box[1] + 306), "触发器关键动态时间参数（5.4.2 脉冲工作特性，PPT P75）", font=get_font(16, bold=True), fill=NAVY)
    pts = [
        "• 建立时间 tsu：时钟有效边沿到达【之前】，输入信号 D 必须提前保持稳定的最短时间",
        "• 保持时间 th ：时钟有效边沿到达【之后】，输入信号 D 必须继续保持不变的最短时间",
        "• 传输延迟 tpd & 最高时钟频率 fmax：决定触发器能可靠工作的速度上限（周期 T ≥ tpd + tcomb + tsu）",
    ]
    for i, p in enumerate(pts[: max(1, min(3, step))]):
        draw.text((box[0] + 16, box[1] + 336 + i * 28), p, font=get_font(14, bold=(i < 2)), fill=RED if i < 2 else TEXT)


def _draw_ch05_convert(draw, box, step):
    x0, y0, x1, y1 = box
    headers = ["原态 Qn", "次态 Qn+1", "D 激励", "J  K 激励", "T 激励", "S  R 激励"]
    rows = [
        ["0", "0", "0", "0  ×", "0", "0  ×"],
        ["0", "1", "1", "1  ×", "1", "1  0"],
        ["1", "0", "0", "×  1", "1", "0  1"],
        ["1", "1", "1", "×  0", "0", "×  0"],
    ]
    draw_table(draw, (x0, y0, x1, y0 + 205), headers, rows, highlight_rows=[1, 2], font_size=15, title="必背！四大触发器激励表（输入表，PPT P101）")
    draw_rounded_box(draw, (x0, y0 + 218, x1, y1), radius=10, fill=BLUE_LIGHT, outline=BLUE)
    draw.text((x0 + 14, y0 + 230), "触发器逻辑功能转换两大母题（PPT P68—72）", font=get_font(17, bold=True), fill=NAVY)
    eqs = [
        "① 代数比较法：JK → D  比较 J·Qn'+K'·Qn = D·Qn'+D·Qn  →  J = D， K = D'",
        "② 代数比较法：JK → T  比较 J·Qn'+K'·Qn = T·Qn'+T'·Qn →  J = K = T（T'=1时 J=K=1）",
        "③ 卡诺图表法：RS → JK（PPT P72 必考）由激励表化简得  S = J·Qn'， R = K·Qn！",
    ]
    for i, e in enumerate(eqs[: max(1, min(3, step))]):
        draw.text((x0 + 16, y0 + 266 + i * 42), e, font=get_font(15, bold=True), fill=ORANGE if i == 2 else TEXT)


def _draw_ch05_analysis(draw, box, step):
    blocks = [
        ("1. 写方程", "写出各触发器驱动方程 W\n和电路输出方程 Z\n(异步加写时钟方程 CLKi)", BLUE),
        ("2. 求状态方程", "将驱动方程代入\n对应触发器特性方程\n得次态方程 Q^(n+1)", CYAN),
        ("3. 列状态表", "遍历所有输入 X 与现态 Qn\n逐行算出次态 Q^(n+1)\n和输出 Z", GREEN),
        ("4. 画图定功能", "画状态图 / 时序波形图\n核查无效态能否自启动\n概括逻辑功能(如模N计数)", ORANGE),
    ]
    draw_flow_blocks(draw, (box[0], box[1], box[2], box[1] + 290), blocks[: max(1, min(4, step))], direction="vertical", title="同步 / 异步时序电路标准分析步骤（PPT P80—95）")
    draw_rounded_box(draw, (box[0], box[1] + 304, box[2], box[3]), radius=10, fill=ORANGE_LIGHT, outline=ORANGE)
    draw.text((box[0] + 14, box[1] + 314), "异步时序电路关键差异（PPT P92）：各触发器时钟不同步！", font=get_font(16, bold=True), fill=RED)
    draw.text((box[0] + 14, box[1] + 344), "修正特性方程：Qi^(n+1) = (Ji·Qi' + Ki'·Qi)·CLKi + Qi·CLKi'  （仅有效沿翻转，其余保持！）", font=get_font(15, bold=True), fill=NAVY)


def _draw_ch05_fsm111(draw, box, step):
    x0, y0, x1, y1 = box
    nodes = [
        ("S0", 0.22, 0.28, "S0\n(00)", False),
        ("S1", 0.78, 0.28, "S1\n(01)", False),
        ("S2", 0.50, 0.74, "S2\n(10)", False),
    ]
    edges = [
        ("S0", "S0", "0/0", 0, BLUE),
        ("S0", "S1", "1/0", -22, GREEN),
        ("S1", "S0", "0/0", -22, BLUE),
        ("S1", "S2", "1/0", 16, GREEN),
        ("S2", "S0", "0/0", 16, BLUE),
        ("S2", "S2", "1/1", 0, RED),
    ]
    if step >= 3:
        nodes.append(("INV", 0.85, 0.76, "无效\n(11)", True))
        edges.append(("INV", "S2", "1/1", 10, ORANGE))
        edges.append(("INV", "S0", "0/0", 36, ORANGE))
    draw_state_diagram(draw, (x0, y0, x1, y0 + 275), nodes, edges, title="压轴母题 1（PPT P97—105）：'111' 序列检测器状态图与自启动")
    draw_rounded_box(draw, (x0, y0 + 288, x1, y1), radius=10, fill=BLUE_LIGHT, outline=BLUE)
    draw.text((x0 + 14, y0 + 298), "选用 D 触发器卡诺图化简结果（PPT P103—104，已自动程序验算）：", font=get_font(15, bold=True), fill=NAVY)
    eqs = [
        "• 驱动方程：D1 = X·(Q0 + Q1)，   D0 = X·Q0'·Q1'",
        "• 输出方程：Z = X·Q1    （Mealy 型：输出同时取决于输入 X 与现态 Q1！）",
        "• 自启动验证（必考！）：无效态 11 在 X=0 → 00(S0)，X=1 → 10(S2)，均回到有效循环 → 能自启动！",
    ]
    for i, e in enumerate(eqs[: max(1, min(3, step))]):
        draw.text((x0 + 16, y0 + 328 + i * 28), e, font=get_font(14, bold=True), fill=ORANGE if i == 2 else TEXT)


def _draw_ch05_mod4(draw, box, step):
    x0, y0, x1, y1 = box
    nodes = [
        ("S0", 0.25, 0.28, "S0\n(00)", False),
        ("S1", 0.75, 0.28, "S1\n(01)", False),
        ("S2", 0.75, 0.74, "S2\n(10)", False),
        ("S3", 0.25, 0.74, "S3\n(11)", False),
    ]
    edges = [
        ("S0", "S1", "X=0", -28, BLUE),
        ("S1", "S2", "X=0", -34, BLUE),
        ("S2", "S3", "X=0", -28, BLUE),
        ("S3", "S0", "X=0", -34, BLUE),
        ("S1", "S0", "X=1", -28, ORANGE),
        ("S2", "S1", "X=1", -34, ORANGE),
        ("S3", "S2", "X=1", -28, ORANGE),
        ("S0", "S3", "X=1", -34, ORANGE),
    ]
    draw_state_diagram(draw, (x0, y0, x1, y0 + 275), nodes, edges, title="压轴母题 2（PPT P108—111）：JK 触发器设计模 4 可逆计数器")
    draw_rounded_box(draw, (x0, y0 + 288, x1, y1), radius=10, fill=ORANGE_LIGHT, outline=ORANGE)
    draw.text((x0 + 14, y0 + 298), "分离状态表 + 对比 T 触发器方程 Q^(n+1) = T ⊕ Qn 秒杀驱动方程：", font=get_font(15, bold=True), fill=NAVY)
    eqs = [
        "• 低位次态：Q0^(n+1) = Q0' = 1 ⊕ Q0   →  J0 = K0 = 1（每拍必翻转）",
        "• 高位次态：Q1^(n+1) = (Q0 ⊕ X) ⊕ Q1  →  J1 = K1 = Q0 ⊕ X（仅需 1 个异或门！）",
        "• 自启动：4 个状态全部为有效状态，无无效状态，天然自启动！",
    ]
    for i, e in enumerate(eqs[: max(1, min(3, step))]):
        draw.text((x0 + 16, y0 + 328 + i * 28), e, font=get_font(15, bold=True), fill=RED if i == 1 else TEXT)


def _draw_ch05_fsm_hazard(draw, box, step):
    x0, y0, x1, y1 = box
    headers = ["对比维度", "Moore 型有限状态机", "Mealy 型有限状态机"]
    rows = [
        ["输出依赖关系", "仅取决于现态：Z = F(Q)", "取决于现态和当前输入：Z = F(X, Q)"],
        ["状态图输出标注", "标在状态圆圈内部（S/Z）", "标在状态转换箭线上（X/Z）"],
        ["相同功能状态数", "通常多 1 个状态", "状态更精简（如111检测仅3态）"],
        ["抗输入毛刺能力", "强（输出随同步时钟稳定变化）", "弱（输入毛刺可能直通输出）"],
        ["VHDL 典型写法", "三进程（时钟 + 次态 + 输出）", "两进程（时钟次态 + 组合输出）"],
    ]
    draw_table(draw, (x0, y0, x1, y0 + 245), headers, rows, col_widths=[1.8, 3.0, 3.0], highlight_rows=[0, 3], font_size=14, title="Moore 型 vs Mealy 型 FSM 全面对比（5.6.4，PPT P112—124）")
    draw_rounded_box(draw, (x0, y0 + 260, x1, y1), radius=10, fill=BLUE_LIGHT, outline=BLUE)
    draw.text((x0 + 14, y0 + 272), "教材补充 5.7：时序逻辑电路中的冒险与消除（教材 P179—181）", font=get_font(16, bold=True), fill=NAVY)
    notes = [
        "• 同步时序电路天然优势：时钟有效边沿采样屏蔽了组合逻辑稳态前的窄毛刺（只要满足 tsu/th）！",
        "• 致命高危区：异步清零 RD'、异步置1 SD' 以及异步时钟信号线上【绝对不能出现毛刺】！",
        "• 消除方法：优先用同步时序架构、组合激励加冗余项、必要时采用格雷码状态编码减少多比特同时翻转。",
    ]
    for i, n in enumerate(notes[: max(1, min(3, step))]):
        draw.text((x0 + 16, y0 + 304 + i * 32), n, font=get_font(14, bold=(i == 1)), fill=RED if i == 1 else TEXT)


CH05_SPEC = {
    "id": "ch05",
    "owner": "宋承阳",
    "reviewer": "张增焱",
    "coverage": "《数字逻辑电路与系统设计（第3版）》第 5 章 PPT 全部 124 页 + 教材 5.7 时序冒险补充",
    "footer": "数字逻辑课程复习系列 | 第 5 章 时序逻辑电路 · 全章核心精讲",
    "slides": [
        {
            "kind": "cover",
            "title": "第 5 章：时序逻辑电路",
            "chapter_badge": "数字逻辑课程复习系列 · 第 5 章",
            "subtitle": "锁存器与边沿触发器 · 功能转换 · 同步时序分析与 FSM 设计",
            "coverage": "依据教材：《数字逻辑电路与系统设计（第3版）》 | 覆盖第 5 章 PPT 全部 124 页 + 教材 5.7 补充",
            "bullets": [
                "E-01 时序电路基本模型（三大方程）与 Mealy / Moore 分类",
                "E-02 锁存器 → 主从触发器 → 边沿触发器（维持阻塞 / CMOS TG）",
                "E-03 四大触发器特性方程、激励表、功能转换与建立/保持时间",
                "E-04 同步/异步分析与压轴设计（'111' 检测器、模 4 可逆、自启动）",
            ],
            "steps": [
                {
                    "speech": "大家好，今天我们攻克整个数字逻辑课程最硬核、分值最重的第五章：时序逻辑电路！从这一章开始，电路拥有了记忆能力。我会带大家打通从锁存器、触发器到同步时序分析和状态机设计的完整闭环，每一道压轴母题都讲透！",
                    "subtitle": "第 5 章精讲：打通锁存器、边沿触发器到时序分析与状态机设计",
                }
            ],
            "transcript_notes": ["封面与第 5 章四大核心专题导航（E-01 ~ E-04）。"],
        },
        {
            "kind": "content",
            "tag": "全局框架",
            "title": "时序电路核心模型与四大模块导航",
            "badges": [("5.1—5.7 全览", BLUE)],
            "layout": "split",
            "draw_fn": _draw_ch05_model,
            "cards": [
                {"heading": "有记忆、有反馈的本质", "pill": "5.1 概述", "color": BLUE,
                 "body": "任意时刻输出不仅取决于当前输入 X，还取决于此前存入存储电路的现态 Q；由组合逻辑 + 反馈存储电路构成。"},
                {"heading": "描述时序电路的三大方程", "pill": "必背基石", "color": CYAN,
                 "body": "① 输出方程 Z(tn)；② 驱动（激励）方程 W(tn)；③ 状态（次态）方程 Q(tn+1)。辅以状态表与状态图。"},
                {"heading": "按时钟与输出双维度分类", "pill": "高频概念", "color": ORANGE,
                 "body": "按时钟分【同步】（共同时钟）与【异步】；按输出分【Mealy 型】（与 X、Q 都有关）与【Moore 型】（仅与 Q 有关）。"},
            ],
            "steps": [
                {"reveal": 1, "speech": "与组合逻辑电路最大的不同是：时序逻辑电路内部增加了存储电路和反馈回路，所以输出既看当前输入，又看过去的状态。", "subtitle": "时序电路 = 组合电路 + 反馈存储电路"},
                {"reveal": 2, "speech": "分析任意时序电路都离不开三大方程：输出方程、驱动方程和状态方程，把状态转移画出来就是状态表和状态图。", "subtitle": "核心三方程：输出方程、驱动方程、状态方程"},
                {"reveal": 3, "speech": "分类要记牢两对词：所有触发器用同一个时钟叫同步，否则叫异步；输出同时跟输入和现态有关叫米里型，只跟现态有关叫摩尔型。", "subtitle": "区分同步/异步，区分 Mealy 型与 Moore 型"},
            ],
            "transcript_notes": ["5.1 概述：时序电路结构模型、三大方程、同步/异步与 Mealy/Moore 分类。"],
        },
        {
            "kind": "content",
            "tag": "E-01",
            "title": "存储单元演进：锁存器 → 主从 → 边沿触发器",
            "badges": [("5.2—5.3", CYAN), ("高频对比", ORANGE)],
            "layout": "split",
            "draw_fn": _draw_ch05_latches_ff,
            "cards": [
                {"heading": "锁存器（电平敏感）", "pill": "5.2", "color": BLUE,
                 "body": "基本 RS 锁存器存在 SD·RD=0 约束；门控 D 锁存器消除约束，但 C=1 期间输出随输入直通变化，易发生【空翻】。"},
                {"heading": "主从触发器（脉冲触发）", "pill": "5.3.1", "color": CYAN,
                 "body": "两级锁存器反相时钟串联，消除空翻；但整个时钟高/低电平采样期间输入干扰仍会被主锁存器锁住（抗干扰弱）。"},
                {"heading": "边沿触发器（现代绝对主流）", "pill": "5.3.2", "color": GREEN,
                 "body": "仅在时钟上升沿或下降沿瞬间采样！掌握维持阻塞 D 触发器与 CMOS 传输门（TG1~TG4）边沿 D 触发器。"},
            ],
            "steps": [
                {"reveal": 1, "speech": "五点二和五点三节是一条非常清晰的进化线！最初的基本 R S 锁存器靠交叉耦合实现双稳态，但有 S R 不能同时有效的约束；门控 D 锁存器消除了约束，却在使能高电平期间输入一变输出就变，容易产生多次翻转也就是空翻。", "subtitle": "锁存器电平敏感，C=1 期间易发生空翻"},
                {"reveal": 2, "speech": "为了干掉空翻，出现了主从触发器，一个时钟周期输出最多变一次；但它采样窗口太长，输入端只要在时钟有效期间闪一下干扰，主锁存器就会误记，抗干扰依然不强。", "subtitle": "主从触发器消除空翻，但存在抗干扰偏弱缺陷"},
                {"reveal": 3, "speech": "最终进化出抗干扰极强的边沿触发器：只在时钟上升沿或下降沿极短瞬间采样！请务必背熟左表四大特性方程：D 触发器次态等于 D，J K 触发器是 J 乘 Q非 加 K非 乘 Q，T 触发器是 T 异或 Q。", "subtitle": "边沿触发器抗干扰最强，背熟 D / JK / T / RS 四大特性方程"},
            ],
            "transcript_notes": ["锁存器 → 主从触发器 → 边沿触发器演进；四大特性方程总表。"],
        },
        {
            "kind": "content",
            "tag": "E-02",
            "title": "边沿 D 触发器波形画法与脉冲时间参数",
            "badges": [("5.3.2 & 5.4.2", BLUE), ("画波形必考", RED)],
            "layout": "split",
            "draw_fn": _draw_ch05_edge_wave,
            "cards": [
                {"heading": "异步置位/清零端优先级最高！", "pill": "PPT P58", "color": RED,
                 "body": "画波形先找异步 RD' 和 SD'！只要 RD'=0（低有效），无论 CLK 和 D 是什么，Q 立刻瞬间清零，绝不等时钟沿！"},
                {"heading": "边沿采样黄金法则", "pill": "画图零失误", "color": BLUE,
                 "body": "在每个有效时钟沿（如上升沿 ↑）画一条竖虚线，只看竖线【左侧紧挨着】的 D 电平，画成向右一直保持到下一沿的台阶！"},
                {"heading": "建立时间 tsu 与保持时间 th", "pill": "5.4.2 必考", "color": ORANGE,
                 "body": "数据 D 必须在时钟沿【前】稳定 tsu、沿【后】保持 th，否则触发器进入亚稳态导致采样出错！"},
            ],
            "steps": [
                {"reveal": 1, "speech": "考试画触发器波形图，记住两条铁律保你一分不丢！第一条，先检查有没有异步清零 R D 非或异步置一 S D 非，只要低电平有效，输出立刻翻转，根本不管时钟！看左图第一个周期，R D 非一拉低，Q 立刻被按死在 0。", "subtitle": "画波形第一铁律：异步 RD'/SD' 优先级最高，立刻生效"},
                {"reveal": 2, "speech": "第二条，异步端无效后，在每个时钟上升沿画竖虚线，只看虚线左边那一瞬间 D 的值，然后向右拉平到下一个上升沿，中间 D 怎么跳都完全忽略！", "subtitle": "画波形第二铁律：只在时钟有效沿左侧一瞬间采样"},
                {"reveal": 3, "speech": "最后记住五点四点二节的脉冲时间参数：时钟沿到来前输入要提前稳住建立时间 tsu，到达后要继续稳住保持时间 th，这两项加上传输延迟共同决定了触发器的最高工作频率 f max。", "subtitle": "记住 tsu（沿前稳定）、th（沿后保持）与 fmax"},
            ],
            "transcript_notes": ["维持阻塞正边沿 D 触发器波形画法（PPT P58）与脉冲工作特性（tsu/th/tpd/fmax）。"],
        },
        {
            "kind": "content",
            "tag": "E-03",
            "title": "触发器激励表与逻辑功能转换双法",
            "badges": [("5.4.1 功能转换", GREEN), ("必背激励表", ORANGE)],
            "layout": "split",
            "draw_fn": _draw_ch05_convert,
            "cards": [
                {"heading": "四大激励表速记口诀", "pill": "设计必备", "color": BLUE,
                 "body": "D 看次态；T 看变不变（不变0，变1）；JK 记 0→0(0×), 0→1(1×), 1→0(×1), 1→1(×0)——大量无关项极易化简！"},
                {"heading": "代数比较法（最快）", "pill": "PPT P68—70", "color": GREEN,
                 "body": "把目标方程凑成已有触发器方程结构对比系数：JK 转 D 得 J=D, K=D'；JK 转 T 得 J=K=T；J=K=1 即 T' 翻转触发器。"},
                {"heading": "图表卡诺图法（万能）", "pill": "PPT P71—73", "color": ORANGE,
                 "body": "如 RS 转 JK：先列 JK 特性表，再查 RS 激励表填 S、R 列，用卡诺图化简立刻得 S = J·Qn'，R = K·Qn！"},
            ],
            "steps": [
                {"reveal": 1, "speech": "左上方这张四大触发器激励表是整个第五章设计的弹药库！尤其是 J K 激励表：0 变 0 是 0 叉，0 变 1 是 1 叉，1 变 0 是叉 1，1 变 1 是叉 0，有一半都是无关项，后面化简特别爽！", "subtitle": "熟记 D / JK / T / RS 四大触发器激励表"},
                {"reveal": 2, "speech": "触发器功能互转有两种方法。结构简单的直接用代数比较法：把 J K 变 D 触发器，令 J 等于 D、K 等于 D非；把 J K 变 T 触发器，把 J 和 K 连在一起接 T 就行。", "subtitle": "代数法：JK→D(J=D,K=D')，JK→T(J=K=T)"},
                {"reveal": 3, "speech": "复杂转换用图表法，比如课件第七十二页把 R S 转成 J K：列出 J K 真值表，逐行查 R S 激励表填入卡诺图，立刻化简得到 S 等于 J 乘 Q非、R 等于 K 乘 Q。另外五点五节还介绍了 R S 消颤开关和 D 触发器单脉冲发生器两个实用电路。", "subtitle": "图表法（PPT P72）：RS→JK 得 S=J·Qn', R=K·Qn"},
            ],
            "transcript_notes": ["激励表速记；JK→D、JK→T、RS→JK（PPT P68-72）；5.5 消颤与单脉冲应用。"],
        },
        {
            "kind": "content",
            "tag": "E-04",
            "title": "同步与异步时序电路标准分析步骤",
            "badges": [("5.6.1—5.6.2", BLUE), ("必考大题", RED)],
            "layout": "split",
            "draw_fn": _draw_ch05_analysis,
            "cards": [
                {"heading": "同步分析 5 步 SOP", "pill": "PPT P80", "color": BLUE,
                 "body": "① 写驱动与输出方程 → ② 代入特性方程求状态方程 → ③ 列状态表 → ④ 画状态图/时序图 → ⑤ 查自启动并概括功能。"},
                {"heading": "异步分析关键加一步", "pill": "PPT P86—95", "color": RED,
                 "body": "异步电路各触发器时钟不同！必须先写每个触发器的【时钟方程 CLKi】，判断哪一拍产生有效沿，无有效沿的触发器一律保持原态！"},
                {"heading": "自启动特性必查！", "pill": "扣分红线", "color": ORANGE,
                 "body": "凡存在无效状态（未进入主循环的编码），必须算出其下一状态，确认能经有限拍回到有效圈，才算具备自启动能力。"},
            ],
            "steps": [
                {"reveal": 1, "speech": "进入压轴大题板块五点六节！同步时序电路分析死守五步流程：一写驱动和输出方程，二代入触发器特性方程算出次态方程，三列全状态表，四画状态图，五总结电路功能并检查自启动。", "subtitle": "同步分析五步法：驱动/输出 → 次态 → 状态表 → 状态图 → 功能"},
                {"reveal": 2, "speech": "如果遇到异步时序电路，千万不能把所有触发器当成同时翻转！一定要多写一步时钟方程，把没有收到有效时钟沿的触发器状态保持不变，或者代入左下方带时钟项的修正特性方程再逐状态推演。", "subtitle": "异步分析关键：增写时钟方程，无有效沿的触发器保持原态"},
                {"reveal": 3, "speech": "提醒大家：无论同步还是异步分析题，只要主循环状态数少于 2 的 n 次方，务必把剩余无效状态也算一遍次态画在状态图外围，说明电路能不能自启动！", "subtitle": "凡有无效状态，务必验算能否回到有效圈（自启动）"},
            ],
            "transcript_notes": ["5.6.1 同步分析 5 步 SOP；5.6.2 异步时钟方程修正；自启动核查。"],
        },
        {
            "kind": "content",
            "tag": "E-04",
            "title": "同步设计压轴一：“111”序列检测器（含自启动）",
            "badges": [("5.6.3 设计", RED), ("PPT P97—105", ORANGE)],
            "layout": "split",
            "draw_fn": _draw_ch05_fsm111,
            "cards": [
                {"heading": "1—3 步：建图、化简与编码", "pill": "4态化3态", "color": BLUE,
                 "body": "需求：连续输入 3 个及以上 '1' 输出 '1'（可重叠）。原始 S2 与 S3 等价合并，化简为 3 态 S0(00)、S1(01)、S2(10)，需 2 个触发器。"},
                {"heading": "4 步：选 D 触发器求驱动与输出", "pill": "卡诺图化简", "color": GREEN,
                 "body": "D 触发器最省事（Dn = Q^(n+1)）！把无效态 11 填无关项 ×，化简得 D1 = X(Q0+Q1)，D0 = X·Q0'·Q1'，Z = X·Q1。"},
                {"heading": "5—6 步：自启动检查与画图", "pill": "绝对必查！", "color": ORANGE,
                 "body": "将无关项填回方程验算无效态 11：X=0 时次态为 00，X=1 时次态为 10，均立刻落入有效状态圈 → 能自启动！"},
            ],
            "steps": [
                {"reveal": 1, "speech": "来看同步时序设计的头号经典母题，课件第九十七页的 111 序列检测器，要求连续收到三个及以上 1 时输出 1。画原始状态图时有四个状态，但 S2 和 S3 在相同输入下次态和输出完全一致，合并消冗后只剩三个状态，用两位编码 00、01、10。", "subtitle": "步 1—3：建原始状态图 → 合并等价态 S2/S3 → 编码 00/01/10"},
                {"reveal": 2, "speech": "第四步选 D 触发器最轻松，因为 D 直接等于次态！把未用的 11 态当作无关项填入卡诺图，立刻化简得到 D1 等于 X 乘 Q0 加 Q1，D0 等于 X 乘 Q0 非 Q1 非，输出 Z 等于 X 乘 Q1。", "subtitle": "步 4：利用无关项化简得 D1=X(Q0+Q1), D0=X·Q0'Q1', Z=X·Q1"},
                {"reveal": 3, "speech": "第五步千万别漏！把无效态 11 代回刚才化简完的方程检查自启动：输入 0 跳回 00，输入 1 跳到 10，不管输入什么一拍就能回到有效圈，完美自启动！最后画出逻辑图就拿满分。", "subtitle": "步 5：回代无效态 11 → 00/10，确证能够自启动"},
            ],
            "transcript_notes": ["PPT P97-P105 '111' 序列检测器完整 6 步设计流程与自启动验算。"],
        },
        {
            "kind": "content",
            "tag": "E-04",
            "title": "同步设计压轴二：JK 触发器模 4 可逆计数器",
            "badges": [("5.6.3 设计", CYAN), ("PPT P108—111", BLUE)],
            "layout": "split",
            "draw_fn": _draw_ch05_mod4,
            "cards": [
                {"heading": "题意与状态图建模", "pill": "双向计数", "color": BLUE,
                 "body": "控制端 X=0 时顺时针加法 0→1→2→3→0；X=1 时逆时针减法 3→2→1→0→3。共 4 态直接编为 00, 01, 10, 11。"},
                {"heading": "第二招：分离状态表秒求方程", "pill": "PPT P110", "color": ORANGE,
                 "body": "直接从状态表写次态方程：Q0^(n+1)=Q0'；Q1^(n+1)=(Q0⊕X)⊕Q1。对比 T 触发器形式立刻得 J0=K0=1，J1=K1=Q0⊕X！"},
                {"heading": "极简硬件落地", "pill": "仅1个异或门", "color": GREEN,
                 "body": "两片 JK 触发器加仅仅 1 个异或门就搞定双向可逆计数！所有 4 态均为有效态，天然自启动。"},
            ],
            "steps": [
                {"reveal": 1, "speech": "再看课件第一百零八页另一道高频母题：用 J K 触发器设计模 4 可逆计数器。X 等于 0 时 0、1、2、3 循环加计数，X 等于 1 时 3、2、1、0 循环减计数，四个状态全占满，没有无效态。", "subtitle": "X=0 顺时针加法计数，X=1 逆时针减法计数"},
                {"reveal": 2, "speech": "这里展示求驱动方程的快捷大招——分离状态表法！观察真值表直接写出次态方程：低位每拍翻转即 Q0 非；高位次态恰好等于 Q0 异或 X 再异或 Q1！对照 T 触发器方程，立刻秒得 J0 等于 K0 等于 1，J1 等于 K1 等于 Q0 异或 X！", "subtitle": "分离状态表对比 T 方程：J0=K0=1，J1=K1=Q0⊕X"},
                {"reveal": 3, "speech": "整个可逆计数器画出来只需要两片 J K 触发器外加一个异或门，而且四个状态全有效，天然具备自启动特性。", "subtitle": "2 片 JK 触发器 + 1 个异或门即可实现，天然自启动"},
            ],
            "transcript_notes": ["PPT P108-P111 模 4 可逆计数器分离状态表法与极简电路。"],
        },
        {
            "kind": "content",
            "tag": "E-04",
            "title": "Moore vs Mealy 状态机与时序冒险（含教材 5.7）",
            "badges": [("5.6.4 VHDL", BLUE), ("含教材补充5.7", ORANGE)],
            "layout": "split",
            "draw_fn": _draw_ch05_fsm_hazard,
            "cards": [
                {"heading": "Moore vs Mealy 速判技巧", "pill": "选择/简答", "color": BLUE,
                 "body": "看输出方程里有没有直接出现外部输入 X：有 X 就是 Mealy 型（状态少但易受输入毛刺影响），没有 X 就是 Moore 型！"},
                {"heading": "FSM 的 VHDL 描述结构", "pill": "PPT P112—124", "color": CYAN,
                 "body": "时钟进程在 clk'event and clk='1' 处更新现态；组合进程用 CASE 描述次态转移与输出逻辑。"},
                {"heading": "时序逻辑电路中的冒险", "pill": "教材5.7补充", "color": RED,
                 "body": "同步时钟采样能天然免疫大部分组合毛刺，但异步清零/置位端与异步时钟线一旦出现毛刺就会直接误翻转，必须严防！"},
            ],
            "steps": [
                {"reveal": 1, "speech": "来看五点六点四节的有限状态机对比。如何一眼区分摩尔型和米里型？就看输出方程里有没有外部输入 X：像刚才 111 检测器输出 Z 等于 X 乘 Q1，有 X 就是米里型；只跟状态 Q 有关的则是摩尔型。", "subtitle": "看输出方程有无输入 X：有 X 为 Mealy，无 X 为 Moore"},
                {"reveal": 2, "speech": "用 V H D L 写状态机时，摩尔型常用三进程（时钟更新、次态计算、输出解码），米里型常用两进程，上升沿标准写法是 clk 撇 event and clk 等于 1。", "subtitle": "VHDL 同步上升沿标准写法：clk'event and clk='1'"},
                {"reveal": 3, "speech": "最后按教材五点七节补充时序冒险：同步时序电路因为只在时钟沿采样，只要满足建立和保持时间，就能挡住中间的组合毛刺；但异步清零、异步置位和异步时钟线绝对不能有毛刺，否则会瞬间触发误动作！", "subtitle": "教材 5.7：同步架构天然防组合毛刺，严防异步控制/时钟线毛刺"},
            ],
            "transcript_notes": ["5.6.4 Moore vs Mealy 对比及 VHDL；补充教材 5.7 时序逻辑电路中的冒险。"],
        },
        {
            "kind": "content",
            "tag": "考前避坑",
            "title": "第 5 章五大高频易错点排查",
            "badges": [("考前避坑清单", ORANGE)],
            "layout": "pitfalls",
            "banner": "【重点提醒】第 5 章是期末最容易一错全崩的章节，这 5 个红线必须死守：",
            "cards": [
                {"heading": "易错 1：混淆锁存器（电平透明）与触发器（边沿采样）画错波形", "pill": "E-01/E-02", "color": RED,
                 "body": "× 把边沿 D 触发器按 C=1 期间跟随输入来画。 √ 纠正：边沿触发器仅在有效沿左侧瞬间采样，其余时间输出保持不变！"},
                {"heading": "易错 2：画波形忽略异步清零 RD' / 置位 SD' 的最高优先级", "pill": "E-02", "color": ORANGE,
                 "body": "× 等到下一个时钟沿才清零。 √ 纠正：异步 RD'=0 或 SD'=0 优先级高于时钟，拉低瞬间立刻强制输出 0 或 1！"},
                {"heading": "易错 3：分析异步时序电路时误把所有触发器当同步同时翻转", "pill": "E-04", "color": BLUE,
                 "body": "× 不写时钟方程直接同步代次态。 √ 纠正：必须先写每个触发器的时钟方程，只有收到有效沿的触发器才翻转！"},
                {"heading": "易错 4：同步时序设计用完无关项后，忘记检验【自启动】", "pill": "E-04", "color": CYAN,
                 "body": "× 化简完卡诺图直接画图交卷。 √ 纠正：只要存在未用无效态，必须回代化简后的方程验算其去向，若掉进死循环须修改圈组！"},
                {"heading": "易错 5：混淆 Moore 型与 Mealy 型，或记反 tsu 与 th", "pill": "E-04", "color": PURPLE,
                 "body": "× 把建立时间当成沿后时间。 √ 纠正：建立时间 tsu 在沿【前】，保持时间 th 在沿【后】；Mealy 输出含 X，Moore 仅含 Q！"},
            ],
            "steps": [
                {"reveal": 1, "speech": "收尾前再过一遍第五章五大高频易错红线。第一，绝不能把边沿触发器当电平锁存器画波形；第二，遇到异步清零置位端，记住它优先级最高立刻生效。", "subtitle": "易错 1—2：边沿只看触发沿，异步清零/置位立即生效"},
                {"reveal": 3, "speech": "第三，异步时序电路必须先写时钟方程判断谁翻转、谁保持。", "subtitle": "易错 3：异步分析先写时钟方程"},
                {"reveal": 5, "speech": "第四，设计题用完无关项一定要把无效态代回去检查自启动；第五，牢记建立时间在沿前、保持时间在沿后，米里看 X 和 Q、摩尔只看 Q！", "subtitle": "易错 4—5：设计必查自启动，tsu 在沿前 th 在沿后"},
            ],
            "transcript_notes": ["第 5 章 5 大易错雷区汇总。"],
        },
        {
            "kind": "outro",
            "title": "全章总结与后续衔接",
            "chapter_title": "第 5 章 时序逻辑电路（E-01 ~ E-04 完整精讲）",
            "takeaways": [
                "全章主线：锁存/主从/边沿演进 → 特性方程与激励表 → 同步/异步分析 → FSM 六步设计与自启动",
                "必背压轴母题：RS→JK 功能转换、'111' 序列检测器（D 触发器）、模 4 可逆计数器（JK 触发器）",
                "配套实践：在线实验台已新增【边沿触发器实时波形 + 111 状态机单步模拟器】等你动手演练！",
            ],
            "next_hint": "下阶段预告：第 6 章《常用时序逻辑功能器件》（计数器 74160/163 与移位寄存器 74194）",
            "steps": [
                {
                    "speech": "好啦，数字逻辑第五章时序逻辑电路就全部精讲完毕！现在打开我们的在线知识库实验台，可以亲自单步打时钟脉冲体验 D 触发器、J K 触发器和 111 序列检测器状态跳变，再配合第五章自测卷把这章彻底吃透。下周我们继续攻克第六章，加油！",
                    "subtitle": "第 5 章精讲完结，欢迎前往在线实验台与自测卷实战巩固",
                }
            ],
            "transcript_notes": ["第 5 章收束与第 6 章预告。"],
        },
    ],
}
