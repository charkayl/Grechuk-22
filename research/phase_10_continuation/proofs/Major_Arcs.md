# X.66　平衡实区间、固定右端的正主弧

令 $W\in C_c^\infty(\mathbb R^3)$ 非负，支集在 $X<0,\ Y>0,\ Z>0$，并在实点 $(-1,1,(\sqrt5-1)/2)$ 附近正。令 $B\to\infty$，
$$
 \begin{split}
 S_B(\alpha)&=\sum_{x,y,z\in\mathbb Z}
 W\big(x/B^4,y/B^3,z/B^6\big)e\big(\alpha(F(x,y,z)-2)\big),\\
 F(X,Y,Z)&=X^3+Z^2+Y^2 Z,\qquad e(t)=\exp(2\pi i t).
 \end{split}
$$
取任意固定 $0<\delta<3,\ Q=B^{3-\delta}$。在 $\mathbb R/\mathbb Z$ 上取无交的弧
$$
 \mathfrak M=\bigcup_{\substack{q\le Q\\(a,q)=1}}
     \{|\alpha-a/q|\le Q/(q B^{12})\}
$$
（每个分母只取一系既约分子）。有
$$
 \int_{\mathfrak M} S_B(\alpha)\,d\alpha
 = B\,\mathfrak S\,\mathfrak J(W)+O_{W,\delta}(B^{1/2+\delta/6}),
 \qquad
 \mathfrak J(W)=\int_{F=0}W\,\frac{dS}{|\nabla F|}>0 .            \tag{69a}
$$
$\mathfrak S>0$ 见 [X.65](Singular_Series.md)。这是**有符号积分的主弧**。尚未得到整数点数的正下界。

## 证明

弧无交由不同分数间距至少 $1/(qq')$ 及 $2Q^2<B^{12}$ 得到。令
$$
 I(t,\xi)=\int W(X,Y,Z)e\big(t F(X,Y,Z)-\xi\cdot(X,Y,Z)\big)\,dX\,dY\,dZ .
$$
支集紧且 $3X^2$ 远离零，故 $I(t,0)\ll_{A,W}(1+|t|)^{-A}$ 对任意 $A>0$ 成立。用 $F$ 作第一变量换元再 Fourier 反演，$\int I(t,0)dt=\mathfrak J(W)$，所选实点在 $F=0$ 且平滑，故为正。

写 $t=B^{12}(\alpha-a/q)$。分剩余类并用三维 Poisson 求和，恰有
$$
 S_B(\alpha)=\frac{B^{13}}{q^3}e(-2t/B^{12})
   \sum_{\mathbf h\in\mathbb Z^3}
   \sum_{\mathbf r\bmod q}e\big((a(F(\mathbf r)-2)+\mathbf h\cdot\mathbf r)/q\big)
   I\left(t,\frac{(B^4 h_1,B^3 h_2,B^6 h_3)}q\right).
$$
当 $\mathbf h\ne0$，按 $\xi$ 的最大坐标在 $W e(tF)$ 上分部积分 $A$ 次（$A$ 为任意正整数）。得上界
$$
 C_{A,W}\big((1+|t|)q/(B^3|\mathbf h|_\infty)\big)^A
 \le C_{A,W}(2 B^{-\delta}/|\mathbf h|_\infty)^A .
$$
取内和的平凡界 $q^3$，再取足够大的 $A$，对全部弧和非零频率的积分比任何指定的 $B$ 的负次幂都小。此处 $\delta$ 固定，未在 $\delta=0$ 使用此断言。

零频率合计为
$$
 B\int_{|t|\le Q} I(t,0)e(-2t/B^{12})
      \sum_{q\le Q/\max(1,|t|)} A_q\,dt .
$$
由 (68) 可将内和换成 $\mathfrak S$，总误差
$\ll BQ^{-1/6}\int |I(t,0)|(1+|t|)^{1/6}dt$。去掉 $e(-2t/B^{12})$ 只付 $O_W(B^{-11})$，补足积分尾部用任意幂衰减。即得 (69a)。

## 至少一个真解的精确门槛

设 $\mathfrak m$ 为余弧。积分在两部分分别是实数，因关于零对称。若对一个固定 $W,\delta$，沿无界序列有
$$
       \int_{\mathfrak m}S_B>- \int_{\mathfrak M}S_B ,
$$
则 Fourier 正交给出窗口内至少一个三元组，且横坐标绝对值随 $B$ 无界。尤其若余弧不低于 $-(1-\eta)B\mathfrak S\mathfrak J(W)$（固定 $0<\eta<1$），沿此序列得到 $\gg B$ 个点。这里真命中专指有整数点满足 $W(x/B^4,y/B^3,z/B^6)>0$，仅在支集边界且权为零的点不算。前一门槛对这个窗口实际上等价于存在真命中，不能当作已经获得的估计。主弧测度 $\ll Q^2 B^{-12}$，余弧占据绝大部分单位区间。非负权只保证两部分之和不小于零。
