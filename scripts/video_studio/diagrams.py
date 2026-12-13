#!/usr/bin/env python3
"""数字逻辑课程复习系列 · 统一工科视觉模板绘图与图解模块（对齐 Ch.1~Ch.2 现代工科蓝白风格）。"""

import math
from PIL import Image, ImageDraw, ImageFont

FONT_REG_PATH = r"C:\Windows\Fonts\msyh.ttc"
FONT_BOLD_PATH = r"C:\Windows\Fonts\msyhbd.ttc"
FONT_MONO_PATH = r"C:\Windows\Fonts\consola.ttf"

# 配色体系（与第 1、2 章精讲视频严格一致）
NAVY = (18, 51, 104)
NAVY_DARK = (11, 31, 66)
BLUE = (37, 99, 235)
BLUE_LIGHT = (232, 241, 255)
CYAN = (8, 145, 178)
CYAN_LIGHT = (228, 248, 252)
ORANGE = (234, 88, 12)
ORANGE_LIGHT = (255, 243, 232)
GREEN = (22, 163, 74)
GREEN_LIGHT = (232, 250, 238)
RED = (220, 38, 38)
RED_LIGHT = (254, 236, 236)
PURPLE = (124, 58, 237)
BG = (244, 247, 251)
WHITE = (255, 255, 255)
BORDER = (212, 224, 240)
TEXT = (24, 38, 64)
MUTED = (92, 112, 142)

_FONT_CACHE = {}


def get_font(size: int, bold: bool = False, mono: bool = False):
    key = (size, bold, mono)
    if key not in _FONT_CACHE:
        path = FONT_MONO_PATH if mono else (FONT_BOLD_PATH if bold else FONT_REG_PATH)
        try:
            _FONT_CACHE[key] = ImageFont.truetype(path, size)
        except Exception:
            _FONT_CACHE[key] = ImageFont.truetype(FONT_REG_PATH, size)
    return _FONT_CACHE[key]


def wrap_text(draw: ImageDraw.ImageDraw, text: str, font, max_w: int):
    """按像素宽度精准折行，支持中英文混排与显式换行符。"""
    lines = []
    for para in text.split("\n"):
        if not para:
            lines.append("")
            continue
        cur = ""
        for ch in para:
            test = cur + ch
            if draw.textlength(test, font=font) <= max_w:
                cur = test
            else:
                if cur:
                    lines.append(cur)
                cur = ch
        if cur:
            lines.append(cur)
    return lines


