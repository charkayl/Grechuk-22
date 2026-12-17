# 三因子绝对质量的反审、定量小值界和周期权推广

**反审结论。** [Absolute_Mass.md](Absolute_Mass.md) 的论证成立。三个因子用同一频率，不需要独立性假设。下面还给出三项加强。

1. 可删去任意满足 $\limsup_T|E_T|<1/9$ 的可测集。下界常数允许依赖这个上极限与 $1/9$ 的差。
2. 二次和小值集有显式衰减界，见 (4)。
3. 三个因子可以分别附加任意固定非零的复周期权，包括各自固定的同余类条件。权仍需按三个变量分离。更一般的二元或三元联合掩码没有从此证明自动得到下界。

全文用 $e(t)=\exp(2\pi i t)$，圆周测度总量为 1。令 $L=T^4,\ M=T^3,\ P=T^6$，令 $A,B,C$ 为光滑、非零、紧支于正半轴的复函数。定义

$$
U=\sum_n A(n/L)e(-4\alpha n^3),\quad
V=\sum_y B(y/M)e(-\alpha y^4),\quad
H=\sum_w C(w/P)e(\alpha w^2).
$$

可在每个因子内乘上述对应的固定周期权。结论为

$$
\int_{\mathbb T\setminus E_T}|U V H|\,d\alpha\asymp T^{13/2}.\tag{1}
$$

目标相位 $e(-8\alpha)$ 在绝对值内消失。此式并不估计固定目标的有符号误差。

## 1. 高次因子的矩和交叠

令 $a=\int|U|^2,\ b=\int|V|^2,\ X=|U|^2/a,\ Y=|V|^2/b$。正整数幂在正支集上单射，故由正交性和各周期剩余类上的 Riemann 和，$a\asymp L,\ b\asymp M$。事实上这节只要两组系数一致有界，分别支于正整数 $O(L),O(M)$ 内，且平方和各有相应量级。

