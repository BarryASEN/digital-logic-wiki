#!/usr/bin/env python3
"""一键批量生成第 3、4、5 章精讲视频（MP4）、同步字幕（SRT）与精确时间戳讲稿（MD）。"""

import sys
from pathlib import Path

STUDIO_DIR = Path(__file__).resolve().parent
ROOT = STUDIO_DIR.parent.parent
sys.path.insert(0, str(STUDIO_DIR))

from engine import build_chapter_video
from ch03_spec import CH03_SPEC
from ch04_spec import CH04_SPEC
from ch05_spec import CH05_SPEC

TARGETS = [
    (
        CH03_SPEC,
        ROOT / "raw" / "videos" / "ch03_组合逻辑电路_全章精讲.mp4",
        ROOT / "raw" / "transcripts" / "video_ch03_组合逻辑电路.srt",
        ROOT / "raw" / "transcripts" / "video_ch03_组合逻辑电路.md",
    ),
    (
        CH04_SPEC,
        ROOT / "raw" / "videos" / "ch04_常用组合逻辑功能器件_全章精讲.mp4",
        ROOT / "raw" / "transcripts" / "video_ch04_常用组合逻辑功能器件.srt",
        ROOT / "raw" / "transcripts" / "video_ch04_常用组合逻辑功能器件.md",
    ),
    (
        CH05_SPEC,
        ROOT / "raw" / "videos" / "ch05_时序逻辑电路_全章精讲.mp4",
        ROOT / "raw" / "transcripts" / "video_ch05_时序逻辑电路.srt",
        ROOT / "raw" / "transcripts" / "video_ch05_时序逻辑电路.md",
    ),
]


def main():
    only = set(sys.argv[1:])
    summary = []
    for spec, mp4, srt, md in TARGETS:
        if only and spec["id"] not in only:
            continue
        dur, size = build_chapter_video(spec, mp4, srt, md)
        if dur > 900:
            raise RuntimeError(f"{spec['id']} exceeded 15-minute limit ({dur:.1f}s)!")
        summary.append((spec["id"], mp4.name, dur, size))

    print("\n=== 本批次视频合成汇总 ===")
    total_dur = 0.0
    for cid, name, dur, size in summary:
        total_dur += dur
        mm, ss = divmod(int(round(dur)), 60)
        print(f"  - {cid}: {name} | {mm:02d}:{ss:02d} ({dur:.1f}s) | {size / (1024*1024):.2f} MB")
    tmm, tss = divmod(int(round(total_dur)), 60)
    print(f"  合计：{len(summary)} 集，总时长 {tmm:02d}:{tss:02d}（单集均严格 ≤ 15:00 ✅）")


if __name__ == "__main__":
    main()
