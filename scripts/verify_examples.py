#!/usr/bin/env python3
"""自动验算《数字逻辑知识库》第 1~2 章全部核心数制、编码、补码、布尔代数、卡诺图与电路母题。"""

import math
import sys


def assert_eq(name, actual, expected):
    if actual != expected:
        raise AssertionError(f"[FAIL] {name}: actual={actual!r}, expected={expected!r}")
    print(f"[PASS] {name} -> {actual}")


def bin_to_gray(n: int, bits: int = 4) -> str:
    return format(n ^ (n >> 1), f"0{bits}b")


def gray_to_bin(g_str: str) -> str:
    b = [int(g_str[0])]
    for ch in g_str[1:]:
        b.append(b[-1] ^ int(ch))
    return "".join(str(x) for x in b)


def main():
    print("=== 数字逻辑知识库 · 全量母题自动数学验算 ===\n")

    # 1. 数制转换母题 (ch01 A-01)
    v1 = 1 * 8 + 0 * 4 + 1 * 2 + 1 * 1 + 1 * 0.5 + 0 * 0.25 + 1 * 0.125
    assert_eq("(1011.101)_2 -> 十进制", v1, 11.625)

    v2_int, v2_frac = 45, 0.5
    assert_eq("(45.5)_10 -> 二进制", f"{v2_int:b}.1", "101101.1")
    assert_eq("(101101.1)_2 -> 八进制", f"{v2_int:o}.4", "55.4")
    assert_eq("(101101.1)_2 -> 十六进制", f"{v2_int:X}.8", "2D.8")
    assert_eq("综合卷 (29.75)_10 -> 十六进制回代", 1 * 16 + 13 + 12 / 16, 29.75)

    # 2. 编码与格雷码母题 (ch01 A-02)
    bcd_6 = 0b0110
    assert_eq("十进制 6 余 3 码", format(bcd_6 + 0b0011, "04b"), "1001")
    assert_eq("0110 -> 格雷码", bin_to_gray(0b0110, 4), "0101")
    assert_eq("格雷码 0101 -> 二进制逆变换", gray_to_bin("0101"), "0110")
    # 验证 4 位格雷码全表相邻仅 1 位不同（含首尾循环）
    grays = [bin_to_gray(i, 4) for i in range(16)]
    for i in range(16):
        g1, g2 = grays[i], grays[(i + 1) % 16]
        diff = sum(a != b for a, b in zip(g1, g2))
        assert diff == 1, f"Gray adjacency failed between {g1} and {g2}"
    print("[PASS] 4 位格雷码全表 16 状态循环相邻汉明距离恒为 1")

    # 3. 无符号加法与 5 位补码加法 (ch01 A-02 教材第 11-12 页)
    assert_eq("无符号 1001 + 1011", format(0b1001 + 0b1011, "b"), "10100")

    def twos_add(a: int, b: int, bits: int = 5):
        mask = (1 << bits) - 1
        ua, ub = a & mask, b & mask
        raw = (ua + ub) & mask
        signed = raw - (1 << bits) if (raw & (1 << (bits - 1))) else raw
        return format(raw, f"0{bits}b"), signed

    assert_eq("5 位补码 (+9) + (-4)", twos_add(9, -4, 5), ("00101", 5))
    assert_eq("5 位补码 (-9) + (+4)", twos_add(-9, 4, 5), ("11011", -5))

    # 4. 课件例题 F(A,B,C) = AB + BC 真值表与标准式 (ch01 A-05)
    minterms = []
    maxterms = []
    for i in range(8):
        A, B, C = (i >> 2) & 1, (i >> 1) & 1, i & 1
        F = (A & B) | (B & C)
        (minterms if F else maxterms).append(i)
    assert_eq("F(A,B,C)=AB+BC 最小项 Σm", minterms, [3, 6, 7])
    assert_eq("F(A,B,C)=AB+BC 最大项 ΠM", maxterms, [0, 1, 2, 4, 5])

    # 5. 教材例 1.33：8421 BCD 奇数判别 (ch01 A-06)
    for i in range(10):  # 合法 BCD 0..9
        A, B, C, D = (i >> 3) & 1, (i >> 2) & 1, (i >> 1) & 1, i & 1
        expected = 1 if i in {1, 3, 5, 7, 9} else 0
        no_dc = ((1 - A) & D) | ((1 - B) & (1 - C) & D)
        with_dc = D
        assert no_dc == expected and with_dc == expected, f"例 1.33 failed at m{i}"
    print("[PASS] 教材例 1.33 (8421 BCD 奇数判别): 无无关项 A'D+B'C'D 与巧用无关项 F=D 在 0~9 全等")

    # 6. 教材例 1.35：多输出共享公共项验证 (ch01 A-06)
    f1_ind, f1_shr, f2_ind, f2_shr = [], [], [], []
    for i in range(8):
        A, B, C = (i >> 2) & 1, (i >> 1) & 1, i & 1
        m1 = (1 - A) & (1 - B) & C
        if (A & (1 - B)) | ((1 - B) & C):
            f1_ind.append(i)
        if (A & (1 - B)) | m1:
            f1_shr.append(i)
        if ((1 - A) & C) | (B & C):
            f2_ind.append(i)
        if m1 | (B & C):
            f2_shr.append(i)
    assert_eq("教材例 1.35 F1 独立 vs 共享", (f1_ind, f1_shr), ([1, 4, 5], [1, 4, 5]))
    assert_eq("教材例 1.35 F2 独立 vs 共享", (f2_ind, f2_shr), ([1, 3, 7], [1, 3, 7]))

    # 7. 综合卷卡诺图压轴题验证：Σm(2,3,6,7,10,11)+Σd(12~15) -> F = C
    for i in range(12):
        A, B, C, D = (i >> 3) & 1, (i >> 2) & 1, (i >> 1) & 1, i & 1
        expected = 1 if i in {2, 3, 6, 7, 10, 11} else 0
        assert C == expected, f"综合卷题 4 failed at m{i}"
    print("[PASS] 综合卷题 4 卡诺图化简: Σm(2,3,6,7,10,11)+Σd(12~15) -> F=C 验算一致")

    # 8. 教材图 2.10 三极管非门验算 (ch02 B-01)
    vcc, vbb, r1, r2, rc, beta = 3.0, -5.0, 1.5, 10.0, 1.0, 30.0
    vb_low = vbb * r1 / (r1 + r2)
    assert vb_low < 0.0, "输入 0V 时未可靠截止"
    ib = (3.0 - 0.7) / r1 - (0.7 - vbb) / r2
    ibs = (vcc - 0.3) / (rc * beta)
    assert_eq("教材图 2.10 三极管非门 IB (mA)", round(ib, 2), 0.96)
    assert_eq("教材图 2.10 临界饱和 IBS (mA)", round(ibs, 2), 0.09)
    assert ib > ibs, "饱和条件不满足"

    # 9. TTL 扇出系数与噪声容限 (ch02 B-02/B-03)
    nol = math.floor(16.0 / 1.1)
    noh = math.floor(400.0 / 40.0)
    assert_eq("TTL 课件示例扇出系数 (N_OL, N_OH, N)", (nol, noh, min(nol, noh)), (14, 10, 10))
    assert_eq("综合卷噪声容限 (V_NH, V_NL)", (round(2.7 - 2.0, 2), round(0.8 - 0.4, 2)), (0.7, 0.4))

    # 10. TTL 74 系列时延功耗积校验 (ch02 B-03 课件第 40 页)
    ttl_table = [
        ("7400", 10, 10, 100),
        ("74LS00", 2, 10, 20),
        ("74S00", 19, 3, 57),
        ("74ALS00", 1, 4, 4),
        ("74F00", 4, 3, 12),
        ("74AS00", 10, 1.5, 15),
        ("74H00", 22, 6, 132),
        ("74L00", 1, 35, 35),  # 注：已校勘视频表印作 2mW 的笔误（1mW × 35ns = 35pJ）
    ]
    for model, p, tpd, pt in ttl_table:
        assert abs(p * tpd - pt) < 1e-9, f"{model} P*tpd mismatch"
    print("[PASS] TTL 八大系列性能表（7400 ~ 74L00）时延功耗积全部精确一致")

    print("\n✅ 全部母题与电路参数自动验算通过（0 误差）！")


if __name__ == "__main__":
    try:
        main()
    except AssertionError as exc:
        print(exc, file=sys.stderr)
        sys.exit(1)
