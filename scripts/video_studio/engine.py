#!/usr/bin/env python3
"""数字逻辑课程复习系列 · 统一视频合成引擎（逐步揭示幻灯片 + Edge-TTS 配音 + 同步 SRT 字幕 + H.264 MP4）。"""

import asyncio
import os
import subprocess
import tempfile
from pathlib import Path
import edge_tts
import imageio_ffmpeg
from mutagen.mp3 import MP3
from PIL import Image, ImageDraw

from diagrams import (
    BG, BLUE, BLUE_LIGHT, BORDER, CYAN, CYAN_LIGHT, GREEN, GREEN_LIGHT,
    MUTED, NAVY, NAVY_DARK, ORANGE, ORANGE_LIGHT, RED, RED_LIGHT, TEXT, WHITE,
    draw_pill, draw_rounded_box, get_font, wrap_text,
)
from watermark import (
    build_ffmpeg_metadata_args, create_hidden_fingerprint_png, draw_visible_watermark,
)

W, H = 1280, 720
VOICE = "zh-CN-XiaoxiaoNeural"
RATE = "+10%"


def fmt_srt_time(sec: float) -> str:
    ms = int(round(sec * 1000))
    hh, rem = divmod(ms, 3600000)
    mm, rem = divmod(rem, 60000)
    ss, ms = divmod(rem, 1000)
    return f"{hh:02d}:{mm:02d}:{ss:02d},{ms:03d}"


def fmt_mmss(sec: float) -> str:
    s = int(round(sec))
    mm, ss = divmod(s, 60)
    return f"{mm:02d}:{ss:02d}"


def render_cover(chapter_badge: str, title: str, subtitle: str, coverage: str, bullets: list, subtitle_text: str):
    im = Image.new("RGB", (W, H), NAVY_DARK)
    draw = ImageDraw.Draw(im)
    # Subtle geometric grid accent
    for gx in range(0, W, 64):
        draw.line((gx, 0, gx, H), fill=(18, 44, 88), width=1)
    for gy in range(0, H, 64):
        draw.line((0, gy, W, gy), fill=(18, 44, 88), width=1)

    draw_rounded_box(draw, (72, 72, W - 72, H - 108), radius=20, fill=(17, 45, 92), outline=(49, 106, 206), width=2)
    draw_pill(draw, 112, 110, chapter_badge, fill=BLUE, font_size=18, pad_x=18, pad_y=7)
    draw.text((112, 174), title, font=get_font(44, bold=True), fill=WHITE)
    draw.text((112, 238), subtitle, font=get_font(24, bold=False), fill=(165, 206, 255))
    draw.line((112, 290, W - 112, 290), fill=(49, 106, 206), width=2)
    draw.text((112, 312), coverage, font=get_font(18), fill=(210, 228, 252))

    # Right/bottom module preview pills
    bx, by = 112, 368
    for idx, btxt in enumerate(bullets):
        col = BLUE if idx % 2 == 0 else CYAN
        draw_rounded_box(draw, (bx, by, W - 112, by + 44), radius=10, fill=(24, 58, 116), outline=col, width=2)
        draw.text((bx + 18, by + 10), btxt, font=get_font(18, bold=True), fill=WHITE)
        by += 54

    draw_subtitle_pill(draw, subtitle_text)
    draw.text((112, H - 36), "现代工科课程复习视频 · PPT讲解 + 关键步骤动画 + 同步字幕", font=get_font(15), fill=(155, 180, 220))
    draw_visible_watermark(im, dark_bg=True, font_size=18, margin_right=26, margin_bottom=12)
    return im


