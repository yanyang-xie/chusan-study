# -*- coding: utf-8 -*-
"""20261129 反比例函数与一次函数 ∠PAQ>90° 求 m 范围 配图
图 02：基本结构（两线在 A 处垂直）
图 04-10：按 m 从 0^- 到 -inf 的顺序逐图（动直线 y=mx 绕原点旋转）
"""
import numpy as np
import math
import matplotlib.pyplot as plt
from matplotlib.patches import Arc

plt.rcParams["font.family"] = ["Hiragino Sans GB", "Arial Unicode MS"]
plt.rcParams["axes.unicode_minus"] = False

OUT = "/Users/xieyanyang/projects/初三知识库/questions/数学/images/2026-11"

C_HYP = "#d62728"   # 双曲线
C_AB = "#1f77b4"    # 直线 y=x+3（过 A、B，锐/钝分界线）
C_L = "#2ca02c"     # 直线 y=-x+1（Q 所在，过 A 且垂直 AB）
C_M = "#9467bd"     # 动直线 y=mx
C_ANG = "#ff9900"

A = np.array([-1.0, 2.0])

def base(ax):
    xh = np.linspace(-3.1, -0.42, 400)
    ax.plot(xh, -2/xh, color=C_HYP, lw=2, zorder=3)
    xl = np.linspace(-3.1, -0.15, 10)
    ax.plot(xl, xl+3, color=C_AB, lw=1.8, zorder=2)
    xl2 = np.linspace(-3.1, 0.35, 10)
    ax.plot(xl2, -xl2+1, color=C_L, lw=1.8, ls="--", zorder=2)
    ax.axhline(0, color="k", lw=0.8)
    ax.axvline(0, color="k", lw=0.8)
    ax.annotate("A(-1, 2)", A, xytext=(-0.72, 2.15), fontsize=11, color=C_AB)
    ax.annotate("B(-2, 1)", (-2, 1), xytext=(-2.75, 1.05), fontsize=11, color=C_AB)
    ax.plot(*A, "o", ms=5, color="k", zorder=5)
    ax.plot(-2, 1, "o", ms=5, color="k", zorder=5)

# ---------- 图 02：基本结构（固定直角） ----------
fig, ax = plt.subplots(figsize=(7.2, 7.2), dpi=150)
base(ax)
d1 = np.array([1, 1])/np.sqrt(2)
d2 = np.array([-1, 1])/np.sqrt(2)
p1 = A + 0.22*d1
p2 = A + 0.22*d2
p3 = p1 + 0.22*d2
ax.plot([p1[0], p3[0], p2[0]], [p1[1], p3[1], p2[1]], color="k", lw=1.2, zorder=6)
ax.text(-0.15, 3.62, "y = x + 3", fontsize=12, color=C_AB, rotation=45)
ax.text(-0.05, 0.75, "y = -x + 1", fontsize=12, color=C_L, rotation=-45)
ax.text(-2.9, 4.6, "y = -2/x（x<0）", fontsize=12, color=C_HYP)
ax.text(-1.02, 1.62, "90°", fontsize=11, color="k")
ax.text(-3.2, 4.85, "两线在 A 处垂直：∠QAB = 90° 恒定", fontsize=13)
ax.set_xlim(-3.3, 0.6)
ax.set_ylim(-0.4, 5.2)
ax.set_aspect("equal")
ax.axis("off")
fig.savefig(f"{OUT}/20261129-02.png")
fig.savefig(f"{OUT}/20261129-02.svg")
plt.close(fig)

# ---------- 图 04-10：逐图（m 从 0^- 到 -inf） ----------
def angle_at_A(P, Q):
    v1 = P-A
    v2 = Q-A
    c = np.dot(v1, v2)/(np.linalg.norm(v1)*np.linalg.norm(v2))
    return math.degrees(math.acos(max(-1, min(1, c))))

