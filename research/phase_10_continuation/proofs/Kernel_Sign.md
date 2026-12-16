# X.57 · 双端求值公式与奇倍数的素因子筛

沿用 [X.54](CM_Odd_Sieve.md) 所列两步回整的全部假设。若 $3\nmid m$，则 $n$ 的任一 $\ell\equiv1\bmod4$ 素因子都必须满足
$$
                 \ell\equiv1\bmod8,\qquad 2^{(\ell-1)/4}\equiv1\bmod\ell .
$$
后一个四次条件例如排除 17，而 X.55 只排除 5 模 8 的素数。对 $3\mid m$ 的分支这里只用 X.55。由此得到下列无高度限制的计数界。在所有允许的第一步奇倍数 $3\le n\le Z$ 中，按不同的 $n$ 计，全部至多
$O(Z/(\log Z)^{1/4})$，只取有 $3\nmid m$ 实现的至多 $O(Z/(\log Z)^{3/8})$。不对每个 $n$ 的实现数作出这一界。

## 核多项式的两个特殊值

按 [X.55](Gaussian_Kernel.md) 取 $E_0:y^2=x^3-x,\ \pi=r+si,\ N\pi=\ell,\ r$ 奇 $s$ 偶，$h=(\ell-1)/4$。不再要求 $h$ 奇。仍有
$$
        G(X)=g(X^2),\qquad
        g(T)=\prod_{P\in\mathcal R}(1-T/x(P)^2)
             \in\mathbb Z[i][T],
$$
其中 $\mathcal R$ 为非零核点在 $\{\pm1,\pm i\}$ 作用下的一组代表。因为 $\ker[\pi]$ 是阶为 $\ell$ 的循环群，$\mathbb Z[i]$ 对它的作用通过 $\mathbb F_\ell=\mathbb Z[i]/(\pi)$。对任何 $\alpha\in\mathbb Z[i]$ 在此域内非零，令
$$
 c(\alpha)=\prod_{P\in\mathcal R} \frac{x([\alpha]P)}{x(P)} .
$$
则 $c(\alpha)\in\{\pm1\}$，且 $c(\alpha)\equiv\alpha^{2h}\bmod\pi$。事实上 $[\alpha]P=[\zeta_P]P'$，其中 $P'$ 置换代表，$\zeta_P$ 是四次单位根。横坐标因子为 $\zeta_P^2$，而把所有点写成固定生成元的非零倍数后取乘积，得 $\alpha^h=\prod\zeta_P\bmod\pi$。

点加法及二倍公式给
$$
 x([1+i]P)=\frac{x(P)^2-1}{2i x(P)},\qquad
 x(2P)=\frac{(x(P)^2+1)^2}{4x(P)(x(P)^2-1)} .
$$
于是
$$
 g(1)=(2i)^h c(1+i),\qquad
 g(-1)^2=4^h c(2)g(1)=(-4)^h g(1).                            \tag{57}
$$
最后一步用 $c(2)=(2/\ell)=(-1)^h$。第一式也独立得到 X.55 的 $G(1)^2=(-4)^h$，全程无需挑选复平方根的符号。

若 $h$ 偶，则
$c(1+i)\equiv(2i)^h=(-1)^{h/2}2^h\bmod\pi$。此时 $2^h\equiv\epsilon_\ell\in\{\pm1\}\bmod\ell$，故
$$
                  g(1)=2^h\epsilon_\ell,\qquad
                  g(-1)^2=2^{3h}\epsilon_\ell.
$$
所以 $\epsilon_\ell=-1$ 时 $g(-1)$ 是非零的纯虚高斯整数，模 3 为 $\pm i$。

## 原曲面的模 3 输入

现在 $3\nmid m$，由 X.54 可先取 $h$ 偶。置
$$
                       \gamma=a^h g(-b/a),\qquad a=-e,\ b=m^2+e .
