# XIII.12　保留全部 y 频率且挖去目标点的正测试

## 1. 结论

以下乘子可以在每条弧上任意变化，可以随 T 选择，也可依赖全部既约分子。令 $N_0=T^{12},Y_0=T^3$。在 $X<0,V>0,Z>0$ 取一张以 $(X,V,F)$ 为坐标的固定实图，其中 $F=X^3+Z^2+V^2Z$。取非负光滑紧支实函数 $r,g,f$，$\int r=\int g=1$，使三者的乘积支集紧含于该图。取
$$
 W(X,V,Z)=F_Z\,r(X)g(V)f(F),\qquad
 S_T(\alpha)=\sum_{\mathbb Z^3}W(x/T^4,y/T^3,z/T^6)e(\alpha(F(x,y,z)-2)).
$$
W 在图外取零。可选 $f(0)>0$，故该权在真水平上不消失。

**定理。** 固定 $0<\epsilon<1,\ 1\le Q\le T^{4-\epsilon}$，令 $m$ 为圆周上支于
$$
 \bigcup_{q\le Q,(a,q)=1}\{|\alpha-a/q|\le Q/(qN_0)\}
$$
的任意有界可测函数。写 $c(n)=\int m(\alpha)e(n\alpha)\,d\alpha$。若
$$
 \Re c(n)\le0\quad\text{对所有}\quad n\in\mathbb Z\setminus\{0\},
 \quad f((n+2)/N_0)>0 ,
$$
则对任意固定 A，
$$
 \boxed{\quad \Re\int m S_T\ \le\
 O_{A,\epsilon,W}(\|m\|_\infty T^{-A}) .\quad}                      \tag{1}
$$
特别地，归一化 $\Re c(0)=1$ 且 $\|m\|_\infty$ 至多 T 的固定幂时，这种 Fourier 下逼近不可能给出正的固定常数级下界。这里是单侧上界，允许积分为负。条件对整段非零整数差提出，若只要求在真实可达的非零差上非正，不直接适用。本定理也没有控制任意补弧的积分，未解决原式有限或无限。

较 [只检验零频的版本](agent_analytic/Walsh.md) 有两处变化。检验精确保留 y 的全部对偶频率，并将测试权的零点强制置于整数差 0，故右端没有 $c(0)$ 项。核心是有限有理频率上的乘法矩阵。

## 2. 频率目标与 Poisson

对 $\xi=a/q\in\mathbb Q/\mathbb Z$ 既约，写 $d(\xi)=q$，$d(0)=1$。取 $\widehat g(\lambda)=\int g(v)e(-\lambda v)dv$。令
$$
 C_q(a,h)=q^{-3}\sum_{\boldsymbol w\bmod q}
 e((a(F(\boldsymbol w)-2)+h w_y)/q),\quad
 B_\xi=\sum_{h\in\mathbb Z} C_q(a,h)\widehat g(hY_0/q).
$$
独立变量 X、V 与 F 使 Fourier 积分在 x,z 对偶频同为零时完全分解。令 $I(t)=\int f(v)e(tv)dv$。于是对弧上 $\alpha=a/q+t/N_0$，
$$
 T^{-13}S_T(\alpha)= B_\xi e(-2t/N_0) I(t)+O_A(T^{-A}).            \tag{2}
$$
其余项可任意次分部积分，因为 $q(1+|t|)\le2Q\ll T^{4-\epsilon}$，x 或 z 对偶变量至少给 $T^4/q$。对三个对偶指标取充分高的额外衰减以支付求和。该估计不需 m 的任何光滑性。

以下使用 [局部和界](agent_analytic/FullLocal.md)。设 $\alpha_0=13/12,\ s=1+1/30$。在 2、3 处也允许固定常数。
$$
 \begin{split}
 |C_{p^e}(a,0)|&\ll p^{-\alpha_0 e}\qquad(p\nmid a),\\
 |B_\xi-C_q(a,0)|&\ll_\eta T^{-3}q^{-1/3+\eta}
 \ll T^{-1/6}q^{-s}\qquad(q\le T^4).
 \end{split}                                                        \tag{3}
