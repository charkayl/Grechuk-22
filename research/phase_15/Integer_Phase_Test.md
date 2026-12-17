# 在真实乘积上用远分母的相位差恢复整数命中数

## 1. 不需要选符号或估计领先常数的检验

取 [真实因子盒](Genuine_Divisor_Hits.md) 的 $\mathcal C,X,U,Y,s$，这里固定
$$
 0<\lambda\le 10^{-6},\quad U=X^{1+\lambda},\quad Y=X^{1-\lambda/2},
 \quad \gamma=10^{-6},\quad P_0=L=X^\gamma,\quad Q=Y^2/L .
$$
允许固定无理数，例 $\lambda=\sqrt2\,10^{-7}$。令
$$
 \mathcal P=\{P_0<p\le2P_0:p\equiv5,23\bmod24,\ p\text{ 为素数}\}.
$$
两个剩余类皆可，或只取其中之一。对 $C\in\mathcal C$ 令 $D_C=4s(C)$。记 $S$ 为 s 恰为平方的样本数，$S_p$ 为其中 $p^2\mid s$ 的个数。两者为**未加权整数**。取任意固定实 $W\in C_c^\infty((1,2))$，$\int W=1$。令 $\lambda_n(D_C)$ 为 [原格自对偶系数](Analytic_Review.md)，与斜率 $\lambda$ 通过下标区分。只由正下标模根数构造
$$
 R_{p,b}=\frac{p^2}{Q}\sum_{C\in\mathcal C}\sum_{n\ge1}\lambda_n(D_C)
       \left(W(n/Q)\cos(2\pi b n/p^2)-W(p^2n/Q)\right),
                    \qquad p\nmid b.                              \tag{1}
