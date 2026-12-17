# 在一支变动六次族上直接检验平方根小数部分

沿用 [Irving_AP.md](Irving_AP.md) 的 $\delta=1/321,\ v=(n^3+2)/u,\ \Delta=v-u$。本页着眼于未缩放的 $\sqrt\Delta$，构造的子族保留了粗度、尺度和指定素因子。它的规模远小于上一页的正比例族。

## 1. 结论

记
$$
 \omega=(1+2\delta)/6,\qquad \sigma=1/400.
$$
给定有限素数集，充分大的 $X$ 时，有
$$
 \gg X^{\omega-\sigma}/(\log X)^2
 \tag{1}
$$
个不同的整数 $X<n<2X,\ 20\mid n$，对每个都有正整数 $u,y$ 满足

* $u\mid n^3+2,\ X^{1+\delta}<u<X^{1+2\delta}$，$P^-(u)\ge X^\delta$，且 $u$ 有素因子 $k\in(X^{3\delta},X^{7\delta/2}]$。
* $\Delta$ 在给定各处是单位平方，$y$ 可取成预设的相容平方根类。
* $|\sqrt\Delta-y|\le X^{-\sigma}$。还可将差限制到 $(X^{-\sigma}/4,X^{-\sigma}/2)$ 或其负区间，数量级下界不变。

定量地，存在常数 $P_0\ge7$。取
$$
 8\prod_{3\le p\le P_0}p\ \mid M,\qquad 5^e\parallel M,\qquad M\le X^{1/2000}.
$$
允许 $M$ 随 $X$ 变动。可要求 $n\equiv0\bmod M,\ \Delta\equiv y^2\bmod M$，
$y\equiv1\bmod M/5^e,\ y\equiv2\bmod5$，下界 (1) 再除以 $M^3$。于是取 $M$ 含全部 $p\le c_*\log X$ 也可，只须固定 $0<c_*<1/2000$。

## 2. 多项式除法和实展开

取
$$
 D=X^{2\delta}/4,\quad D<d\le2D,\quad d\ \text{非平方},\qquad
 b=dt+1,\quad c=b^2-d,\quad
 B=2c^2-b,\quad u=4c^3-6bc+2b^3+1,\qquad n=(u-B)/d.
\tag{2}
$$
这是三次范数 $N(1+b\theta+c\theta^2)$ 的特殊化。$b,c,B,u\equiv1\bmod d$，故 $n$ 是整数，$(d,u)=1$。直接展开
$$
 B^3-2d^3=(2c^3-b^3)u,\quad B^2-cu=d(1-2bc).
$$
因此
$$
 u\mid n^3+2,\qquad
 d^3\Delta=u^2-3uB+3B^2-2c^3+b^3-d^3u.
$$
限制 $t$ 于
$$
 5X/4<4b^6/d<3X/2 .
\tag{3}
$$
该实区间长度 $T_d\asymp T=X^{\omega-2\delta}$，$b\asymp X^\omega$，$c\sim b^2,\ u\sim4b^6,\ n\sim4b^6/d$，所以 §1 的 $n,u$ 范围成立。由 (2) 得
$$
 \sqrt\Delta
  =\frac{P_d(t)}{d^{3/2}}+O(d^{3/2}/b^2),\qquad
 P_d(t)=u-\frac32 B+\frac38 c-\frac{d^3}2+\frac1{32}.
\tag{4}
$$
确实，先写
$d^{3/2}\sqrt\Delta=u\sqrt{(1-B/u)^3-d^3/u+2d^3/u^3}$。
展开至 $B^3/u^2$ 项得
$u-3B/2+3B^2/(8u)+B^3/(16u^2)-d^3/2+O(d^3/b^2)$，
再用 $B^2/u=c+O(d/b^3),\ B^3/u^2=1/2+O(b^{-3})$ 即得。首项系数为
$$
 [t^6]P_d(t)/d^{3/2}=4d^{9/2}.
$$
这里排除的平方 $d$ 本身不会产生真点。若 $d$ 是平方，$32P_d(t)$ 为奇数，故 $P_d(t)/d^{3/2}$ 距整数至少 $1/(32d^{3/2})$，一致大于 (4) 的误差。

## 3. 模类和大素因子

对 $M/5^e$ 取 $d\equiv0,\ 5t\equiv2$。这给出 $u\equiv1,\ n\equiv0$，因为把 (2) 当作 $d,t$ 的整系数多项式时 $n=5t-2+d\,G(d,t)$。模 5 则取 $d\equiv1,\ t\equiv4$，有 $b=0,\ c=-1,\ B=u=2,\ n=0$，$\Delta\equiv-1$。模 $5^e$ 令 $d$ 为 $1-4d^3-2d^2\equiv0$ 在 $1\bmod5$ 的提升，因该点导数 $-16$ 可逆。取 $t\equiv-1/d$，于是 $b=0,\ B=u=2d^2,\ n=0$ 在模 $5^e$ 仍成立。相应 $\Delta\equiv d^{-2}-2d^2$ 的平方根选取 $2\bmod5$ 的提升。这两组条件各自合并为一条模 $M$ 的级数。定 $y_*\bmod M$ 如 §1。

