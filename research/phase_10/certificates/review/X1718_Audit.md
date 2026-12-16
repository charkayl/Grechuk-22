# Phase X 独立审稿第六包 · X.17–X.18 和四次幂自由部分高度界

审稿对象为 [Short_Frequencies.md](../../Short_Frequencies.md)，以及指定的 Irving 与 Bérczes 等论文。

**结论。** X.17 的逐项核界和 X.18 的线性底数计数、符号、总误差及 $1/2$ 单边判据均成立。Irving 的卷号应由 167 改为 **171.1 (2015), 67–80**，引理和数学应用吻合。Bérczes 等的 Proposition 4.3 确给四次幂自由部分指数 288；对负值应把符号放入方程的系数 $b$，对所有整数的统一表述可用 $h(x)=\log\max(1,|x|)$。

## X.17 · 三角核与符号

对每个整数 $w\ge1$，令 $s=\sqrt w,\ R=2s,\ e(t)=\exp(2\pi it)$。由定义
$$
 R^2K(w)=\sum_{h\in\mathbb Z}(R-|h|)_+e(hs).
$$
写 $j=\lfloor R\rfloor,\ t=R-j$。每个绝对频率 $|h|$ 都为整数，故 $(R-|h|)_+$ 在区间 $[j,j+1]$ 上线性，可用两个整数权线性插值。整数 $l$ 的权 $(l-|h|)_+$ 是 $\left|\sum_{r=0}^{l-1}e(rs)\right|^2$ 展开后的系数。若 $s$ 整，则 $R$ 整，直接求和得 $K(w)=1$。若 $s$ 非整，可以除以 $\sin^2(\pi s)$，所得恰为正文两个正平方的凸组合，故 $K(w)\ge0$。

取最近整数 $m$，令 $b=s-m$，有 $0<|b|\le1/2$。对 $l=j,j+1$，精确等式为
$$
 ls=lm+(w-m^2)+(l-s-m)b .
$$
前两项是整数，因为被测量 $w$ 为整数。最后系数满足 $|l-s-m|\le|l-2s|+|b|\le3/2$。因而两个分子平方各至多 $(3\pi|b|/2)^2$，分母 $\sin^2(\pi b)\ge4b^2$。再除 $R^2=4w$，得到
$$
 0\le K(w)-\mathbf 1_{w=\square}\le \frac{9\pi^2}{64w}<\frac4w .
$$
证明含所有 $w\ge1$，只在正平方处使用整数情形，负 $w$ 与 $w=0$ 未出现。

## X.18 · Irving 原文确给所需的中间因子区间

取固定 $\delta=1/321$，$X=N$，$\theta=\sqrt[3]2$。Irving 第 2 节的对象正是 $\alpha=n+\theta,\ N<n\le2N$。文中式 (2)–(3) 为
$$
 N^{1+\delta}<{\rm N}(KL)\le N^{1+2\delta},\qquad
 N^{3\delta}<{\rm N}(K)\le N^{4\delta},
$$
其中 $K$ 一次素理想。定义 $Q$ 为其筛规范下的小素数积。筛权和 $S$ 可以有符号，而文中明确给 $S\le \sum_\alpha W(\alpha)$，后者的 $W$ 是满足两个区间、$KL\mid(\alpha)$、$({\rm N}(L),Q)=1$ 的理想对计数。Lemma 2.3 在同一 $\delta$ 下保证适当选定 $L(K)$ 使 $S\ge(9.2\cdot10^{-8}+o(1))N$。

定义 $\Omega_\delta(\alpha)$ 为 $(\alpha)$ 的范数至少 $N^\delta$ 的素理想总次数，含重数。Irving 紧随定义的上界为
$$
 W(\alpha)\le\min(\Omega_\delta(\alpha),\lfloor1/\delta\rfloor)\,2^{\Omega_\delta(\alpha)}.
$$
因为 ${\rm N}((\alpha))=n^3+2\le8N^3+2$，有 $\Omega_\delta\le\log(8N^3+2)/(\delta\log N)=O_\delta(1)$。故仅用这一粗界与 $S$ 的线性下界，就得到 $\#\{\alpha:W(\alpha)>0\}\gg_\delta N$。原文 §5 还给这同一个支持集更强的显式线性常数，但此处不需要其优化。正权支持蕴含存在满足式 (2) 的理想因子 $KL$，取 $d={\rm N}(KL)$。理想商为整理想，范数乘法给 $d\mid n^3+2$。因此是线性多个**不同 $n$** 各有此区间内的正整数因子，毋须把大素因子主定理当作中间区间结论。[Irving，§2 式 (2)–(3) 和 Lemma 2.3](https://www.impan.pl/shop/en/publication/transaction/download/product/91014#page=5)，[arXiv 1412.0024](https://arxiv.org/pdf/1412.0024)。

## X.18 · 负底数、互近边和频率总误差