def render_outro(chapter_title: str, next_hint: str, takeaways: list, subtitle_text: str):
    im = Image.new("RGB", (W, H), NAVY_DARK)
    draw = ImageDraw.Draw(im)
    for gx in range(0, W, 64):
        draw.line((gx, 0, gx, H), fill=(18, 44, 88), width=1)
    for gy in range(0, H, 64):
        draw.line((0, gy, W, gy), fill=(18, 44, 88), width=1)

    draw_rounded_box(draw, (140, 96, W - 140, H - 120), radius=20, fill=(17, 45, 92), outline=(59, 130, 246), width=2)
    t1 = "数字逻辑课程复习系列"
    w1 = draw.textlength(t1, font=get_font(38, bold=True))
    draw.text(((W - w1) / 2, 136), t1, font=get_font(38, bold=True), fill=WHITE)

    t2 = f"本集已完成：{chapter_title}"
    w2 = draw.textlength(t2, font=get_font(22, bold=True))
    draw.text(((W - w2) / 2, 200), t2, font=get_font(22, bold=True), fill=(170, 212, 255))

    y = 262
    for tk in takeaways:
        draw_rounded_box(draw, (200, y, W - 200, y + 42), radius=10, fill=(23, 56, 112), outline=CYAN, width=1)
        wt = draw.textlength(tk, font=get_font(17))
        draw.text(((W - wt) / 2, y + 9), tk, font=get_font(17), fill=WHITE)
        y += 52

    draw_rounded_box(draw, (220, H - 196, W - 220, H - 148), radius=10, fill=(38, 46, 76), outline=ORANGE, width=2)
    wn = draw.textlength(next_hint, font=get_font(17, bold=True))
    draw.text(((W - wn) / 2, H - 183), next_hint, font=get_font(17, bold=True), fill=(255, 215, 175))

    draw_subtitle_pill(draw, subtitle_text)
    draw_visible_watermark(im, dark_bg=True, font_size=18, margin_right=26, margin_bottom=12)
    return im


def draw_subtitle_pill(draw, text: str):
    if not text:
        return
    font = get_font(20, bold=True)
    # Trim or split nicely if long
    lines = wrap_text(draw, text, font, W - 180)
    if len(lines) > 2:
        lines = [lines[0], "".join(lines[1:])[:38] + "..."]
    max_tw = max(draw.textlength(l, font=font) for l in lines)
    pad_x, pad_y = 22, 9
    bh = len(lines) * 28 + pad_y * 2
    bw = int(max_tw) + pad_x * 2
    x0 = (W - bw) // 2
    y0 = H - 46 - bh
    draw.rounded_rectangle((x0, y0, x0 + bw, y0 + bh), radius=12, fill=(14, 34, 72), outline=(72, 128, 224), width=2)
    for idx, ln in enumerate(lines):
        tw = draw.textlength(ln, font=font)
        draw.text(((W - tw) / 2, y0 + pad_y + idx * 28 - 2), ln, font=font, fill=WHITE)


