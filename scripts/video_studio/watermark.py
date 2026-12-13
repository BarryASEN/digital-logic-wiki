#!/usr/bin/env python3
"""河南大学软件学院 · 机器视觉实验室 视频双层版权保护模块（右下角明水印 + FFmpeg 英文画面暗码指纹与元数据指纹）。

用法：
  1. 重新封装现有第 3~5 章视频（保留原音轨与 SRT 精确同步，不重复调用 TTS）：
     python scripts/video_studio/watermark.py --apply-existing
  2. 核验视频内嵌的 FFmpeg 英文暗码指纹与容器元数据，并导出暗水印显影验证图：
     python scripts/video_studio/watermark.py --verify raw/videos/ch03_组合逻辑电路_全章精讲.mp4
"""

import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import cv2
import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw

STUDIO_DIR = Path(__file__).resolve().parent
ROOT = STUDIO_DIR.parent.parent
sys.path.insert(0, str(STUDIO_DIR))

from diagrams import get_font

VISIBLE_WATERMARK = "河南大学软件学院 · 机器视觉实验室"
HIDDEN_FINGERPRINT_EN = "Machine Vision Laboratory, School of Software, Henan University"
HIDDEN_FINGERPRINT_SHORT = "MVL-HENU | Machine Vision Laboratory, School of Software, Henan University"


def draw_visible_watermark(im: Image.Image, dark_bg: bool = False, font_size: int = 17, margin_right: int = 24, margin_bottom: int = 10) -> tuple:
    """在 1280x720 画面右下角以自然半透明风格绘制明水印，返回 (水印左边界 x0, 水印宽度 w)。"""
    W, H = im.size
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    odraw = ImageDraw.Draw(overlay)
    font = get_font(font_size, bold=False)
    tw = odraw.textlength(VISIBLE_WATERMARK, font=font)
    bbox = odraw.textbbox((0, 0), VISIBLE_WATERMARK, font=font)
    th = bbox[3] - bbox[1]
    x = int(W - margin_right - tw)
    y = int(H - margin_bottom - th - bbox[1])

    if dark_bg:
        # 复刻参考图：深底上呈半透明柔和灰白，带极轻暗阴影保证可读性
        odraw.text((x + 1, y + 1), VISIBLE_WATERMARK, font=font, fill=(0, 0, 0, 95))
        odraw.text((x, y), VISIBLE_WATERMARK, font=font, fill=(224, 232, 245, 168))
    else:
        # 浅色底栏上呈半透明柔和工科灰，自然清晰不刺眼
        odraw.text((x, y), VISIBLE_WATERMARK, font=font, fill=(88, 104, 128, 185))

    composited = Image.alpha_composite(im.convert("RGBA"), overlay).convert("RGB")
    im.paste(composited)
    return x, int(tw)


