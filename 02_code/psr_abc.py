"""PSR 拒绝采样：CSD v1 的四因子先验 vs 经验锚区间。
可复算脚本；固定种子，输出 Markdown 表。
"""
import numpy as np

rng = np.random.default_rng(20261130)
N = 4_000_000

LAM_LO, LAM_HI = 0.0771, 0.0955          # A1 反解，未治疗组
LAM_TRT_LO, LAM_TRT_HI = 0.0291, 0.0648  # A4 反解，干预组
RR_LO, RR_HI = 1.56, 1.95                # A3
P12 = 12

def surv(lam, n=P12):
    return (1.0 - lam) ** n

def accept(k, bw, dist, loose, extra=None):
    lam = k * bw * dist * loose
    ok = (lam >= LAM_LO) & (lam <= LAM_HI)
    lam_trt = lam / 2.0                       # 干预＝带宽减半
    ok &= (lam_trt >= LAM_TRT_LO) & (lam_trt <= LAM_TRT_HI)
    rr = surv(lam_trt) / surv(lam)             # 戒断 RR
    ok &= (rr >= RR_LO) & (rr <= RR_HI)
    if extra:
        for lo, hi, v in extra:
            ok &= (v >= lo) & (v <= hi)
    return ok, lam

print("| 先验与约束 | 接受率 | 可行域 λ 分位 [5%, 50%, 95%] |")
print("|---|---|---|")

# V1: 四因子均匀先验，仅 λ 相关约束
k = rng.uniform(0, 1, N); bw = rng.uniform(0, 1, N)
dist = rng.uniform(0, 1, N); loose = rng.uniform(0, 1, N)
ok, lam = accept(k, bw, dist, loose)
print(f"| V1 U[0,1]^4，K1+K2(A1,A3,A4 分组) | **{ok.mean()*100:.2f}%** | "
      f"{np.quantile(lam[ok], [.05,.5,.95]).round(4).tolist()} |")

# V1b: 仅 λ 窗口，不含 A3/A4 分组约束
lam_only = k * bw * dist * loose
okb = (lam_only >= LAM_LO) & (lam_only <= LAM_HI)
print(f"| V1b U[0,1]^4，仅 λ 窗口（A1） | **{okb.mean()*100:.2f}%** | "
      f"{np.quantile(lam_only[okb], [.05,.5,.95]).round(4).tolist()} |")

# V2: 直接对 λ 取均匀先验
lam2 = rng.uniform(0, 1, N)
ok2 = (lam2 >= LAM_LO) & (lam2 <= LAM_HI)
print(f"| V2 λ ~ U[0,1] | **{ok2.mean()*100:.2f}%** | "
      f"{np.quantile(lam2[ok2], [.05,.5,.95]).round(4).tolist()} |")

# V3: V1 + bw 窗口（ego-depletion 锚，d≈0.04–0.06 → bw 小）
extra = [(0.05, 0.20, bw), (0.24, 1.00, loose)]
ok3, _ = accept(k, bw, dist, loose, extra)
print(f"| V3 V1 + bw∈[0.05,0.20] + loose∈[0.24,1] | **{ok3.mean()*100:.2f}%** | — |")

# V4: V3 + dist∈[0.4,0.6]
ok4, _ = accept(k, bw, dist, loose, extra + [(0.40, 0.60, dist)])
print(f"| V4 V3 + dist∈[0.4,0.6] | **{ok4.mean()*100:.3f}%** | — |")

# 多解性：同一 λ 下四个因子的分布仍很宽
s = ok
print()
print(f"可行域内 bw 的 5–95% 区间：{np.quantile(bw[s], [.05,.95]).round(3).tolist()}")
print(f"可行域内 dist 的 5–95% 区间：{np.quantile(dist[s], [.05,.95]).round(3).tolist()}")
print(f"可行域内 loose 的 5–95% 区间：{np.quantile(loose[s], [.05,.95]).round(3).tolist()}")

# PSR 指数重算（演示域固定：λ_demo=0.30，干预＝减半）
lam_demo = 0.30
p1_demo = 1 - surv(lam_demo)
p3_demo = surv(lam_demo/2) / surv(lam_demo)
p1_emp = 1 - surv(lam[s])
p3_emp = surv(lam[s]/2) / surv(lam[s])
print()
print(f"P1 demo {p1_demo:.3f} | emp 中位 {np.median(p1_emp):.3f} 比值 {np.median(p1_emp)/p1_demo:.3f} | emp 5-95% {np.quantile(p1_emp,[.05,.95]).round(3).tolist()}")
print(f"P3 demo {p3_demo:.2f} | emp 中位 {np.median(p3_emp):.2f} 比值 {np.median(p3_emp)/p3_demo:.3f}")
print(f"P3 emp 区间 [{np.quantile(p3_emp,.05):.2f}, {np.quantile(p3_emp,.95):.2f}]")

# ===== 扩展锚（A5 线索反应、A6 睡眠障碍）：预先声明的可实现性约束 =====
# 映射口径：OR 近似作为 λ 的倍数比（换算，C4 记 0.5）；
# 约束形式：因子在 [0,1] 支持内必须能实现该倍数比，即 factor ≤ 1/M_min。
M_loose_adj = 1.25   # A5 trim-and-fill 校正区间下限
M_loose_raw = 1.94   # A5 未校正区间下限（敏感性）
M_bw = 1.30          # A6 OR 区间下限
ok5, lam5 = accept(k, bw, dist, loose, [(0.0, 1.0 / M_loose_adj, loose)])
ok6, lam6 = accept(k, bw, dist, loose,
                   [(0.0, 1.0 / M_loose_adj, loose), (0.0, 1.0 / M_bw, bw)])
ok7, lam7 = accept(k, bw, dist, loose,
                   [(0.0, 1.0 / M_loose_raw, loose), (0.0, 1.0 / 4.0, bw)])
print()
print(f"V5 四锚 + A5（校正 1.31，loose≤{1/M_loose_adj:.3f}） | {ok5.mean()*100:.2f}% | "
      f"{np.quantile(lam5[ok5], [.05,.5,.95]).round(4).tolist()}")
print(f"V6 V5 + A6（OR≥1.3，bw≤{1/M_bw:.3f}） | {ok6.mean()*100:.2f}% | "
      f"{np.quantile(lam6[ok6], [.05,.5,.95]).round(4).tolist()}")
print(f"V7 未校正 A5(1.94) + A6 上界(4 倍) | {ok7.mean()*100:.3f}% | "
      f"{np.quantile(lam7[ok7], [.05,.5,.95]).round(4).tolist()}")
s6 = ok6
p1_6 = 1 - surv(lam6[s6]); p3_6 = surv(lam6[s6]/2) / surv(lam6[s6])
print(f"V6 下 P1 中位 {np.median(p1_6):.3f} 比值 {np.median(p1_6)/p1_demo:.3f}；"
      f"P3 中位 {np.median(p3_6):.2f} 比值 {np.median(p3_6)/p3_demo:.3f}")
print(f"V6 可行域 bw 5-95%：{np.quantile(bw[s6], [.05,.95]).round(3).tolist()}；"
      f"loose 5-95%：{np.quantile(loose[s6], [.05,.95]).round(3).tolist()}；"
      f"dist 5-95%：{np.quantile(dist[s6], [.05,.95]).round(3).tolist()}")
