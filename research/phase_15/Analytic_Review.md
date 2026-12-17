# 独立复核及一个带正主项的平方检测恒等式

## 一、固定弧形与正测度

[Positive_Mass_Arcs.md](Positive_Mass_Arcs.md) 的定理及其第 4 节限定的障碍通过复核。关键细节如下。

* 自相关的四重卷积有八个一次因子，端点阶为七，左右两边二阶导均最终为正；Fourier 变换衰减八次幂已足以在整个实轴使用所列微分。分子绝对值至少 $1-e^{-r/4}$，故 $\rho$ 无实零点，$1/\rho(F)$ 与各阶导数最多多项式增长。取 A 的顺序无循环，它可在固定 $\psi$ 后继续增大。
* $m_J$ 的首项是 $J^4$，选择 J 后两系数均正。固定 $u,v$ 后 $\int G\,ds=0$ 的等式精确，$\psi(s-J)$ 与乘多项式都不扩大频谱支集。$q=KZ$ 端点也不留非零频。每个 $z\bmod q$ 类的相位是常数，故不涉及原格与全 w 格的相差因子。
* 复原 $e(-2t/T^{12})$ 时在原格留有一个不依赖整数变量的相位，故可以对完整的 $S_T$ 使用 $T^{-12}\|S_T\|_1$ 而不把误差逐个整数点相加。每一 Fourier 系数上界 $O(XY)$ 对所有整数水平均成立，z 实权不紧支没有问题，每对 x,y 固定后至多两个 z。故 $T^{-12}(XY\cdot XYZ)^{1/2}=T^{-2}$ 正确。
* 无权小段版本的合计误差为 $O(T^{12}\cdot T^{-12}\cdot T^{13}\cdot T^{-16})=O(T^{-3})$。这是极细的可测子集。若改回一个完整矩形弧，非零指数型整函数的零点计数为 $O(R)$，与 $F(u,v,s)$ 为二次造成的 $\gg R^2$ 个真实零点相冲突。反向带宽必要性使用全部大实数 Z、全部 q 及全部 z 剩余类的逐类消去，不能推为任意有符号和的障碍。

特别核对了正主项问题。删去任意 $q\le o(Z)$ 虽然不改变弧测度极限，却没有评估未覆盖的区域。若以保留正主项的标准主弧替换小 q 弧，补集将同时扣去相同的一份。下面第三至五节给出另一个从同一逐类公式出发、保留主项并精确显示剩余误差的恒等式。

## 二、素幂计量及筛的量词

[Prime_Audit.md](Prime_Audit.md) 采用 [Prime_Root_Balance.md](Prime_Root_Balance.md) 的 $X,U,Y,\mathcal S,\mathcal Y_P,R_P,R,Z(I),j$ 等记号。反审结论是，(A)、(B) 可由原有输入推出，(F) 的模数写法需要以下小修正。

1. **应使用最小公倍数。** $l$ 中允许含 $p_0<q\le z_0/2$ 的素数，这些 q 也整除 $m_0$。因此文中“$m_0 l$ 的平方自由模数”须理解为
$$
       [m_0,l]=m_0 l_{>z_0},\qquad l_{>z_0}=\prod_{\substack{q\mid l\\q>z_0}}q .
