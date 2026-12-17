# XIII.10　能否用主弧上的 Fourier 下逼近绕过余弧

写 $N_0=T^{12}$，避免与计数 N 混淆。对支于 $\mathfrak M(Q)$ 的有界可测乘子 m，设
$$
 c(n)=\int_0^1 m(\alpha)e(n\alpha)\,d\alpha .
$$
若 $\Re c(n)\le0$ 对权函数支集内所有可能的非零整数差 $n=F(x,y,z)-2$ 成立，且 $\Re c(0)>0$，则 $\Re\int m S_T$ 的正下界可用作原始真解下界。以下检查几种足够条件。限制全部整数差的符号强于只限制可达差的符号。

## A　接近 1 的弧权必有正的非零 Fourier 系数

假定 $Q\to\infty,\ Q<T^4,\ \|m\|_\infty=O(1)$ 且在 $|\alpha|\le Q/N_0$ 上 $m=1+o(1)$ 一致。取任意 $Z$ 满足 $ZQ/N_0\to\infty$，例如 $Z=\lceil N_0 Q^{-1/2}\rceil$。则
$$
 \sum_{0<|n|< Z}(1-|n|/Z)\Re c(n)=1+o(1).
$$
确实，Fejér 核质量为 1，零弧外的质量至多 $O(N_0/(QZ))$，而 $|c(0)|\ll Q^2/N_0$。故存在正系数。更一般，若每条弧上 $m=1+o(1)$ 一致，对任何 $d\le Q,\ dN_0/(ZQ)=o(1)$，只取 $d\mid n$ 结论相同。因为筛后的核是 d 个平移的平均，全部峰值落在分母整除 d 的弧内。这个检验直接适用于 [XIII.9](Reweighted_Arcs.md)，包括复权。所测的 n 未必全是实际可达值。

## B　可变符号、分母权有正则性时的障碍

取实权 W 如 [固定目标计数](Fixed_Target_Counting.md)。设 $T^a\le Q\le T^4$，a 为任一固定正数，m 一致有界，同一 q 内关于 $t=N_0(\alpha-b/q)$ 的函数 $m_q(t)$ 与既约分子 b 无关。定义
$$
 B_q=\int_{-Q/q}^{Q/q}m_q(t)e(-2t/N_0)I(t,0)\,dt .
$$
假定在每个二进分母区间 $B_q$ 的总变差为 $O(1)$，例如普通整弧权或固定光滑形状。若
$$
 \Re c(n)\le0\qquad(0<|n|\le C_W N_0),\qquad C_W>1+\sup_{\operatorname{supp}W}|F|,
$$
则对每个 $A>0$，
$$
 \Re\sum_{q\le Q} A_q B_q\ll_{W,A}(\log\log T)^{-A}.             \tag{2}
$$
$A_q=G(q,0)/q$ 与 [X.65](../phase_10_continuation/proofs/Singular_Series.md) 相同。特别地若 $Q=T^3(\log T)^\tau,\ 0\le\tau<\kappa$，非零频率沿用 XIII.5 的绝对上界（只需 m 有界，先合并分子），故 $\Re\int m S_T\le o(T)$。单靠此方式不能得到 T 量级的正积分。若将该积分再除以极小 $c(0)$，式 (2) 本身不排除更弱界，也不排除某些极小正值。

证明。令 f 为体积权 W 在 F 下的推前密度，光滑非负紧支，因支集上 $F_X\ne0$。$I(t,0)=\int f(v)e(tv)\,dv$。取
$$
 L=c_*\log T,\quad r=36\prod_{3<p\le L}p\le T,\quad
 \nu(n)=r^{-2}\#\{\boldsymbol x\bmod r:F(\boldsymbol x)\equiv2+n\bmod r\},