def render_content_slide(slide: dict, reveal_count: int, subtitle_text: str, page_idx: int, total_pages: int, series_footer: str):
    """渲染标准 16:9 现代工科内容页，支持卡片按步骤逐步揭示。"""
    im = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(im)

    # Top header bar (68 px)
    draw.rectangle((0, 0, W, 68), fill=NAVY)
    nx = draw_pill(draw, 28, 17, slide["tag"], fill=BLUE, font_size=17, pad_x=14, pad_y=6)
    draw.text((nx + 16, 17), slide["title"], font=get_font(26, bold=True), fill=WHITE)

    # Right badges
    rx = W - 28
    for badge_txt, badge_col in reversed(slide.get("badges", [])):
        bf = get_font(14, bold=True)
        bw = int(draw.textlength(badge_txt, font=bf)) + 24
        rx -= bw
        draw.rounded_rectangle((rx, 20, rx + bw, 48), radius=14, fill=badge_col)
        draw.text((rx + 12, 24), badge_txt, font=bf, fill=WHITE)
        rx -= 10

    # Content area: y = 84 .. H - 108 (reserve space for subtitle + footer)
    content_top, content_bot = 84, H - 108
    layout = slide.get("layout", "split")  # split | full_cards | pitfalls | summary

    if layout == "split":
        # Left visual diagram area (60%), right stepped explanation cards (40%)
        left_box = (28, content_top, 756, content_bot)
        draw_rounded_box(draw, left_box, radius=14, fill=WHITE, outline=BORDER)
        if slide.get("draw_fn"):
            slide["draw_fn"](draw, (44, content_top + 14, 740, content_bot - 14), reveal_count)

        cards = slide.get("cards", [])
        visible_cards = cards[:reveal_count]
        cx0, cx1 = 776, W - 28
        avail_h = content_bot - content_top
        n_total = max(1, len(cards))
        gap = 12
        card_h = min(168, int((avail_h - gap * (n_total - 1)) / n_total))
        cy = content_top
        for idx, card in enumerate(visible_cards):
            accent = card.get("color", BLUE)
            is_latest = (idx == len(visible_cards) - 1)
            bg_c = WHITE if not is_latest else (248, 251, 255)
            draw_rounded_box(draw, (cx0, cy, cx1, cy + card_h), radius=12, fill=bg_c, outline=accent if is_latest else BORDER, width=3 if is_latest else 2)
            draw.rectangle((cx0, cy + 12, cx0 + 6, cy + card_h - 12), fill=accent)
            draw.text((cx0 + 18, cy + 10), card["heading"], font=get_font(17, bold=True), fill=accent)
            if card.get("pill"):
                pf = get_font(12, bold=True)
                pw = int(draw.textlength(card["pill"], font=pf)) + 16
                draw.rounded_rectangle((cx1 - pw - 10, cy + 10, cx1 - 10, cy + 32), radius=10, fill=accent)
                draw.text((cx1 - pw - 2, cy + 13), card["pill"], font=pf, fill=WHITE)
            lines = wrap_text(draw, card["body"], get_font(15), cx1 - cx0 - 30)
            for li, ln in enumerate(lines[:5]):
                draw.text((cx0 + 18, cy + 38 + li * 22), ln, font=get_font(15), fill=TEXT)
            cy += card_h + gap

    elif layout in ("pitfalls", "summary", "full_cards"):
        cards = slide.get("cards", [])
        visible_cards = cards[:reveal_count]
        banner = slide.get("banner")
        cy = content_top
        if banner:
            b_col = ORANGE if layout == "pitfalls" else NAVY
            b_bg = ORANGE_LIGHT if layout == "pitfalls" else BLUE_LIGHT
            draw_rounded_box(draw, (28, cy, W - 28, cy + 44), radius=10, fill=b_bg, outline=b_col, width=2)
            draw.text((46, cy + 10), banner, font=get_font(17, bold=True), fill=b_col)
            cy += 56
        n_total = max(1, len(cards))
        gap = 10
        card_h = min(102, int((content_bot - cy - gap * (n_total - 1)) / n_total))
        for idx, card in enumerate(visible_cards):
            accent = card.get("color", RED if layout == "pitfalls" else BLUE)
            is_latest = (idx == len(visible_cards) - 1)
            draw_rounded_box(draw, (28, cy, W - 28, cy + card_h), radius=10, fill=WHITE, outline=accent if is_latest else BORDER, width=3 if is_latest else 2)
            draw.rectangle((28, cy + 10, 36, cy + card_h - 10), fill=accent)
            draw.text((48, cy + 10), card["heading"], font=get_font(18, bold=True), fill=accent)
            if card.get("pill"):
                pf = get_font(13, bold=True)
                pw = int(draw.textlength(card["pill"], font=pf)) + 18
                draw.rounded_rectangle((W - 40 - pw, cy + 10, W - 40, cy + 34), radius=11, fill=accent)
                draw.text((W - 31 - pw, cy + 13), card["pill"], font=pf, fill=WHITE)
            lines = wrap_text(draw, card["body"], get_font(15), W - 96)
            for li, ln in enumerate(lines[:3]):
                draw.text((48, cy + 38 + li * 22), ln, font=get_font(15), fill=TEXT)
            cy += card_h + gap

    # Progress bar & footer (右下角固定放置实验室可视水印，页码整齐置于其左侧无重叠)
    draw.rectangle((0, H - 36, W, H), fill=WHITE)
    draw.line((0, H - 36, W, H - 36), fill=BORDER, width=2)
    prog_w = int(W * page_idx / max(1, total_pages))
    draw.rectangle((0, H - 38, prog_w, H - 34), fill=BLUE)
    draw.text((28, H - 28), series_footer, font=get_font(14), fill=MUTED)

    wm_x, _ = draw_visible_watermark(im, dark_bg=False, font_size=16, margin_right=22, margin_bottom=8)
    draw = ImageDraw.Draw(im)
    div_x = wm_x - 14
    draw.line((div_x, H - 26, div_x, H - 10), fill=BORDER, width=2)
    pg_txt = f"第 {page_idx:02d} / {total_pages:02d} 页"
    pw = draw.textlength(pg_txt, font=get_font(14, bold=True))
    draw.text((div_x - 14 - pw, H - 28), pg_txt, font=get_font(14, bold=True), fill=NAVY)

    draw_subtitle_pill(draw, subtitle_text)
    return im


