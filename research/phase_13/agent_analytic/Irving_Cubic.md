# 三次范数族的真相位估计和近平方计数

本页独立于 [六次族](Irving_Phase.md)，只用 [Irving_AP.md](Irving_AP.md) 已列的 Heath-Brown 一维下界筛和标准指数和估计。本页的族同时有参数 $m$ 和自变量 $t$。先在 $m$ 方向控制小分母的例外，再在 $t$ 方向估计实际小数部分。所有量均取整数，另有说明除外。

## 1. 结论

写 $\delta=1/321,\ \omega=(1+2\delta)/3,\ \mathcal E=\omega+1/5-2\delta=0.5291796\ldots$。令 $M$ 为 $120$ 的倍数，$M\le X^{1/10000}$，可随 $X$ 变动。对一切充分大的 $X$，至少有
$$
 \gg \frac{X^{\mathcal E-.001}}{M^5(\log X)^3}
 \tag{1}
$$
个不同的 $X<n<2X$，每个都有 $u>0,y>0$ 满足
$$
 \begin{gathered}
 u\mid n^3+2,\quad X^{1+\delta}<u<X^{1+2\delta},\quad
 P^-(u)\ge X^\delta,\qquad
 \exists\ \text{素数 } k\mid u,\ X^{3\delta}<k\le X^{4\delta},\\
 n\equiv0,\quad u\equiv y\equiv1\pmod M,\qquad
 \Delta=\frac{n^3+2}{u}-u,\qquad
 |\sqrt\Delta-y|\le X^{-.001}.
 \end{gathered}
 \tag{2}
$$
可以把式末的差限于 $(X^{-.001}/4,X^{-.001}/2)$，或负的对应区间，计数下界相同。这是未缩放平方根的检验。证明也给出有符号和的上界，见 §5。固定任意有限素数集，可使 $\Delta$ 在这些地方均为单位平方，且 $20\mid n$。也可覆盖全部 $p\le c_*\log X$，取 $0<c_*<1/10000$ 即可。最后一节另给较薄子族的更高精度估计。

## 2. 代数恒等式和模条件

令 $\theta=\sqrt[3]2,\ A=X^\omega,\ B=X^{.1},\ Y=X^{.3-2\delta}$。取
$$
 3B<b<4B,\quad B<c<1.1B,\quad (b,c)=1,\qquad
 b\equiv1,\ c\equiv0\pmod M .
$$
这样的 $(b,c)$ 有 $\gg B^2/M^2$ 对。用 Möbius 反演即可，主项为盒面积除以 $M^2$ 再乘 $\prod_{p\nmid M}(1-p^{-2})$，误差 $O(B\log B)$。置
$$
 \begin{aligned}
 d&=b^3-2c^3\asymp X^{.3},&
 u&=N(t+b\theta+c\theta^2)=t^3-6bct+2b^3+4c^3,\\
 P&=ct^2+b^2t-4bc^2,& n&=(m u+P)/d.
 \end{aligned}
 \tag{3}
$$
有 $(6bcM,d)=1$。限制
$$
 .80 A<t<.81 A,\qquad
 \frac52 d X^{-2\delta}<m<3dX^{-2\delta}.
\tag{4}
$$
这里 $m$ 区间长 $\asymp Y$。令 $R=b^2/c\bmod d$。由 $R^2=2bc\bmod d$，有
$$
 u\equiv(t-R)^2(t+2R),\qquad P\equiv c(t-R)(t+2R)\pmod d .
$$
故只需
$$
 (m(3mR-c),d)=1,\qquad t\equiv R-c/m\pmod d
\tag{5}
$$
就有 $(u,d)=1,\ n\in\mathbf Z$。又要求 $m\equiv1,\ t\equiv-1\bmod M$，从而 $u\equiv1,\ n\equiv0\bmod M$。每个 $p\mid d$ 在 (5) 中恰删掉两个不同的 $m$ 类，故允许的 $m$ 个数 $H$ 满足
$$
 H\gg \frac Y M\prod_{p\mid d}(1-2/p)
       \gg\frac{Y}{M(\log X)^2}.
