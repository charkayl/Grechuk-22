# XII.1 复核及矩形全范围的改善

在 [XII.1](../../phase_12/proofs/False_Hits.md) 的相同范围，固定正长度闭区间 $I,J\subset[-1,1]$，$0\notin I$，并设 $Y^4-4X^3\ge c>0$ 在 $I\times J$ 上成立。置
$$
 D=y^4-4x^3+8,\quad R=(-y^2+\sqrt D)/2,\quad
 \sigma(M)=M^{-2}\#\{F\equiv2\bmod M\}.
$$
在 $x/T^4\in I,\ y/T^3\in J$ 中计整三元组，使 $F=x^3+y^2z+z^2\equiv2\bmod M$，且 $z-R$ 落在长度 $\ell\le1/3$ 的一个共用半开区间。对任意正整数 $M\le T^{16/21}$，计数为
$$
 \boxed{\ |I||J|\,\sigma(M)\frac{\ell}{M}T^7
       +O_{I,J,\epsilon}(T^{7-16/21+\epsilon})\ }.                    \tag{W}
$$
旧指数为 $2/3$，新指数为 $16/21$。改善包含 $J$ 穿过 0 的情形。特别取 $[\Delta/2,\Delta)$，$0<\Delta\le1/3$，若 $M/\Delta\le T^{16/21-\eta}$ 且 $\eta>0$ 固定，则有正渐近，但被计入的每一个 $D$ 都**不是平方**，因为 $w-\sqrt D=2(z-R)\in[\Delta,2\Delta)\subset(0,1)$。故这仍是筛法假命中量，不能当成固定目标的真解下界。

## 1. 旧证复核

给定剩余类 $r,s$ 时 z 根数记作 $\rho(r,s)$，$L_s^2=M^{-1}\sum_r\rho(r,s)^2$。有
$$
 M^{-1}\sum_s L_s^2\ll_\epsilon M^\epsilon,\qquad
 M^{-\epsilon}\ll_\epsilon\sigma(M)\ll_\epsilon M^\epsilon .
$$
奇素幂上平方根数的平方至多为 $4\gcd(D,p^e)$。$p>3$ 时 $D=0$ 光滑，模 $p^j$ 零点比例为 $O(p^{-j})$。模 3 若 $s$ 是单位，可按 $s$ 提升，否则只能 $r\equiv-1\bmod3$，此时 $D\equiv3\bmod9$ 无后续提升。模 2 若 $s$ 奇，按 $z$ 光滑提升，若 $s$ 偶则配方的右边 $2-r^3+4(s/2)^4$ 阶至多 1。故第二矩取 CRT 后只需除数级代价。下界依赖 [X.64](../../phase_10_continuation/proofs/Local_Trace.md) 的正因子。

固定 $y$，对每个 x 及模 $M$ 的全部根 $c$ 在圆周上布点 $(R-c)/M$。欲计数的是长度 $\ell/M$ 的反向弧。频率 $h$ 上的权 $B_h(r)=\sum_c e(-hc/M)$ 作周期傅里叶展开，其系数绝对值和不超过 $\sqrt M L_y$，因为按 $1/M$ 规范化，Parseval 后用 Cauchy 即得。每个相位是
$f(x)=hR(x,y)/M+kx/M$。旧证中 $R_{xx}=-6x(y^4-x^3+8)D^{-3/2}$，绝对值 $\asymp T^{-2}$ 无误。以二阶导数界直接求和得到 $L_y(T^3\sqrt h+MT/\sqrt h)$，取 $H=\lfloor T^{2/3}\rfloor$ 在 Erdős–Turán 下确给 XII.1 的误差。空频对 x、y 两个不整周期分别只需 $O(T^{3+\epsilon})$ 及 $O(T^{4+\epsilon})$ 误差。复核通过。

## 2. 转换后第四导数的退化

取 $N=T^4,\ H=\lfloor T^{16/21}\rfloor,\ 1\le h\le H$，并置 $L=hT^2/M$。显然 $T^{2-16/21}\le L\le T^{2+16/21}$。记
$$
 X=x/N,\quad Y=y/T^3,\quad A=Y^4+8/T^{12},\quad r(X)=\tfrac12\sqrt{A-4X^3}.