$$
第二式可由 $C_q(a,h)\ll_\eta q^{-4/3+\eta}(q,h)^{1/3}$ 和
$\sum_{1\le h\le H}(q,h)^{1/3}\ll_\eta H q^\eta$ 得到，取 $\eta$ 充分小。局部密度 $D_{p^e}(n)=p^{-2e}\#\{F\equiv2+n\bmod p^e\}$ 在全部层、全部 n 上正且固定 p 时有正的统一下界。对 $p>3$，由 $D_p(n)=1+O(1/p)$ 和 [局部增量](agent_analytic/Walsh.md) 可取 $D_{p^e}=1+O(1/p)$ 一致。其 Fourier 符号取 $e(-n\xi)$，层 $\xi=a/p^j, j\le e$ 的系数为 $C_{p^j}(a,0)$。

## 3. 有理频率上的代数范数

取有限循环群的全体频率 $\Gamma\subset\mathbb Q/\mathbb Z$，其阶可以很大。约定 $u(n)=\sum_{\xi\in\Gamma} u_\xi e(-n\xi)$。写 $\Pi_X$ 保留 $d(\xi)\le X$ 的频率，定义 $\|u\|_s=\max_\xi d(\xi)^s|u_\xi|$。凡 $X\le T^{O(1)}$ 且 s 固定大于 1，
$$
 \|\Pi_X(uv)\|_s\le T^{o(1)}\|u\|_s\|v\|_s.                         \tag{4}
$$
事实上对输出 $\xi$，卷积的核和
$$
 \sum_{\beta\in\Gamma}\frac{d(\xi)^s}{d(\beta)^s d(\xi-\beta)^s}
$$
逐素因子分解。若 p 不整除 $d(\xi)$，局部和至多 $1+O_s(p^{1-2s})$。其余 p，因 p 进分母的超度量性质，至少一个输入的局部分母不小于输出，故局部和至多 $2\sum_{j\ge0}p^{(1-s)j}\ll_s1$。相乘后由除数界得 (4)，量词不依赖群阶。s 必须严格大于 1。

## 4. 低分母空间上可逆且无幂损失

取 $E_p=\max\{e:p^e\le Q\}$，
$$
 S(n)=\prod_{p\le Q}s_p(n),\qquad s_p(n)=\sqrt{D_{p^{E_p}}(n)} .
$$
可在含这些频率的任意更大群上工作。对于低分母 $\xi$，$(S^2)_\xi=C_q(a,0)$。令 $M_S$ 表示点乘 S，即频率卷积。置 $\beta_0=(s+\alpha_0)/2$。将证明
$$
 \|S\|_{\beta_0}\ll 1,\qquad
 \|(\Pi_Q M_S\Pi_Q)^{-1}\|_{s\to s}\le T^{o(1)}                     \tag{5}
$$
第二式只在低分母子空间求逆。

**局部光滑变换。** 对任一固定 p，把平均记作条件期望 $\mathbb E_e$，保留模 $p^e$ 的信息。设正函数 D 及其条件平均都落在固定正紧区间，D 的每个精确层 e 的非零 Fourier 系数为 $O(p^{-\alpha_0 e})$。取二阶导数有界且一阶有界的函数 $\phi$。则 $\phi(D)$ 在同层也满足该界且
$$
 \left\|\mathbb E_{e-1}\{\phi(\mathbb E_eD)-\phi(\mathbb E_{e-1}D)\}\right\|_{L^1}
 \ll p^{-(2\alpha_0-1)e}.                                        \tag{6}
$$
这里 $L^1$ 是归一化。证明为逐层 Taylor 展开。余项的平均绝对值由增量平方均值控制，用 Parseval 得 (6)。一次项是低层函数乘精确层增量，只贡献到精确层。低层函数 $\phi'(\mathbb E_{e-1}D)$ 的 Fourier 系数绝对和须一致有界，下段给出本题所需的验证。