async def synth_one(text: str, out_mp3: str):
    comm = edge_tts.Communicate(text, VOICE, rate=RATE)
    await comm.save(out_mp3)


async def synth_all(segments: list, tmp_dir: str):
    sem = asyncio.Semaphore(5)

    async def worker(idx, text):
        mp3_path = os.path.join(tmp_dir, f"seg_{idx:03d}.mp3")
        async with sem:
            for attempt in range(3):
                try:
                    await synth_one(text, mp3_path)
                    if os.path.exists(mp3_path) and os.path.getsize(mp3_path) > 500:
                        return mp3_path
                except Exception:
                    if attempt == 2:
                        raise
                    await asyncio.sleep(1.0)
        return mp3_path

    tasks = [worker(i, seg["speech"]) for i, seg in enumerate(segments)]
    return await asyncio.gather(*tasks)


def build_chapter_video(spec: dict, out_mp4: Path, out_srt: Path, out_transcript: Path):
    """完整生成单章 MP4 视频、SRT 同步字幕与精确 [MM:SS] 时间戳讲稿。"""
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    slides = spec["slides"]
    total_pages = len(slides)
    series_footer = spec["footer"]

    # Flatten slide steps into spoken segments
    segments = []
    for p_idx, sl in enumerate(slides, start=1):
        steps = sl["steps"]
        for s_idx, st in enumerate(steps, start=1):
            segments.append({
                "page_idx": p_idx,
                "slide": sl,
                "reveal": st.get("reveal", s_idx),
                "speech": st["speech"],
                "subtitle": st.get("subtitle", st["speech"]),
            })

    with tempfile.TemporaryDirectory(prefix="dlogic_vid_") as tmp_dir:
        print(f"[{spec['id']}] 正在通过 Edge-TTS 合成 {len(segments)} 段配音...")
        mp3_paths = asyncio.run(synth_all(segments, tmp_dir))

        # Measure durations and render step PNGs
        concat_img_lines = []
        concat_aud_lines = []
        srt_blocks = []
        slide_timestamps = {}  # page_idx -> [start, end, [speeches]]
        cur_t = 0.0

        for idx, (seg, mp3_p) in enumerate(zip(segments, mp3_paths)):
            dur = float(MP3(mp3_p).info.length)
            # Small breathing room included in frame duration matching audio
            sl = seg["slide"]
            p_idx = seg["page_idx"]
            if sl["kind"] == "cover":
                im = render_cover(
                    sl["chapter_badge"], sl["title"], sl["subtitle"],
                    sl["coverage"], sl["bullets"], seg["subtitle"]
                )
            elif sl["kind"] == "outro":
                im = render_outro(sl["chapter_title"], sl["next_hint"], sl["takeaways"], seg["subtitle"])
            else:
                im = render_content_slide(sl, seg["reveal"], seg["subtitle"], p_idx, total_pages, series_footer)

            png_p = os.path.join(tmp_dir, f"frame_{idx:03d}.png")
            im.save(png_p, optimize=False)

            png_esc = png_p.replace("\\", "/")
            mp3_esc = mp3_p.replace("\\", "/")
            concat_img_lines.append(f"file '{png_esc}'\nduration {dur:.4f}")
            concat_aud_lines.append(f"file '{mp3_esc}'")

            srt_blocks.append(f"{idx + 1}\n{fmt_srt_time(cur_t)} --> {fmt_srt_time(cur_t + dur)}\n{seg['subtitle']}\n")

            if p_idx not in slide_timestamps:
                slide_timestamps[p_idx] = [cur_t, cur_t + dur, []]
            else:
                slide_timestamps[p_idx][1] = cur_t + dur
            slide_timestamps[p_idx][2].append(seg["speech"])
            cur_t += dur

        # Repeat last frame line per ffmpeg concat demuxer rule
        last_png = os.path.join(tmp_dir, f"frame_{len(segments) - 1:03d}.png").replace("\\", "/")
        concat_img_lines.append(f"file '{last_png}'")

        img_list = os.path.join(tmp_dir, "images.txt")
        aud_list = os.path.join(tmp_dir, "audios.txt")
        Path(img_list).write_text("\n".join(concat_img_lines), encoding="utf-8")
        Path(aud_list).write_text("\n".join(concat_aud_lines), encoding="utf-8")

        merged_audio = os.path.join(tmp_dir, "merged.m4a")
        subprocess.run(
            [ffmpeg, "-y", "-f", "concat", "-safe", "0", "-i", aud_list, "-c:a", "aac", "-b:a", "128k", merged_audio],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE
        )

        out_mp4.parent.mkdir(parents=True, exist_ok=True)
        hidden_png = create_hidden_fingerprint_png(Path(tmp_dir) / "hidden_fp.png", chapter_id=spec["id"], alpha=8)
        print(f"[{spec['id']}] 正在封装 1280x720 H.264 MP4 + FFmpeg 暗码指纹（预计时长 {fmt_mmss(cur_t)}）...")
        subprocess.run(
            [
                ffmpeg, "-y",
                "-f", "concat", "-safe", "0", "-i", img_list,
                "-i", str(hidden_png),
                "-i", merged_audio,
                "-filter_complex", "[0:v][1:v]overlay=0:0:format=auto[vout]",
                "-map", "[vout]", "-map", "2:a:0",
                "-c:v", "libx264", "-r", "20", "-pix_fmt", "yuv420p",
                "-crf", "22", "-preset", "fast", "-tune", "stillimage",
                "-c:a", "copy",
                *build_ffmpeg_metadata_args(spec),
                "-movflags", "+faststart", "-shortest",
                str(out_mp4),
            ],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE
        )

    out_srt.parent.mkdir(parents=True, exist_ok=True)
    out_srt.write_text("\n".join(srt_blocks), encoding="utf-8")

    # Write exact timestamped transcript
    tr_lines = [
        f"# 视频逐帧时间戳讲稿与画面笔记：`{out_mp4.name}`\n",
        "## 1. 视频元信息与团队归属\n",
        f"- **原始文件**：`raw/videos/{out_mp4.name}`",
        f"- **配套字幕**：`raw/transcripts/{out_srt.name}`",
        f"- **视频时长**：`{fmt_mmss(cur_t)}`（{cur_t:.1f} 秒；1280×720 16:9 HD；文件大小 {out_mp4.stat().st_size / (1024*1024):.2f} MB）",
        f"- **主责制作**：{spec['owner']} | **交叉互审**：{spec['reviewer']}",
        f"- **依据教材与覆盖范围**：{spec['coverage']}",
        f"- **页面规模**：共 {total_pages} 页精讲幻灯片，全片严格控制在 15 分钟以内。\n",
        "---\n",
        f"## 2. 精确分段时间戳与讲解实录（全 {total_pages} 页）\n",
    ]
    for p_idx, sl in enumerate(slides, start=1):
        t0, t1, speeches = slide_timestamps[p_idx]
        heading = sl.get("title", f"第 {p_idx:02d} 页")
        tag = sl.get("tag", sl["kind"].upper())
        tr_lines.append(f"### `[{fmt_mmss(t0)} - {fmt_mmss(t1)}]` 第 {p_idx:02d} 页（{tag}）：{heading}")
        if sl.get("transcript_notes"):
            for note in sl["transcript_notes"]:
                tr_lines.append(f"- {note}")
        tr_lines.append(f"- **旁白实录**：{''.join(speeches)}\n")

    out_transcript.parent.mkdir(parents=True, exist_ok=True)
    out_transcript.write_text("\n".join(tr_lines), encoding="utf-8")

    print(f"[DONE] {spec['id']} -> {out_mp4.name} | 时长 {fmt_mmss(cur_t)} | 大小 {out_mp4.stat().st_size / (1024*1024):.2f} MB")
    return cur_t, out_mp4.stat().st_size
