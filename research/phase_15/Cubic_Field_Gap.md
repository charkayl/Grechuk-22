# 小判别式区必须改变哪些算术数据

采用 [原始硬壳](Hard_Box_Phases.md) 的 $H=\max(|x|^{1/4},|y|^{1/3})$，取 $w=|2z+y^2|$。本页从真点构造
$$
            f(t)=t^3-3xt-y^2,\qquad \operatorname{disc} f=-27(w^2-8).
$$
这里与 [X.121](../phase_10_continuation/proofs/Resolvent_Reciprocity.md) 页首的 $t^3+3xt+w$ 不同。结论只在指定的数域或公共因子条件下成立。

**定理。** 对任意固定 $\epsilon>0$ 有如下断言，隐常数和有限例外集允许依赖固定数据。

1. 若 f 可约，则除有限多个点外 $w\gg H^4$。
2. 固定任意三次数域 K。若 f 不可约且 $\mathbb Q[t]/(f)\cong K$，则除有限多个点外 $w\gg_{K,\epsilon} H^{2-\epsilon}$。
3. 再固定任意有限有理素数集 S。若还要求
$$
                     p^2\mid x,\ p^2\mid y\quad\Longrightarrow\quad p\in S,
                                                                    \tag{1}
$$
则除有限多个点外
$$
                            w\gg_{K,S,\epsilon} H^{5-\epsilon}.     \tag{2}
$$
特别地，在 $w\le H^{2+\sigma}$，$0<\sigma<1/6$ 的真点序列上，当 $H\to\infty$ 时，f 最终不可约。不能同时只用有限多个三次域和固定的 S。这里公共平方条件包括 $\gcd(x,y)$ 平方自由的情形。不能由 (2) 推出该余区的全部点有限。

## 1. 可约与固定域

