# X.32 · 偶纵坐标的极大序主立方分支有幂次节省

设 $\mathcal C(N)$ 为 $|x|\le N$、$y$ 偶的原方程整点中满足
$$
 A=y^2/2,\quad l=z+A,\quad E=A^2+2,\quad K=\mathbb Q(\sqrt E),\quad
 \beta=l+\sqrt E\in\mathcal O_K^\times K^{\times3}
$$
的全部点。即 $(\beta)$ 是一个**主理想的立方**，不要求在原二次序内取根。此条件对交换 $u,v$ 不变。则存在绝对常数 $\kappa>0$ 使
$$
 \#\mathcal C(N)\ll N^{1-\kappa}.                                 \tag{32}
$$
包含 $\gcd(x,l)=1,\ h_3(y)=1$ 的所有偶 $y$ 整点。更一般地仅须极大序中 $(\beta)$ 为理想立方且 $h_3(y)=1$。若三阶扭子群不平凡，定理仍包含其中根理想为主类的点。结论不用 IX.5，不要求素因子支撑有界。使用一篇公开预印本的一般四次式尾计数引理，细节见下。

## 单位的三个剩余类

固定 $y$，写 $y^4+8=4E=f^2D_K$。对这三类合计，
$$
 B_{\mathcal C}(y)\le30\tau(f)3^{\omega(f)}\ll_\epsilon (1+|y|)^\epsilon.
$$
这是 [X.20 的 (21)](Class_Weighted_Count.md) 的直接应用。单位模立方只有三个选择，立方根元自动整，故理想代表 $I=\mathcal O_K$，不需非主类和分裂标签。若 $(\beta)$ 是理想立方，根理想的类为三阶扭元。特别在 $(x,l)=1$ 时 $(\beta),(\bar\beta)$ 互素（公共素理想会除 $x,2l$，而 $x$ 奇），乘积为 $(-x^3)$，故均为立方。

除有限个 $y$ 外，三个单位剩余类可取 $1,\epsilon_A,\epsilon_A^{-1}$，其中 $\epsilon_A=1+A^2+A\sqrt E$。事实上若 $\epsilon_A=\xi^3$，则 $N\xi=1$，且 $s=\operatorname{Tr}\xi/2\in\mathbb Z$，因为 $E\equiv2\bmod4$。对 $A>0$ 取 $\sqrt E>0$ 给 $s>1$，
$$
 1+A^2=4s^3-3s,\qquad A^2=(s-1)(2s+1)^2.
$$
于是 $s-1=d^2,\ A=d(2d^2+3)$ 且 $d>0$ 偶。代 $d=2r,\ y=2q$ 得 $q^2=r(8r^2+3)$。右边是无重根三次式，仿射曲线光滑且射影模型亏格一，Siegel 定理给有限个整点。也排入 $y=0$。这些例外纵坐标合计只给有限个原整点，不能说单位永不为立方，例如 $r=3,q=15$ 满足这个必要方程，此时 $E=38\cdot73^2,\ \epsilon_A=(37+6\sqrt{38})^3$。

若 $\beta=\xi^3$，则 $k=2l=h^3+3xh,\ h=\operatorname{Tr}\xi\in\mathbb Z$，且 $y^4+8=(x+h^2)^2(4x+h^2)$。故 [X.11 中从 (7) 起的计数](Isogeny_Images.md) 直接给 $O_\epsilon(N^{4/5+\epsilon})$。另外两类恰可用 [X.31](Cubic_Resolvent.md) 处理。这里 $\epsilon_A^{-1}$ 类可交换因子，因为 $-\bar\beta=-l+\sqrt E$，负号为立方。

## 四次式尾部输入

存在固定 $0<\delta<1/20$，对 $H\ge2$，
$$
 \#\{1\le n\le H:\exists d\ge H^{1/5},\ d^2\mid n^4+8\}
   \ll H^{1-\delta}.                                               \tag{32a}
