# 近平方反查和越过平方根尺度的最佳间距

## 一、无理斜率与较窄区域的核验

[无理斜率](Irrational_Slope.md) 所述非稠密的必要条件成立。限制到 $u\ne0$ 时投影是有限二次覆盖，$u=0$ 上有理函数的阶为 $-1$，故范数不会把非零函数变成零。即使从复系数关系出发，同一有限支撑的求值矩阵有理行秩与复行秩相同，取有限组极大无关行即可。若投影关系总次数为 $D$，两项竞争给有理数 $p/q$，$q\le D$。首面单项式的 $u$ 次数彼此同余模 $q$，所以正根重数至多 $D/q$，与次大权差至少 $1/q$ 合得 $n^{-1/D}$ 界。取 $r=0$ 时 $q=1$ 也成立。无界尺度子列中 $n>X$ 保证出现无穷多不同点。固定 $0<\lambda<2/321$ 时非稠密会要求分母至少 161。若达到 $X^{\lambda/2}$ 个因子对，$T\asymp X^{(1-\lambda/2)/3}$ 同时覆盖 $n,y$，且正 $u$ 由 $u^2+y^2u=n^3+2$ 唯一决定。以上均保留真命中的存在前提。

[近平方定理](Sharp_Near_Squares.md) 的以下核验采用原文 $X<n\le2X,\ U<u\le 2U,\ U=X^{1+\lambda},\ uv=n^3+2,\ s=v-u$。写 $a=c/d>0$ 既约，$t=u/a^2-n,\ C=a^4,\ q=n+t,\ k=(2-t^3)/q,\ Y=X^{1-\lambda/2}$，固定 $0<\lambda\le2/321$。当 $|t|\le X^{9/20},\ d\le X^{1/100}$，
$$
 W=\frac{2n-t-C}{2a}
   =\frac{3nc^2d^4-d^6u-c^6}{2c^3d^3},\qquad
 4a^2s=(2n-t-C)^2+3t^2-6Ct-C^2+4k.
$$
若 $j=s-y^2=O(X^{2/3-8\lambda/9}),\ y\ge0$，则 $|W-y|\ll X^{-1/10}$，而 $2c^3d^3\ll X^{.06+3\lambda/2}$。所以 $W=y$，分子模 $p\mid d$ 迫使 $d=1$。于是 $t$ 整，$u=c^2q$。因模 4、9 都无 $-2$ 的立方根，$c^2\mid n^3+2$ 给 $(c,6n)=1$。再由 $t\equiv2n,\ q\equiv3n\bmod c$，有 $K=k\in\mathbb Z,\ K\equiv6/n\bmod c,\ c\mid K^3+108$。非零的 $K^3+108$ 给 $|K|\gg c^{1/3}$，继而 $|t|\gg X^{1/3+\lambda/18}$，$j\sim3t^2/(4c^2)\gg X^{2/3-8\lambda/9}$。

### 达到族及两次模数因子

早先的素数方案在 $K>3,\ K\equiv2\bmod3$ 的素数上，$c=K^3+108$，沿 $X=(c/1.04)^{2/\lambda}$ 取值可行。改为 $K=3P,\ c=(P^3+4)/5$，若 $P=1+2b^3,\ 15m\mid b$，有 $P\equiv1\bmod30m,\ (-1/b)^3\equiv2\bmod P$。取 $m\le X^\delta,\ \delta<\lambda/18$，目标 $b\asymp X^{\lambda/18}$ 有固定相对宽度，因此每个充分大的 $X$ 可取到。两种方案均有 $\rho=6/K\bmod c,\ \rho^3\equiv-2\bmod c$，唯一提升至 $c^2$。第二次提升用
$$
 2-t^3-K(t+\rho),\qquad t\equiv2\rho\bmod c.
$$
导数乘 $\rho$ 模 $c$ 为 $24-6=18$，故也是单位。

完整稿把 $P$ 改为三次范数，两个 $m^{-1}$ 的来源可分别核验。记 $L=X^{\lambda/6},\ T_0=X^{1/3+\lambda/18},\ P_0=(5\cdot1.04)^{1/3}L,\ M=P_0^{1/3}$。