seq = [
    (-0.25, "① m = -0.25（-1/2 < m < 0）：P 在 AB 上方，Q 在 AB 下方 → 异侧"),
    (-0.5,  "② m = -1/2：直线扫过 B，P 落在 AB 上 → 正好 90°（临界）"),
    (-0.75, "③ m = -0.75（-1 < m < -1/2）：P 越过 AB 到了下方，Q 还在下方 → 同侧"),
    (-1.0,  "④ m = -1：直线与 y=-x+1 平行，Q 飞到无穷远，不存在（临界）"),
    (-1.5,  "⑤ m = -1.5（-2 < m < -1）：Q 从最左端回来（AB 上方），P 在下方 → 异侧"),
    (-2.0,  "⑥ m = -2：直线扫过 A，P、Q 同时到达 A，角不存在（临界）"),
    (-3.0,  "⑦ m = -3（m < -2）：P 越过 AB 到了上方，Q 回到下方 → 异侧；此后直到 m→-∞ 不再变"),
]
for idx, (m, title) in zip(range(4, 11), seq):
    fig, ax = plt.subplots(figsize=(7.6, 7.0), dpi=150)
    base(ax)
    ax.text(-0.15, 3.55, "y = x + 3（分界线 AB）", fontsize=10, color=C_AB, rotation=45)
    ax.text(-0.02, 0.55, "y = -x + 1", fontsize=10, color=C_L, rotation=-45)
    xm = np.linspace(-3.1, 0.5, 10)
    ax.plot(xm, m*xm, color=C_M, lw=1.8, zorder=2)
    xp = -math.sqrt(-2/m)
    yp = m*xp
    if m == -2:
        ax.plot(*A, "o", ms=9, color=C_ANG, zorder=6)
        ax.text(A[0]+0.12, A[1]-0.4, "P = Q = A", fontsize=11, color=C_ANG)
        note = "∠PAQ 不存在"
        col = "#8a6d00"
    else:
        P = np.array([xp, yp])
        ax.plot(*P, "o", ms=6, color=C_ANG, zorder=6)
        ax.annotate("P", P, xytext=P+np.array([0.08, -0.32]), fontsize=12, color=C_ANG)
        ax.plot([A[0], P[0]], [A[1], P[1]], color=C_ANG, lw=2, zorder=4)
        if m == -1:
            note = "Q 不存在"
            col = "#8a6d00"
        else:
            xq = 1/(m+1)
            yq = m*xq
            Q = np.array([xq, yq])
            ax.plot([A[0], Q[0]], [A[1], Q[1]], color=C_ANG, lw=2, zorder=4)
            if -3.2 < xq < 0.6 and -0.9 < yq < 5.2:
                ax.plot(*Q, "o", ms=6, color=C_ANG, zorder=6)
                ax.annotate("Q", Q, xytext=Q+np.array([0.08, 0.14]), fontsize=12, color=C_ANG)
            else:
                qq = np.clip(Q, -3.2, 5.1)
                ax.annotate("Q（出图方向）", qq, xytext=qq+np.array([-0.2, 0.1]), fontsize=10, color=C_ANG)
            deg = angle_at_A(P, Q)
            note = f"∠PAQ = {deg:.1f}°" + ("（>90° ✓）" if deg > 90 else "（<90° ✗）" if deg < 90 else "（=90° 临界）")
            col = "#c00000" if deg > 90 else ("#2e7d32" if deg < 90 else "#8a6d00")
            a1 = np.degrees(np.arctan2(*(P-A)[::-1]))
            a2 = np.degrees(np.arctan2(*(Q-A)[::-1]))
            lo, hi = sorted((a1, a2))
            if hi-lo > 180:
                lo, hi = hi, lo+360
            ax.add_patch(Arc(A, 0.75, 0.75, theta1=lo, theta2=hi, color=C_ANG, lw=1.6, zorder=5))
        if m == -0.5:
            ax.plot(-2, 1, "o", ms=9, color=C_ANG, zorder=7)
            ax.annotate("P = B", (-2, 1), xytext=(-2.35, 0.55), fontsize=11, color=C_ANG)
    ax.text(-3.25, 5.45, title, fontsize=11.5, va="top")
    ax.text(-3.25, -0.72, note, fontsize=12, color=col)
    ax.set_xlim(-3.3, 0.6)
    ax.set_ylim(-0.9, 5.2)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.tight_layout()
    stem = f"{OUT}/20261129-{idx:02d}"
    fig.savefig(stem+".png")
    fig.savefig(stem+".svg")
    plt.close(fig)
print("done")