定义 $\mathcal D_N$ 时保留全部满足条件的整数对 $(n,d)$，无需人为挑每个 $n$ 的一个 $d$。令 $x=-n,\ u=-d,\ v=(n^3+2)/d$。则 $uv=-n^3-2=x^3-2$，因子和恰为 $w=v-d$。由盒子范围和 $\delta<1/4$，
$$
 N^{2-2\delta}\le v\le9N^{2-\delta},\qquad
 d/v\le N^{-1+4\delta}\to0 .
$$
故 $w\ge \frac12 N^{2-2\delta}$、$w\le9N^{2-\delta}$、$v>d>2n$ 对充分大 $N$ 成立。两因子的大端和小端都大于 $2|x|$，故都是唯一最近代表。不同 $(n,d)$ 的无序因子边不同，因为 $x=-n$ 和唯一负因子确定该对。由 X.6 的最近边覆盖，两条互近大边不可能属于同一分量：从一条离开沿无回退路径会逐步增长，来边是每步新顶点的唯一最近边。这个部分允许边不提升为曲面点。若 $w$ 是平方则 $y\ne0$，$z=d,-v$ 各有两个 $y$ 符号。反向按 $x$ 与负因子恢复 $(n,d)$，所以该盒的点贡献恰为 $4C_N^-$。

逐 $w$ 配对正负频率，$h=0$ 的权为 $1/R$，$h>0$ 的成对贡献为 $2\Re((R-h)_+ e(hs)/R^2)$。因 $R\le6N^{1-\delta/2}$，统一上限包含所有非零权。所以 $P_N+V_N=\sum_{\mathcal D_N}K(w)$ 是有限的精确等式。线性多个不同 $n$ 给至少同样多的 $(n,d)$，且每个 $1/R\ge \frac16N^{-1+\delta/2}$，故 $P_N\gg N^{\delta/2}$。另一方面普通除数界给
$$
 |\mathcal D_N|\le\sum_{N<n\le2N}\tau(n^3+2)\ll_\epsilon N^{1+\epsilon},
$$
其中逐点除数指数可取 $\epsilon/3$。再由 X.17 逐项求和，$E_N=P_N+V_N-C_N^-$ 非负且 $\ll_\epsilon N^{-1+2\delta+\epsilon}$。取固定小 $\epsilon$，有 $E_N<1/2$ 对充分大 $N$ 成立。若 $V_N\ge-P_N+1/2$，则 $C_N^-=P_N+V_N-E_N>0$；反过来 $C_N^-\ge1$ 给 $P_N+V_N\ge1$。因此判据等价于本盒命中。若在线性比例意义 $P_N+V_N\ge cP_N,\ c>0$，则 $C_N^-\gg_c N^{\delta/2}$。若整点有限，对所有充分大的 $N$ 有 $C_N^-=0$，此时 $V_N=-P_N+E_N$，原文两边界随即成立。

## Bérczes 等 · Proposition 4.3 的直接代入

原文 Proposition 4.3 要求 $f\in O_S[X]$ 次数 $n\ge2$、仅有单根，且 $m\ge3$。对 $f(x)=b y^m$ 的 $S$-整数解给
$$
 h(x)\le (6ns)^{14m^3n^3s}
 |D_K|^{2m^2n^2}H(f)^{8[K:\mathbb Q]m^2n^3}
 Q_S^{3m^2n^2}N_S(b)^{2m^2n^2}.
$$
这里取 $K=\mathbb Q,\ S=\{\infty\},\ O_S=\mathbb Z,\ s=1,\ |D_K|=Q_S=1,\ f(X)=X^3-2,\ n=3,\ m=4$。该多项式确无重根，且绝对乘法高度 $H(f)=2$。$N_S(b)=|b|$，故明确得到
$$
 h(x)\le 18^{24192}2^{3456}|b|^{288}.
$$
提取方法是写 $A=x^3-2\ne0$ 和
$$
 b=\operatorname{sgn}(A)\prod_p p^{\,v_p(|A|)\bmod4},\qquad
 y=\prod_p p^{\lfloor v_p(|A|)/4\rfloor}.
$$
这样 $A=by^4$ 且 $b,y$ 都非零。若 $\mathrm{sf}_4$ 定义不含符号，则 $|b|=\mathrm{sf}_4(A)$；含符号时 $|b|=|\mathrm{sf}_4(A)|$。所以对全部整数 $x$ 的严谨形式是 $h(x)=\log\max(1,|x|)\ll |\mathrm{sf}_4(A)|^{288}$，特别给非零 $x$ 的 $\log|x|$ 界。Proposition 4.3 无 $y$ 非单位条件；$y=1$ 也涵盖。没有必要把 $b$ 的素因子加入 $S$，否则会改变其他因子。[Bérczes 等，Proposition 4.3](https://arxiv.org/pdf/2310.09704#page=19)。

本轮核验论文的定理陈述及上述应用，未重证其筛法或高度定理。X.18 的正频率常数项有下界，但仍缺直接控制 $V_N$ 的单边估计。
