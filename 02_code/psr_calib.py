"""PSR 判据的操作特性校准。
只校准"判据层"：给定一个经验区间，判定规则在真值取不同值时给出
存活／不可判／推翻的概率。不校准"全流程"（参数后验→预测重算）。
复制：python3 psr_calib.py   （numpy，种子 20261130）
"""
import numpy as np

rng = np.random.default_rng(20261130)
N_SIM = 400_000
Z = 1.96
D0 = 0.30          # 承诺门槛（自我损耗演示）
BE_LO, BE_HI = 1/3, 3.0   # 量级比值带

def labels(theta, se):
    """门槛式判据：U<d0 → 推翻；L>=d0 → 存活；否则不可判。"""
    m = rng.normal(theta, se, N_SIM)
    L, U = m - Z*se, m + Z*se
    ref = (U < D0).mean()
    sur = (L >= D0).mean()
    unj = 1 - ref - sur
    dref = ((U < 0)).mean()          # 方向推翻（整段为负）
    dsuv = ((L > 0)).mean()          # 方向存活（整段为正）
    return ref, unj, sur, dref, dsuv

def ratio_rule(true_ratio, se):
    """比值式判据：经验中值/演示值 < 1/3 → 不存活（点估计判定）。"""
    r = rng.normal(true_ratio, se, N_SIM)
    return (r < BE_LO).mean(), ((r >= BE_LO) & (r <= BE_HI)).mean(), (r > BE_HI).mean()

print("== 门槛式判据（d0=0.30，区间 = m ± 1.96·se）==")
print(f"{'真值':>5} {'每组n':>6} {'k':>3} {'se':>6} {'推翻':>7} {'不可判':>7} {'存活':>7} {'假阴':>7} {'假阳':>7}")
for theta in (0.0, 0.30, 0.45, 0.62):
    for n in (50, 100, 200, 1000):
        for k in (1, 4, 10):
            se = np.sqrt(2.0/n)/np.sqrt(k)
            ref, unj, sur, dref, dsuv = labels(theta, se)
            fn = ref if theta >= 0.62 else float('nan')
            fp = sur if theta == 0.0 else float('nan')
            print(f"{theta:5.2f} {n:6d} {k:3d} {se:6.3f} {ref:7.3f} {unj:7.3f} {sur:7.3f} "
                  f"{fn if theta>=0.62 else float('nan'):>7.3f} {fp if theta==0.0 else float('nan'):>7.3f}")

print("\n== 方向判据（同区间）==")
print(f"{'真值':>5} {'每组n':>6} {'se':>6} {'方向推翻':>9} {'方向不可判':>10} {'方向存活':>9}")
for theta in (0.0, 0.04, 0.62):
    for n in (50, 200, 1000):
        se = np.sqrt(2.0/n)
        ref, unj, sur, dref, dsuv = labels(theta, se)
        print(f"{theta:5.2f} {n:6d} {se:6.3f} {dref:9.3f} {1-dref-dsuv:10.3f} {dsuv:9.3f}")

print("\n== 比值式判据（带 [1/3, 3]，点估计判定）==")
print(f"{'真比值':>6} {'比值se':>6} {'判不存活':>8} {'存活':>7} {'判放大':>7}")
for tr in (0.44, 0.76, 1.00, 0.169):
    for se in (0.02, 0.05, 0.10, 0.20):
        a, b, c = ratio_rule(tr, se)
        print(f"{tr:6.2f} {se:6.2f} {a:8.3f} {b:7.3f} {c:7.3f}")