$$
$c_*>0$ 由 Chebyshev 上界取充分小。以 $\nu(n) f((n+2)/N_0)$ 乘符号条件求和。n=0 贡献至多 $O(rQ^2/N_0)$，其余非正。离散 Fourier 展开 $\nu$ 后，约分到 $b/q,\ q\mid r$ 的系数为
$$
 q^{-3}\sum_{\boldsymbol v\bmod q}e(b(F(\boldsymbol v)-2)/q)
$$
所配指数为 $e(-nb/q)$。各系数模至多 1。Poisson 给另一因子
$$
 \sum_n f((n+2)/N_0)e(n(\alpha-b/q))
 =N_0\sum_{\ell\in\mathbb Z} e(-2\beta)I(N_0\beta,0),
 \quad \beta=\alpha-b/q-\ell .
$$
在 m 的支集上若既约中心不同，则 $|\beta|\ge1/(2rQ)$（用中心距至少 $1/(q q')$，弧半宽 $Q/(q'N_0)$）。Schwartz 衰减可压过全部代价。相同中心的积分正是 $B_q$。因此
$$
 \Re\sum_{q\le Q,\ q\mid r} A_qB_q\le O(T^{-3}).
$$

由 X.65 的好素数高次项为零和坏素数只出现 4、9，漏项都有最大素因子 $p>L$。写 $q=pu$，则 $p>P^+(u)$，$P^+(1)=1$。由 [X.64 的有限 Galois 迹](../phase_10_continuation/proofs/Local_Trace.md) 平均为零及固定域素数定理，对任意 $D>0$ 有 $\sum_{p\le X}a_p\ll_D X/\log^D X$。故固定 u，按 p 的二进段，利用总变差和 $A_p=a_p/p$，
$$
 \left|\sum_{\max(L,P^+(u))<p\le Q/u} A_pB_{pu}\right|
 \ll_D (\log\max(L,P^+(u)))^{1-D}.
$$
而 $\sum_{P^+(u)\le e^j}|A_u|\ll(1+j)^6$，由 $|a_p|\le6$ 与素数倒数和即得。将 $P^+(u)$ 按 $[e^j,e^{j+1})$ 汇总，取 $D>A+9$，漏项在 (2) 的误差内。全程仅对测试权作平均，没有把平均右端结果转移到 8。

## C　形状固定时的幂次界

若更有 $|B_q-B_1|\ll(q/Q)^\lambda$ 且每个 $[X,2X]$ 段上变差 $\ll (X/Q)^\lambda$，$\lambda>1/3$，取上证 r=1 得 $\Re B_1\ll Q^2/N_0+O(T^{-10})$。由 [自然截断改进](agent_analytic/HardTail.md) 和部分求和，
$$
 \Re\sum_{q\le Q} A_q B_q
 \le O_\epsilon(Q^{-1/3+\epsilon}+Q^2/N_0).
$$
固定 $0<\eta<1,\ Q=T^{3-\eta}$ 时 x、y、z 非零频均任意次衰减，因此 $\Re\int m S_T\ll_\epsilon T^{\eta/3+\epsilon}$。条件约束的是乘子积分的尺度，仍须注意 $c(0)$ 极小的问题。

## D　在真正可达的整数差上仍然失败

[独立复核](agent_geo/Reweighted_Review.md) 给出了直接计数。对 XIII.9 的权，每个 n 的 $|c(n)|\ll Q^2/N_0$。固定 x 时原题由 $|x^3-2|$ 的因子对决定，故真解只有 $O_\epsilon(T^{4+\epsilon})$ 个。它们对变权积分的贡献至多 $O_\epsilon(T^{-2+2\delta+\epsilon})=o(1)$。因此真实出现的非零整数差在加权后独自贡献 $T\mathfrak S\mathfrak J(W)+O(T^{1-c})$。进一步由 Gram 解的二范数及 Ramanujan 和，至少有 $\gg_\epsilon T^{9/2-2\delta-\eta/2-\epsilon}$ 个不同的可达非零差满足 $\Re c(n)>0$。这里 $\eta$ 是 XIII.9 的频率截断余量。这一项对可达差直接给证据，强于只用全体整数符号作测试。