$$
去掉常数和线性项后 $f=NLr(X)$。$r''$ 绝对值离零且有界，其更高固定阶导数有界。必要时把整个相位取反使二阶导数为正。按 [Lutsko–Sourmelidis–Technau，定理 1.3，页 4074](https://ems.press/content/serial-article-files/51183#page=6) 的 B 过程，原区间和化为常相位乘
$$
 \sum_m \frac{e(g(m))}{\sqrt{f''(x_m)}}
 +O\big(\sqrt{N/L}+\log(2+L)\big),\qquad
 f'(x_m)=m,\quad g(m)=f(x_m)-mx_m.
$$
这里二阶导数大小参数为 $L/N$，三、四阶导数上界依次为 $O(L/N^2),O(L/N^3)$，区间长固定倍数 $N$，符合该定理条件。端点闭开变动只产生 $O(1)$ 原和误差。对偶区间长 $O(L)$，权的最大值和总变差均 $O(\sqrt{N/L})$，可按部分求和移除。

直接微分有
$$
 g^{(4)}=\frac{f'' f^{(4)}-3(f''')^2}{(f'')^5}(x_m),\qquad
 3(r''')^2-r''r''''=
 \frac{108 A(A^3+60AX^6+20X^9)}{(A-4X^3)^5}.
$$
为核查后一式，设 $B=X^3$，则三阶导数分子为 $-6(A^2+10AB-2B^2)$，分母 $(A-4B)^{5/2}$。四阶导数分子为 $-6X^2(60A^2+168AB-12B^2)$，分母 $(A-4B)^{7/2}$。

记 $E=A^3+60AX^6+20X^9$。在固定矩形内，若 $E=0$，则 $X<0$ 且 $A/|X|^3$ 为 $s^3+60s-20=0$ 的唯一正根。此根为单根，在 $X$ 上的导数也离零。故一致于 $Y,T$，$|E|\le T^{-1}$ 的 x 归一化区间总长 $O(T^{-1})$，组成区间个数有界。对应对偶 m 至多 $O(1+L/T)$ 个，直接取绝对值。其余分成 $O(\log T)$ 个区间满足 $|E|\asymp\delta$，$T^{-1}\ll\delta\ll1$（上界常数依区间）。此时
$$
 |g^{(4)}|\asymp\lambda=\frac N{L^3}A\delta .
$$

## 3. 差分两次并求和

长度至多 $O(L)$ 的每个子区间上，若 $|g^{(4)}|\asymp\lambda$，则
$$
 \left|\sum_m e(g(m))\right|
 \ll L\lambda^{1/14}+L^{3/4}\lambda^{-1/14}.                         \tag{W1}
$$
为免对短子区间误用导数界，说明证明。若 $\lambda\gg1$ 或 $\lambda\ll L^{-7/2}$，直接取平凡界。否则取差分步数 $R_1\asymp\lambda^{-1/7}$，对每步 $r$ 取第二次差分步数 $R_2\asymp(r\lambda)^{-1/3}$。若 $r\lambda\ll L^{-3}$，相应三阶界已大于等于 $L$，无需再差分。其余两次步数均可取不超过 $L$。短和补零至长度 $O(L)$，差分相交后仍是子区间。对双差二阶导数用重积分得其绝对值 $\asymp sr\lambda$。因此第一次差分后每个三阶和除以 $L$ 的界为
$(r\lambda)^{1/6}+L^{-1/2}(r\lambda)^{-1/6}$。再把这些界对 $r\le R_1$ 平均，加上对角 $O(R_1^{-1})$，开方即得 (W1)。

由部分求和、(W1) 及小 $\delta$ 处的直接计数，原 x 和对各 $k$ 一致至多
$$
 \ll_\epsilon T^\epsilon\big(
 N^{4/7} L^{2/7}
 +N^{3/7}L^{13/28}T^{1/14} A^{-1/14}
 +\sqrt{N/L}(1+L/T)\big).
$$
把周期系数的 $\sqrt M L_y$ 乘回来，前两项分别变为
$$
 T^{20/7}M^{3/14}h^{2/7},\qquad
 T^{19/7}M^{1/28}h^{13/28}A^{-1/14}
$$
再乘 $T^\epsilon L_y$。最后项只给 $MT/\sqrt h+T^2\sqrt h$。在 $M,h\le H$ 下，第一项指数至多 $68/21=4-16/21$，第二项去掉 $A$ 后指数至多 $65/21$。而
$$
 \sum_{|y|\le T^3} A^{-1/7}\ll T^3
$$
由 $y=0$ 单列及其余 $|Y|^{-4/7}$ 可积而得。与 $\sum_y L_y^2\ll_\epsilon T^{3+\epsilon}$ 用 Cauchy 即控制第二项。Erdős–Turán 的无频截断项总计 $O_\epsilon(T^{7+\epsilon}/H)$，正频加权求和的对数可由 $\epsilon$ 吸收。空频周期误差仍如第 1 节。合并得 (W)。

取包含零的窗口试图以模数迫使等号，仍需 $\ell/M\ll T^{-6}$ 及合适常数，与 (W) 给出的非平凡范围相距甚远。
