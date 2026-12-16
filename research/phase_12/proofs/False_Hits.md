# XII.1　任意增长模数与缩小实窗口的联合渐近

**无条件。** 固定正长度的闭区间 I、J，位于 $[-1,1]$，I 不含零，矩形上 $Y^4-4X^3\ge c>0$。正、负 x 均可选。对 $x/T^4\in I,y/T^3\in J$，令
$$
 R(x,y)=\frac{-y^2+\sqrt{y^4-4x^3+8}}2,\quad
 \sigma(M)=M^{-2}\#\{(r,s,c)\bmod M:F(r,s,c)=2\bmod M\}.
$$
取任意正整数 $M\le T^{2/3}$（允许任意素数幂），任意 $0<\Delta\le1/3$。计满足
$$
 F(x,y,z)\equiv2\bmod M,\qquad  \Delta/2\le z-R(x,y)<\Delta
$$
的整三元组。其数为
$$
 \boxed{\quad |I||J|\,\frac{\sigma(M)\Delta}{2M}T^7+
 O_{I,J,\epsilon}(T^{19/3+\epsilon}).\quad}                         \tag{1}
$$
可将实窗口换成长度 $\ell\le 1/3$ 的任一固定位置半开区间，将 $\Delta/2$ 换成 $\ell$。这里「固定位置」指对整个盒共用，区间可随 T 改变。若 $M/\Delta\le T^{2/3-\eta}$，固定 $\eta>0$，主项占优。

原窗口中的命中都是不同的底点 $(x,y)$，因为每对至多一个 z。它们均满足 $D(x,y)$ 模 $4M$ 为平方，且有一个整数 $w=2z+y^2$ 与 $\sqrt D$ 的距离在 $[\Delta,2\Delta)$。严格落在相邻两整数之间，故 **D 不是平方**。此外
$$
 F-2=(z-R)(\sqrt D+z-R)\asymp T^6\Delta>0 .
$$
这是对主问题中同一自然盒的筛法误判量化。没有使用改变右端后的平均命中来声称原水平有解。旧 [14X.15](../../phase_10/Square_Gap.md) 研究另一种因子分配，那里还控制全部乘积素位，本命题则允许在自然盒内任意选择 M。

## 1　计数每条剩余类的平均代价

令 $\rho(r,s)$ 为给定 r,s 时 c 的模 M 解数，记
$L_s^2=M^{-1}\sum_r\rho(r,s)^2$。则
$$
 M^{-1}\sum_s L_s^2\ll_\epsilon M^\epsilon,\qquad
 M^{-\epsilon}\ll_\epsilon \sigma(M)\ll_\epsilon M^\epsilon .       \tag{2}
$$
先用 CRT 只看 $p^e$。奇素数时配方，平方根数的平方不超过 $4\gcd(D,p^e)$。对零剩余类直接数，其余先提取偶数阶，再用单位平方根至多两个。模 $p^j$ 随机取 r,s，$p^j\mid D$ 的比例为 $O(p^{-j})$。当 $p>3$ 时模 p 至多 $3p$ 个解，且零集光滑。3 处 s 是单位时按 s 提升，s 非单位时只能 $r\equiv-1\bmod3$，此时 $D\equiv3\bmod9$。由 $\gcd(D,p^e)=\sum_{j=0}^e\varphi(p^j)\mathbf1_{p^j\mid D}$ 得平均 $O(e+1)$。在 2 处，s 奇则 z 导数为单位，s 偶则
$(z+s^2/2)^2=4(s/2)^4-r^3+2$
的右端阶为 0 或 1，根数有绝对上界。各处相乘，标准除数估计给第一式。第二式上界用 Cauchy，下界用 [X.64](../../phase_10_continuation/proofs/Local_Trace.md) 各因子正且 $p>3$ 为 $1+O(1/p)$。

## 2　傅里叶展开与二阶导数

固定整数 y。对每个 x 取全部 c，构成圆周上点 $(R(x,y)-c)/M\bmod1$。所求整数 z 条件恰为该点落在相应长度 $\Delta/(2M)$ 的反向弧内。端点按原半开约定。总点数为
$$
 |I|T^4 N_y(M)/M+O(N_y(M)),\quad N_y(M)=\sum_r\rho(r,y)\le M L_y .
$$
对正频率 h，以 $e(t)=\exp(2\pi it)$，令 $B_h(r)=\sum_c e(-hc/M)$，c 遍历该剩余纤维。对 r 作周期傅里叶展开，系数取除 M 的规范化。由 Parseval、Cauchy
$\sum_k|\widehat B_h(k)|\le\sqrt M L_y$。每个相位是 $hR(x,y)/M+kx/M$。有
$$
 R_{xx}=-6x(y^4-x^3+8)D^{-3/2},\qquad |R_{xx}|\asymp_{I,J}T^{-2}.
$$
正 x 时括号为 $D+3x^3$，负 x 时各项同号。van der Corput 二阶导数界给每个 k 的和
$$
 \ll T^4\sqrt{h/(MT^2)}+\sqrt{MT^2/h}.
$$
乘以 Fourier 系数总模，单频总和至多 $O(L_y(T^3\sqrt h+MT/\sqrt h))$。特别地，直接逐个剩余类使用二阶导数界会在第一项多损失 $\sqrt M$。

Erdős–Turán 不等式取 $H=\lfloor T^{2/3}\rfloor$。对这个 y 的实弧计数与总点数乘弧长之差为
$$
 O\big(L_y(T^4/H+T^3\sqrt H+MT)\big)\ll L_y T^{10/3}.
$$
按区间 J 内的整数 y 求和，由完整周期、非负性和 (2) 得 $\sum_y L_y\ll_\epsilon T^{3+\epsilon}$。用 $\sum_{s\bmod M} N_s(M)=M^2\sigma(M)$ 求空频，末段不完整周期产生 $O(T^4\Delta\sigma(M))$，x 端点产生 $O_\epsilon(T^{3+\epsilon})$。合并得 (1)。

## 3　该估计离真解有多远

对于围绕 0 的实窗口，要仅靠 M 整除残差与其绝对值小于 M 强迫相等，需要 $\Delta\ll M/T^6$ 并控制常数。这里得到正渐近所需的是 $\Delta/M\ge T^{-2/3+\eta}$，相差 $T^{16/3+\eta}$。即使换最简单的 M=1，(1) 给出的也是窗口计数，不能把区间长度取为零再留下主项。