$$
预筛的根数已经恒为二，只对 $l_{>z_0}$ 另作 CRT 平均。此修正只缩小模数，不改变 (F)。实际上 $[m_0,l]\le X^{10^{-6}+o(1)}<U^{.00022/3}$。下面明确给出误差传递。
2. 固定 $0<\lambda<2/321$，当 X 充分大，统一对 $0\le b\le(\log\log X)/2$ 有 $T_{\rm cof}=20e^b<z_0/2$。$a\le T_{\rm cof}$ 的每个素因子均在固定非零平方的预筛段内，故在含重数的模 a 上有 $2^{\omega(a)}$ 个根。(F) 的 l 平方自由、$(l,aM)=1$，且 $al\le20\sqrt{\log X}\, B^{1/5}<B$，可对每个 P 用 (C)。对 $\mathcal S'$ 的条件事件和模 $[m_0,l]$ 上的函数 $r_{l_{>z_0}}(s)/l_{>z_0}\in[0,1]$ 整体使用 XIV 输入，除以筛选概率后误差 $O(X^{-10^{-5}+o(1)})$。由于 $R_P=(1+O(e^{-.022r}))2^r\eta$，加权平均与逐 P 平均相差 $O(e^{-.022r})$。结合 (C) 的相对误差即得 (F) 的 $O(e^{-.015r})$，不依赖所选区间或 a,l。这里没有对 $X^{1-o(1)}$ 个样本逐个使用 CRT 期望。
3. 对 $p\mid M$，附加的 $p^2,p^3$ 逆元测试只作用于模 $M/p$ 的根集。令 $y=y_0+p^{i+1}t,\ i=1,2$，逐个提升根处理，t 在模 $M/p$ 的区间比例为 $\eta/p^i$。故 (D) 第一项有界，第二项 $\ll (\log H)\cdot r/z_0^2\ll1$，已覆盖 $\nu\ge2$ 的全部高赋值。对 $p\nmid M$，$\nu\ge3$ 时的粗根数界给 $\ll\sum_p(\log p)/p^2$；$\nu=2$ 的额外项由 $p^2\mid s$ 和预筛处理。失败样本只对非零 j 估计 $O(e^{-.003r}\log H)=o(1)$，不能以此删除真根的 $\Psi_M(D_b)$ 项。真根在 $B$ 以下的贡献才是 $\ll B/(2^r\eta)=o(1)$。
4. 筛权所用 $[d,e]\le Q^2$，$\sum|\lambda_d|\le O(Q^2)$ 给单 a 累积误差 $O(Q^4e^{-.015r})$。因 $\log Q=r/2000$，再乘 $T_{\rm cof}\log X$ 后仍趋零。Euler 下界中 $\log z=r/20000$，$(\log z_0)(\log z)\asymp\log X$。$\sum g(q)\log q\le 2\log z+O(1)$ 所用的是全体平方自由乘积上的概率，限制 $d\le Q$ 前按 Markov 至少保留一半，方向正确。大于 B 的素数底 p 不能等于筛素数 $q\le z$，故写 $|j|=t p^\nu$ 后，$a$ 吸收所有 $>p_0$ 的 t 素因子（含重数）即足够。小于等于 B 的底 p 虽然可有高次，逐 P 至多 $O(T_{\rm cof} B\log H)$ 种 y，乘单样本最大漏权 $O(\log H)$ 后仍可忽略。因而 $\mathcal R_b\ll (1+b)^2$ 一致。
5. $Z(I)/R\ll(2^r\eta)^{-1}$ 使 (E) 中的 $(Z/R)\log H=o(1)$，但并不使 $\Psi_M(D_b) Z(I)/R$ 可忽略。对数恒等式由每个非零整数 j 的素幂展开直接给出，故减掉尾项的负号无误。取 $b=L^{1/3}$ 时 $(1+b)^2=o(L)$；原 $b=L/2$ 不能作此简化。删去 $O(X^{1-\sigma})$ 个样本、其余加 $1+O(X^{-\sigma})$ 正权时，必须在同一预筛规则下重算 R 与 Z。按原稿先独立估计所有非零 j 项再比较删权扰动，确实足够。这只排除了在非空真根删除后仍精确复制该强统计的某些情形，没有给出中心区间先验下界。


## 三、保留主项的精确正核

### 3.1. 算术系数及恒等式

对任意正整数判别式 $D\equiv0,1\bmod4$，定义
$$
 \rho_q(D)=\#\{w\bmod 2q:w^2\equiv D\bmod 4q\},\quad
 a_q(D)=\sum_{d\mid q}\mu(q/d)\rho_d(D).
$$
这里的 $\rho_q$ 是根数，与第一节实变换无关。对原题 $D=y^4-4x^3+8$，有精确等式
$$
 a_q(D)=\frac1q\sum_{a\bmod q}^{*}\sum_{z\bmod q}e_q(a(F-2)).
                                                               \tag{1}
$$
因为 $w=2z+y^2\bmod 2q$ 恰遍历所需奇偶性的类，且 $w^2-D=4(F-2)$。故 $\rho_q$ 是模 q 的 z 根数。用 Ramanujan 和的除数恒等式，或者先把全部分子约分再作 Möbius 反演，即得 (1)，包括偶模数。

设
$$
 f(t)=(8\pi t^2-2)e^{-\pi t^2},\qquad
 G(t)=\sum_{b\ge1} f(b^2t)\quad(t>0),\qquad G(0)=1.
$$
**定理。** $G$ 在零点光滑，$G-1$ 在零点平坦，且无穷处连同各阶导数快速衰减。每个上述 D 均满足
$$
 \boxed{\displaystyle
    \mathbf1_{\square}(D)
      =\frac1{\sqrt D}\sum_{q\ge1} a_q(D)\,G(q/\sqrt D).}            \tag{2}