1. 范数 $P=A^3+2B^3+4b^3-6ABb$，$A/M\in(1,1.0001),\ B/M,b/M\in(.001,.002)$。保守界 $.99997<P/P_0<1.00031$ 够用。模 $q_0=30m$ 的目标是单位 1，不需要另求 $-2P$ 的平方根。对 $p>3$ 范数来自可分有限代数，模 $p$ 满射，每个单位纤维至少 $(p-1)^2$ 个点，去掉至多三个标量，逐次升幂有 $p^2$ 个选择。2 处 $A$ 奇且 $B,b$ 不全偶，同乘标量方向可升幂。3 处模 3 取 $(-1,1,0)$，高次取 $B\equiv1,\ b\equiv0\bmod9,\ A=-1+3l$，则 $(P-1)/9$ 模 3 在 $l$ 上为一次，斜率 $1-2Bb\equiv1$。故合计有 $q_0^2X^{-o(1)}$ 个模类。$M/q_0\gg X^{\lambda/18-\delta}$ 保证两次容斥的误差可吸收，详见 [移动范数](Tubes_Audit.md) 第二节。$F=B^2-Ab$，先排除 $(B,b)>1$，再对 $p\mid B^3-2b^3,\ p\nmid q_0$ 排除 $F\equiv0\bmod p$，可保证 $(P,F)=1$。$B^3-2b^3\ne0$，而 $p\mid b,F$ 会与 $(B,b)=1$ 冲突。由 $r=(2b^2-AB)/F\bmod P$ 得 $r^3\equiv2,\ A+Br+br^2\equiv0\bmod P$。因 $(P,6)=1$，根数至多 $3^{\omega(P)}$。每个 $P,r$ 的不同参数向量之差的非零范数为 $P$ 的倍数，距离 $\gg M$，重数为 $O(1)$。参数计数 $q_0^2(M/q_0)^3X^{-o(1)}$ 给至少 $Lm^{-1}X^{-o(1)}$ 个不同 $P$。
2. 对每个 $P$，有 $1.02X^{\lambda/2}<c<1.06X^{\lambda/2},\ c\equiv1\bmod6m,\ (c,K)=1$。再取 $t\equiv-1\bmod6m,\ t\equiv r\bmod P$ 以及上述模 $c^2$ 的类，三模数两两互素。负 $t$ 区间长 $\asymp T_0$，比例 $T_0/(X^\lambda m L)$ 按幂趋无穷。这里是第二个 $m^{-1}$。由 $Pq=(2-t^3)/3\equiv1\bmod2m$ 得 $q\equiv1\bmod2m$，故 $n\equiv2,\ u\equiv1,\ v\equiv10\bmod m$。$q\sim n$，原区间的固定余量够用。$c,t$ 奇给 $2c\mid2n-t-c^4$。在 $-t^3/K<1.32X$ 下 $K<6L$，故 $|t|<2T_0$，常数 $100$ 有余量，所选平方确为最近。由 $u/n=c^2+o(1)$ 可复原 $c$，再复原 $t,K,P$，每个 $n$ 至多损失除子函数倍数。合并为 $T_0 X^{-\lambda-o(1)}m^{-2}$。

### 任意 $m$ 的上界

**加强。** 在近平方定理二的上界中可取消平方自由及有界重因子限制，仍统一于 $1\le m\le X^\delta,\ \delta<\lambda/18$。

达到指定常数的近距必有 $|t|\asymp T_0,\ |K|\asymp L$，所以 $h_0=(K^3+108)/c$ 是有界非零整数。因 $c^2q\equiv1,\ t\equiv c^{-2}-2\bmod m$，由 $Kq=2-t^3$ 得
$$
 F(T)=10T^3-12T^2+6T-1,\qquad
 c^4 K\equiv F(c^2),\qquad G(c)=F(c^2)^3+108c^{12}-h_0c^{13}\equiv0\bmod m .
