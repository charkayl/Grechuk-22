# 三次值的粗除子，同时指定被除数参数和除子模类

本页研究 $n>0,\ x=-n,\ u>0,\ v=(n^3+2)/u,\ \Delta=v-u$。若 $\Delta=y^2$ 是整数平方，取 $z=u$ 即得原式。以下结论覆盖任意有限组允许的局部开条件。实相位的另两种估计见 [三次族](Irving_Cubic.md) 和 [六次族](Irving_Phase.md)。

## 1. 结论与所用原文

记 $\delta=1/321$，$P^-(u)$ 为最小素因子。固定非空开区间 $I\subset(1,2)$。对一切足够大的 $X$，整数 $1\le m\le X^\delta/6$ 和模 $m$ 的任意两类 $r,t$，其中 $(t,m)=1$，有

$$
\#\left\{ n\in XI\cap\mathbf Z:
\begin{array}{l}
 n\equiv r\pmod m,\quad
 \exists\ u\mid n^3+2,\quad u\equiv t\pmod m,\\
 X^{1+\delta}<u<X^{1+2\delta},\quad P^-(u)\ge X^\delta,\\
 \exists\ \text{素数 }k\mid u,\quad X^{3\delta}<k\le X^{4\delta}
\end{array}
\right\}\gg_{I,\varepsilon} X/m^{2+\varepsilon}.
\tag{1}
$$

这里 $\varepsilon>0$ 任意，常数与各模类无关。还可把 $u$ 截在任一固定正宽度的指数子区间内。若只取一倍区间 $A^3<u<2A^3$，其中 $X^{1+\delta}\le A^3\le X^{1+2\delta}/2$，下界再除以 $\log X$。对任意一批不同的 $(r,t)$，相应的下界可以相加，计不同的 $n$ 时仍只损失绝对常数。这来自每个 $n$ 的粗除子总重数界，而非独立性假设。