$$
级数绝对收敛。另有 $G(t)>0$ 对所有 $t\ge0$，这一正性在 §3.3 含一个有限有理数核验。(2) 本身不依赖该核验。正的是核，算术系数仍可有两种符号。尤其 (2) 不允许直接截去大分母取得真下界。

这个等式由 [Soundararajan–Young《The Prime Geodesic Theorem》§2 的 Zagier 系数](https://arxiv.org/pdf/1011.5486#page=4) 所具的 Poisson 对称性得到。下面重证所有需要的恒等式，尤其包括非基本判别式和平方例外。此处不主张一般的 Zagier 函数方程是新发现。实际用途在于直接把原 z 格的合并分子系数 (1) 送入一个在零点保留主项、无需另估第三对偶频的固定核。

### 3.2. 推导

唯一写 $D=d m^2$，d 是正基本判别式，允许 $d=1$。记 $\chi=\chi_d$ 为 Kronecker 特征，$d=1$ 时它在所有整数恒为一。置
$\lambda_n=\sum_{b^2 q=n} a_q(D)$ 于正整数 n。则
$$
           \lambda_n=\sum_{\substack{a b\mid m\\a b^2\mid n}}
                  \mu(a)\chi(a)b\,\chi(n/(a b^2)).                \tag{3}
$$
给出局部证明。令 $j=v_p(m)$，则
$$
 \sum_{k\ge0}\rho_{p^k}(D)u^k
  =(1+u)\left(\sum_{l=0}^{j-1}(pu^2)^l
                 +\frac{(pu^2)^j}{1-\chi(p)u}\right).             \tag{4}
$$
奇 p 在 $k\le2j$ 时根数为 $p^{\lfloor k/2\rfloor}$；$k>2j$ 时除掉 $p^{2j}$ 并去掉平方单位，根数为 $p^j\rho_{p^{k-2j}}(d)$。基本判别式在正层上的根数依 $\chi(p)=1,-1,0$ 分别为恒二、恒零、首层一其余零。

在 p 为 2 时，基本奇判别式模八为一或五，模 $2^{k+2}$ 的四个单位根在模 $2^{k+1}$ 下给两个类，或无根。基本偶判别式模十六为八或十二，故也符合首层一其余零。对 $j\ge1$，$w=2v$ 后数模 $2^k$ 的 $v^2\equiv D/4$。前 $2j-2$ 层同零剩余类。第 $2j-1,2j$ 层再令 $v=2^{j-1}v'$，分别对 $v'$ 模二、模四的平方作限制，二者都恰规定一个奇偶性，根数为 $2^{j-1},2^j$。$k>2j$ 时除掉 $2^{2j}$ 得到 $2^j\rho_{2^{k-2j}}(d)$。所以 (4) 对所有素数成立。根数乘性由 CRT 得到，2 处单独处理 w 的奇偶性即可。把 (4) 乘 $(1-u)/(1-u^2)$ 再展开，得到 (3)。

将 (3) 延拓至所有整数 n，特别 $\lambda_{-n}=\lambda_n$，
$$
 \lambda_0=
 \begin{cases}
 0,&d>1,\\
 \sum_{ab\mid m}\mu(a)b=m,&d=1.
 \end{cases}
$$
因此 $\lambda_0=\sqrt D\,\mathbf1_{\square}(D)$。对任意 Schwartz 函数 h，二次本原偶特征的 Poisson 公式为
$$
 \sum_{n\in\mathbb Z}\chi(n)h(n/R)
     =\frac R{\sqrt d}\sum_{n\in\mathbb Z}\chi(n)\widehat h(nR/d)
     \quad(R>0).
$$
这里用 $\sum_{x\bmod d}\chi(x)e_d(nx)=\sqrt d\,\chi(n)$ 的正基本判别式二次 Gauss 和公式。$d=1$ 即通常 Poisson。对 (3) 中固定 a,b，取 $R=m\sqrt d/(a b^2)$。变换后前系数 b 变为 $m/(ab)$，参数对应把 b 换成 $m/(ab)$。这是 $ab\mid m$ 上的对合。因此
$$
  \sum_{n\in\mathbb Z}\lambda_n h(n/\sqrt D)
     =\sum_{n\in\mathbb Z}\lambda_n\widehat h(n/\sqrt D).
$$
取 $h=f$。由高斯变换的二次微分直接有 $\widehat f=-f,\ f(0)=-2$。左右两侧互为相反数，故都为零，移去零项并配对正负 n 后得到 (2)。多项式增长与高斯衰减保证交换和式合法。

记 $\Phi(x)=(8x^4-2)e^{-x^4}$。它是 $2(-x e^{-x^4})'$，积分为零。令 $u=\sqrt\pi t$，普通 Poisson 给
$$
       G(t)=1+u^{-1/2}\sum_{n\ge1}\widehat\Phi(n/\sqrt u).         \tag{5}
$$
所以 $G-1$ 连同任意固定阶导数在零点均比任何正幂小，大 t 时直接按原级数估计。另有
$$
                 \int_0^\infty G(t)\,dt=\zeta(2).
$$
这来自 $\sum b^{-2}<\infty$ 和 $\int_0^\infty f=-\widehat f(0)/2=1$。

### 3.3. 正性的有限核验

$\Phi'(x)=8x^3(5-4x^4)e^{-x^4}$，半轴上的两个非零极值出现在 $x^4=(6\pm\sqrt{21})/4$，因 $\Phi''(x)=8x^2(15-48x^4+16x^8)e^{-x^4}$。两处 $x^4$ 分别在 $(.35,.36)$、$(2.64,2.65)$。前者 $|\Phi'|<10$，后者 $<7$，直接用 $e^{-.35}<.71,\ e^{-2.64}<.072$ 即可。因此 $\|\Phi''\|_1<68$。由 (5) 分部积分两次，当 $0<u\le.07$ 时
$$
                 |G(t)-1|\le 68\sqrt u/24<1 .
$$
$u\ge.5$ 时各项非负且第二项严格正。余下 $u\in[.07,.50]$ 只需保留 $b=1,\ldots,5$，其余各项为正。每项是 $L(b^2u)$，其中 $L(z)=(8z^2-2)e^{-z^2}$。在正半轴上 L 先增后减，故小区间上的下界取于两端之一。以下独立的 Python 有理数证书逐一核验 43 个长 .01 的闭区间。$x=z^2$ 时用 $(1-x/64)^{64}\le e^{-x}$ 于 $0\le x\le8$，负系数时改用 $e^{-x}\le(1+x/16)^{-16}$。核验已执行，所有断言成立。


```python
from fractions import Fraction as F
def lower(z):
    x = z*z
    c = 8*x-2
    if c < 0:
        return c/(1+x/16)**16
    if x > 8:
        return F(0)
    return c*(1-x/64)**64
for i in range(7,50):
    bound = sum(min(lower(F(i*b*b,100)), lower(F((i+1)*b*b,100)))
                for b in range(1,6))
    assert bound > F(4,25)
```


## 四、按第三坐标保留实密度和主项

以下 $X=T^4,\ Y=T^3,\ Z=T^6$，
$D=y^4-4x^3+8,\ d_\infty(u,v)=\sqrt{v^4-4u^3}$。
固定任意非负非零 $\tau\in C_c^\infty((-1.1,-.9)\times(.9,1.1))$。令 $V=d_\infty\tau$。固定 $K,r$ 如 [Positive_Mass_Arcs.md](Positive_Mass_Arcs.md)，采用其弧形构造及其中的 $A,\rho,C_0,\kappa$（A 将取得足够大）。

**命题。** 可以选固定非负 Schwartz 权 W，第一、二坐标支于上述矩形，并在该矩形内同时满足
$$
 \begin{aligned}
    \int_\mathbb R W(u,v,s)\widehat\kappa(F(u,v,s))\,ds
       &=\tau(u,v),\\
    \sum_{s:F(u,v,s)=0}\frac{W(u,v,s)}{|F_s(u,v,s)|}
       &=\tau(u,v).
 \end{aligned}                                                     \tag{6}
$$
第二式是精确实密度。左端有效权在 s 方向的频谱仍紧含于 $(-1/K,1/K)$。若 $I_T(Q)$ 记 $1\le q\le Q$ 的所有中心弧上 $\kappa S_T$ 的有符号积分和，$1\le Q\le KZ$，则
$$
 I_T(Q)=\frac1Z\sum_{x,y}\tau(x/X,y/Y)\sum_{q\le Q}a_q(D)+O(T^{-2}).
                                                                    \tag{7}
$$
同时完整圆积分满足
$$
 \mathcal N_T:=\int_{\mathbb T}S_T(\alpha)d\alpha
   =\sum_{x,y} V(x/X,y/Y)\mathbf1_\square(D)+O(T^{-5}).
                                                                    \tag{8}
$$
以上 W、$\kappa$ 均无需随 T 或 q 调整。

**证明。** 记 $s_\pm=(-v^2\pm d_\infty)/2$。在闭矩形上取非负 Schwartz 函数 $\psi(s)$，其频谱紧含于 $(-1/K,1/K)$，并在所有 $s_+(u,v)$ 上严格为正。取一个低带宽光滑频谱的逆变换，在零点非零，横向放宽后取模平方即可。对 s 方向的函数 P 记
$$
  B(P)=\int(A^2-F^2)P\,ds,\qquad
  C(P)=\frac{C_0}{\rho(0)d_\infty}
                   \big(P(s_+)+P(s_-)\big).
$$
取 $P_+=F^2\psi(s)$，$P_-=F^2\psi(s-J)$。在整个矩形上 $\int F^2\psi>0$ 一致有正下界。故增大 A 后有 $B(P_+)>0$，再取 J 大使 $B(P_-)<0$，因为关于 J 的最高项为 $-J^8\int\psi$。同时 $C(P_\pm)=0$。取 $P_0=\psi/C(\psi)$，令 $c>0$ 足够大使 $1-B(P_0)+c>0$ 一致成立，设
$$
 P=P_0+\frac{1-B(P_0)+c}{B(P_+)}P_+
                    +\frac c{-B(P_-)}P_-.
$$
则 $P\ge0,\ B(P)=C(P)=1$，各系数在矩形上光滑。令
$W=C_0\tau P/\rho(F)$，外部延零。这个权与原稿同样非负、Schwartz，并由 $W\widehat\kappa(F)=\tau(A^2-F^2)P$ 得到 (6)。在零水平上 $|F_s|=d_\infty$，两根均已计入。这里可按 $\tau$ 的正开片理解零水平上的正性。式 (6) 第一行中具有有限带宽的是被积函数，不要求 W 本身带宽有限。

复原目标相位的误差仍由原稿的 Parseval 论证控制在 $O(T^{-2})$。对 z 每个类使用 Poisson，现只留下零频 $(Z/q)\tau$。按分子求和并用 (1)，得到 (7)，因为 $ZT^{-12}=Z^{-1}$。在整数解上两个根为
$s_{\pm,T}=(-v^2\pm\sqrt{d_\infty^2+8/Z^2})/2$，
其与 $s_\pm$ 一致相差 $O(T^{-12})$。当 D 为平方时它在支集上严格正，且两根对应的 z 都为整数，因 w 与 $y^2$ 奇偶相同。由 (6) 第二式，两个 W 值之和为 $V+O(T^{-12})$。共有 $O(XY)=O(T^7)$ 对 x,y，故得 (8)。证毕。

## 五、仅在 $q=T^{6+o(1)}$ 附近留下弧积分与真实计数之差

写 $K_q(m,h)$ 如 [Cross_Modulus_Cancellation.md §1](Cross_Modulus_Cancellation.md)，对二元权 H 令
$$
  \mathcal L_q(H)=\frac{T}{q}\sum_{m,h\in\mathbb Z} K_q(m,h)
                         \widehat H(mX/q,hY/q).
$$
对给定 q，按 (1) 作 x,y 两维 Poisson，正好得到
$$
                   \mathcal L_q(H)
     =\frac1Z\sum_{x,y} H(x/X,y/Y)a_q(D).                           \tag{9}
$$
事实上 $\sum_{x,y\bmod q} e_q(mx+hy)a_q(D)=q K_q(m,h)$，且 $XY/Z=T$。

**定理。** 定义
$$
  H_{q,T}(u,v)=\tau(u,v)G\left(\frac{q}{Z d_\infty(u,v)}\right),
  \qquad J_{q,T}= H_{q,T}-\tau\,\mathbf1_{q\le KZ}.
$$
对任意固定 $\epsilon>0$，有
$$
\begin{aligned}
  \mathcal N_T&=\sum_{q\ge1}\mathcal L_q(H_{q,T})
                                    +O_\epsilon(T^{-2+\epsilon}),\\
  \mathcal N_T-I_T(KZ)&=
     T\sum_{q\ge1}\frac1q
       \sum_{(m,h)\ne(0,0)}
       K_q(m,h)\widehat J_{q,T}(mX/q,hY/q)+O_\epsilon(T^{-1+\epsilon}).
\end{aligned}                                                       \tag{10}
$$
式 (10) 第二行右边 q 和可限制为
$$
                       T^{6-\delta}<q<C_A T^6\sqrt{\log T}         \tag{11}
$$
对任意固定 $\delta,A>0$，代价 $O_{\delta,A}(T^{-A})$，上端常数可依赖 A。下端截断只用于差值，不适用于第一行。不能藉此省略 $I_T(KZ)$ 的非零频率。

与此同时，两边的全零频都为
$$
       T\mathfrak S \int_{\mathbb R^2}\tau(u,v)\,du\,dv
                               +O_\epsilon(T^{-1+\epsilon}),       \tag{12}
$$
其中 $\mathfrak S>0$ 取 [X.65](../phase_10_continuation/proofs/Singular_Series.md) 的原格系数。特别对 $Q_0=T^{3-\delta},\ 0<\delta<3$，
$$
                I_T(Q_0)=T\mathfrak S\int\tau
                                +O_\epsilon(T Q_0^{-1/3+\epsilon}).
                                                                    \tag{13}
$$
这使同一正测度弧形的早段保留了正主项。若只用 X.65 而不用 XIII 的硬尾界，可把 $1/3$ 换成 $1/6$，相应地 (10)、(12) 的零频误差为 $O(1)$。

**证明。** 由 (4) 和除数界，任意正判别式上有
$$
       |a_q(D)|\le\sum_{l\mid q}\rho_l(D)\ll_\epsilon q^{1/2+\epsilon}.
$$
用 (2) 代入 (8)，此时 $D=Z^2(d_\infty^2+8/Z^2)$。把 $\sqrt{d_\infty^2+8/Z^2}$ 一致替换为 $d_\infty$，在每项实权中产生的误差至多 $O_B(T^{-12}(1+q/Z)^{-B})$，因为 $d_\infty$ 离零且 G 及导数快速衰减。由上述点值界，合计至多
$$
            O_\epsilon(T\cdot T^{-12} Z^{3/2+\epsilon})
                                =O_\epsilon(T^{-2+6\epsilon}).
$$
把 $\epsilon$ 缩小即可。再用 (9) 得 (10) 第一行。对 $I_T(KZ)$ 用 (7)、(9) 作同样展开。

有 $\frac1qK_q(0,0)=A_q$ 为 X.65 的奇异级数项。[XIII HardTail (H1)](../phase_13/agent_analytic/HardTail.md) 给
$\sum_{q>U} A_q\ll_\epsilon U^{-1/3+\epsilon}$。对硬截断直接代入即可。对光滑 G，以 $s=q/Z$ 为变量，$\int\tau G(s/d_\infty)$ 在零点为 $\int\tau$，其导数在零点平坦、无穷处快速衰减。分部求和给 $O_\epsilon(T Z^{-1/3+\epsilon})$ 误差，得 (12)。相减消去两个主项，得到 (10) 第二行。

当 $q\le T^{6-\delta}$ 时，$G(q/(Z d_\infty))-1$ 由 (5) 连同任意固定阶实导数均为任意负幂小量。上端 $q\ge C_A Z\sqrt{\log T}$ 时，原 G 的高斯衰减给同样的小量，并有任意多余的 q 幂可供求和。用 (9) 以及独立的零频平凡估计就能控制被删的两端，证明 (11)。最后 $q\le Q_0$ 时任一非零二元频率均至少有一坐标 $\gg T^\delta$，按光滑权的 Fourier 衰减及 $|K_q|\le q^2$，所有非零项可压到任意负幂，再用硬尾界给 (13)。

**剩余困难和评级。** (2) 是精确检测恒等式，(6)–(13) 提供了原 z 格、同一非负实权、同一弧形下的主项与算术误差分离。真实平方数对大 q 没有被预先删掉，未替换为平均目标。得到的误差只含原先已分析的 $K_q(m,h)$ 而不需要第三对偶频，但当 $q\asymp Z$ 时仍有约 $T^2$ 个 x 频和 $T^3$ 个 y 频。若 $I_T(KZ)$ 的非零部分和 (10) 的差值频率合计沿无界序列大于 $-(1-\theta)T\mathfrak S\int\tau$，其中固定 $\theta>0$，即可得无穷多真点。目前没有独立证明该不等式。仅凭核正性，或再把 (2) 的右侧重写为平方标签，均没有得到真实命中。故本稿作为方法及边界结果，建议 B 级；新恒等式的项目化使用待独立反审。
