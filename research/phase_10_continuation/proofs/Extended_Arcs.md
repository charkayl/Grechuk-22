# X.68　越过最短变量尺度的主弧

保持 [X.66](Major_Arcs.md) 的权与实支集。令 $\kappa=1-1/\sqrt2$，现在把弧段参数换成
$$
           Q=B^3(\log B)^\tau,\qquad 0\le\tau<\kappa.
$$
对固定 $\epsilon>0$ 有
$$
 \int_{\mathfrak M(Q)} S_B(\alpha)\,d\alpha
 = B\,\mathfrak S\,\mathfrak J(W)
    +O_{W,\epsilon,\tau}(B(\log B)^{-\kappa+\tau+\epsilon}).      \tag{72}
$$
弧仍由 $q\le Q,\ |\alpha-a/q|\le Q/(q B^{12})$ 定义。这在 $Q=B^3$ 以及大于 $B^3$ 一个对数幂时包含非平凡的非零频率控制。

## 证明

零频率如 X.66 仍有 $O(BQ^{-1/6})$ 误差。若 $h_1\ne0$ 或 $h_3\ne0$，则实际对偶频率最大值至少为 $B^4/q$，并同时至少为 $B^3|\mathbf h|_\infty/q$。用各自独立的分部积分界取几何平均，或将总导数阶分开，可对任意 $A$ 取得
$$
 |I|\ll_{A,W}(2Q/B^4)^A(2Q/B^3)^4|\mathbf h|_\infty^{-4}.
$$
这仍可压过所有求和代价。只剩 $\mathbf h=(0,h,0),h\ne0$。

支集上 $F_X$ 不为零，故将 $F$ 换作第一个实坐标后，$I(t,(0,\xi,0))$ 是固定光滑紧支函数在两个频率上的 Fourier 变换。因而
$$
 \int_{\mathbb R}|I(t,(0,\xi,0))|\,dt\ll_{A,W}(1+|\xi|)^{-A}.
$$
先对每个整弧的**全部既约分子求和**，再取绝对值。这一步用各分子相同的积分区间，得上述剩余项的总界
$$
 \ll_{A,W} B\sum_{q\le Q}\frac1q\sum_{h\ne0}
             |G(q,h)|(1+B^3|h|/q)^{-A}.                          \tag{73}
$$
$q\le B^2$ 或 $|h|>B^2$ 用 $|G(q,h)|\le q^2$ 并取 $A$ 足够大，贡献 $O(B^{-2})$。其余按二进盒 $X/2<q\le X$ 计，$B^2\le X\le 2Q$。[X.67](First_Harmonic.md) 可逐个 $1\le |h|\le B^2\le X$ 应用。每盒贡献至多
$$
 \ll B(\log B)^{-\kappa+\epsilon}
        \sum_{h\ge1}(1+B^3 h/X)^{-A}
 \ll B(\log B)^{-\kappa+\epsilon} X/B^3 .
$$
按几何级数求和得 (72)。允许截断的最外盒直接用完整盒上界。

## 界限

(73) 是先合并分子再逐项取绝对值的界。若继续把 $Q$ 推至 $B^{3+c}$，$c>0$ 固定，现估计会付 $B^c$ 的损失。余弧的测度仍趋于一，不能宣称 (72) 是整点渐近。要继续，须利用不同 $q,h$ 之间的抵消、对原式有针对性的其他分解，或绕开这个计数方式。