这一步可对全部素数统一处理。写 $\Delta_i=\mathbb E_iD-\mathbb E_{i-1}D$。由 Parseval，
$\|\Delta_i\|_2\ll p^{-(\alpha_0-1/2)i}$。函数
$\phi'(\mathbb E_iD)-\phi'(\mathbb E_{i-1}D)$ 的二范数至多常数乘这个界，且只有至多 $p^i$ 个 Fourier 系数。故 Fourier 绝对和至多 $O(p^{-(\alpha_0-1)i})$。按 i 求和加常数项即得一致界。对 e 层一次项用卷积的绝对和乘最大系数，余项由 (6) 所用的二阶误差控制，再加所有更高层的同样余项，便得 $\phi(D)$ 的精确层系数界。先用于密度的平方根，再用于 $s_p$ 各层条件均值的倒数，所有取值都在固定正紧区间内。$s_p$ 的常数系数为 $1+O(p^{-(2\alpha_0-1)})$，由 (6) 及反复取平均得到。在权指数 $\beta_0$ 下，各非零层的局部因子至多 $Cp^{-(\alpha_0-\beta_0)e}$，除固定有限个素数外均小于 1。故常数和各层相乘给 (5) 首式。不能把全群指数直接取为 $\alpha_0$ 并假设所有分母至多 T 的固定幂。

**显式逆矩阵。** 仅在本段用 $M_p$ 表示乘以 $s_p$。令 $R_{p,e}$ 为 $M_p$ 压到分母 $\le p^e$ 的局部子群后的逆，向其余坐标补零。此处局部分母条件是只允许 p 的幂。该压缩等于乘以 $\mathbb E_e s_p$，故逆在子群内的矩阵元为 $(1/\mathbb E_e s_p)_{\xi-\beta}$。置
$L_{p,e}=R_{p,e}-R_{p,e-1}$，约定 $R_{p,-1}=0$。若 $i\le j$，直接相乘有 $R_{p,i} M_p R_{p,j}=R_{p,i}$，交换两边亦然。于是 $L_{p,i} M_p L_{p,j}=\mathbf1_{i=j}L_{p,i}$。因此所需全局逆为
$$
 R=\sum_{\prod p^{e_p}\le Q}\ \bigotimes_{p\le Q} L_{p,e_p}.          \tag{7}
$$
确实其像落在低分母子空间，乘以 $M_S$ 后对每个允许的张量增量像都为恒等（指 $RM_S$）；这些像张成该空间，因为所有 $\bigotimes R_{p,e_p}$ 的像均在其和中，且覆盖所有允许的基向量。

设局部行 $\xi$ 的分母为 $p^j$。取绝对值后，局部加权行和
$$
 \sum_{e\ge j}\sum_{\beta:\ d(\beta)\mid p^e}
 |L_{p,e}(\xi,\beta)|\,p^{s(j-\log_p d(\beta))}
$$
为 $O_s(1)$，且 $j=0$ 时为 $1+O_s(p^{-1-c_s})$ 某 $c_s>0$。分项核对如下。$e=j$ 同层诸列按行差分母求绝对和为 $O(1)$，因为每层有至多 $p^i$ 个差。更低的列总计 $O(p^{-(\alpha_0-s)j}\sum_{i<j}p^{(1-s)i})$。$j=0,e=0$ 是 $1+O(p^{-(2\alpha_0-1)})$。当 $e>j$，精确 e 层的列给 $O(p^{sj+(1-s-\alpha_0)e})$，所有较低列用 (6) 对倒数给 $O(p^{sj-(2\alpha_0-1)e})$。因 $s<\alpha_0<2\alpha_0-1$，这些和满足所述界。按素相乘证明 (5) 的第二式。

## 5. 保留低项且恰好挖去 0

固定 $\gamma=\epsilon/10$，置 $U=\max(T^\gamma,Q), R=UT^\gamma$。取 $\Gamma$ 含所有分母至 $R^2$ 的频率，例如用这些整数的最小公倍数为阶。所有投影均在有限群中完成，无需对该群的大小作多项式假设。

在 $R/2<d(\xi)\le R$ 上取等权平均
$$
 P(n)=\frac{1}{M}\sum_{R/2<d(\xi)\le R}e(-n\xi),\quad
 M=\sum_{R/2<d\le R}\varphi(d)\asymp R^2.
