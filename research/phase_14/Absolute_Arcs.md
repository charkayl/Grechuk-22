# 固定水平补弧上的绝对质量与逐素分子抵消

采用 [XIII.5](../phase_13/Fixed_Target_Counting.md) 的原格。令 $X=T^4,\ Y=T^3,\ Z=T^6,\ F(x,y,z)=x^3+z^2+y^2z$，$e(t)=\exp(2\pi i t)$，
$$
 S_T(\alpha)=\sum_{x,y,z\in\mathbf Z}W(x/X,y/Y,z/Z)e(\alpha(F(x,y,z)-2)).
$$
以下对**每个固定非零、非负、光滑紧支实权** $W\in C_c^\infty(\mathbf R^3)$ 成立，不要求 y 单侧或避开临界点。取
$$
 \mathfrak M(Q)=\bigcup_{q\le Q,(a,q)=1}
 \{\|\alpha-a/q\|\le Q/(qT^{12})\},\qquad
 \mathfrak m(Q)=(\mathbf R/\mathbf Z)\setminus\mathfrak M(Q).
$$

## 1. 无条件命题

存在常数 $C>1,\ 0<c<1,\ t_0>0$，只依赖 W。对所有充分大的 T，所有 $CY\le P,\ 2P\le cX$，设
$$
 \mathcal E(P)=\bigcup_{\substack{P\le p\le 2P\\p\ {\rm prime},\ p\equiv7\bmod12}}
 \bigcup_{a=1}^{p-1}
 \{\|\alpha-a/p\|\le t_0/T^{12}\}.
$$
则
$$
 \boxed{\displaystyle
 \int_{\mathcal E(P)}|S_T(\alpha)|\,d\alpha
 \asymp_W\frac{P}{T^{1/2}\log P},
 \qquad
 \sum_p\int_{-t_0}^{t_0}
 \left|\sum_{a=1}^{p-1}S_T(a/p+t/T^{12})\right|\frac{dt}{T^{12}}
 \ll_W \frac{P}{T^2\log P}.}                                    \tag{1}
$$
后式 p 取同一组。前后相差至少 $T^{3/2}$ 倍，实际抵消发生在**把同一素分母的所有分子相加**这一步。特别地，对所有 $1\le Q\le cX/4$，
$$
 \boxed{\displaystyle\int_{\mathfrak m(Q)} |S_T(\alpha)|\,d\alpha
 \gg_W T^{7/2}/\log T.}                                         \tag{2}
$$
这涵盖 $Q=T^3(\log T)^\tau$ 的任意固定 $\tau\ge0$，不限于历史主弧渐近成立的参数。若只取与该 Q 同阶但更大的 $P=C'Q,\ C'\ge\max(2,C)$ 固定，则 (1) 分别给
$\asymp T^{5/2}(\log T)^{\tau-1}$ 和 $\ll T(\log T)^{\tau-1}$。

不需关于三次 Gauss 和辐角的分布定理。证明把其平方展开为常数和两个三次特征，用扭二阶矩吸收。再用光滑射影四次曲面的平面截面控制短四次和的四阶矩，得到 (2) 中的额外幂次。

## 2. 四次相位的二阶矩和三次扭曲

写 $e_p(x)=e(x/p)$，变量中的分数表示在 $\mathbf F_p$ 内取逆。对固定紧支、各阶导数一致有界的一族光滑函数 V，令
$$
 B_a(V)=\sum_{y\in\mathbf Z}V(y/Y)e_p(-ay^4/4).
$$
以下 p 满足 $CY\le p\le cX,\ p\equiv7\bmod12$，取 C 大于 V 支集直径及离原点最大距离的固定倍数。定义
$$
 v_j=p^{-1}\sum_y V(y/Y)e_p(-jy),\quad |j|\le(p-1)/2,\qquad H=p/Y.
$$
Poisson 给每个固定 $N>1$
$$
 |v_j|\ll_N H^{-1}(1+|j|/H)^{-N},\quad \sum_j|v_j|\ll1.           \tag{3}