核对了 [Wooley 定理 2，第 1 页](https://www.math.purdue.edu/~twooley/publ/1995%20T3P.pdf#page=1) 的三次幂情形和 [Browning、Heath-Brown 式 (5)，第 2 页](https://arxiv.org/pdf/math/0506497#page=2) 所引的 Hooley 界。对 $d=3,4$，正整数 $r_i\le R$ 的 $r_1^d+r_2^d=r_3^d+r_4^d$ 除两类排列以外至多有 $O_\epsilon(R^{5/3+\epsilon})$ 组。三次情形所排除的 $r_1=r_3$ 或 $r_1=r_4$ 恰好就是两类排列。即使是复权，排列项仍给系数平方绝对值的乘积，重复的全等项为 $O(R)$。因此

$$
\mathbb E X=\mathbb E Y=1,\quad
\mathbb E X^2=2+o(1),\qquad \mathbb E Y^2=2+o(1).
$$

混合矩中固定 $y_1\ne y_2$，非零立方差的绝对值 $\ll T^{12}$。若它是整数，则 $n_1-n_2$ 是有符号因子，固定差后关于 $n_2$ 至多有两个解。因此非对角为 $O_\epsilon(M^2 T^\epsilon)=o(LM)$，而对角为 $ab$，得到 $\mathbb E XY=1+o(1)$。固定非零整数相位系数只改变隐常数。

原稿的 $\mathbb E\min(X,Y)\ge1-1/\sqrt2-o(1)$ 和 $\mathbb E\min(X,Y)^2\le1+o(1)$ 都正确，其中第二式的左端指对平方取期望。给定阈值 $1/10$，超过阈值的测度至少 $1/100$ 是有效的保守常数。

**加强交叠。** 对 $t>0$，令 $G=\{\min(X,Y)\ge t\},\ r=|G|,\ v=\int_G(X-Y)^2$。在补集 $X+Y\le |X-Y|+2t$，在 $G$ 上有 $\int_G(X+Y)^2=v+4\int_G XY\le v+4+o(1)$。由 Cauchy–Schwarz，

$$
2\le \sqrt{r(4+v+o(1))}+
\sqrt{(1-r)(2-v+o(1))}+2t,\quad 0\le v\le2+o(1).\tag{2}
$$

若 $t\downarrow0,\ T\to\infty$ 时有一列 $r$ 收敛到 $r_0<1/9$，再取子列使 $v$ 收敛。极限中两根式之和关于 $v\in[0,2]$ 的最大值在 $v=0$，因为 $r_0<2/3$，此时和函数的导数非正。可是

$$
2\sqrt{r_0}+\sqrt{2(1-r_0)}<2
\qquad (0\le r_0<1/9),
$$

与 (2) 矛盾。因此每个 $\kappa<1/9$ 都有固定 $t>0$ 使充分大 $T$ 时 $|G|>\kappa$。仅从这五个矩不能提高常数 $1/9$。例如随机向量取 $(3,3),(3/2,0),(0,3/2)$，概率分别为 $1/9,4/9,4/9$，恰具有上述极限矩，且两坐标同时正的概率为 $1/9$。这只是矩条件的例子，没有断言实际指数和达到该界。

## 2. 原稿二次小值引理的逐项核对

Dirichlet 逼近给既约 $a/q,\ q\le\lfloor P\rfloor$，且 $|\alpha-a/q|\le2/(qP)$，按圆周解释。$q<\rho_0 P$ 的弧总测度不超过 $4\rho_0$，因为每个分母最多 $q$ 个分子。其余令 $\rho=q/P,\ t=P^2(\alpha-a/q)$，则 $|t|\le2/\rho_0$。Poisson 分班后有

$$
H=\frac Pq\sum_{k\in\mathbb Z}
\widehat{C_t}(k/\rho)\mathcal G(a,k;q),\qquad
C_t(u)=C(u)e(tu^2),\quad
\mathcal G(a,k;q)=\sum_{v\bmod q}e((av^2+kv)/q).
$$

Fourier 变换的指数为负，故完整和内一次项为正。取模平方，先对两变量之差求和给

$$
|\mathcal G|^2=q\sum_{\substack{h\bmod q\\ q\mid 2h}}e((ah^2+kh)/q).
$$

因此奇 $q$ 时模长 $\sqrt q$。偶 $q$ 时仅 $k\equiv q/2\bmod2$ 可保留，模长 $\sqrt{2q}$。逐类核对相位如下，忽略与 $k$ 无关的单位因子。

- 奇 $q$ 时配方得 $e(-\overline{4a}k^2/q)$。
- $4\mid q$ 时设 $k=2l$，平移 $\bar a l$ 得 $e(-\bar a l^2/q)$。
- $q=2d,\ d$ 奇且 $k$ 奇，模 2 的因子为 2，模 $d$ 的二次和两个系数都乘 $\overline2$。配方得 $e(-\overline{8a}k^2/d)$。不能直接把奇模公式的分母换成 $2d$。

这些公式对合数模同样成立。逆元置换不会重合，第三类还用到模 $2d$ 的单位到模 $d$ 单位的双射。原稿 $|H|/\sqrt P\ge |F|$ 来自 $q\le P$。前两类常数项为 $\int C(u)e(tu^2)\,du$，第三类首项为 $2\int C(u)\cos(2\pi u/\rho)e(tu^2)\,du$。即使 $C$ 是复函数，也不要求 $\int C\ne0$。要用的是这两个关于 $t$ 的整函数均不恒为零，这由正支集上的换元 $u^2$ 和 Fourier 单射性保证。

对固定 $\rho$ 先去掉首项系数的零测 $t$ 集，再用 Jensen 公式及 Fatou 引理，确实得到圆盘解析函数的边界零集测度为零。这里每个 $\rho$ 允许不同的例外集。原稿随后对连续截断的二维积分用 Dini 定理，在固定 $\rho_0>0$ 后对 $\rho\in[\rho_0,1]$ 一致成立。补全逆元网格时权非负，故应以网格总数 $D$ 乘全网格平均，不需除以 $\varphi(q)$。最后求和的尺度为 $\sum D/P^2\ll1$。先令 $P\to\infty$，再令阈值下降，最后令 $\rho_0\downarrow0$，没有交换不一致的极限。

## 3. 固定周期权下的定量版本

以下另证一个更强版本。固定整数 $m\ge1$ 和非全零的复数列 $(c_r)_{r\bmod m}$，令

$$
H_c(\alpha)=\sum_w c_{w\bmod m}C(w/P)e(\alpha w^2),\qquad
\Lambda=\min\{\log(1/\lambda),\tfrac12\log P\}.
\tag{3}
$$

对 $\Lambda\ge2$，有

$$
\boxed{\quad
\operatorname{meas}\{\alpha:|H_c(\alpha)|\le\lambda\sqrt P\}
\ll_{m,c,C} \frac{\log(2\Lambda)}{\Lambda}.\quad}\tag{4}
$$

### 3.1. 有限种周期系数与一个网格角

仍在 $a/q$ 的逼近弧，取 $\rho=q/P,\ R=1/\rho,\ |t|\le2R$。模 $mq$ 分班，得到

$$
H_c=\frac P{mq}\sum_k \widehat{C_t}(kR/m)\mathcal A(a,k;q),\qquad
\mathcal A=\sum_{v\bmod mq}c_{v\bmod m}e\left(\frac{av^2}{q}+\frac{kv}{mq}\right).
$$

写 $v=r+mu,\ 0\le r<m,\ u\bmod q$，令 $d=(q,m^2),\ N=q/d$。固定 $r$ 的内和是

$$
c_r e\left(\frac{ar^2}q+\frac{kr}{mq}\right)
\sum_{u\bmod q}e\left(\frac{am^2u^2+(2amr+k)u}q\right).
$$

末和若 $d\nmid k+2amr$ 则为零，否则为
$d\mathcal G(am^2/d,(k+2amr)/d;N)$。二次系数与 $N$ 互素。为统一第 2 节的三类公式，记 $b_r=(k+2amr)/d$。在已经 $d\mid k+2amr$ 的前提下使用下表。

| $N$ | 额外要求 | $D$ | $\ell$ | $g$ | $\nu$ |
|---|---|---:|---:|---:|---:|
| 奇数 | 无 | $N$ | 1 | 4 | 1 |
| 被 4 整除 | $b_r$ 偶 | $N$ | 2 | 1 | 2 |
| $2\bmod4$ | $b_r$ 奇 | $N/2$ | 1 | 8 | 2 |

有 $g\ell^2D=4N$。取 $b=\overline{g a m^2/d}\bmod D$ 的标准代表，并令

$$
h=(b g a m^2/d-1)/D,\qquad \theta=-b/(D\ell^2d^2),\qquad \sigma=N/D .
$$

下文只需 $q\ge P/\Lambda$，故可设 $D>1$。高斯和中依赖 $k,r$ 的相位为 $e(\theta(k+2amr)^2)$。与外侧相位合并，利用 $4a m b/(D\ell^2 d^2)=(1+hD)/(mq)$，得到精确的等式

$$
\theta(k+2amr)^2+\frac{ar^2}q+\frac{kr}{mq}
=\theta k^2-\frac{h(rk+amr^2)}{m d\sigma}.
$$

于是存在与 $k$ 无关的单位复数 $\zeta$，使

$$
\mathcal A=\zeta\,d\sqrt{\nu N}\,e(\theta k^2)\,\beta_k,\qquad
\beta_k=\sum_{r\ {\rm 合格}} c_r e\left(-\frac{h(rk+amr^2)}{m d\sigma}\right).
$$

合格条件只看 $k+2amr\bmod 2d$。因 $d\mid m^2$，$\beta_k$ 的周期整除 $2md$，且随 $a,q$ 只可能出现有限多种序列。每种实际出现的序列都不恒零，否则长度 $mq$ 的非零向量 $c_{v\bmod m} e(av^2/q)$ 的全部离散 Fourier 系数都会为零。固定 $q$ 时，$\theta$ 位于 $D\ell^2d^2\asymp_m q$ 点网格中，每个角最多对应 $q/D\le2m^2$ 个 $a$，这是因为 $b$ 唯一确定 $a\bmod D$。因此只需对有限种非零 $\beta$ 分别估计

$$
F_R(t,\theta)=\sum_{k\in\mathbb Z}\beta_k\widehat{C_t}(kR/m)e(\theta k^2),
\qquad |H_c|/\sqrt P=\frac{\sqrt{\nu d R}}m|F_R|.
\tag{5}
$$

### 3.2. 实参数上一条对数积分界

记 $\log^- x=\max(0,-\log x)$。对 $R\ge1,\ |t|\le2R$，分部积分任意固定次数给

$$
|\widehat{C_t}(kR/m)|\ll_{j,m,C}(1+|k|)^{-j}.
$$

确实 $C_t$ 的 $j$ 阶导数为 $O_{j,C}(R^j)$，可与 Fourier 分母的 $R^j$ 抵消。因此 $F_R$ 及其对 $\theta$ 的一阶导数一致有界。

取最小的 $k_0\ge0$ 使 $\beta_k$ 在 $|k|=k_0$ 上不全为零。首项系数是整函数

$$
B_R(z)=\int C(u)e(zu^2)
\left(\sum_{|k|=k_0}\beta_k e(-kRu/m)\right)\,du .
$$

在 $k_0=0$ 时括号只含一项。对所有 $R\ge1$，存在统一的正数 $b_0,b_1$ 使

$$
\int_{\mathbb R}|B_R(t)|^2dt\ge b_0,\qquad
\int_{\mathbb R} t^2 |B_R(t)|^2dt\le b_1 R^2.
$$

换元 $s=u^2$ 后按 Plancherel，第一式左侧为 $\int |C(u)|^2|\sum\beta_ke(-kRu/m)|^2/(2u)\,du$。若有两项，则交叉项在 $R\to\infty$ 时由 Riemann–Lebesgue 趋零。每个有限 $R>0$ 上括号在任意非空区间不恒零，故由紧性得到统一正下界。第二式由同一换元后对 $s$ 求一次导数得到，因为支集远离零。故可选 $t_0\in[-K R,K R]$ 使 $|B_R(t_0)|\gg R^{-1/2}$，这里 $K$ 固定且足够大。先用第二式使该区间外的二次积分至多 $b_0/2$，再在区间内平均即可。

由此推出

$$
\int_{-2R}^{2R}\log^-|B_R(t)|\,dt\ll R^2.\tag{6}
$$

给出细节。令 $f(z)=B_R(t_0+(K+2)Rz)$，则 $|f(0)|\gg R^{-1/2}$，由紧支集得 $\sup_{|z|\le5}|f(z)|\le e^{O(R)}$。Jensen 公式给 $|z|\le3$ 内的零点数（含重数）为 $O(R)$。将 $f$ 除以这些零点对应的 $\prod (z-z_i)/8$，所得整函数 $g$ 在开圆盘 $|z|<3$ 无零点。圆 $|z|=4$ 上每个除数因子模长至少 $1/8$，故由最大模原理 $\log|g|\le K_1R$ 于 $|z|\le4$，且 $|g(0)|\ge |f(0)|$。对正调和函数 $K_1 R+1-\log|g|$ 在半径 3 的开圆盘用 Harnack 不等式，得 $|z|\le1$ 时 $\log|g|\ge-O(R)$。每个线性因子在 $[-1,1]$ 上的负对数积分一致为 $O(1)$，可将零点投影到实轴后积分上界。加总后 $\int_{-1}^1\log^-|f(x)|dx\ll R$。放大回实区间即得 (6)。

### 3.3. 从连续角参数回到离散网格

对每个 $B_R(t)\ne0$ 的 $t$，在圆盘中把 $F_R$ 的幂级数除去 $z^{k_0^2}$。其常数项为 $B_R(t)$，闭圆盘上一致有界。由 Jensen 公式及 Fatou 引理，

$$
\int_0^1\log^-|F_R(t,\theta)|\,d\theta\ll1+\log^-|B_R(t)|.
$$

对 $t$ 积分并用 (6)，得到

$$
\int_{-2R}^{2R}\int_0^1\log^-|F_R(t,\theta)|\,d\theta\,dt\ll R^2.\tag{7}
$$

丢弃 $q<P/\Lambda$ 的弧，损失 $O(1/\Lambda)$。余下每个 $q$ 上实际只需 $|t|\le2R$，其中 $R=P/q$。若某网格点对应 $|H_c|\le\lambda\sqrt P$，由 (5)，在以它为中心的完整网格小区间中，同一个 $\beta$ 对应的函数满足

$$
|F_R|\ll_m\lambda+O_{m,c,C}(1/q)\ll_{m,c,C}e^{-\Lambda}.
$$

这里用 $\partial_\theta F_R$ 的一致界及 $q^{-1}\le\Lambda/P\le\Lambda e^{-2\Lambda}$。当 $\Lambda$ 足够大时，该区间内 $\log^-|F_R|\ge\Lambda/2$。同一序列的各网格小区间除端点外不交，逆元重复数和序列种数均有固定上界。由 (7) 和 $d\alpha=dt/P^2$，固定 $q$ 的小值集总测度至多

$$
\ll \frac{q}{P^2}\frac{R^2}{\Lambda}=\frac1{q\Lambda}.
$$

从 $P/\Lambda$ 到 $P$ 求和即为 $O(\log(2\Lambda)/\Lambda)$。有界 $\Lambda$ 由放大常数覆盖，证毕。

## 4. 合并及适用边界

选择 $\limsup |E_T|<\kappa_0<\kappa_1<1/9$，由第 1 节有固定 $t>0$ 使 $|G|>\kappa_1$ 最终成立。再选固定小 $\lambda>0$ 使 (4) 的坏集测度小于 $(\kappa_1-\kappa_0)/2$。删去坏集和 $E_T$ 后，在至少 $(\kappa_1-\kappa_0)/2$ 的测度上，

$$
|UVH_c|\ge t\lambda\sqrt{abP}\gg T^{13/2}.
$$

上界由 $\int|UV|^2=ab(1+o(1))$、$\int|H_c|^2\asymp P$ 和 Cauchy–Schwarz 得到。故 (1) 成立。若二次相位 $\alpha$ 前乘任意固定非零整数，圆周乘法保测度，(4) 仍可使用。

对独立整格 $w$ 的原题乘积权，积分取到目标时 $w^2\equiv y^4\bmod4$，所以 $z=(w-y^2)/2$ 为整数。正 $w$ 选取一支根。该结论给出绝对值积分的双边界。有符号积分仍可因跨频率抵消而很小。把若干乘积权相加后先取模长，或引入随 $T$ 增长的周期掩码，均需另行分析。