$$
由约数反演即可得最后的估计。P 实，$P(0)=1,\ \|P\|_s\ll R^{s-2}$。对任意支于 $d\le U$ 的 v，定义
$$
 Ev=v-v(0)P,\qquad \|Ev-v\|_s\ll (U/R)^{2-s}\|v\|_s.
$$
这是因为 $\sum_{q\le U}\varphi(q)q^{-s}\ll U^{2-s}$。于是 $(Ev)(0)=0$，成本只扩大一个小幂。令 $z=E\Pi_U S$，由 (5) 及 $\|(1-\Pi_U)S\|_s\le U^{s-\beta_0}\|S\|_{\beta_0}$，存在固定 $b>0$ 使
$$
 \|z-S\|_s\le T^{-b},\qquad
 \|E-1\|_{\{d\le U\},s\to s}\le T^{-b}.
$$

要找实值的低分母函数 u 使
$$
            \Pi_Q (z+Eu)^2=\sum_{d(\xi)\le Q} B_\xi e(-n\xi).
$$
在实值函数的 Fourier 共轭对称子空间求解。目标确为实值，因为 $B_{-\xi}=\overline{B_\xi}$，由同时将 h 反号可知。由 (3)–(5)，初始残差 $\mathcal E$ 的 s 范数为 $O(T^{-b_1})$，某 $b_1>0$。线性化 $J u=2\Pi_Q(z Eu)$ 与 $2\Pi_Q M_S\Pi_Q$ 的算子范数差有幂次节省，故由 Neumann 级数 $\|J^{-1}\|_{s\to s}\le T^{o(1)}$。于是
$$
 u\longmapsto-J^{-1}\{\mathcal E+\Pi_Q(Eu)^2\}
$$
在 $\|u\|_s\le T^{-b_1/2}$ 的闭球内是严格压缩且映入自身，由 (4) 应用于二次项及其差即可。其不动点给出
$$
 \nu(n)=(z+Eu)^2,\quad \nu(n)\ge0,\quad \nu(0)=0,\quad
 \nu_\xi=B_\xi\quad (d(\xi)\le Q).                                \tag{7a}
$$
所有频率分母不超过 $R^2$，因为相加的分母不超过两分母之积。系数绝对和是 T 的固定幂以内，直接用支于 $d\le R$ 的两因子及 s 范数即得。这一步以许多较高分母的小改动换取目标点严格为零。没有对局部同余解赋予全局整点意义。

## 6. 从正测试到单侧界

由 (7a)，
$$
  \Re\sum_n \nu(n) f((n+2)/N_0)c(n)\le0.
$$
在有限和中展开 $\nu$。频率 $\xi$ 的贡献使用
$$
 \sum_n f((n+2)/N_0)e(n(\alpha-\xi))
 =N_0\sum_{\ell\in\mathbb Z}e(-2\beta)I(N_0\beta),\quad
 \beta=\alpha-\xi-\ell .
$$
对 $\alpha$ 所在弧中心 $a/q$ 与 $\xi$ 不同的项，中心距至少为 $1/(qR^2)$。因 $QR^2/N_0\ll T^{-c_\epsilon}$，扣去弧半宽 $Q/(qN_0)$ 后仍有 $N_0|\beta|\gg T^{c_\epsilon}$。Schwartz 衰减足以支付全部系数。相同中心保留 (7a) 的 $B_\xi$，由 (2) 得
$$
 \sum_n \nu(n) f((n+2)/N_0)c(n)
  =T^{-1}\int m S_T+O_A(\|m\|_\infty T^{-A}).
$$
调大 A 得 (1)。本证明对乘子无光滑或变差要求，且没有先取 $T\to\infty$ 再改变乘子的步骤。

## 7. 适用边界

当 $Q$ 接近或超过 $T^4$，有两个独立问题。其一是 x 的非零 Poisson 项，其二是平方后分母上界 $R^2$ 使 $QR^2/N_0$ 不再小。即使解决其中一个，另一个仍须处理。全圆正交乘子 1 的支集也不在此范围。若权通过未归一化 $c(0)$ 来给真点下界，(1) 须先除 $\Re c(0)$，极端小的归一化系数不能被忽略。