$$
对每个这样的 $h_0$，$G$ 无重根。若有重根 $b$，由 $13G(b)-bG'(b)=0$，$T=b^2$ 满足
$$
 D(T)=(13F-6TF')F^2+108T^6=0.
$$
$D$ 升幂系数为
$$
 (-13,198,-1296,4746,-10440,13176,-6240,-6120,10800,-5000).
$$
它模 109 不可约。可复算 $T^{109^9}\equiv T\bmod D$，且 $T^{109^3}-T$ 的余式升幂系数为 $(106,5,56,10,29,87,23,83,44)$，与 $D$ 的 Euclid 算法最后一个非零余式为 55。第一项检验意味着不可约因子次数都整除 9 且无重复，第二项排除次数 1、3。故 $D$ 在 $\mathbb Q$ 上不可约，$T$ 在 $\mathbb Q(T)$ 的范数为 $-13/5000<0$。但 $T\ne0$ 且 $G(b)=0$ 给 $b=(F(T)^3+108T^6)/(h_0 T^6)\in\mathbb Q(T)$，使 $T=b^2$ 的范数非负，矛盾。

取整数 Bézout 关系 $UG+VG'=R\ne0$。若 $p\nmid R$，模 $p$ 的至多 18 个根各唯一提升。若 $p\mid R,\ e=v_p(R)$，模 $p^\ell,\ \ell>2e+1$ 的每个根 $x$ 有 $v_p(G'(x))\le e$。同模 $p^{e+1}$ 的另一个根 $z$ 与 $x$ 作差，商的赋值为 $v_p(G'(x))$，故 $z\equiv x\bmod p^{\ell-e}$。根数至多 $p^{2e+1}$，较小 $\ell$ 时此界自动成立。因 $h_0$ 的集合固定有限，合计模 $m$ 只有 $O(18^{\omega(m)})=X^{o(1)}$ 个根，每根决定 $K\bmod m$。所以 $K$ 有 $\ll Lm^{-1}X^{o(1)}$ 种取值。

给定 $K,h_0$ 得 $c$，上述两次提升决定 $t\bmod c^2$。条件 $2-t^3-K(t+2)\equiv0\bmod m|K|$ 来自 $n\equiv2\bmod m$。对 $p\mid K,\ p>3$ 模 $p$ 的至多三个根导数可逆，对 $p=2,3$ 有 $v_p(K)\le1$ 因模 4、9 都无 2 的立方根，故在 $t\bmod m$ 基础上至多各多一个素数因子。对 $p\mid m,\ p\nmid K$ 已有 $t\bmod m$。由于 $(c,mK)=1$，每个 $K,h_0$ 至多有 $T_0 X^{-\lambda+o(1)}/(mL)$ 个 $t$。这得到任意 $m$ 的匹配上界。

## 二、越过 $\sqrt X$ 后的最小间距

保持上述 $\mathcal C,\lambda,s,a,c,d,t,C,q,k$。定义
$$
 0\le\beta\le1/100,\qquad
 \frac12\le\tau<\frac59-\frac{4\lambda}9-2\beta,\qquad
 Z_\beta=X^{2/3-7\lambda/3-6\beta}.
$$
这里 $\beta,\tau$ 固定。**定理。** 对所有充分大 $X$，在 $d\le X^\beta,\ |t|\le 5X^\tau$ 的真因子中，
$$
                 \min_{\substack{(n,u,v)\in\mathcal C,\ a=c/d\\
                       d\le X^\beta,\ |t|\le5X^\tau,\ y\in\mathbb Z}}
                 |s-y^2|\asymp_{\lambda,\beta,\tau} Z_\beta . \tag{1}
$$
式中 $a=c/d$ 遍历满足条件的正既约有理数，$y$ 遍历所有整数。下界对每个因子和每个 $y$ 成立，5 可换成任意固定正上界常数。上界由 $X^\tau< t <5 X^\tau,\ d\asymp X^\beta$ 的显式因子达到，只主张存在一个这样的因子。因而这个区域无真整数命中。对全部 $d\le X^{.01}$ 至少覆盖 $\tau=.53$。和 [已有空区](Genuine_Divisor_Hits.md) 相比，后者可到 $.57$，本节在稍窄的区域给出两侧匹配的间距。

### 1. 下界的整除

以下写 $A\ll B$ 时常数可依赖固定参数。取 $y\ge0,\ j=s-y^2$，仅需讨论 $|j|\le Z_\beta$。设
$$
 h=2ay-2n+t+C,\quad r=c^2t=d^2u-c^2 n,\quad
 H=c^2d^4 h,\quad K=c^4 d^2 k,\quad L=3d^2 K+4Hr .
$$
这里 $H,r,K,L$ 都为整数。确有
$$
 H=2c^3d^3y-2d^6u+3d^4r+c^6,\qquad
 K=(2c^6-r^3)/u=c^6v-d^6u^2+3d^4ru-3d^2r^2,
$$
$K\ne0$，因为 2 无有理立方根。$a^2\asymp X^\lambda,\ c\asymp d X^{\lambda/2}$，$q\asymp X$。若 $h=0$，不再需要第一节的分母估计。直接由 $y=W$ 得 $d=1$，其余整除和下界仍成立，因为 $C=o(|t|)$ 和 $|k|=o(t^2)$ 仍满足。此时 $|j|\gg X^{2/3-8\lambda/9}\gg Z_\beta$。

若 $h\ne0$，则 $|h|\ge1/(c^2d^4)$。由
$$
 h(2ay+2n-t-C)=3t^2-6Ct-C^2+4k-4a^2j
$$
知 $X/(c^2d^4)\ll t^2+C^2+1+a^2|j|$。这里 $C^2+1+a^2 Z_\beta=o(X/(c^2d^4))$，因为 $X/(c^2d^4)\gg X^{1-\lambda-6\beta}$。所以
$$
 t^2\gg X/(c^2d^4),\quad h\asymp t^2/X>0,\quad |k|\asymp |t|^3/X .
$$
记 $B=C-h$。比较 $2ay=2n-t-B$ 与第一节的平方恒等式，得
$$
 4qh=3t^2-6Bt-B^2-4a^2j+4k,\qquad
 3t^2-4qh=\frac{L t^2}{c^4d^4 k}-\frac{8h}{k}.                 \tag{2}
$$
第二式来自 $qk=2-t^3$。于是
$$
 \frac{|L|}{c^4d^4}
 \ll h(C+h)+\frac{|t|}{X}a^2 |j|,                         \tag{3}
$$
其中用到 $h=O(|t|),\ C=o(|t|)$。

另一方面
$$
 K\mid L^3-2c^6(4H)^3\ne0.                                 \tag{4}
$$
整除只用 $L\equiv4Hr,\ r^3\equiv2c^6\bmod K$，非零则由 $H\ne0$ 与 2 非有理立方得出。并且
$$
 \frac{c^2H}{|K|^{1/3}}\ll |t|X^{-2/3+4\lambda/3+6\beta}=o(1).
$$
从而
$$
 \frac{|L|}{c^4d^4}\gg\frac{|K|^{1/3}}{c^4d^4}
 \asymp |t|X^{-1/3-4\lambda/3} d^{-6}
 \gg |t|X^{-1/3-4\lambda/3-6\beta}.                         \tag{5}
$$
将 (3) 中 $hC,h^2$ 分别除以 (5) 最右端，所得至多为
$O(X^{\tau-2/3+10\lambda/3+6\beta})$ 和 $O(X^{3\tau-5/3+4\lambda/3+6\beta})$。在给定区间两指数均严格为负。故唯有 $j$ 项可达 (5) 的大小，即 $|j|\gg Z_\beta$。

### 2. 反向构造达到 (5) 的量级

令 $g$ 为与 $(1.04 X^{\beta+\lambda/2})^{1/4}$ 相差有界的正偶数，且 $3\nmid g$。置 $c=g^4+3$，故 $(c,6)=1$。取 $d=D^2$，其中
$$
 .9999 X^{\beta/2}<D\le X^{\beta/2},\qquad (D,6c)=1 .
$$
当 $\beta=0$ 取 $D=1$。否则容斥主项 $.0001X^{\beta/2}\varphi(6c)/(6c)$ 大于误差 $O(\tau_{\rm div}(6c))$，$\tau_{\rm div}$ 表约数函数。于是 $1.02X^{\lambda/2}<c/d<1.06 X^{\lambda/2}$。

取正整数 $H$ 满足
$$
 \begin{gathered}
 c^2d^4 X^{2\tau-1}\le H\le8c^2d^4 X^{2\tau-1},\\
 H^4\equiv-3d^6\bmod c^2,\qquad H\equiv c^6\bmod d^3,\qquad H\equiv5\bmod6 .
 \end{gathered}                                               \tag{6}
$$
模 $c$ 时 $gD^3$ 是第一式所需的根，导数可逆，故可提升至模 $c^2$。模数互素，区间长大于步长 $6c^2d^3$。有 $(H,6cd)=1$。

令
$$
 L_0=H^2d^{-4}\bmod c^3,\qquad
 R(l)=\frac{l-d^2l^3}{4H},\quad V(l)=\frac{-3R(l)^3}{l^3},
 \quad \Phi(l)=H+2d^6V(l)-3d^4R(l).
$$
这里各式先在模 $c^3$ 的单位分母上使用。由 (6) 在模 $c^2$ 下
$$
 d^2 L_0^2=-3,\quad R(L_0)=H/d^4,\quad V(L_0)=H/d^6,\quad\Phi(L_0)=0 .
$$
在模 $c$ 下 $R'(L_0)=5/(2H),\ V'(L_0)=9/(2Hd^2)$，从而 $\Phi'(L_0)=3d^4/(2H)$ 为单位。唯一提升 $L_1\equiv L_0\bmod c^2$ 使 $\Phi(L_1)\equiv0\bmod c^3$。

选负整数 $L$ 满足
$$
 \begin{gathered}
 L\equiv L_1\bmod c^3,\qquad dL\equiv1\bmod H,\qquad
 L\equiv1\bmod2,\qquad L\equiv-H\bmod3,\\
 L\sim-\left(\frac{64H^3 c^2\cdot1.3X}{3d^8}\right)^{1/6}.
 \end{gathered}                                               \tag{7}
$$
这是可行的，因为模数互素，目标绝对值除以步长 $6Hc^3$ 的阶为 $X^{2/3-\tau-11\lambda/6-7\beta}$，指数在给定范围严格为正。

现在定义
$$
 K=\frac{L^3-2c^6(4H)^3}{3},\qquad
 r=\frac{L-3d^2K}{4H},\qquad
 u=\frac{2c^6-r^3}{K},\qquad n=\frac{d^2u-r}{c^2}.           \tag{8}
$$
所有整性须逐项检验。

* $K$ 整且奇，因为 $c^6\equiv1\bmod3,\ L\equiv-H\bmod3$。又 $(K,4Hc)=1$，由 $L$ 在 $H,c$ 上为单位知之。
* $4Hr=L(1-d^2L^2)+2d^2c^6(4H)^3$ 被 $8H$ 整除，因为 $dL\equiv1\bmod H$ 且 $dL$ 为奇。故 $r$ 整且偶。
* $L\equiv4Hr\bmod K$，第一式给 $K\mid(4H)^3(r^3-2c^6)$。所以 $u$ 整。在模 $c^3$ 下 $r\equiv R(L),\ u\equiv V(L)$。特别在模 $c^2$ 下 $r\equiv H/d^4,\ u\equiv H/d^6$，故 $n$ 整、$(c,u)=1$。由 $c^6(n^3+2)=(d^2u-r)^3+2c^6$ 及 $Ku=2c^6-r^3$，得到 $v=(n^3+2)/u$ 整。
* 令
$$
 y=\frac{H+2d^6u-3d^4r-c^6}{2c^3d^3}.
$$
分子被 $c^3$ 整除来自 $\Phi(L)$，被 $d^3$ 整除来自 (6)，偶性来自 $H,c$ 奇、$r$ 偶。因此 $y$ 是整数。此时 $r=c^2t,\ H=c^2d^4h,\ K=c^4d^2k$ 全部与下界部分定义一致。

### 3. 实尺度和实际距离

因 $|L|\gg H c^3,\ c\to\infty$，有 $K\sim L^3/3<0,\ r\sim-3d^2K/(4H)>0,\ u\sim-r^3/K>0$。所以
$$
 q=\frac{d^2u}{c^2}\sim\frac{27d^8 K^2}{64H^3c^2}\sim1.3X,\quad
 t^2\sim\frac43 hq,\quad X^\tau<t<5X^\tau
$$
对充分大 $X$ 成立。最后一式用 $X^{2\tau-1}\le h\le8X^{2\tau-1}$。故 $n=q-t,\ u=(c/d)^2q$ 满足指定盒，且 $y\asymp Y$ 正。

在 (2) 中，$|L|\sim(3|K|)^{1/3}$ 正好达到 (5) 的量级。$hC,h^2$ 与该式的比值仍趋零，所以
$$
 4a^2j
 =\frac{L t^2}{c^4d^4 k}-\frac{8h}{k}-6Bt-B^2+4k
 \sim\frac{L t^2}{c^4d^4 k}>0,\qquad
 j\asymp X^{2/3-7\lambda/3}d^{-6}\asymp Z_\beta .
$$
因 $Z_\beta=o(Y)$，$y^2$ 的确是最近平方。证明完成。

## 三、仅对精确命中的再一次有理间隙

**定理。** 在同一真因子盒，$d\le X^\beta,\ 0\le\beta\le.01$。若
$$
 |t|\le X^\tau,\qquad
 \tau<\min\left(\frac23-\frac{7\lambda}3-6\beta,\
                 \frac58-\frac{3\lambda}8-\frac{9\beta}4\right),
$$
则充分大的 $X$ 上 $s$ 不可能是整数平方。这包括 $\beta=.01,\ \tau=.592$，以及 $d=1,\ \tau=.622$。本节只排除精确命中。

设 $s=y^2,\ y\ge0$。由第二节仅须看 $|t|> X^{.53}$。此时 $h\asymp t^2/X\gg X^{.06}$，$C\ll X^{2\lambda}=o(h)$，且 $h=o(|t|)$。消去 $q$，由 (2) 得
$$
 4k^2+(3t^2-6Bt-B^2)k+4h(t^3-2)=0.
$$
依照 [第一次消项](Genuine_Divisor_Hits.md) 记
$$
 \begin{aligned}
 A&=-4h/3,\qquad b=8h(h-9C)/27,\qquad e=k-At-b,\\
 L_1&=(4h/81)(-h^2+162hC+351C^2),\qquad M_1=4b^2-B^2b-8h,\\
 V&=8A-6B,\qquad W_1=8b-B^2,\qquad U_1=2h+702C.
 \end{aligned}
$$
将 $At+b$ 代替 $k$，余项为 $L_1 t+M_1$。因 $k,At+b=o(t^2)$，两次代入的差商为 $(3+o(1))t^2$。由 $L_1\sim-4h^3/81,\ M_1=O(h^4)$，
$$
 e\sim-L_1/(3t),\qquad 0<|e|\asymp h^3/|t|=o(h^2).
$$
保留 $e$ 代回原式，则
$$
 3e t^2+(L_1+eV)t+M_1+eW_1+4e^2=0 .
$$
取带符号平方根 $S=-(6et+L_1+eV)\sim L_1$，所以
$$
 S^2=(L_1+eV)^2-12e(M_1+eW_1+4e^2).
$$
直接展开得精确恒等式
$$
 \begin{aligned}
 (L_1+eU_1)^2-S^2=e\bigg[&
 h^2\left(\frac{106496}9 C^2-\frac43 e\right)
 +h(24576 C^3+2520Ce-96)\\
 &+492756C^2e+48e^2\bigg].                                      \tag{9}
 \end{aligned}
$$
其中 $U_1$ 使括号里 $h^4,h^3$ 的系数消失。因和因子 $\sim2L_1$，有
$$
 |S-L_1-eU_1|\ll |e|(C^2+|e|)/h .
$$
令 $P=c^2d^4$。$Ph,PC,Pt,P^2 k,27P^2 e$ 均为整数，所以 $81P^3(S-L_1-eU_1)$ 为整数。其绝对值至多为常数乘
$$
 X^{7\lambda+18\beta+3\tau-2}+X^{3\lambda+18\beta+8\tau-5}=o(1).
$$
因此 (9) 的括号为零。由于 $C=o(h), e=o(h^2)$，先除以 $h^2$ 可知 $e\sim(26624/3)C^2$。再代回得
$$
 e-(26624/3)C^2=O(C^3/h).
$$
由 $|e|\asymp |t|^5/X^3\asymp C^2$ 知 $|t|\asymp X^{3/5+4\lambda/5}$。于是
$$
 P^2 C^3/h\ll X^{-1/5+32\lambda/5+12\beta}=o(1).
$$
乘 $27P^2$ 后再次由整性得 $e=(26624/3)C^2$。此时 (9) 括号的二次项消失，一次项与常数项均为正，矛盾。

## 四、复算和边界

[整数复算程序](scripts/secant_sharp.py) 只用标准库。第一部分核验模 109 的不可约证书。第二部分取 $X=2^{12000},\lambda=1/200,\ \beta\in\{0,.01\},\ \tau\in\{.5,.53\}$，逐项按 (6)–(8) 构造、整除、检查原乘积与最近平方。可在本阶段目录运行 python -B scripts/secant_sharp.py，见 [复算结果](checks/secant_sharp.expected.txt)。四个例子是对公式的有限校验，定理的渐近量词由上文证明。

第二节说明在 $\sqrt X$ 附近最小间距发生变化。第一节的整数 $W$ 分支仍受原下界限制，而非零 $H$ 的新分支能产生更接近平方的真乘积分解。第三节利用精确命中消去更多项，未给出新范围的最佳间距。第二、三节是独立新推导，待交叉审查。本文未提高 $N(T)$ 的真解下界。