$$
这是 $Y/p$ 乘 $\widehat V(Y(j/p+\ell))$ 对整数 $\ell$ 的和。因而把 y 上整数和改成模 p 完整和时只需乘以这些系数。

由 $\gcd(4,p-1)=2$，$y^4=y'^4$ 模 p 当且仅当 $y'=\pm y$ 模 p。按 a 正交给
$$
 \sum_{a\ne0}|B_a(V)|^2\ll pY.
$$
若 $V=V_t$ 形如
$$
 V_t(v)=\int_{\mathbf R^2} W(u,v,w)e(tF(u,v,w))\,du\,dw,\qquad |t|\le t_0,     \tag{4}
$$
则还有 $\sum_{a\ne0}|B_a(V_t)|^2\gg_W pY$。事实上选 $t_0>0$ 小到支集上的指数相角都落在 $[-\pi/8,\pi/8]$。于是碰撞的每一对权乘积实部均非负，保留 y 对角已经有 $p\sum_y|V_t(y/Y)|^2\gg_W pY$，因为非零非负的 W 在某小开盒上有正下界。删掉 $a=0$ 损失 $O_W(Y^2)$，取 C 足够大即可。对于一般 V 的上界只需其上确界和上述支集，后面允许这些界带有衰减因子。

令 $\chi$ 为任一非平凡三次特征，零处取零。则
$$
 \left|\sum_{a\ne0}\chi(a)|B_a(V)|^2\right|\ll p^{3/2}.          \tag{5}