## 8. 一般实权与可忽略的异常集

**加强。** 设 $W\ge0$ 为任意固定光滑紧支函数，支集不含原点。在 $W>0$ 的实像内，以 $n\ne0,\ (n+2)/N_0\in F(\{W>0\})$ 为符号条件范围，即得同一 (1)。特别地可包含 $F_Z=0$ 的一部分。更一般，若 W 支集上 $(V,F)$ 是秩二的映射，写 $Q\le T^a$ 且 $0<a<4$ 固定。在符号条件中允许再删去任意
$$
 |\mathcal H|\le T^{(12-3a)/2-\eta},\qquad \eta>0
$$
个非零整数差（可随 T 选取），结论仍成立。后一强化在一般 W 的删去水平远离零时需要秩二条件，不能对未检符号的水平直接丢掉非负实权。

**实权。** 先不考虑额外例外。因 $F_X=F_Z=0$ 在 $F=0$ 上仅可能于原点，取 $0\le\psi\le1$ 在零附近恒为 1，在极小邻域外为零，$W\psi(F)$ 支集上 $(V,F)$ 秩二。原积分实部至多为该权的积分实部，因删去的是只对应非零差的非正项。若本来全支集秩二则不需此步，允许额外例外。令非负光滑紧支 $D(v,V)$ 是体积权沿 $(F,V)$ 的联合推前。对每个 q 的 y 频率，截到 $|h|\le T^\lambda q/Y_0$，取 $0<\lambda<1/100$。尾项由 D 的任意次联合 Fourier 衰减忽略。此时 (2) 右端改为
$$
 e(-2t/N_0)\int_{\mathbb R}
 \left(\sum_{|h|\le T^\lambda q/Y_0} C_q(a,h)e(-hY_0V/q)\right)
 \left(\int D(v,V)e(tv)\,dv\right) dV .
$$
括号内的频率系数对应的误差在 (3) 所用的估计中仅多 $T^\lambda$，仍有幂次节省。对每个 V 分别作上述正测试，取 $f(v)=D(v,V)$，常数一致，再对 V 积分即可。所有 V 下的解可由同一压缩迭代给出，依 V 连续。此处把 h 截短后再拆出 V 是必要的，不可对固定 V 的 Dirac 测度宣称平滑衰减。

**同时挖去许多整数差。** 只需考虑 $0<\eta<(12-3a)/2$。取 $1<s<1+1/30$ 充分接近 1，$U=T^a,\ R=T^{(12-a)/2-\eta/4}$，使
$$
 (2-s)\big((12-3a)/2-\eta/4\big)>(12-3a)/2-\eta .
$$
沿用 $\beta_0=(s+\alpha_0)/2$。此时 $QR^2/N_0\le T^{-\eta/2}$。只保留 $|n|\le C_WN_0$ 内的例外，连同 0 组成集合 H。在第 5 节的 P 中，若 $0<|l|\le2C_WN_0$，由 Ramanujan 和展开
$$
 |P(l)|\ll R^{-2}\sum_{d\le R}\sum_{k\mid(d,l)} k
 \ll R^{-1}\tau(|l|).
$$
故矩阵 $(P(n-n'))_{n,n'\in H}$ 在行和范数距恒等阵为 $O(T^{o(1)}|H|/R)=o(1)$。对给定 v，解
$\sum_{n'\in H} P(n-n')b_{n'}=v(n)$ 于 H 上。令
$$
 Ev(n)=v(n)-\sum_{n'\in H}b_{n'}P(n-n').
$$
则 $Ev|_H=0$，且
$$
 \|E-1\|_{s\to s,\ d\le U}\ll |H|(U/R)^{2-s}
$$
仍有幂次节省。其余证明不变。特别地，若一个多项式有界的主弧乘子对这样的 W 给出固定幂量级的正积分，必在超过上述阈值个非零整数差上有正实部 Fourier 系数。该基数结论是关于实像内的整数差，实际原格的可达性另需论证。