def draw_rounded_box(draw, box, radius=12, fill=WHITE, outline=BORDER, width=2):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def draw_pill(draw, x, y, text, fill=BLUE, text_color=WHITE, font_size=15, pad_x=12, pad_y=5):
    font = get_font(font_size, bold=True)
    tw = int(draw.textlength(text, font=font))
    th = font_size + 4
    box = (x, y, x + tw + pad_x * 2, y + th + pad_y * 2)
    draw.rounded_rectangle(box, radius=(th + pad_y * 2) // 2, fill=fill)
    draw.text((x + pad_x, y + pad_y - 1), text, font=font, fill=text_color)
    return box[2]


def draw_table(draw, box, headers, rows, col_widths=None, highlight_rows=None, font_size=16, title=None):
    """在指定矩形区域内绘制清爽现代的工科真值表/对比表。"""
    x0, y0, x1, y1 = box
    highlight_rows = set(highlight_rows or [])
    y = y0
    if title:
        f_t = get_font(18, bold=True)
        draw.text((x0 + 4, y), title, font=f_t, fill=NAVY)
        y += 30
    w = x1 - x0
    ncols = len(headers)
    if col_widths is None:
        col_widths = [w / ncols] * ncols
    else:
        s = sum(col_widths)
        col_widths = [w * cw / s for cw in col_widths]

    n_total = len(rows) + 1
    row_h = min(40, max(24, int((y1 - y) / max(1, n_total))))
    f_h = get_font(font_size, bold=True)
    f_c = get_font(font_size, bold=False)

    # Header
    draw.rounded_rectangle((x0, y, x1, y + row_h), radius=6, fill=NAVY)
    cx = x0
    for idx, h in enumerate(headers):
        cw = col_widths[idx]
        tw = draw.textlength(h, font=f_h)
        draw.text((cx + max(4, (cw - tw) / 2), y + (row_h - font_size) / 2 - 2), h, font=f_h, fill=WHITE)
        cx += cw
    y += row_h

    for r_idx, row in enumerate(rows):
        if y + row_h > y1 + 4:
            break
        if r_idx in highlight_rows:
            fill = ORANGE_LIGHT
        else:
            fill = WHITE if r_idx % 2 == 0 else (246, 250, 255)
        draw.rectangle((x0, y, x1, y + row_h), fill=fill, outline=BORDER, width=1)
        cx = x0
        for c_idx, cell in enumerate(row):
            cw = col_widths[c_idx]
            txt = str(cell)
            f_use = get_font(font_size, bold=(r_idx in highlight_rows or c_idx == 0))
            tw = draw.textlength(txt, font=f_use)
            col = ORANGE if (r_idx in highlight_rows and c_idx == len(row) - 1) else TEXT
            draw.text((cx + max(4, (cw - tw) / 2), y + (row_h - font_size) / 2 - 2), txt, font=f_use, fill=col)
            cx += cw
        y += row_h


def draw_kmap(draw, box, var_label, row_labels, col_labels, cells, loops=None, title=None):
    """绘制严格格雷码排布的 3/4 变量卡诺图，支持彩色高亮圈组。"""
    x0, y0, x1, y1 = box
    y = y0
    if title:
        draw.text((x0, y), title, font=get_font(18, bold=True), fill=NAVY)
        y += 30

    nrows, ncols = len(row_labels), len(col_labels)
    hdr_w, hdr_h = 74, 34
    cell_w = min(84, (x1 - x0 - hdr_w - 10) // ncols)
    cell_h = min(64, (y1 - y - hdr_h - 10) // nrows)
    gx = x0 + (x1 - x0 - hdr_w - cell_w * ncols) // 2
    gy = y + 6

    # Corner label
    draw.line((gx, gy, gx + hdr_w, gy + hdr_h), fill=BORDER, width=2)
    draw.text((gx + 4, gy + 14), var_label.split("\\")[0], font=get_font(14, bold=True), fill=NAVY)
    draw.text((gx + 36, gy + 2), var_label.split("\\")[1], font=get_font(14, bold=True), fill=CYAN)

    for c, cl in enumerate(col_labels):
        cx = gx + hdr_w + c * cell_w
        tw = draw.textlength(cl, font=get_font(16, bold=True))
        draw.text((cx + (cell_w - tw) / 2, gy + 8), cl, font=get_font(16, bold=True), fill=CYAN)

    for r, rl in enumerate(row_labels):
        ry = gy + hdr_h + r * cell_h
        tw = draw.textlength(rl, font=get_font(16, bold=True))
        draw.text((gx + (hdr_w - tw) / 2, ry + (cell_h - 18) / 2), rl, font=get_font(16, bold=True), fill=NAVY)
        for c in range(ncols):
            cx = gx + hdr_w + c * cell_w
            val = str(cells[r][c])
            fill = BLUE_LIGHT if val == "1" else (ORANGE_LIGHT if val in ("×", "X") else WHITE)
            draw.rectangle((cx, ry, cx + cell_w, ry + cell_h), fill=fill, outline=BORDER, width=2)
            col = BLUE if val == "1" else (ORANGE if val in ("×", "X") else MUTED)
            f_v = get_font(22, bold=True)
            vw = draw.textlength(val, font=f_v)
            draw.text((cx + (cell_w - vw) / 2, ry + (cell_h - 26) / 2), val, font=f_v, fill=col)

    # Loops: list of (r1, c1, r2, c2, color, label)
    for lp in (loops or []):
        r1, c1, r2, c2, color, lbl = lp
        lx0 = gx + hdr_w + c1 * cell_w + 5
        ly0 = gy + hdr_h + r1 * cell_h + 5
        lx1 = gx + hdr_w + (c2 + 1) * cell_w - 5
        ly1 = gy + hdr_h + (r2 + 1) * cell_h - 5
        draw.rounded_rectangle((lx0, ly0, lx1, ly1), radius=12, outline=color, width=3)
        if lbl:
            draw.text((lx0 + 4, ly0 + 2), lbl, font=get_font(12, bold=True), fill=color)


def draw_waveforms(draw, box, signals, title=None, glitch_markers=None, clock_edges=None):
    """绘制数字逻辑时序波形图（含上升沿箭头与毛刺红圈标注）。"""
    x0, y0, x1, y1 = box
    y = y0
    if title:
        draw.text((x0 + 4, y), title, font=get_font(18, bold=True), fill=NAVY)
        y += 30
    draw_rounded_box(draw, (x0, y, x1, y1), radius=10, fill=WHITE, outline=BORDER)
    pad_l, pad_r, pad_t, pad_b = 88, 22, 18, 16
    ns = len(signals)
    row_h = (y1 - y - pad_t - pad_b) / max(1, ns)
    amp = min(28, row_h * 0.56)
    wx0, wx1 = x0 + pad_l, x1 - pad_r
    ww = wx1 - wx0

    # Vertical dashed grid
    nsteps = len(signals[0][1]) if signals else 8
    dx = ww / max(1, nsteps)
    for k in range(nsteps + 1):
        gx = int(wx0 + k * dx)
        for yy in range(int(y + pad_t), int(y1 - pad_b), 8):
            draw.line((gx, yy, gx, min(yy + 4, int(y1 - pad_b))), fill=(225, 232, 242), width=1)

    palette = [NAVY, BLUE, CYAN, GREEN, ORANGE, RED]
    for s_idx, (name, vals) in enumerate(signals):
        cy_base = y + pad_t + s_idx * row_h + row_h * 0.72
        cy_high = cy_base - amp
        col = palette[s_idx % len(palette)]
        draw.text((x0 + 12, cy_high + 2), name, font=get_font(16, bold=True), fill=col)

        pts = []
        for k, v in enumerate(vals):
            px0 = wx0 + k * dx
            px1 = wx0 + (k + 1) * dx
            py = cy_high if v == 1 else (cy_base if v == 0 else (cy_base + cy_high) / 2)
            if pts and pts[-1][1] != py:
                pts.append((px0, py))
            pts.append((px0, py))
            pts.append((px1, py))
        if len(pts) >= 2:
            draw.line(pts, fill=col, width=3)

        # Rising edge arrows on CLK
        if clock_edges and s_idx == 0:
            for k in clock_edges:
                ex = wx0 + k * dx
                ym = (cy_high + cy_base) / 2
                draw.polygon([(ex, ym - 6), (ex - 5, ym + 4), (ex + 5, ym + 4)], fill=RED)

    # Glitch markers: (signal_idx, step_pos, label)
    for gm in (glitch_markers or []):
        s_idx, pos, lbl = gm
        cy_base = y + pad_t + s_idx * row_h + row_h * 0.72
        cy_high = cy_base - amp
        gx = wx0 + pos * dx
        # Draw narrow negative spike
        draw.line((gx - 4, cy_high, gx - 4, cy_base, gx + 4, cy_base, gx + 4, cy_high), fill=RED, width=3)
        draw.ellipse((gx - 14, cy_high - 6, gx + 14, cy_base + 6), outline=RED, width=2)
        draw.text((gx + 16, cy_high - 4), lbl, font=get_font(14, bold=True), fill=RED)


def draw_chip_block(draw, box, chip_name, subtitle, left_pins, right_pins, bottom_note="", accent=BLUE):
    """绘制规范的 MSI 中规模集成芯片框图与引脚功能说明。"""
    x0, y0, x1, y1 = box
    draw_rounded_box(draw, box, radius=12, fill=WHITE, outline=BORDER)
    bx0, by0, bx1, by1 = x0 + 158, y0 + 24, x1 - 158, y1 - (44 if bottom_note else 20)
    draw.rounded_rectangle((bx0, by0, bx1, by1), radius=10, fill=BLUE_LIGHT, outline=accent, width=3)

    f_title = get_font(22, bold=True)
    tw = draw.textlength(chip_name, font=f_title)
    draw.text(((bx0 + bx1 - tw) / 2, by0 + 18), chip_name, font=f_title, fill=NAVY)
    f_sub = get_font(15, bold=False)
    sw = draw.textlength(subtitle, font=f_sub)
    draw.text(((bx0 + bx1 - sw) / 2, by0 + 50), subtitle, font=f_sub, fill=MUTED)

    f_pin = get_font(13, bold=True)
    # Left pins
    nl = len(left_pins)
    for i, (pin, desc) in enumerate(left_pins):
        py = by0 + 78 + i * ((by1 - by0 - 94) / max(1, nl - 1)) if nl > 1 else (by0 + by1) / 2
        draw.line((bx0 - 22, py, bx0, py), fill=NAVY, width=2)
        if pin.endswith("'") or pin.startswith("/"):
            draw.ellipse((bx0 - 10, py - 5, bx0, py + 5), fill=WHITE, outline=RED, width=2)
        pw = draw.textlength(desc, font=f_pin)
        draw.text((max(x0 + 6, bx0 - 26 - pw), py - 8), desc, font=f_pin, fill=TEXT)
        draw.text((bx0 + 10, py - 8), pin, font=f_pin, fill=accent)

    # Right pins
    nr = len(right_pins)
    for i, (pin, desc) in enumerate(right_pins):
        py = by0 + 78 + i * ((by1 - by0 - 94) / max(1, nr - 1)) if nr > 1 else (by0 + by1) / 2
        draw.line((bx1, py, bx1 + 22, py), fill=NAVY, width=2)
        if pin.endswith("'") or pin.startswith("/"):
            draw.ellipse((bx1, py - 5, bx1 + 10, py + 5), fill=WHITE, outline=RED, width=2)
        pw = draw.textlength(pin, font=f_pin)
        draw.text((bx1 - 10 - pw, py - 8), pin, font=f_pin, fill=accent)
        draw.text((bx1 + 26, py - 8), desc, font=f_pin, fill=TEXT)

    if bottom_note:
        f_n = get_font(15, bold=True)
        nw = draw.textlength(bottom_note, font=f_n)
        draw.text(((x0 + x1 - nw) / 2, y1 - 34), bottom_note, font=f_n, fill=ORANGE)


def draw_state_diagram(draw, box, nodes, edges, title=None):
    """绘制有限状态机状态转换图（圆圈状态 + 有向弧线 + X/Z 标签）。"""
    x0, y0, x1, y1 = box
    y = y0
    if title:
        draw.text((x0 + 4, y), title, font=get_font(18, bold=True), fill=NAVY)
        y += 28
    draw_rounded_box(draw, (x0, y, x1, y1), radius=10, fill=WHITE, outline=BORDER)
    cw, ch = x1 - x0, y1 - y
    r = 32

    pos_map = {}
    for nid, nx, ny, label, is_invalid in nodes:
        px = x0 + int(nx * cw)
        py = y + int(ny * ch)
        pos_map[nid] = (px, py)

    # Edges first
    for src, dst, lbl, curve, col in edges:
        sx, sy = pos_map[src]
        dx, dy = pos_map[dst]
        if src == dst:
            # Self loop above/left
            draw.arc((sx - 24, sy - r - 34, sx + 24, sy - r + 10), start=160, end=20, fill=col, width=2)
            draw.text((sx - 18, sy - r - 52), lbl, font=get_font(13, bold=True), fill=col)
        else:
            ang = math.atan2(dy - sy, dx - sx)
            mx = (sx + dx) / 2 - math.sin(ang) * curve
            my = (sy + dy) / 2 + math.cos(ang) * curve
            # Quadratic bezier approx
            pts = []
            for t_i in range(21):
                t = t_i / 20.0
                bx = (1 - t) ** 2 * sx + 2 * (1 - t) * t * mx + t ** 2 * dx
                by = (1 - t) ** 2 * sy + 2 * (1 - t) * t * my + t ** 2 * dy
                pts.append((bx, by))
            # Trim endpoints outside circle r
            trimmed = [p for p in pts if math.hypot(p[0] - sx, p[1] - sy) >= r + 2 and math.hypot(p[0] - dx, p[1] - dy) >= r + 2]
            if len(trimmed) >= 2:
                draw.line(trimmed, fill=col, width=2)
                ex, ey = trimmed[-1]
                px, py = trimmed[-2]
                ea = math.atan2(ey - py, ex - px)
                a1 = (ex - 10 * math.cos(ea - 0.45), ey - 10 * math.sin(ea - 0.45))
                a2 = (ex - 10 * math.cos(ea + 0.45), ey - 10 * math.sin(ea + 0.45))
                draw.polygon([(ex, ey), a1, a2], fill=col)
                mid_p = trimmed[len(trimmed) // 2]
                tw = draw.textlength(lbl, font=get_font(13, bold=True))
                draw.rounded_rectangle((mid_p[0] - tw / 2 - 4, mid_p[1] - 10, mid_p[0] + tw / 2 + 4, mid_p[1] + 9), radius=4, fill=WHITE)
                draw.text((mid_p[0] - tw / 2, mid_p[1] - 9), lbl, font=get_font(13, bold=True), fill=col)

    # Nodes on top
    for nid, nx, ny, label, is_invalid in nodes:
        px, py = pos_map[nid]
        fill = ORANGE_LIGHT if is_invalid else BLUE_LIGHT
        outline = ORANGE if is_invalid else BLUE
        draw.ellipse((px - r, py - r, px + r, py + r), fill=fill, outline=outline, width=3)
        lines = label.split("\n")
        total_h = len(lines) * 18
        for li, ltxt in enumerate(lines):
            f_n = get_font(14 if len(lines) > 1 else 16, bold=True)
            tw = draw.textlength(ltxt, font=f_n)
            draw.text((px - tw / 2, py - total_h / 2 + li * 18), ltxt, font=f_n, fill=ORANGE if is_invalid else NAVY)


def draw_flow_blocks(draw, box, blocks, direction="horizontal", title=None):
    """绘制清晰的步骤/架构流向框图。"""
    x0, y0, x1, y1 = box
    y = y0
    if title:
        draw.text((x0 + 4, y), title, font=get_font(18, bold=True), fill=NAVY)
        y += 30
    n = len(blocks)
    gap = 28
    if direction == "horizontal":
        bw = (x1 - x0 - gap * (n - 1)) / max(1, n)
        bh = min(130, y1 - y - 10)
        by = y + (y1 - y - bh) / 2
        for i, (head, desc, col) in enumerate(blocks):
            bx = x0 + i * (bw + gap)
            draw_rounded_box(draw, (bx, by, bx + bw, by + bh), radius=10, fill=WHITE, outline=col, width=2)
            draw.rounded_rectangle((bx, by, bx + bw, by + 32), radius=8, fill=col)
            tw = draw.textlength(head, font=get_font(15, bold=True))
            draw.text((bx + max(6, (bw - tw) / 2), by + 6), head, font=get_font(15, bold=True), fill=WHITE)
            lines = wrap_text(draw, desc, get_font(14), int(bw - 16))
            for li, ltxt in enumerate(lines[:4]):
                draw.text((bx + 8, by + 40 + li * 21), ltxt, font=get_font(14), fill=TEXT)
            if i < n - 1:
                ax0, ax1 = bx + bw + 4, bx + bw + gap - 4
                ay = by + bh / 2
                draw.line((ax0, ay, ax1 - 6, ay), fill=NAVY, width=3)
                draw.polygon([(ax1, ay), (ax1 - 9, ay - 6), (ax1 - 9, ay + 6)], fill=NAVY)
    else:
        bh = (y1 - y - gap * (n - 1)) / max(1, n)
        for i, (head, desc, col) in enumerate(blocks):
            by = y + i * (bh + gap)
            draw_rounded_box(draw, (x0, by, x1, by + bh), radius=10, fill=WHITE, outline=col, width=2)
            draw.rectangle((x0, by + 8, x0 + 8, by + bh - 8), fill=col)
            draw.text((x0 + 18, by + 8), head, font=get_font(16, bold=True), fill=col)
            lines = wrap_text(draw, desc, get_font(14), int(x1 - x0 - 28))
            for li, ltxt in enumerate(lines[:3]):
                draw.text((x0 + 18, by + 32 + li * 20), ltxt, font=get_font(14), fill=TEXT)
            if i < n - 1:
                ay0, ay1 = by + bh + 3, by + bh + gap - 3
                ax = (x0 + x1) / 2
                draw.line((ax, ay0, ax, ay1 - 6), fill=NAVY, width=3)
                draw.polygon([(ax, ay1), (ax - 6, ay1 - 9), (ax + 6, ay1 - 9)], fill=NAVY)