$$
这里及下文 V 的隐常数依赖已规定的支集和导数界。按 a 求 Gauss 和先取出模长 $\sqrt p$ 的因子，剩下 $\bar\chi(y^4-y'^4)$ 的加权双和（常数单位相位略去）。由 (3) 只需证对 $k,l\bmod p$ 有
$$
 \sum_{u,v\bmod p}\bar\chi(u^4-v^4)e_p(ku+lv)\ll p .
$$
$v=0$ 一行平凡界已够。其余令 $u=sv$，因 $\bar\chi^4=\bar\chi$，按 v 取 Gauss 和，再需
$$
 \sum_{s\bmod p} \bar\chi(s^4-1)\chi(ks+l)\ll\sqrt p .
$$
若 $k=l=0$ 左端为零。其余情况所涉有理函数 $(s^4-1)/(ks+l)$ 至少有三个不同简单零点，故几何上不是立方，消去公因子带来的例外至多一点。具体地，取三个不同立方陪集的常数 d，对 $z^3=d(s^4-1)/(ks+l)$ 各取光滑射影正规化。它们几何整，至多六个分支点，驯 Riemann–Hurwitz 给属至多四。由 [Hasse–Weil 界](https://math.mit.edu/~poonen/papers/Qpoints.pdf#page=220)，每条曲线点数 $p+1+O(\sqrt p)$，去掉零极点及无穷纤维只损失 $O(1)$。按三次特征加权合并这三式即得所需估计，从而 (5) 成立。

## 3. 去掉零频后的四阶矩

在上述 p 的整个范围内有
$$
                    \sum_{a\ne0}|B_a(V)|^4\ll pY^2 .             \tag{6}
$$
这里不能把 $a=0$ 加回，因为其单项最大有 $Y^4$ 的量级。

**完整四次相关和。** 置
$D(\mathbf z)=z_1^4+z_2^4-z_3^4-z_4^4$，
$\mathcal X:D=0\subset\mathbf P^3_{\mathbf F_p}$。由梯度可知光滑。定义
$$
 R(\mathbf h)=\sum_{a\ne0}\sum_{\mathbf z\in\mathbf F_p^4}
 e_p(aD(\mathbf z)+\mathbf h\cdot\mathbf z).
$$
有 $R(\mathbf0)=O(p^3)$，因为每个一维无扭四次和模长为 $\sqrt p$，这里四次幂的非零原像数与平方相同。正交性给
$R(\mathbf0)=p(1+(p-1)\#\mathcal X(\mathbf F_p))-p^4$，所以
$\#\mathcal X(\mathbf F_p)=p^2+p+1+O(p)$。
对 $\mathbf h\ne0$，记 $\mathcal X_{\mathbf h}$ 为平面 $\mathbf h\cdot\mathbf z=0$ 的截面。正交性后在锥面上按射影点及非零缩放合并，得
$$
 R(\mathbf h)=p\{1-\#\mathcal X(\mathbf F_p)+p\#\mathcal X_{\mathbf h}(\mathbf F_p)\}. \tag{7}
$$
若截面几何整，四次平面曲线的光滑射影正规化属至多三，Hasse–Weil 给 $\#\mathcal X_{\mathbf h}(\mathbf F_p)=p+1+O(\sqrt p)$。即便截面奇异也成立，因其奇点至多 12 个，由与非零偏导的 Bézout 即得，每个奇点至多四支，故换正规化只需 $O(1)$。于是 $|R(\mathbf h)|\ll p^{5/2}$。其他截面一律有 $|R|\ll p^3$，由平面上非零四次式至多 $O(p)$ 个射影零点即可。没有整个平面包含在光滑四次曲面内。

**坏平面的几何形状。** 所有几何非整截面都含几何直线或几何不可约二次曲线，因为平面四次式分解或有重因子时，最小因子次数至多二。对本固定方程，在所有充分大 p 上，这些直线与不可约二次曲线的总数有绝对上界。给出该统一性的论证，避免直接移用复数域的数值分类。

在特征零代数闭域，任一直线或光滑平面二次曲线 C 均为 $\mathbf P^1$。四次曲面的典范类为零，故由伴随公式 $C^2=-2$，法丛 $\mathcal O_C(C)$ 没有非零整体截面。因此这些曲线没有非零的一阶嵌入变形。具体地，在曲面上局部写 C 为方程 g，置换为 $g+\epsilon h,\ \epsilon^2=0$，各片上 $h\bmod g$ 按法丛的过渡函数粘合。若该截面为零，方程只变了可逆因子。直线用 Grassmannian 的有限个仿射图参数化，光滑平面二次曲线用平面和非奇异二次式的系数在各自射影图参数化。其在四次曲面内的条件都是有限型代数条件。前者是限制四次式为零，后者可引入另一个唯一的二次式，要求两式之积等于限制四次式，已选二次式的一个系数归一为一。参数的一阶变化若使嵌入曲线不变，本身必平凡。直线由一次理想确定，二次曲线的张成平面由唯一一次关系确定，平面内的二次关系又确定归一化后的二次式。这几种关系对对偶数环上的固定曲线仍然成立。因此参数空间在特征零各几何闭点的切空间为零，有限型保证只有有限点。

以上有限个图可在 $\mathbf Z[1/2]$ 上定义，非零条件用倒元变量表达。每一图的坐标代数张量 $\mathbf Q$ 后有限维，故各生成元满足有理首一多项式。局部化掉一个固定非零整数使这些有限个关系同时在基环上成立，代数成为有限模，故各几何纤维点数有一致上界。若某图的有理纤维空，同样可在局部化后使它为空。这足以处理充分大素数，无须知道任何特征下曲线数的最优上界。

因此坏的非零 $\mathbf h$ 属于有界多个至多二维线性子空间的并，因为包含一条固定直线的平面系数空间是二维，包含一条不可约二次曲线的仅一维。若相关子空间只在代数闭包上定义，其 $\mathbf F_p$ 点仍在至多二维的 $\mathbf F_p$ 子空间内。把 $\mathbf h=\mathbf0$ 也并入例外。

**返回加权四矩。** 展开四个 y 的权，按 (3) 对模 p 完整和求和，频率符号和共轭不影响绝对值，a 乘以 $-1/4$ 只是置换。一般 $\mathbf h$ 的贡献绝对值总和 $O(p^{5/2})$。每个例外线性子空间上选至多两个坐标使投影单射，按这些坐标用 (3) 的一范数，其余至少两坐标各用上确界 $O(H^{-1})$。故例外总贡献至多 $O(p^3/H^2)=O(pY^2)$。最后 $p^{5/2}\le pY^2$ 等价于 $p^{3/2}\le Y^2$，由 $p\le T^4$ 成立，证得 (6)。

## 4. 两个 Poisson 方向与一阶绝对矩

定义
$$
 C_p(a,m)=\sum_{x\bmod p}e_p(ax^3+mx),\quad
 G_p(a)=\sum_{z\bmod p}e_p(az^2),\qquad
 V_{m,k;t}(v)=\int W(u,v,w)e(tF(u,v,w)-mXu/p-kZw/p)\,du\,dw .
$$
对 $a\ne0$，有 $|G_p(a)|=\sqrt p,\ |C_p(a,m)|\ll\sqrt p$。后者可用 [Lei Fu, Corollary 0.2](https://arxiv.org/pdf/math/0607164#page=5) 一维情形，非原点面仅三次项，环面偏导非零，再补回零点。任意阶 v 导数满足
$$
 \|\partial_v^j V_{m,k;t}\|_\infty\ll_{j,N,W}
 (1+|m|X/p)^{-N}(1+|k|Z/p)^{-N},\qquad |t|\le t_0.               \tag{8}
$$
按 x、z 两方向模 p 作 Poisson，再配方 z，得到
$$
\begin{aligned}
 S_T(a/p+t/T^{12})={}&
 e(-2t/T^{12})e_p(-2a)\frac{XZ}{p^2} G_p(a)
 \sum_{m,k\in\mathbf Z} C_p(a,m)e_p(-k^2/(4a))\\
 &\qquad\qquad\quad\cdot
 \sum_y V_{m,k;t}(y/Y)e_p(-ay^4/4-ky^2/2).
\end{aligned}                                                    \tag{9}
$$
因 $Z/p\gg T^2$，全部 $k\ne0$ 甚至逐 a 是 $O_{L,W}(T^{-L})$，L 可任意固定。此处 $X/p$ 可能只有一个固定大常数，故 $m\ne0$ 不能照此省略。

**零项。** 令 $V=V_{0,0;t}$，即 (4)。写 $C_a=C_p(a,0)$，它是
$\bar\chi(a)\tau(\chi)+\chi(a)\tau(\bar\chi)$，由三次原像数及 Gauss 和得出。因此 $|C_a|^2$ 是常数 $2p$ 加三次特征和其共轭各一项，两个系数模长均为 p。由 (5) 得
$$
 \sum_{a\ne0}|C_a B_a(V)|^2
 =2p\sum_{a\ne0}|B_a(V)|^2+O_W(p^{5/2})
 \asymp_W p^2Y,                                                  \tag{10}
$$
因为 $\sqrt p/Y\ll T^{-1}$。由 (6)，
$\sum_{a\ne0}|C_a B_a(V)|^4\ll_W p^3Y^2$。
对非负数列 $s_a$，Hölder 给
$(\sum s_a^2)^{3/2}\le(\sum s_a)(\sum s_a^4)^{1/2}$。
用 (10) 及四矩界得一阶绝对矩下界，上界用 Cauchy，合并为
$$
                    \sum_{a\ne0}|C_a B_a(V)|\asymp_W p^{3/2}\sqrt Y.
$$
故 (9) 的 $m=k=0$ 部分对 a 取一阶绝对矩后为 $\asymp_W XZ\sqrt Y$，其下界常数与小参数 c 无关，只需 $c\le1$。

**非零 x 频。** 对每个 $m\ne0,\ k=0$，由 (8)、第 2 节二矩上界和 Cauchy，
$$
 \sum_{a\ne0}|B_a(V_{m,0;t})|
 \ll_{N,W}p\sqrt Y(1+|m|X/p)^{-N}.
$$
因此这些项在 (9) 的一阶绝对矩总成本至多
$O_{N,W}(XZ\sqrt Y\,c^N)$，取固定 $N=3$ 再取 c 足够小，使它至多为零项下界的四分之一。加上 k 尾部得到
$$
 \sum_{a=1}^{p-1}|S_T(a/p+t/T^{12})|\asymp_W XZ\sqrt Y
                         = T^{23/2}\cdot\Theta_W(1),               \tag{11}
$$
对全部所取 t、p 一致。这里 $\Theta_W(1)$ 只表示两个正的常数界。

## 5. 仅合并同一 p 的分子

对 (9) 的 $k=0$，保留全部 m。对 $a\ne0$ 写 $G_p(a)=\phi(a)\tau(\phi)$，其中 $\phi$ 为二次特征，$\phi(0)=0$。按 a 求和得到
$$
 \sum_{a\ne0}G_p(a)e_p(a(x^3-y^4/4-2))
 =\tau(\phi)^2\phi(x^3-y^4/4-2).
$$
因此只需对任意 m、j 证明
$$
 \left|\sum_{x,y\bmod p}\phi(x^3-y^4/4-2)e_p(mx+jy)\right|\ll p . \tag{12}
$$
由 [Fu, Corollary 0.3](https://arxiv.org/pdf/math/0607164#page=6)，在 $x,y\ne0$ 上检验
$$
 mx+jy+w(x^3-y^4/4-2).
$$
Newton 多面体满维，因为 $(3,0,1),(0,4,1),(0,0,1)$ 线性无关，体积一致有界。对不含原点的任一面，取法向权 $(u,v,h)$ 且最大值 $M>0$。若含 x 的两项只出现一个，x 偏导在环面非零；y 同理。若两项都含 x，且均在该面，则 $u=3u+h=M$，所以 $h=-2M$。y 两项都在需要 $h=-3M$，不可能同时发生。仅一对都在且另一对都不在时，$-2w$ 也不在，w 偏导为单个非零项。两对均不在时只可能剩下 $-2w$。这些检查在 m 或 j 等于零时仍适用。假定 $p>3$ 即足够。再把坐标轴损失 $O(p)$ 补回得 (12)。

用 (3) 在 y 上补全，系数一范数因 (8) 至多 $O_W((1+|m|X/p)^{-3})$。在 (9) 合并分子后，Gauss 因子贡献 p，(12) 贡献 $O(p)$，均被 $p^{-2}$ 抵消。对 m 求和及吸收 k 尾得
$$
 \left|\sum_{a=1}^{p-1}S_T(a/p+t/T^{12})\right|\ll_W XZ=T^{10}.  \tag{13}
$$
这一步保留了常数 2，并非对所有右端取平均。

## 6. 弧的位置、量级和限制

$\mathcal E(P)$ 各弧中心间距至少 $1/(4P^2)$，故弧互不相交。固定模数 12 的素数定理给所取 p 的个数 $\asymp P/\log P$，也可用 [Shute, Theorem 5.6](https://www.cambridge.org/core/journals/journal-of-the-institute-of-mathematics-of-jussieu/article/polynomials-represented-by-norm-forms-via-the-beta-sieve/967CC74D681A1832C0AA219B4DF1A6CB) 的固定域 Chebotarev 应用于分圆域。将 (11)、(13) 对 t 积分，乘 $T^{-12}$ 并按 p 求和，即得 (1)。

取 $P=cX/2$，当 $Q\le cX/4$ 时，每个所取 p 都大于 Q。对 $q\le Q$ 的任一主弧，中心距至少 $1/(pq)$。两半径之和至多 $(t_0q+Q)/(qT^{12})$，且 $p(t_0q+Q)=O_W(T^8)<T^{12}$，故 $\mathcal E(P)\subset\mathfrak m(Q)$。这证明 (2)。同理 $P=C'Q$ 时也包含在补弧中。

在 XIII.5 的正实权主弧主项为 T 量级的情况下，(2) 表示补弧逐点绝对值至少超出它 $T^{5/2}/\log T$ 的因子。这个下界属于 $S_T$ 本身，已经合并 x、y、z 的全部频率，与把 Poisson 各项先取绝对值的障碍不同。对于 $P\asymp T^4$ 的这簇弧，(13) 后的上界仍达 $O(T^2/\log T)$；对于 $P\asymp T^3(\log T)^\tau,\ \tau<1$，同一做法已经是 $o(T)$。其他弧并未估计。既不能由绝对质量推出负抵消已经恰好发生，也不能由分子间的节省推出固定右端有无界真命中。

**自查要点。** (6) 只求 $a\ne0$；几何非整截面包括非约化者；所有几何估计允许丢掉固定有限个素数；(11) 在 $p\asymp cX$ 时按二矩吸收非零 x 频，没有误用 $O(T^{-L})$。本节以上只依赖列出的历史定义和外部通用定理。独立反审状态以阶段签核为准。

## 附录：对零水平的第二、三节独立反查

[Zero_Arcs.md](Zero_Arcs.md) 第二、三节通过。以下核定只把第一节的 B 分母部分和及其绝对值壳估计作为输入，不另作一次首节分类签核。

在 $p>3,\ p\equiv1\bmod3$ 处，取三次特征 $\chi$ 和二次特征 $\phi$。对每个非平凡三次特征项，x、z 完成后带来的 a 权为 $\lambda=\phi\bar\chi$，确有六阶，前系数为 $\tau(\chi)\tau(\phi)$。对 a 求和得到 $\tau(\lambda)\bar\lambda(-y^4/4)$，包括 $y=0$ 时为零。剩下的 y 特征 $\bar\lambda^4$ 为非平凡三次，故 h 为零模 p 时和为零，否则模长 $\sqrt p$。四个 Gauss 因子乘积模长 $p^2$，除以 $p^2$ 后每项至多一，两项合计至多二。$p\equiv2\bmod3$ 时 x 立方置换使和为零。

对恰出现一次的好素数组成的平方自由 m，$d_3=1*\chi_3$ 在分裂素数值二，在惰性素数值零，正好支配对应乘积。该卷积在所有素幂上非负，且 $\sum_{m\le B}d_3(m)\le B$ 可按外层常数序列逐项用 $\sum_{b\le N}\chi_3(b)\in\{0,1\}$ 证明。其余部分 n 的主要项为 $p^{k/6}$ 乘绝对常数，每个不同素数一次。$k\ge2$ 时乘 $p^{-k}$ 可绝对求和，2、3 的一次项单独处理，故 $\sum_n g(n)/n<\infty$。CRT 使频率乘逆元，逐素取上确界后对 n 卷积得 $\sum_{q\le Q}\sup_h|G_0(q,h)|\ll Q$。原稿 (3) 所需的 3 处递推在首层 $k=3$ 也成立，平移 3 的线性增量为 $9x^2$，其余增量为 27 的倍数。

Poisson 体积为 $T^{13}/q^3$，弧坐标微分为 $T^{-12}dt$，分子与三维剩余和的归一化给 $q^2G_0$，合成 $T/q$。对偶指数与 $I(t,hY_0/q)$ 的符号一致。x 或 z 对偶频非零时，$|\nu|\ge T^4/q$，$|t|/|\nu|\le T^{-\delta}$，最大坐标方向相位一阶导数一致远离零且至少为 $|\nu|$ 的常数倍。对支集上的高阶导数可用 $O_W(|t|)$，任意次分部积分确能保留任意幂节省。留四阶求和足以覆盖三维格，因 $Q\le T^{4-\delta}$ 其余一切求和只损失固定幂。所用弧两两不交由 $2Q^2<T^{12}$ 保证。

原稿支集紧含于 $X<0$，所以 $F_X$ 有正下界。可先把 $(X,Y,Z)$ 换为 $(F,Y,Z)$，把 W 乘雅可比后关于 Z 积掉，即得 $I(t,\xi)$ 是光滑紧支函数的二维 Fourier 变换。于是对 $N>2$
$$
 \sum_{h\ne0}\int_{\mathbf R}|I(t,hY_0/q)|\,dt
 \ll_N\sum_{h\ne0}(1+|h|Y_0/q)^{1-N}\ll_N q/Y_0 .
$$
由上一段均值可得总误差 $O(TQ/Y_0)$。零频的双向无穷积分正是原实密度，截尾按 $2^{-j-1}Q<q\le2^{-j}Q$ 的绝对值壳界乘 $O(2^{-2j})$ 后可求和。故第二、三节的归一化、求和次序与误差指数均未发现遗漏。