让 $k$ 遍历 §1 区间内 $T_0^3\equiv2\bmod k$ 有根的素数，每个 $k$ 只选一个根 $\vartheta$。由 [Heath-Brown §6 式 (6.3) 的素理想估计](https://ora.ox.ac.uk/objects/uuid%3A141ff1ff-9698-4f09-a74c-8cdeb78df8ce/files/mc4c1fec12cd34ddb7ec70272d6cc0fed#page=22)，这些 $k$ 的 $\sum1/k\gg1$，因为带根数权的和趋于 $\log(7/6)$，权至多 3。

对每个 $k$，只需
$$
 1+b\vartheta+(b^2-d)\vartheta^2\equiv0\bmod k
$$
即可保证 $k\mid u$，判别式为 $\vartheta^2(4d\vartheta^2-3)$。在指定的 $d\bmod M$ 中至少 $\gg D/M$ 个 $d$ 使后一个因子为非零平方。具体而言，沿级数对该线性式的 Legendre 符号求和，误差 $O(\sqrt k\log k)$。此界可由模 $k$ Fourier 展开直接得到，零频消失，每个非零频 Gauss 和的模为 $\sqrt k$，区间变换的绝对值之和为 $O(k\log k)$。由于 $7\delta/4<2\delta-1/2000$，该误差和剔除平方 $d$ 的 $O(\sqrt D)$ 都为 $o(D/M)$。每个留下的 $(d,k)$ 选一个根 $b\bmod k$，等价于固定 $t\bmod k$，因 $d<k$。至此 $t$ 被限定在模 $kM$ 的一条级数上。


## 4. 真平方根的有符号和

给定 §3 的一组 $(d,k)$。先对任意整数 $\ell\le X^{13\delta}$，在 $t$ 的任一模 $M k\ell$ 的级数上求和，仍限于 (3)。记项数为 $J$。有
$$
 J=T_d/(M k\ell)+O(1)\gg X^{\omega-(2+7/2+13)\delta-1/2000}
 >X^{.109}.
$$
对每个 $1\le |h|\le X^{.005}$，一致有
$$
 \left|\sum_t e\left(\frac{h\sqrt\Delta}{M}\right)\right|
       \ll J X^{-.0033}.
 \tag{5}
$$
证明如下。由 (4) 替换相位每项只损失
$O(X^{.005+3\delta-2\omega})$，可忽略。代入级数 $t=t_0+M k\ell j$，所得六次多项式的首项系数为
$$
 \alpha=4h d^{9/2} M^5(k\ell)^6,\qquad 0<|\alpha|\ll X^{.344}.
$$
$\alpha$ 是无理数且 $\alpha^2$ 为整数。Dirichlet 逼近取 $(a_0,q)=1,\ 1\le q\le X^{1/2}$，使 $|q\alpha-a_0|\ll X^{-1/2}$，且 $|\alpha-a_0/q|<q^{-2}$。从
$1\le|q^2\alpha^2-a_0^2|\ll q X^{.344-1/2}$
得 $q\gg X^{.156}$。应用 [Lê 与 Spencer, Lemma 3，Weyl 不等式](https://www.math.ksu.edu/~cvs/le_spencer-intersective.pdf#page=7)，六次和的上界是
$$
 \ll_\varepsilon J^{1+\varepsilon}
       (J^{-1}+q^{-1}+qJ^{-6})^{1/32}
 \ll J X^{-.0033},
$$
因 $.109/32>.0034$。这证明了 (5)，包括 $M=1$ 时的未缩放相位，同样论证也可在步长 $Mk\ell$ 不变时去掉相位中的 $1/M$（系数上界改为 $X^{.345}$）。

以 $0\le w\le1$ 为固定非零光滑函数，支于 $(-1,1)$ 或 §1 所说的更小区间。令
$$
 W(t)=\sum_{y\equiv y_*\bmod M} w(X^\sigma(\sqrt\Delta-y)),\qquad
 \beta=X^{-\sigma}/M\ge X^{-.003}.
$$
对每个 $t$，至多一个 $y$ 有贡献。对 $(\sqrt\Delta-y_*)/M$ 作周期 Fourier 展开，系数为 $\beta\widehat w(h\beta)$，绝对和 $O_w(1)$，$|h|>X^{.005}$ 的尾任意幂小。由 (5)，在任一上述级数上
$$
 \sum W(t)=\widehat w(0)\beta\frac{T_d}{Mk\ell}
             +O_w\left(\frac{T_d}{Mk\ell}X^{-.0033}\right).
\tag{6}
$$
所取的 $\beta$ 已包括限制 $y$ 模类的代价。

## 5. 保留粗度的短筛

还要确保 $p<X^\delta$ 不整除 $u$。若 $p\mid d$，已经有 $u\equiv1$。若 $p\mid M$，§3 已确保为单位。余下 $p>P_0$ 在 $t\bmod p$ 上令 $\rho(p)$ 为禁用类数，$g(p)$ 为 $T_0^3\equiv2\bmod p$ 的根数。关键改进为
$$
 \rho(p)\le2g(p).
\tag{7}
$$
若 $p\mid u$，在某个 $\mathbf F_p$ 的有限扩张中有 $\theta^3=2$ 且 $1+b\theta+c\theta^2=0$。用此式和乘以 $\theta$ 的式子消元得 $d\theta=B$，即 $\theta\in\mathbf F_p$。固定 $\theta$ 后，关于 $b$ 的方程是二次，且 $d$ 可逆。这证明 (7)。在 $p\mid M d$ 可记 $\rho(p)=0$。

这里给一个足以核算水平的有限容斥。设 $Z=X^\delta$，把 $P_0<p< Z$ 按
$$
 Z^{2^{-j-1}}<p\le Z^{2^{-j}},\qquad j=0,1,\ldots
$$
分块，首块去掉可能的 $p=Z$。由素理想定理的倒数和估计及 (7)，可先取 $P_0$ 充分大，使每块的 $\mu_j=\sum \rho(p)/p\le1.5$ 且 $V_j=\prod(1-\rho(p)/p)\ge e^{-1.6}$。因为区间端点是平方关系，平均质量上界为 $2\log2+o(1)$，最后一块截短也适用。

令 $s_j(t)$ 为第 $j$ 块禁用事件的发生次数，取
$$
 U_j=\sum_{i=0}^{4+2j}(-1)^i\binom{s_j(t)}{i},
 \qquad R_j=\binom{s_j(t)}{5+2j}.
$$
由容斥截断 $0\le{\bf1}_{s_j=0}\le U_j,\ 0\le U_j-{\bf1}_{s_j=0}\le R_j$，故
$$
 \prod_j{\bf1}_{s_j=0}\ \ge\
 \prod_j U_j-\sum_j R_j\prod_{i\ne j}U_i.
\tag{8}
$$
只取非空块。右侧展开中每个模数 $\ell$ 平方自由，系数的绝对值至多 1，因超出偶截断的块至多一个且由素因子集唯一决定。此外
$$
 \ell\le Z^{1+\sum_{j\ge0}(4+2j)2^{-j}}=Z^{13}.
$$
把 (6) 用于 (8)。主项由 CRT 等于以独立概率 $\rho(p)/p$ 触发禁用事件时的 (8) 右侧期望乘以 $\widehat w(0)\beta T_d/(Mk)$。在该模型中 $\mathbf E U_j\ge V_j$，$\mathbf E R_j\le1.5^{5+2j}/(5+2j)!$，且
$$
 \sum_j \frac{\mathbf E R_j}{\mathbf E U_j}
 \le e^{1.6}\sum_{j\ge0}1.5^{5+2j}/(5+2j)! <0.34.
$$
所以期望 $\gg \prod V_j\gg(\log X)^{-2}$，最后一步由 (7) 和 $\sum_{p<Z}g(p)/p=\log\log Z+O(1)$ 得到。另一方面 (6) 误差总计
$$
 \ll \frac{T_d}{Mk}X^{-.0033}\prod_{p<Z}(1+\rho(p)/p)
 \ll \frac{T_d}{Mk}X^{-.0033}(\log X)^2,
$$
由 $\beta\ge X^{-.003}$ 知它比主项小。这给出每个 $(d,k)$ 的有效下界
$$
 \gg \frac{X^{-\sigma} T}{M^2k(\log X)^2}.
$$

## 6. 重数与精度

每个 $k$ 允许 $\gg D/M$ 个 $d$，而 $\sum_k1/k\gg1$。合计得到 §1 的下界，因 $DT\asymp X^\omega$。对固定 $n$，粗除子 $u$ 至多 $2^{963}$ 个。给定 $n,u$，有 $0<B\ll X^{4\omega}=o(n)$，于是 $d=\lfloor u/n\rfloor$。给定 $d$ 后 $u$ 对正 $b$ 在 (3) 上严格递增，故 $t$ 唯一。每个 $u$ 可选的 $k$ 也有绝对个数上界，重数问题至此解决。

该族 $\sqrt\Delta\asymp X^{1-\delta}$，所以所得 $|\Delta-y^2|\ll X^{1-\delta-\sigma}$，可以强制为 $M$ 的倍数。要单靠整数间距推出 $\Delta=y^2$，还需将误差压到 $<1$，或利用额外同余压到 $<M$。两者此处都没有做到。此外，未加相位限制的参数对 $(d,t)$ 总数仅 $O(X^\omega)$，远小于 $X^{1-\delta}$。不能把这支族上的 (5) 当成正比例候选上的误差估计。§1 的窄区间也明确表明，靠近平方的数量下界可全部来自非平方。