$$
这组齐次取值在 $e=-2$ 时也适用。模 3 有 $a\equiv b\equiv-1$，故当 $\epsilon_\ell=-1$ 时，$\gamma\equiv\pm i\bmod3$。以下假定这个负号，导出矛盾。

$\gamma$ 实部奇、虚部偶。若 $e=1$，则 $a=-1$ 且 $b$ 偶，X.55 的二进证明还给虚部被 4 整除，$N\gamma\equiv1\bmod8$。若 $e=-2$，则 $a=2,\ b$ 奇，模 2 只看 $g$ 的最高系数，它是 $\pm\pi$ 因而实部奇、虚部偶。最高系数的证明为 X.55 第一节的横坐标恒等式：无穷处 $R(X)$ 的首项为 $X/c_h^2$，其中 $c_h$ 是 $g$ 的最高系数；局部参数 $-x/y$ 下 $[\pi]$ 线性项为 $\pi$，亦得首项 $X/\pi^2$。

若 $p\mid N\gamma$，则 $p\ge5,\ p\nmid ab$。同 X.55 的整除，并对齐次式 $G_\ell(b,a)$ 用
$$
                 G_\ell(b,a)=(-a)^{D_\ell} G_\ell(-b/a,-1)
$$
得 $p\mid G_\ell(b,a)$，从而 $p\mid L$。惰性 $p$ 会迫使两个共轭核模 $p$ 有公共横坐标，故不可能。于是 $p\equiv1\bmod12$。在第二纤维，令 $r_0^3=-2e^3,\ w^2=3$，四阶点的横坐标为 $r_0(1+w)$，纵坐标平方为
$$
                         -3e^3w(1+w)^2 .
$$
故 $(w/p)=(e/p)$。取 $p$ 上方任一高斯素因子 $\mathfrak p$，则
$$
              [-3/\mathfrak p]_4=(-1)^{(p-1)/4}(e/p).
$$
当 $e=-2$ 时该值为 1（$p\equiv1\bmod4$）。当 $e=1$ 时，对 $(\gamma)$ 的所有素因子计重相乘，结果仍为 1，因 $N\gamma\equiv1\bmod8$。按 X.55 将 $\gamma$ 乘 $\pm1$ 作 primary 化，四次互反给 $[\gamma/(-3)]_4=1$。但 $\gamma\bmod3=\pm i$ 给 $\gamma^2=-1\bmod3$，矛盾。

## 计数

所有分支排除了分裂于 $\mathbb Q(i)$ 却不完全分裂于 $\mathbb Q(\zeta_8)$ 的奇素数。$3\nmid m$ 时则排除了分裂于 $\mathbb Q(i)$ 却不完全分裂于 $\mathbb Q(i,\sqrt[4]2)$ 的奇素数，因为含 $i$ 时四次式有根即全分裂。三个固定 Galois 扩张次数依次为 2、4、8，最后一个次数由 $T^4-2$ 的 Eisenstein 性和实根域不含 $i$ 得到。完全分裂素数的倒数和为 $d^{-1}\log\log Z+O(1)$，其中 $d$ 是扩张次数。可用 [Chebotarev 集的 Mertens 定理](https://arxiv.org/abs/2103.14747)，或直接在各数域对一次素理想用 Mertens，完全分裂时恰有 $d$ 个一次理想，其余非分歧素数没有一次理想。

故两种禁用集合的倒数和主系数分别为 $\delta=1/4,3/8$。令 $f(n)$ 为没有禁用素因子的示性函数。由素数幂恒等式及 Chebyshev 界，
$$
 \sum_{n\le Z}f(n)\log n
 \le\sum_{d\le Z} f(d)\sum_{j\le Z/d}\Lambda(j)
 \ll Z\sum_{d\le Z}\frac{f(d)}d\ll Z(\log Z)^{1-\delta}.
$$
最后一步用允许素数上的 Euler 积。在 $n>\sqrt Z$ 上除以 $\frac12\log Z$，其余至多 $\sqrt Z$，定理得证。