固定 $w=0,1,2$ 时，$y^4=4x^3+w^2-8$ 的光滑模型亏格三，故整数点有限。确实作为到 x 线的四次覆盖，三单根和无穷点均全分歧，仿射光滑，由 Riemann–Hurwitz 得亏格，再用 [Siegel 定理](https://www.pdmi.ras.ru/~lowdimma/BSD/Silverman-Arithmetic_of_EC.pdf#page=290)。以下只考虑 $w\ge3$。若 $w\ge H^6/2$，三条均已满足。在余下范围 $x\asymp H^4>0,\ |y|\asymp H^3$，由 $4x^3=y^4+8-w^2$ 及 H 的定义直接得出。

若可约，存在整数根 r，由多项式除法及判别式
$$
         f(t)=(t-r)(t^2+rt+r^2-3x),\qquad
                     w^2-8=(r^2-x)^2(r^2-4x).
$$
故 $r^2-4x\ge1$，得第一条。

若不可约，将唯一实根对应的元素记为 $\alpha\in\mathcal O_K$，固定实嵌入 $\sigma_1$ 和一对非实嵌入 $\sigma_2,\sigma_3$。若 K 全实则此情形空。令 $\|\alpha\|=\max_i|\sigma_i\alpha|$，有
$$
 \operatorname{Tr}\alpha=0,\quad N\alpha=y^2,\quad
 \|\alpha\|\asymp H^2,\qquad w\asymp H^4|\Im\sigma_2\alpha|.          \tag{3}
$$
根界由 $t=H^2u$ 缩放即得，实根大于 $\sqrt{3x}$，非实根的实部为实根的负一半。因此实根与两非实根之差的模均 $\asymp H^2$，代入判别式得末式。迹零整格取固定基 $\beta_1,\beta_2$。实线性式
$\Im\sigma_2(a\beta_1+b\beta_2)$
的系数为非零实代数数且比值无理。否则非零迹零元会有两个嵌入相同，在素数次域中它只能是有理数，矛盾。由 [Roth 定理](https://pub.math.leidenuniv.nl/~evertsejh/Subspace.pdf#page=1)，该线性式在非零整数对上的绝对值 $\gg_\eta \max(|a|,|b|)^{-1-\eta}$。用格基范数等价和 (3)，取 $\eta=\epsilon/2$ 得第二条。

## 2. 平方类有限

在 (1) 下，把 2、3 和分歧素数都加入 S。若 $p\notin S$ 且 $p\mid x,y$，则 $\alpha^3\equiv0\bmod p\mathcal O_K$。因 p 无分歧，商为有限域之积，故 $\alpha\in p\mathcal O_K$。特征多项式一次系数 $-3x$ 被 $p^2$ 整除，常数项 $-y^2$ 被 $p^3$ 整除，违背 (1)。

若 $p\notin S,\ p\mid y$，则 $p\nmid x$。模 p 有 $f(t)=t(t^2-3x)$ 且可分，p 不整除 $\mathbb Z[\alpha]$ 的判别式。故 p 不整除整环指数，模 p 可用这个多项式计算，只有一个 p 上的素理想整除 $\alpha$，剩余次数为一。其赋值恰为 $2v_p(y)$。若 $p\nmid y$ 则没有 p 上的素理想整除 $\alpha$。所以 S 以外赋值均偶。

于是 $\alpha$ 在 $K^\times/K^{\times2}$ 中只取有限多值。具体写 $(\alpha)=\mathfrak d\mathfrak b^2$，$\mathfrak d$ 在 S 之上平方自由，只有有限可能。由类群有限，给 $\mathfrak b$ 的每个可能类取固定代表，余下是主分式理想。消去主因子的平方后只差单位，Dirichlet 单位定理保证模平方的单位有限。这两条为一般数域的标准定理，不要求类数一。

## 3. 迹零圆锥及四次式的简单零点

固定出现的平方类 $\delta$，写 $\alpha=\delta\beta^2$，$\beta\in K^\times$。在 K 的固定整基上有光滑射影圆锥
$$
                       \operatorname{Tr}(\delta\beta^2)=0 .
$$
过代数闭包，三个嵌入给可逆线性坐标 $b_i$，方程变成 $\sum_i\delta_i b_i^2=0$，其中 $\delta_i=\sigma_i\delta$ 均不为零。这也证明了光滑性。有点时取一个有理点，过点直线参数化给 $\mathbb P^1$ 到圆锥的同构，由三个二元二次齐次式表示且无共同射影零点。也可将有理点移到 $[1:0:0]$，把圆锥写成 $XZ=Q(Y,Z)$，其中 $Q(1,0)\ne0$，则参数式为 $[Q(a,b):ab:b^2]$。

将此参数式送入 $\delta\beta^2$ 后清除固定分母，得到整基坐标为三个整四次式的 K 值形式 $P(a,b)$。它们没有共同复射影零点，因为在三个嵌入坐标上这一步只是对坐标平方再乘非零常数。于是可写
$$
 \alpha=\lambda P(a,b),\quad (a,b)=1,\quad R=\max(|a|,|b|),\quad
 |\lambda|\gg1,\qquad H^2\asymp|\lambda|R^4.                       \tag{4}
$$
这里 $\lambda\in\mathbb Q^\times$ 与因子盒的斜率无关。证明下界时，在两个仿射图上的三个一元多项式分别用 Bézout 恒等式，清分母再齐次化可得其所生成的理想包含 $C a^m,C b^m$，某固定正整数 C,m。因此互素参数下三个整数值的公因子整除 C，$\alpha$ 的整性迫使 $\lambda$ 的分母整除 C。上式的范数比较由紧性及无共同零点得到。

实四次齐次式 $P_*(a,b)=\Im\sigma_2 P(a,b)$ 只有简单射影零点。在圆锥上相应的条件为
$$
           \delta_2 b_2^2=\delta_3 b_3^2,\qquad
           \delta_1 b_1^2=-2\delta_2 b_2^2 .
$$
除去射影比例，四种符号给四个互异复点，任一坐标均非零。故拉回的四次式无重根。它没有有理零点，否则给出非零且两个嵌入相同的迹零元。特别 $[1:0]$ 不是零点。

应用 Roth 于各实根，在 $R=|b|$ 的图上，若 $a/b$ 接近一根，其余因子一致远离零，故 $|P_*|\gg_\eta R^{4-2-\eta}$。远离全部根时由紧性得 $\gg R^4$。在 $R=|a|$ 的图上对倒数根作同样论证，可能的坐标为零时直接由无有理零点处理。合并得
$$
 |\Im\sigma_2\alpha|\gg_\eta|\lambda| R^{2-\eta}
   \asymp H^2 R^{-2-\eta}\gg_\eta H^{1-\eta/2}.
$$
取 $\eta=2\epsilon$ 并用 (3)，得 (2)。证毕。

本证明中 Roth 与 Siegel 的使用不提供有效的首次高度。若 K 或 S 可随解变化，没有统一常数。对 $w$ 具有自然大小 $H^6$ 的区域也没有排除作用。

## 4. 哪些公共素数真正需要限制

可将 (1) 放宽。对非零 x,y 记
$$
 m_p=\min(\lfloor v_p(x)/2\rfloor,\lfloor 2v_p(y)/3\rfloor),\quad
 c=\prod_{p>3} p^{m_p}.
$$
在定理第三条，只要求所有使 $m_p$ 为奇数的 $p>3$ 落在固定 S 即可。且在第二条的条件下（无 S 限制），
$$
               w\gg_{K,\epsilon} c^2H^{2-\epsilon}.
$$
这两条只需在 $w<H^6/2$ 且 H 充分大时证明。其余非零 x,y 因 $c\le\sqrt{|x|}\le H^2$ 自动满足。

事实上 $\alpha/c$ 整，因为代入后的首一多项式有整数系数。对 $p>3$，若 $\alpha/p^j$ 整，则由特征多项式的整系数 $j\le m_p$。对 $\alpha/c$ 在第一节的迹零格上应用 Roth 可得
$$
    |\Im \sigma_2\alpha|\gg_{K,\eta} c(H^2/c)^{-1-\eta}.
$$
结合 (3)，取 $\eta=\epsilon/2$ 并用 $c\ge1$，得后一条。在放宽后的条件下，设 $p\notin S$ 且排除 2、3 及分歧素数。令 $m=m_p$ 为偶数，局部改用
$$
  \alpha'=\alpha/p^m,\quad x'=x/p^{2m},\quad y'=y/p^{3m/2}.
$$
三者仍满足同型三次多项式关系。$p$ 不能同时整除 $x',y'$，否则无分歧性使 $\alpha'\in p\mathcal O_K$，违反 m 的最大性。重复第二节的单根论证知 $\alpha'$ 在 p 上各赋值皆偶。乘回 $p^m$ 不改变奇偶性，其余证明不变。

故对固定 $0<\sigma<1/6$，在固定 K 且 $w\le H^{2+\sigma}$ 的序列上，当 $H\to\infty$ 时，对每个 $\epsilon>0$ 有 $c\ll H^{\sigma/2+\epsilon}$，同时 c 的平方自由核须趋于无穷。否则有一条无界子列仅需有限的 S，违背 (2)。这是对同一变量的两个相反限制，它们尚可同时满足。