$$
说明所引结果的版本。采用 [OpenAI，2026-09-24 原稿，命题 1.4](https://mathcommunity.github.io/oai-math-revised/papers/Squarefree-values-of-quartics-and-power-free-values-of-polynomials-September-24-2026/manuscript.pdf#page=5) 及其 §§4–11 的计数引理。对 $X<n\le2X,\ p>X$ 的素平方直接得正幂次节省。$T^4+8$ 本原、首一、无实根，不可约，因为两个首一整二次因式须为 $(T^2+aT+b)(T^2-aT+c)$，而 $bc=8,\ a(c-b)=0,\ b+c=a^2$ 矛盾。判别式为 $2^{17}$。

**临界带的迁移。** 该文[命题 12.2](https://mathcommunity.github.io/oai-math-revised/papers/Squarefree-values-of-quartics-and-power-free-values-of-polynomials-September-24-2026/manuscript.pdf#page=46) 的陈述专指 $T^4+1$。使用它的证明中对 $X^{1-10^{-6}}\le p\le X$ 的一般四次式步骤。逐接口说明见 [R20](../certificates/review/Tail_Interface.md)。固定坏素数已避开，$p^2>X$ 仍保证给定简单根类在输入段至多一个整数。故 §4 仍有同一理想分解和平衡后重数。§§5–9 的盒、格、消去和例外集只依赖前述重数、固定不可约四次式的嵌入及传递性。按 §11.2 的数域路线，无需 $T^4+1$ 的特殊欧氏环。沿用[附录 A.1](https://mathcommunity.github.io/oai-math-revised/papers/Squarefree-values-of-quartics-and-power-free-values-of-polynomials-September-24-2026/manuscript.pdf#page=53) 加宽格，主计数和删除项的余量分别为 $1941/100000,\ 15319/120000$。均能吸收固定小损失和分段。这里没有将命题 1.4 的输入区间直接缩短，也没有声称对本迁移做过 Lean 验证。

对 $X^{1/10}<p<X^{1-10^{-6}}$ 按每个奇素数至多四个简单根类，求和 $4(X/p^2+1)$，得 $O(X^{9/10}+X^{1-10^{-6}})$。将所有段按二倍区间相加，得 $p>H^{1/10}$ 的尾界。若 $d$ 无这样的大素因子，逐个相乘至首次达到 $H^{1/10}$，得到 $H^{1/10}\le b\le H^{1/5},\ b^2\mid n^4+8$。按 CRT 与 Hensel 每个 $b$ 至多 $O_\epsilon(b^\epsilon)$ 个根类（2 的指数至多一）。求和 $b^\epsilon(H/b^2+1)\ll_\epsilon H^{9/10+\epsilon}$，可得 (32a)。

## 三个高度范围

X.31 中 $e\le N^{1/4}$ 时，若 $|B|\le e$，直接由 $|A|\ll e^3$ 得 $|y|\ll N^{3/8}$。若 $|B|>e$，则 $2|B|e^3\le (W^2+2B^2)^2/2$，故
$$
 N\ge |x|\ge (W^2+2B^2)^2/(2e^2W^2),\qquad
 |B|/W\ll N^{1/4}e^{1/2}W^{-1/2}.
$$
由 (31.2) 得 $|y|\ll e^{3/2}+N^{3/8}e^{3/4}\ll N^{9/16}$。按纵坐标求和是 $O_\epsilon(N^{9/16+\epsilon})$。

取 $H=N^{1+\delta/4}$。当 $e>N^{1/4},\ 0<|y|\le H$，用 $e^2\mid E$ 和 (32a)，贡献至多 $O_\epsilon(H^{1-\delta+\epsilon})$。而 $|y|>H$ 时，任意原整点都有
$\min(|u|,|v|)\le 2|x^3-2|/y^2\ll N^{1-\delta/2}$。按 [X.10 的公共计数引理](Isogeny_Images.md) 得 $O_\epsilon(N^{1-\delta/4+\epsilon})$。合并可取 $\kappa=\delta/8$。这只是固定正数，无需它是最佳值。

**边界。** 奇 $y$ 时 $\epsilon_A$ 不是此处的整单位。偶 $y$ 时若有分裂素数处指数为 $(1,2)\bmod3$，或根理想为非主三阶类，亦不在此证明的覆盖保证内。外部论文的薄族平方因子估计不能直接给这些纤维的三阶类群均值。