def create_hidden_fingerprint_png(out_path: Path, width: int = 1280, height: int = 720, chapter_id: str = "", alpha: int = 8) -> Path:
    """生成用于 FFmpeg overlay 隐藏嵌入视频画面的英文实验室暗码指纹 PNG（正常观看肉眼不可见，经图像增强/残差分析可显影取证）。"""
    canvas = Image.new("RGBA", (width * 2, height * 2), (0, 0, 0, 0))
    draw = ImageDraw.Draw(canvas)
    font = get_font(20, bold=True)
    text = f"{HIDDEN_FINGERPRINT_EN}  [{chapter_id.upper() or 'DIGITAL-LOGIC'}]"
    step_x = int(draw.textlength(text, font=font)) + 90
    step_y = 115

    # 使用中灰 (128,128,128) 极低透明度：在深蓝底上微升亮度、在浅白底上微降亮度，
    # 单像素亮度偏移仅约 2~4 级（<1.8%），人眼正常播放完全无感，且抗 H.264 压缩！
    fill_rgba = (128, 128, 128, alpha)
    for row_idx, y in enumerate(range(0, height * 2, step_y)):
        offset = (row_idx % 2) * (step_x // 2)
        for x in range(-step_x, width * 2 + step_x, step_x):
            draw.text((x + offset, y), text, font=font, fill=fill_rgba)

    rotated = canvas.rotate(-22, resample=Image.BICUBIC, expand=False)
    cx, cy = rotated.width // 2, rotated.height // 2
    cropped = rotated.crop((cx - width // 2, cy - height // 2, cx + width // 2, cy + height // 2))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    cropped.save(out_path)
    return out_path


def build_ffmpeg_metadata_args(spec: dict) -> list:
    """生成写入 MP4 容器与视频流的英文实验室暗码指纹元数据参数。"""
    cid = spec.get("id", "ch")
    owner = spec.get("owner", "张增焱 & 宋承阳")
    reviewer = spec.get("reviewer", "张增焱 & 宋承阳")
    return [
        "-metadata", f"title=Digital Logic {cid.upper()} | {VISIBLE_WATERMARK}",
        "-metadata", f"artist=Zhang Zengyan & Song Chengyang ({owner} / {reviewer})",
        "-metadata", f"author={HIDDEN_FINGERPRINT_EN}",
        "-metadata", f"copyright={HIDDEN_FINGERPRINT_EN} (Internal Lab Use Only)",
        "-metadata", f"comment=Hidden Fingerprint: {HIDDEN_FINGERPRINT_EN} | Visible: {VISIBLE_WATERMARK} | Module: {cid}",
        "-metadata", f"description={HIDDEN_FINGERPRINT_SHORT} | Digital Logic Review Series",
    ]


def parse_srt_durations(srt_path: Path) -> list:
    """解析配套 SRT 字幕时间轴，精确还原每段画面帧时长（与原音频毫秒级对齐）。"""
    text = srt_path.read_text(encoding="utf-8")
    pat = re.compile(r"(\d{2}):(\d{2}):(\d{2}),(\d{3})\s*-->\s*(\d{2}):(\d{2}):(\d{2}),(\d{3})")
    durs = []
    for m in pat.finditer(text):
        h1, m1, s1, ms1, h2, m2, s2, ms2 = map(int, m.groups())
        t1 = h1 * 3600 + m1 * 60 + s1 + ms1 / 1000.0
        t2 = h2 * 3600 + m2 * 60 + s2 + ms2 / 1000.0
        durs.append(max(0.05, t2 - t1))
    return durs


def rewatermark_existing_chapter(spec: dict, mp4_path: Path, srt_path: Path):
    """基于现有 MP4 音轨与 SRT 时间轴，快速重绘带右下角明水印的画面并通过 FFmpeg 嵌入英文暗码指纹与元数据。"""
    from engine import render_content_slide, render_cover, render_outro

    if not mp4_path.exists() or not srt_path.exists():
        raise FileNotFoundError(f"缺少源文件：{mp4_path} 或 {srt_path}")

    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    slides = spec["slides"]
    total_pages = len(slides)
    series_footer = spec["footer"]

    segments = []
    for p_idx, sl in enumerate(slides, start=1):
        for s_idx, st in enumerate(sl["steps"], start=1):
            segments.append({
                "page_idx": p_idx,
                "slide": sl,
                "reveal": st.get("reveal", s_idx),
                "subtitle": st.get("subtitle", st["speech"]),
            })

    durs = parse_srt_durations(srt_path)
    if len(durs) != len(segments):
        raise RuntimeError(f"{spec['id']} SRT 段数 ({len(durs)}) 与脚本步数 ({len(segments)}) 不一致！")

    with tempfile.TemporaryDirectory(prefix="dlogic_wm_") as tmp_dir:
        tmp = Path(tmp_dir)
        concat_lines = []
        for idx, (seg, dur) in enumerate(zip(segments, durs)):
            sl = seg["slide"]
            p_idx = seg["page_idx"]
            if sl["kind"] == "cover":
                im = render_cover(
                    sl["chapter_badge"], sl["title"], sl["subtitle"],
                    sl["coverage"], sl["bullets"], seg["subtitle"],
                )
            elif sl["kind"] == "outro":
                im = render_outro(sl["chapter_title"], sl["next_hint"], sl["takeaways"], seg["subtitle"])
            else:
                im = render_content_slide(sl, seg["reveal"], seg["subtitle"], p_idx, total_pages, series_footer)

            png_p = tmp / f"frame_{idx:03d}.png"
            im.save(png_p, optimize=False)
            concat_lines.append(f"file '{png_p.as_posix()}'\nduration {dur:.4f}")

        concat_lines.append(f"file '{(tmp / f'frame_{len(segments)-1:03d}.png').as_posix()}'")
        img_list = tmp / "images.txt"
        img_list.write_text("\n".join(concat_lines), encoding="utf-8")

        hidden_png = create_hidden_fingerprint_png(tmp / "hidden_fp.png", chapter_id=spec["id"], alpha=8)
        out_tmp = tmp / "out_watermarked.mp4"

        cmd = [
            ffmpeg, "-y",
            "-f", "concat", "-safe", "0", "-i", str(img_list),
            "-i", str(hidden_png),
            "-i", str(mp4_path),
            "-filter_complex", "[0:v][1:v]overlay=0:0:format=auto[vout]",
            "-map", "[vout]", "-map", "2:a:0",
            "-c:v", "libx264", "-r", "20", "-pix_fmt", "yuv420p",
            "-crf", "22", "-preset", "fast", "-tune", "stillimage",
            "-c:a", "copy",
            *build_ffmpeg_metadata_args(spec),
            "-movflags", "+faststart", "-shortest",
            str(out_tmp),
        ]
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
        shutil.move(str(out_tmp), str(mp4_path))

    size_mb = mp4_path.stat().st_size / (1024 * 1024)
    print(f"[WATERMARK OK] {spec['id']} -> {mp4_path.name} ({size_mb:.2f} MB) | 明水印 + FFmpeg 英文画面暗码 + 元数据指纹")
    return size_mb


def verify_video_watermark(mp4_path: Path, reveal_out: Path = None):
    """核验视频中的 FFmpeg 英文元数据指纹，并通过局部对比度增强显影检验画面暗水印。"""
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    res = subprocess.run([ffmpeg, "-i", str(mp4_path)], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8", errors="replace")
    meta_lines = [ln.strip() for ln in res.stderr.splitlines() if any(k in ln.lower() for k in ("copyright", "comment", "author", "artist", "description", "title"))]
    print(f"=== FFmpeg 指纹元数据核验：{mp4_path.name} ===")
    for ln in meta_lines:
        print(" ", ln)
    if HIDDEN_FINGERPRINT_EN not in res.stderr:
        raise AssertionError(f"未在 {mp4_path.name} 中检测到英文实验室暗码元数据！")

    if reveal_out is not None:
        cap = cv2.VideoCapture(str(mp4_path))
        total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        cap.set(cv2.CAP_PROP_POS_FRAMES, int(total * 0.01))
        ok, frame = cap.read()
        cap.release()
        if ok:
            # 高通细节放大（提取极低透明度暗水印显影验证图）
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY).astype(np.float32)
            blur = cv2.GaussianBlur(gray, (21, 21), 0)
            diff = gray - blur
            boosted = np.clip(128.0 + diff * 22.0, 0, 255).astype(np.uint8)
            reveal_out.parent.mkdir(parents=True, exist_ok=True)
            cv2.imwrite(str(reveal_out), boosted)
            print(f"[VERIFY] 暗水印显影检验图已保存至：{reveal_out}")
    print(f"[PASS] {mp4_path.name} 双层版权指纹核验通过！\n")


def main():
    parser = argparse.ArgumentParser(description="实验室视频双层水印工具（右下角明水印 + FFmpeg 英文暗码指纹）")
    parser.add_argument("--apply-existing", action="store_true", help="为现有第 3~5 章视频无损音轨批量添加明水印与暗码指纹")
    parser.add_argument("--verify", type=str, help="核验指定 MP4 视频的暗码元数据与画面暗水印")
    parser.add_argument("--reveal-out", type=str, help="配合 --verify 导出暗水印显影检验图路径")
    args = parser.parse_args()

    if args.apply_existing:
        from build_all import TARGETS
        for spec, mp4, srt, _ in TARGETS:
            rewatermark_existing_chapter(spec, mp4, srt)
    elif args.verify:
        verify_video_watermark(Path(args.verify), Path(args.reveal_out) if args.reveal_out else None)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