\tag{6}
$$
第一步用容斥，取整误差为 $O(3^{\#\{p:p\mid d\}})=X^{o(1)}$，第二步由素数 Mertens 乘积。

令 $\alpha=t+b\theta+c\theta^2,\ J=(\alpha),\ z=b\theta+c\theta^2$。关系
$d\theta=b^2z-c(z^2-4bc)$ 在模 $J$ 化为 $d\theta\equiv-P$。因 $(d,u)=1$，有 $J\mid(n+\theta)$，故 $u\mid n^3+2$。从 (4) 可知
$$
 u\sim t^3,\qquad n\sim (m/d)u,\qquad
 X<n<2X,\qquad X^{1+\delta}<u<X^{1+2\delta}.
$$
这里 $.80^3\cdot 2.5>1$ 且 $.81^3\cdot3<2$。

## 3. 素理想与实展开

让 $k$ 遍历 (2) 的素数区间内不整除 $d$、且 $T^3\equiv2\bmod k$ 有根的素数。按 [Heath-Brown §6 式 (6.3)](https://ora.ox.ac.uk/objects/uuid%3A141ff1ff-9698-4f09-a74c-8cdeb78df8ce/files/mc4c1fec12cd34ddb7ec70272d6cc0fed#page=22) 的素理想估计，有 $\sum_k1/k\gg1$，删去的 $p\mid d$ 的倒数和在这个区间为 $o(1)$。对每个 $k$ 选定一根 $\vartheta$，取 $t\equiv-b\vartheta-c\vartheta^2\bmod k$，即 $k\mid u$。与 (5) 及模 $M$ 条件合并得到一条模 $dMk$ 的级数。

设 $p<X^\delta,\ p\nmid dM$。令 $\rho(p)$ 是模 $p$ 的 $u(t)=0$ 的根数，则
$$
 \rho(p)\le g(p)=\#\{\vartheta\bmod p:\vartheta^3=2\}.
\tag{7}
$$
因为若 $u(t)=0$，则某有限扩域中有 $t+b\vartheta+c\vartheta^2=0,\ \vartheta^3=2$。用 (3) 后的恒等式得到 $\vartheta=-P/d\in\mathbf F_p$。每个根 $\vartheta$ 至多给一个 $t$。在 $p\mid dM$ 处设 $\rho(p)=0$，相应的互素条件已保证。把 $\rho$ 乘性延拓到无平方因子的数。

实相位在本盒内具有一致展开
$$
 \sqrt\Delta
  =\left(\frac md\right)^{3/2}u
    +\frac{3\sqrt m}{2d^{3/2}}P
    -\frac12\left(\frac dm\right)^{3/2}
    +O(X^{-.06}).
 \tag{8}
$$
事实上令 $a=m/d\asymp X^{-2\delta},\ b_*=P/d\ll X^{2\omega-.2}$，则
$\Delta=a^3u^2(1+b_*/(au))^3-u+2/u$。除列出项外的误差
$$
 \ll a^{-1/2} b_*^2/u+a^{-9/2}/u+a^{-3/2}/u^2
 \ll X^{\delta+\omega-.4}+X^{-1+7\delta}\ll X^{-.06}.
$$
交叉项由平方项控制。

## 4. 三次首项的有理逼近

固定 $b,c,k$ 和无平方因子的 $\ell\le X^{3\delta},\ (\ell,dM)=1$。将 $t$ 限于模 $dMk\ell$ 的一条级数，记步长 $L=dMk\ell$，实长度
$$
 J_0=.01A/L\gg X^{\omega-.3-7\delta-.0001}> X^{.013}.
\tag{9}
$$
实际项数是 $J_0+O(1)$。对任意固定 $1\le |h|\le X^{.002}$，把 $t=t_0+Lj$ 代入 (8) 的主项，乘 $h/M$，关于 $j$ 的三次首项系数为
$$
 \alpha_m=h(md)^{3/2}M^2(k\ell)^3 .
$$
这里 $t_0$ 可任意依赖 $m$，不影响首项系数。

**断言。** 在 (4) 的全部整数 $m$ 中（暂不筛 (5) 和模 $M$），除 $O(Y X^{-.004})$ 个以外，存在 $(a_q,q)=1$ 满足
$$
 X^{.006}< q\le X^{.026},\qquad |\alpha_m-a_q/q|<q^{-2}.
\tag{10}
$$
同样断言适用于直接对 $h\sqrt\Delta$ 求和，只需将 $\alpha_m$ 中 $M^2$ 换成 $M^3$。

证明。Dirichlet 逼近给出分母至多 $\lfloor X^{.026}\rfloor$ 的既约近似，且 $\|q\alpha_m\|\ll X^{-.026}$。只须控制 $q\le X^{.006}$ 发生这一小数部分事件的 $m$。对 $1\le j\le X^{.010}$，考虑 $f(x)=j q\alpha_x$。四阶导数在 (4) 上符号不变，大小在常数倍内，且
$$
 X^{-.285}\le |f^{(4)}(x)|\le X^{-.200}.
$$
下界用 $d^{3/2}Y^{-5/2}\asymp X^{-.3+5\delta}$，上界指数至多
$-.3+5\delta+.010+.006+.002+.0003+21\delta<-.200$。

两次 van der Corput 差分，均取步长上限 $H_0=\lfloor X^{.045}\rfloor$。对任意 $1\le r,s\le H_0$，二阶差分 $f(x+r+s)-f(x+r)-f(x+s)+f(x)$ 的二阶导绝对值为原四阶导在矩形内的积分，故仍在常数倍内，大小 $\lambda$ 满足 $X^{-.285}\ll\lambda\ll X^{-.11}$。二阶导数估计给出其指数和
$$
 \ll Y\sqrt\lambda+\lambda^{-1/2}\ll YX^{-.055}.
$$
这里该标准估计也可直接看出。把一阶导数离整数 $<\sqrt\lambda$ 的区间平凡计数，至多 $O((Y\lambda+1)(1+\lambda^{-1/2}))$ 项。余下分成 $O(Y\lambda+1)$ 个导数单调且远离整数的区间，各用一阶导估计 $O(\lambda^{-1/2})$。后一估计对相邻指数项之差用分部求和即可。差分两次回代，得
$$
 \frac1Y\left|\sum_{m\ \text{满足 (4)}}e(jq\alpha_m)\right|
 \ll (H_0^{-1}+X^{-.055})^{1/4}\ll X^{-.01125}.
$$
令 $R_0=\lfloor X^{.010}\rfloor$，以
$R_0^{-2}|\sum_{j=1}^{R_0}e(jq\alpha_m)|^2$
主控 $\|q\alpha_m\|\ll X^{-.026}$ 的指标（乘绝对常数即可）。该核常数项 $1/R_0$，其余系数绝对和至多 1。因而每个 $q$ 的例外至多 $O(YX^{-.010})$，对小分母求和即证断言。

## 5. 有符号和及受限平方根

在 (10) 成立时，[Lê 与 Spencer, Lemma 3 的 Weyl 不等式](https://www.math.ksu.edu/~cvs/le_spencer-intersective.pdf#page=7) 对三次多项式给出上界
$$
 \ll_\varepsilon J_0^{1+\varepsilon}
  (q^{-1}+J_0^{-1}+qJ_0^{-3})^{1/4}
 \ll J_0 X^{-.0014}.
$$
(8) 替换对每项只损失 $O(X^{-.058})$。其余 $m$ 用平凡界。由 (6) 及例外数的估计，得到
$$
 \sum_{m\ \text{允许}}
 \left|\sum_{\substack{t\ \text{满足 (4)}\\t\equiv t_0(m)\bmod L}}
 e(h\sqrt\Delta/M)\right|\ll H J_0 X^{-.0014}.
\tag{11}
$$
该式只在使 $n$ 整的级数上应用。即使去掉相位中的 $1/M$ 也成立。实际上上述证明在所有级数上都成立，若 $n$ 不整，则把 $n,\Delta$ 按相同公式视为实数。这里没有取 $\Delta$ 模某个有限素数来替换实相位。

取不恒零的光滑 $0\le w\le1$，支于 $(-1,1)$ 或 §1 中的更小区间（以 $X^{-.001}$ 归一化后）。设
$$
 W(t,m)=\sum_{y\equiv1\bmod M}w(X^{.001}(\sqrt\Delta-y)),
 \qquad \beta=X^{-.001}/M\ge X^{-.0011}.
$$
每个 $t,m$ 至多一个 $y$ 有贡献。在 $(\sqrt\Delta-1)/M$ 上按周期 1 展开，Fourier 系数为 $\beta\widehat w(h\beta)$。其绝对和 $O_w(1)$，$|h|>X^{.002}$ 的尾部任意幂小。

令 $S_\ell$ 为所有允许的 $m$ 及 §3 已确定的模 $dMk$ 级数中的 $t$ 的 $W(t,m)$ 之和，另要求 $\ell\mid u(t)$。CRT 及 (11) 给出
$$
 S_\ell=\frac{.01 A H}{dMk}
    \frac{\rho(\ell)}{\ell}\left(\beta\widehat w(0)+O_w(X^{-.0014})\right).
\tag{12}
$$
事实上对每个 $m$ 有 $\rho(\ell)$ 条级数，按 $\ell$ 的根逐条使用 (11)。若 $(\ell,dM)>1$，则两边同为零。这里零频的 $O(1)$ 取整误差已由 (9) 吸收。

## 6. 下界筛与重数

用 [Heath-Brown §2 式 (2.7)–(2.8)](https://ora.ox.ac.uk/objects/uuid%3A141ff1ff-9698-4f09-a74c-8cdeb78df8ce/files/mc4c1fec12cd34ddb7ec70272d6cc0fed#page=7) 的一维下界 Rosser 权，筛去 $u$ 的 $p<X^\delta$ 因子，水平 $X^{3\delta}$。由 (7)，维度上界条件逐项弱于 Heath-Brown §6 已验证的 $g(p)$ 情形。因此在 (12) 中主项筛去后保留至少常数乘
$$
 \frac{A H}{dMk}\ \frac{\beta}{\log X}.
$$
误差之和至多常数乘
$$
 \frac{A H}{dMk} X^{-.0014}
 \prod_{p<X^\delta}(1+\rho(p)/p)
 \ll \frac{A H}{dMk}X^{-.0014}\log X.
$$
它小于主项的任意固定正比例。筛权有逐点下界性质且 $W\ge0$，因此该下界可以用于未加权计数。再对 $k$ 求和，用 (6) 及 $(b,c)$ 对数，得
$$
 \gg \frac{B^2}{M^2}\cdot \frac{Y}{M(\log X)^2}
       \cdot\frac{A}{X^{.3}M}
       \cdot\frac{X^{-.001}}{M\log X},
$$
即 (1) 的下界。

最后，$1<\alpha/u^{1/3}<1+\theta+\theta^2$，因为在该盒上 $\alpha=t+\Theta(B),\ u^{1/3}=t+O(B^2/t)$。故每个理想 $J$ 只有一个这样的生成元，参见 Heath-Brown (2.13)。固定 $n$，由 $J\mid(n+\theta)$ 和粗度，可能的 $J$ 至多 $2^{963}$ 个，每个 $k$ 的选择总数至多 321。由 $n,J$ 及生成元唯一确定 $m=(dn-P)/u$。所以按不同的 $n$ 计数只损失绝对常数。

## 7. 较薄子族的高精度估计

可以用更简单的族把 $X^{-.001}$ 改成 $X^{-1/16}$，代价是把下界 (1) 换为
$$
 \gg\frac{X^{\omega-1/16}}{M^3\log X}.
\tag{13}
$$
此处允许 $120\mid M,\ M\le X^{.005}$。独立取参数
$$
 X^{2\delta}/4<b\le X^{2\delta}/2,\quad b\equiv0\bmod M,\quad
 b\text{ 非平方},\qquad
 t=bs+1,\quad s\equiv0\bmod M,\quad
 5X/4<t^3/b<3X/2,
$$
设
$$
 u=t^3-2b^3,\qquad n=(u-t)/b=b^2s^3+3bs^2+2s-2b^2.
$$
有 $n\equiv0,\ u\equiv1\bmod M,\ (b,u)=1$。直接立方给出
$$
 b^3\Delta=u^2-3ut+3t^2-1-b^3u,\qquad
 \sqrt\Delta=\frac{u-3t/2-b^3/2}{b^{3/2}}+O(X^{-.33}),
$$
所以 $u\mid n^3+2$ 且满足 (2) 的尺度。误差来自恒等式
$4b^3\Delta-(2u-3t-b^3)^2=3t^2-6b^3t-b^6-4$，因 $b^3=o(t)$。若被略掉的 $b$ 是平方，则 $2u-3t-b^3\equiv-t\equiv-1\bmod b$，主项距整数至少 $1/(2b^{3/2})$，大于误差。这种 $b$ 不能给真点。

同 §3 选 $k$，此处 $k>b$，令 $t\equiv b\vartheta\bmod k$ 即固定 $s\bmod k$。仍有 (7)，因为对 $p\nmid b$，只要 $t/b$ 是立方根，$p\mid b$ 时 $u\equiv1$。对 $\ell\le X^{3\delta}$，在任一模 $Mk\ell$ 的 $s$ 级数上，长度
$J_1\asymp X^{\omega-2\delta}/(Mk\ell)\gg X^{.302}$。
取 $1\le |h|\le X^{.08}$。相位 $h\sqrt\Delta/M$ 的三次首项系数为
$$
 \alpha_*=h b^{3/2} M^2(k\ell)^3.
$$
即使相位去掉 $1/M$ 后把 $M^2$ 换成 $M^3$，仍有 $|\alpha_*|\ll X^{.170}$。因 $b$ 非平方，$\alpha_*$ 为无理数但 $\alpha_*^2$ 为整数。取 Dirichlet 既约逼近 $a/q$，$q\le X^{.54},\ |q\alpha_*-a|\ll X^{-.54}$，有
$1\le|q^2\alpha_*^2-a^2|\ll q X^{.170-.54}$。
所以 $q\gg X^{.370}$。三次 Weyl 界给出
$$
 \left|\sum_s e(h\sqrt\Delta/M)\right|
 \ll J_1 X^{-.074}.
$$
相位替换误差 $O(X^{-.25})$ 已吸收。以
$\beta=X^{-1/16}/M\ge X^{-.0675}$
替换 §5 的参数，重复 (12) 和 §6 的下界筛。对 $b$ 有 $\gg X^{2\delta}/M$ 种选择。确实，区间中 $M$ 的倍数有 $\asymp X^{2\delta}/M$ 个。若 $M\mid r^2$，则 $\prod_{p^e\parallel M}p^{\lceil e/2\rceil}\mid r$，后一个除数至少 $\sqrt M$，所以平方数至多 $O(1+\sqrt{X^{2\delta}/M})$ 个。$s$ 的原区间长 $\asymp X^{\omega-2\delta}$，合计得到 (13)。对固定 $n,u$，有 $b=\lfloor u/n\rfloor$，因为 $u=bn+t,\ 0<t<n$。随后 $t,s$ 唯一，重数界照旧。

## 8. 解释范围

两支族上 $\sqrt\Delta\asymp X^{1-\delta}$。在 (1) 中，$\Delta-y^2$ 虽为 $M$ 的倍数，但所得绝对值上界只有 $O(X^{1-\delta-.001})$。式 (13) 也只有 $O(X^{1-\delta-1/16})$。要靠整数间距强制真点，还须把绝对值压至 $<M$。这两支族都能在给定的窄区间中产生明确的非平方，因此这些下界本身并不含真点结论。它们也只刻画经过参数化选择的较薄子族；[正比例族](Irving_AP.md) 的真平方根相位仍缺少相应估计。

## 9. 任意固定内部指数，包括无理指数

为与 [XIII.24 的固定指数检验](../Rough_Square_Test.md) 对接，可取任意固定
$1+\delta<\vartheta<1+2\delta$，并令 $\lambda=\vartheta-1,\ \omega=\vartheta/3$。将两支族的目标区间改为
$$
 X^\vartheta<u<2 X^\vartheta .
$$
此时 (1) 中的 $\mathcal E$ 改为 $\omega+1/5-\lambda$，(13) 中用新的 $\omega$，所有误差尺度不变。式 (13) 的薄族另要求 $M\le\min(X^{.005},X^{\lambda-\varepsilon_0})$，其中 $0<\varepsilon_0<\lambda$ 固定。逐项改动如下。

1. 对 §2 改取 $Y=X^{.3-\lambda},\ 1.01A<t<1.02A,\ 1.2dX^{-\lambda}<m<1.3dX^{-\lambda}$。因此 $u\sim t^3$，且 $1.2(1.01)^3>1,\ 1.3(1.02)^3<2$。式 (8) 的首个余项指数为 $\lambda/2+\omega-.4<-.06$，其余更小。
2. (9) 改为 $J_0>X^{.012}$，仍有 $q J_0^{-3}<X^{-.010}$。四阶导数的基准指数为 $-.3+5\lambda/2$，故其下界改为 $X^{-.293}$，上界不变。二阶导数法的较小项变为 $O(X^{.1465}/Y)$，仍为 $o(X^{-.055})$。之后 §5、§6 原样成立。
3. §7 改为 $.82 X^\lambda<b<X^\lambda$。由新增限制，$X^\lambda/M\ge X^{\varepsilon_0}$。按 §7 的同一论证，平方数只占 $O(\sqrt{M/X^\lambda})$ 的比例，可取 $\gg X^\lambda/M$ 个非平方倍数。由 $5X/4<t^3/b<3X/2$ 及 $u=t^3-2b^3$ 得所需区间。因 $\omega-\lambda$ 关于 $\lambda$ 递减，$J_1$ 下界仍成立。$b^{3/2}$ 上界不变，实相位余项仍为 $O(X^{-.33})$。

特别地 $\vartheta=1+\sqrt2/321$ 时，两支族都能在给定的无理指数区域中直接给出 (2) 或 (13) 的近平方数量。若在此区域产生无界真命中，才可用无理指数的单项式分离推出 Zariski 稠密。