$$
这里 \(\lambda_n(4s)=\sum_{a^2q=n}\sum_{d\mid q}\mu(q/d)
  \#\{r\bmod d:r^2\equiv s\bmod d\}\)。无须在定义时预知真平方标签。

**定理。** 一致于每个 $p\in\mathcal P$ 和任意这样的 b，有
$$
                 R_{p,b}=pS_p-S+O_{\lambda,W}(X^{-3\gamma}).      \tag{2}
$$
特别对充分大 X，

* 取最近整数、变号再模 p 就得到 $S\bmod p$。任取 $\lceil 3/\gamma\rceil$ 个不同 p 即能由 CRT 唯一恢复 S。
* 若 $S=0$，则所有 $|R_{p,b}|\ll X^{-3\gamma}$。若 $S>0$，则除了 $O_\gamma(1)$ 个 p 以外，**每个** $b$ 都有 $|R_{p,b}|\ge 1-O(X^{-3\gamma})$。更强地，除了 $o(\#\mathcal P)$ 个 p，其余同时满足
$$
      |R_{p,b}|\ \ge\ \min\{S,\ P_0/(\log P_0)^2\}-O(X^{-3\gamma}). \tag{3}
$$

因此若能独立证明沿无界 X 每次有任一 p,b 使 $|R_{p,b}|>1/2$，即解决无限性，并在固定无理斜率时推出 Zariski 稠密。只需证明一个无符号二阶量不太小，例如某种选择 $p\mapsto b_p$ 使 $\sum_p |R_{p,b_p}|^2/\#\mathcal P>X^{-2\gamma}$ 沿无界序列成立。**尚未得到任一种这样的估计。** 本文证明整数分辨能力及必要的误差精度，没有证明这个问题明显更容易。

## 2. 证明

将 W 偶延拓，$g=\widehat W$，以 $j\in\mathbb Z$ 记自对偶下标。对每个 $C$ 分别作 Poisson，与 [素平方相位 §§2–3](Prime_Square_Phases.md) 的局部恒等式相同。置
$$
 F_j(D)=\mathbf1_{p^2\mid j+bD}\lambda_{(j+bD)/p^2}(D),\qquad
 H_j(D)=p^2F_j(D)-\lambda_j(D).
$$
在条件不成立时第一项为零。两次变换的实参数都为 $Qj/(p^2D)$，故
$$
 R_{p,b}=\sum_C\frac1{2\sqrt{D_C}}\sum_{j\in\mathbb Z}
              H_j(D_C)g\!\left(\frac{Qj}{p^2 D_C}\right).         \tag{4}
$$
零项为 $pS_p-S$，因为 $g(0)=2$，$F_0(D)=\sqrt D\,\mathbf1_\square(D)\mathbf1_{p^2\mid D}/p$。非零 j 时 $H_j$ 是模 $4p^2|j|$ 的函数，大小 $\ll_\epsilon p^2 |j|^{1/2+\epsilon}$，且固定非 p 部分后在 D 的 p 部分均匀平均为零。只用所引局部规则，不把原 $(x,y)$ 候选盒的均匀分布假定用于此处。

**为什么所有 p 进层均匀。** 在局部模型 $uv=n^3+2$ 上，$p\equiv2\bmod3$，模 p 的 $u,v$ 自由且唯一确定 n，故 $s=v-u$ 均匀。两个方程 $uv-n^3-2,\ v-u-s_0$ 的梯度若相关，必有 $n=0,\ v=-u,\ u^2=-2\bmod p$。但 $p\equiv5,7\bmod8$ 给 $(-2/p)=-1$。因此每指定 s 的一个新数位，恰有 p 种提升，未指定时有 $p^2$ 种。对所有幂次 s 均匀，4 为单位故 $4s$ 亦然。由 CRT，$H_j(4s)$ 在 XIV 的 $\mathcal V^*(4p^2|j|)$ 上期望恰零。2、3 处按历史原限制。这个步骤避免了原 $(x,y)$ 盒中 $D\equiv8\bmod p$ 的提升修正。

**真整数样本的总误差。** 令 $J=X^{4\gamma}$。尺度 $D_C\asymp Y^2$，所以 $p^2 D_C/Q\ll X^{3\gamma}$。当 $|j|>J$，(4) 的总贡献为任意负幂，由 g 快速衰减和 $\#\mathcal C\ll_\epsilon X^{1+\epsilon}$ 即得。余下 $4p^2|j|\le16 X^{6\gamma}\le A^{.00022}$，$A=U^{1/3}$。取 $t=n_{\rm box}/X,\ r=u/U$，其中 $n_{\rm box}$ 是乘积方程的 n。在 $[1,2]^2$ 用
$$
 \frac{Y}{2\sqrt{D_C}}g\left(\frac{Qj}{p^2D_C}\right),\qquad
 D_C/(4Y^2)=t^3/r+2/(rX^3)-rX^{-1+2\lambda},
$$
作为实权，各固定阶导数一致有界，包括 $|j|/(p^2 L)$ 很大时。依 [XIV §2 (5)](../phase_14/Divisor_Square_Arcs.md) 使用宽 $A^{-.00005}$ 的 t 内截断，r 不必截断。实样本被去掉的边带至多 $O((1+XA^{-.00005})X^{10^{-6}})$，因为逐 n 用除子界。除去 $H_j$ 的上界并乘回，零均值消去主项，每个非零 j 因而贡献
$$
 \ll_\epsilon (X/Y)(A^{-.001}+X^{-15\gamma})\ p^2 |j|^{1/2+\epsilon}.
$$
按 j 求和的指数至多
$\lambda/2-15\gamma+2\gamma+(3/2+\epsilon)4\gamma\le(-6.5+4\epsilon)\gamma$。
取小的固定 $\epsilon$，充分保证 (2)。甚至按上述选择还可用 $O(X^{-6\gamma})$。所有常数可依赖固定斜率及权，未宣称实用的首次阈值。

**整数间隔。** 直接有 $0\le S\le X^2$ 对充分大 X 成立。CRT 模乘积大于 $X^2$。$S\ne0$ 时，$\mathcal P$ 中至多 $2/\gamma$ 个 p 整除 S。又若 $|pS_p-S|<\min(S,P_0/(\log P_0)^2)$，则 p 整除某个正整数 $S+a$，$|a|<P_0/(\log P_0)^2$。每个这样的整数有 $O_\gamma(1)$ 个该段素因子。由固定模 24 的素数定理，这一并集有 $o(\#\mathcal P)$ 个素数。得到 (3)。

## 3. 反例与可估性

- 变换全程保留真实 $uv=n^3+2$，只取固定因子区，没有换成平均右端。定义 (1) 用两个远分母区间及不同相位。判断 $S=0$ 时无需领先常数，也不要求正负方向。CRT 是在 (2) **完成之后**对整数 S 使用。
- XIV 删去全部指定近平方，再作 $1+O(A^{-.00015})$ 补权。在 (4) 的非零 j 端按绝对值计算，误差至多 $O_\epsilon(X^{\lambda/2}p^2J^{3/2+\epsilon}(A^{-.00015}+A^{-.000604}))$，仍足够小。零项全无。故若真平方非空，除有界个 p 外，原 (1) 与删后样本相差至少 $1-o(1)$。式 (2) 的小误差对这种实权扰动仍有效，但 CRT 和 (3) 用了原始整数性。
- (4) 对非零 j 的独立消除说明低模估计只留下整数差。目前没有独立理由使 (1) 的绝对值大于误差。本检验很昂贵，可直接枚举时计算平方更简单。若先把 (1) 的远分母求和恢复成 (4) 的中心项再假设其非零，将是循环论证。