依据 [D. R. Heath-Brown, The Largest Prime Factor of $X^3+2$](https://doi.org/10.1112/plms/82.3.554)（下称 HB，页码按 [Oxford 开放稿](https://ora.ox.ac.uk/objects/uuid%3A141ff1ff-9698-4f09-a74c-8cdeb78df8ce/files/mc4c1fec12cd34ddb7ec70272d6cc0fed#page=1)）及 [A. J. Irving, Lemma 2.3](https://arxiv.org/pdf/1412.0024#page=5)。Irving 引述的是无附加同余的下界筛加权和 $\ge(9.2\cdot10^{-8}+o(1))X$。这里不沿用该数值。式 (1) 是下文重作误差与主项所得的附加结论。外部输入为 HB Theorem 2 及 §5 的 $k=2,D=1$ 特例，§2 式 (2.7)–(2.8) 的一维下界筛，§6 的素理想定理估计和 Lemma 9 的 Mertens 乘积。分项核对见下。

## 2. 模类和计数盒

令 $M=\operatorname{lcm}(6,m)\le X^\delta$。把 $r,t$ 任意提升为模 $M$ 的类，仍令 $t$ 可逆。记 $\theta=\sqrt[3]2$，在 $\mathbf Z[\theta]$ 取
$$
 \alpha=a+b\theta+c\theta^2,\quad u=N\alpha=a^3+2b^3+4c^3-6abc,\quad q=a^3-2b^3.
$$
模 $M$ 至少有 $\gg_\varepsilon M^{2-\varepsilon}$ 个三元组满足
$$
 u\equiv t\pmod M,\qquad (q,M)=1.
 \tag{2}
$$
证明如下。

* 在 $2^e$ 上任取 $b,c$，唯一奇 $a$ 可解，因 $\partial_a u$ 为奇数。
* 在 $3^e$ 上，模 9 的六个单位由 $(1,0,0),(0,1,0),(1,0,1)$ 和它们的负给出，且 $3\nmid q$。固定对应模 3 的三元组，任意模 9 提升不改变 $u\bmod 9$。在这三个代表上，$\nabla u/3=(a^2-2bc,2b^2-2ac,4c^2-2ab)$ 都有单位分量。因此在其模 3 邻域令三元组为代表加 $3\mathbf v$，映射 $(u-t)/9$ 对 $\mathbf v$ 有单位偏导，逐位提升得 $\gg3^{2e}$ 个解。$e=1$ 单独直接取代表。
* $p>3$ 时，代数 $\mathbf F_p[\theta]$ 按 $T^3-2$ 的分解型分成有限域的积。每个非零范数纤维的大小相应为 $p^2+p+1,p^2-1,(p-1)^2$。$q=0$ 至多给 $3(p-1)+1$ 种 $(a,b)$，每对至多三个 $c$。故 $p\ge13$ 时留下 $p^2+O(p)>0$ 个解。$p=5,11$ 用 $b=c=0$ 取立方根，$p=7$ 时 $2$ 非立方，仅 $(0,0)$ 需剔除。Euler 齐次恒等式确保 $\nabla u$ 有单位分量，每步提升增至 $p^2$ 倍。

中国剩余定理及 $\prod_{p\mid M}(1-O(1/p))\gg_\varepsilon M^{-\varepsilon}$（小素数单列）给出 (2)。

固定一个这样的三元组类，在下列盒内计数
$$
 1.01A<a\le1.02A,\qquad .01A<b,c\le .02A,\quad N=X^{(1+2\delta)/3}.
 \tag{3}
$$
直接代入得 $A^3<q,u<2A^3$，且 $1\le\alpha/u^{1/3}<1+\theta+\theta^2$。后一条件保证每个主理想只出现一次，见 HB (2.13)。以下要求 $q$ 无平方因子且有两个素因子
$$
 N^{5/7}<q_1\le N^{5/7+\delta},\qquad N^{6/7}<q_2\le N^{6/7+\delta}.
 \tag{4}
$$
若有多种选择，用其中固定一对。由于 (2)，$(6,q)=1$。再要求
$$
 C=b^2-ac,\quad D=a^2+bc,\qquad (CD,q)=1.
\tag{5}
$$
因此 $(ab,q)=1$。据 [HB Lemma 4、§3 式 (3.1)–(3.3)](https://ora.ox.ac.uk/objects/uuid%3A141ff1ff-9698-4f09-a74c-8cdeb78df8ce/files/mc4c1fec12cd34ddb7ec70272d6cc0fed#page=12)，$(q,u)=(C,u)=1$，且 $J=(\alpha)\mid(n+\theta)$ 等价于唯一剩余类
$$
 n\equiv k_J=-B/C\bmod u,\qquad B=2c^2-ab.
$$
特别地 $\mathbf Z[\theta]/J\simeq\mathbf Z/u\mathbf Z$，$J$ 的每个素理想因子均为一次，且不可能出现两个不同但同范数的素理想。

## 3. 好的 $(a,b)$ 有正比例

本节证明对固定的两类 $a,b\bmod M$ 且 $(q,M)=1$，盒内满足 (4) 的平方自由 $q$ 给出
$$
 \sum_{a,b}\ \prod_{p\mid q}(1-2/p)\ \gg A^2/M^2.
 \tag{6}
$$
这里无需假定多项式素值。证明用 HB Lemma 10 的短 Fourier 论证，以下重写以允许平移格和小幂模数。

先固定大常数 $P$，以
$M'=M\prod_{p\le P,\ p\nmid M}p^2$
分组，去掉这些 $p$ 的 $p^2\mid q$。所留 $(a,b)\bmod M'$ 的类数 $\gg (M'/M)^2$，隐常数独立于 $P$。事实上在新加入的每个 $p\ge5$，若 $p\mid b$ 则还需 $p\mid a$ 才有 $p^2\mid q$，否则 $a/b$ 是模 $p^2$ 的至多三个立方根之一，坏比例至多 $4/p^2$。

对每对 (4) 的素数令 $R=q_1q_2$，取任一 $w^3\equiv2\bmod R$。对固定的剩余类写 $a=a_*+M'i,\ b=b_*+M'j$，变为一条 $i-wj\equiv d\bmod R$ 的同余。$(M',R)=1$。若两段整数各长 $L_1,L_2=.01 A/M'+O(1)$，直交展开所得主项为 $L_1 L_2/R$。非零频误差的绝对值至多
$$
 \ll \sum_{\substack{0<|h|,|\ell|\le R/2\\
                  \ell\equiv-wh\bmod R}}\frac{R}{|h\ell|}.
$$
因 $w$ 可逆，$\ell\ne0$。每一项满足 $R\mid \ell^3+2h^3$，右侧整数非零，故对一切 $R,w$ 加总的误差为 $O_\varepsilon(N^{11/7+2\delta+\varepsilon})$，这里用除数界及每个 $R$ 至多九个根。由 HB §6 素理想定理，记 $g(p)=\#\{w\bmod p:w^3=2\}$，则
$$
 \sum_{N^\beta<p\le N^{\beta+\delta}}\frac{g(p)}p
   =\log(1+\delta/\beta)+o(1),\qquad \beta=5/7,\ 6/7.
$$
故主项合计 $\gg A^2/(M')^2$，一致压倒误差，因 $M\le X^\delta,\ A\ge X^{(1+\delta)/3}$，且 $P$ 先固定。每个 $(a,b)$ 的计数重数有绝对上界，由 $q\ll N^3$ 及 (4) 即知。汇合所有允许的类，得 $\gg A^2/M^2$ 对，常数独立于 $P$。

当 $P<p\le A^{1/10}$ 且 $p\nmid M$ 时，按模 $Mp^2$ 计数，$p^2\mid q$ 的对数 $\ll A^2/(M^2p^2)$，因为 $Mp^2\ll A$。取 $P$ 足够大后损失至多上述下界的一半。再考察 $p>A^{1/10}$。

* $p\mid(a,b)$ 时，忽略模 $M$ 条件总计 $O(A^{1.9})$ 对。
* 其余 $p^2\mid q$ 时，若 $p\ne q_1,q_2$，则 $p^2q_1q_2\le q$，故 $p\ll A^{5/7}$。若相等，则 $p\le N^{6/7+\delta}< A^{.87}$。逐 $b$ 用至多三个模 $p^2$ 的类，损失
$\ll\sum_{A^{.1}<p\le A^{.87}}(A+A^2/p^2)\ll A^{1.9}$。

这些均是 $o(A^2/M^2)$。最后，按模 $Mp$ 计数给出 $5\le p\le A^{.1}, p\nmid M$ 时 $p\mid q$ 的对数 $\ll A^2/(M^2p)$，大素因子个数本身有界。故在所有对上 $\sum_{a,b}\sum_{p\mid q}p^{-1}\ll A^2/M^2$。在保留的正比例子集上内和有界，因而其乘积 $\prod_{p\mid q}(1-2/p)\gg1$，证得 (6)。

## 4. 下界筛的主项

令 $K\mid J$ 跑过范数 $X^{3\delta}<k\le X^{4\delta}$ 的一次素理想，$L=J/K$。令 $Q$ 是所有 $p<X^\delta$ 的乘积，$\lambda_d$ 是 HB (2.7)–(2.8) 中水平 $X^{3\delta}$ 的下界 Rosser 权。定义
$$
 \Lambda(L)=\sum_{d\mid(Q,NL)}\lambda_d
   \ \le\ {\bf1}_{P^-(NL)\ge X^\delta}.
$$
若 $p\mid NL$，由 §2 可知只有一个范数 $p$ 的理想因子可选。故求和等价于遍历 $\mathfrak d\mid L$，其范数 $d$ 无平方因子且 $d\mid Q$。取非零光滑 $0\le\psi\le1$，支于 $I$。考察
$$
 S=\sum_{a,b,c}\sum_{K\mid J}\Lambda(L)
    \sum_{\substack{n\equiv k_J\bmod u\\ n\equiv r\bmod M}}\psi(n/X),
 \qquad S_0=\sum_{a,b,c}\sum_{K\mid J}\Lambda(L)/u.
$$
这里 $a,b,c$ 均在已定单个模类，满足 (3)–(5) 及 $q$ 平方自由。由 CRT 与 Poisson，零频即 $X\widehat\psi(0)S_0/M$。

依 [HB §6](https://ora.ox.ac.uk/objects/uuid%3A141ff1ff-9698-4f09-a74c-8cdeb78df8ce/files/mc4c1fec12cd34ddb7ec70272d6cc0fed#page=21)，固定 $a,b,K,\mathfrak d$，必有 $(kd,Mq)=1$。反过来满足该互素条件的一次 $K$ 及由范数互异的一次素理想组成的 $\mathfrak d$ 均可列入。因 $\theta$ 在这些奇素理想可逆，$K\mathfrak d\mid J$ 给出唯一 $c\bmod kd$。对每个 $p\mid q$，(5) 删去两个不同的 $c\bmod p$，因为 $C=D=0$ 会导致 $a^3=-b^3=2b^3\bmod p$，与 $(3ab,q)=1$ 矛盾。容斥和单调区间上的部分求和给出
$$
 S_0=\frac1M\sum_{a,b} I(a,b)\prod_{p\mid q}(1-2/p)\,
 \sigma_1(qM)\sigma_2(qM)+O_\varepsilon(X^{7\delta+\varepsilon}/A),
 \qquad
 I(a,b)=\int_{.01A}^{.02A}u(a,b,c)^{-1}dc\asymp A^{-2}.
$$
确切地说，每条 $c$ 级数的误差 $O(A^{-3})$，有 $O_\varepsilon(X^\varepsilon)$ 条容斥项，$K,\mathfrak d$ 总数 $O_\varepsilon(X^{7\delta+\varepsilon})$，$a,b$ 按 $O(A^2)$ 对计即可。两因子为
$$
 \sigma_1=\sum_{\substack{X^{3\delta}<p\le X^{4\delta}\\p\nmid qM}}g(p)/p
      =\log(4/3)+o(1),\qquad
 \sigma_2=\sum_{d\mid Q}\lambda_d\,g_{qM}(d)/d,
$$
其中 $g_{qM}$ 乘性，在 $p\mid qM$ 取零，其余素数取 $g(p)$。删去的素数使一维筛上界条件变弱，HB §6 证明的
$\prod_{w\le p<z}(1-g(p)/p)^{-1}\le(\log z/\log w)(1+O(1/\log w))$
对 $g_{qM}$ 仍一致成立。因筛参数为 3，HB (2.8) 和 Lemma 9 给出
$$
 \sigma_2\gg\prod_{p<X^\delta}(1-g_{qM}(p)/p)\gg1/\log X.
$$
代回 (6)，上列误差可忽略，得
$$
 S_0\gg\frac{1}{M^3\log X}.
 \tag{7}
$$

## 5. 非零频的一致估计

采用 $e(z)=\exp(2\pi iz)$，$e_q(z)=e(z/q)$，横线表示对应模的逆。令
$$
 E=2a^2c+4bc^2-4ab^2,\qquad CE=-ab\,u-Bq.
$$
所以 $qk_J\equiv E\bmod u$。若 $n_*$ 代表 $n$ 的 CRT 类，写 $n_*=r+Mm_*$，则
$$
 m_*\equiv(E-rq)\overline{Mq}\pmod u,\qquad
 \frac{n_*}{Mu}\equiv-\frac{(E-rq)\bar u}{Mq}+\frac{E}{Mqu}\pmod1.
\tag{8}
$$
这是互反公式 $\overline{Mq}/u+\bar u/(Mq)\equiv1/(Mqu)$ 的直接代入。特别地，对任意 $h\ne0$，
$$
 e(hn_*/(Mu))
 =\zeta_h\ e_q(h\,\overline M\,ab\,\overline C)\ e(hE/(Mqu)),
\qquad
 \zeta_h=e_M(-h(E-rq)\overline{uq}).
\tag{9}
$$
$\zeta_h$ 在已定三元组类上恒定，此处用到了提前要求 $q$ 在模 $M$ 可逆。

Poisson 的单项为
$\frac X{Mu}\widehat\psi(hX/(Mu))e(hn_*/(Mu))$。
置 $H=MA^3/X\ge X^\delta$，截断于 $|h|\le HX^\eta$ 的误差为任意幂小，$\eta>0$ 任意固定。去掉 (9) 前两个模相位后，剩余权对 $c$ 的上确界加总变差为 $O_\psi(H^{-1})$。事实上 $u\asymp A^3,\ |u'|\ll A^2$，$\widehat\psi(z)$ 及 $z\widehat\psi'(z)$ 有界，最后一个相位的指数及 $A$ 乘其导数均 $\ll |h|/(MA^3)\ll X^{-1+\eta}$。

固定 $a,b,K,\mathfrak d$。保留 $(C,q)=1$ 作为逆元定义域，只对 $(D,q)=1$ 作 Möbius 展开。对 $s\mid q,\ s\mid D$，$c$ 限于一条模 $Mskd$ 的级数，且 $(C,s)=1$ 自动。式 (9) 的有理模相位在 $s$ 上恒定。在 $q'=q/s$ 上剩下
$$
 \sum_{j\in J_0,\ (b^2-a(c_0+Mskd\,j),q')=1}
 e_{q'}\left(w\,\overline{b^2-a(c_0+Mskd\,j)}\right),
\tag{10}
$$
其中 $J_0$ 是任意子区间，长度至多 $B_0=1+A/(Mskd)$，$w=h\,ab\overline{Ms}\bmod q'$。此处先在原互素定义域写出 (9)，再把逆元相位按 (10) 延拓供容斥使用，延拓不须 $(u,q)=1$。

令 $q_i'=q_i/(q_i,s)\ (i=1,2),\ q_0'=q'/(q_1'q_2')$。[HB Theorem 2，§5 第 18–19 页](https://ora.ox.ac.uk/objects/uuid%3A141ff1ff-9698-4f09-a74c-8cdeb78df8ce/files/mc4c1fec12cd34ddb7ec70272d6cc0fed#page=19) 对 $k=2,D=1$ 适用，因 $q'$ 平方自由，各素因子 $>4$，分子为 1，分母在每个素因子上均为非常数一次式。若 $q'=1$ 则直接用第一项。于是 (10) 的绝对值至多常数乘
$$
 X^\eta\left\{
 B_0(q_0')^{-1/8}(q_0',h)^{1/8}
 +B_0^{3/4}(q_0')^{1/8}
 +B_0^{3/4}(q_1')^{1/4}
 +B_0^{1/2}(q_2')^{1/2}
 \right\}.
$$
由 (4)，$N^{10/7-5\delta}/s\ll q_0'\ll N^{10/7}$，且 $B_0^{1/2}s^{1/8}\ll N^{1/2}$。四项合计
$$
 \ll X^\eta B_0^{1/2}N^{3/7+\delta/2}(q,h).
\tag{11}
$$
对第一项用 $1/2-5/28+5\delta/8\le3/7+\delta/2$，对第二三项用 $B_0^{1/4}\ll N^{1/4}$。

部分求和后利用 $\sum_{1\le h\le HX^\eta}(q,h)\le HX^\eta\tau(q)$ 抵消 $H^{-1}$。同时
$$
 \sum_{K,\mathfrak d}\sum_{s\mid q} B_0^{1/2}
 \ll X^{O(\eta)}(N/M)^{1/2}X^{7\delta/2}.
$$
此式只需 $Mkd\le X^{8\delta}\ll N$、每个 $d$ 的可选理想至多 $3^{\omega(d)}$，以及 $\sum_{d\le D_0}d^{-1/2}\ll D_0^{1/2}$。计入 $O(N^2/M^2)$ 对 $(a,b)$ 得
$$
 S-\widehat\psi(0)\frac X M S_0
 \ll_{\psi,\varepsilon} M^{-5/2} X^{\xi+\varepsilon},
\qquad
 \xi=\frac{1+2\delta}{3}\left(3-\frac1{14}+\frac\delta2\right)
      +\frac{7\delta}{2}=0.9936985324\ldots.
\tag{12}
$$
这里先取足够小的 $\eta$ 吸收到 $\varepsilon$。因 $1-\xi-\tfrac32\delta>0.00162$，(7) 主项一致压倒 (12)，所以每个固定三元组类的单盒下界为 $\gg X/(M^4\log X)$。

## 6. 去权和合并

由筛权的逐点上界，仅保留 $P^-(NL)\ge X^\delta$ 即可把正的 $S$ 转为无权下界。固定 $n$，有 $n^3+2\le9X^3$，其范数至少 $X^\delta$ 的素理想因子按重数至多 963 个，范数超过 $X^{3\delta}$ 的至多 321 个（$X$ 足够大）。故 $(K,L)$ 选法至多 $321\cdot2^{963}$，与 [Irving 第 5 页](https://arxiv.org/pdf/1412.0024#page=5) 的粗重数界相同。盒的单位归一化排除了对同一个 $J$ 的重复计数。合并 (2) 的三元组类和 $\asymp\log X$ 个不交的 $u$ 倍区间，再按同一界去重，即得 (1)。合并多个不同的 $(r,t)\bmod m$ 后，给定 $n,J$ 仍只能落入其中一类，因此重数界不变。

## 7. 平方的有限局部条件

取 $n\equiv0,\ u\equiv1\bmod m$，则 $\Delta\equiv1\bmod m$。给定任意有限素数集，令 $m$ 为 40 与集合内各奇素数的最小公倍数，就同时有 $n\equiv0\bmod20$ 与每处 $\Delta\in\mathbf Z_p^{\times2}$。这用到奇素数上的 Hensel 提升和奇单位模 8 为 1 的 $2$ 进平方判据。式 (1) 给出 $\gg_m X$ 个不同 $n$。更一般地，任何在 $(n,u)$ 上非空的有限局部开条件，只要各处 $u$ 为单位，都可预先固定相容的模类后套用 (1)。

还可令素数集随 $X$ 增长。固定 $2,3,5,7$ 上述种子模类，设余下的素数集为 $\mathcal P$，其中 $p\ge11$，只要求
$$
 8\cdot3\cdot5\cdot7\prod_{p\in\mathcal P}p\le X^\delta/6.
$$
对每个 $p$ 取 $u\bmod p$ 的非零且 $u^2\ne2$ 的类。曲线 $uY^2=T^3+2-u^2$ 光滑，唯一无穷点有理。[Hasse 界，Sutherland Theorem 7.3](https://math.mit.edu/classes/18.783/2022/LectureNotes7.pdf#page=2) 给出至少 $p-2\sqrt p-3$ 个 $Y\ne0$ 的仿射点。每个 $T$ 恰对应两个这样的 $Y$ 或零个，所以至少 $(p-3)(p-2\sqrt p-3)/2$ 对 $(n,u)\bmod p$ 使 $\Delta$ 成非零平方。由 CRT 和 §6 合并，得 $\ge X^{1-o(1)}$ 个不同 $n$，在所有这些素数上同时为局部单位平方。这里可用 $\#\mathcal P=O(\log X/\log\log X)$ 及 (1) 的任意小 $\varepsilon$。特别地，对任意固定 $0<c_*<\delta$，素数定理允许覆盖所有 $p\le c_*\log X$。

若保留 §2 的乘积损失而不吸收进 $\varepsilon$，最后一个下界还可写为
$$
 \gg_I X\,2^{-\#\mathcal P}
       \exp\left(-C\sum_{p\in\mathcal P} p^{-1/2}\right)
$$
其中 $C>0$ 是绝对常数。因为对每个 $p\ge11$，§2 的三元组数为下界 $p^2(1-O(1/p))$，且有限个小素数可单列。这里保证的是同一对 $(n,u)$ 对指定的各局部域同时可解。剩余的整数平方条件仍须另证。


## 8. 相关进展与复算

[Ivan Ermoshin, The largest prime factor of an irreducible cubic polynomial, 2026](https://arxiv.org/abs/2602.03642) 将最大素因子结论推广到任意首一不可约整系数三次式，所得指数依赖多项式。该文的主定理不直接给 (1)。例如为施加同余而代入 $n=20j$ 会得到首项系数 8000；即便单独得到一个大素因子，也不能由此指定除子的窄区间、粗度及模类。本文使用了 §1 列出的原始输入，未用这一推广作推理前提。

[verify_irving.py](verify_irving.py) 可复算 (8)–(9) 的互反同余、两份实相位附录的整除恒等式及指数余量。它只做有限算术检查。筛下界和指数和的证明依赖正文。
