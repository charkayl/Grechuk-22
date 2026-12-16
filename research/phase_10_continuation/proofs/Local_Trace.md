# X.64　原方程的全部素数密度与两种有限阶特征

记 $F=x^3+z^2+y^2z$，$N(q)=\#\{(x,y,z)\bmod q:F\equiv2\bmod q\}$。令 $E:V^2=U^3-2U,\ a_E(p)=p+1-\#E(\mathbb F_p)$，点数含无穷远点。设 $p>3$，写
$$
 d_p=\#\{t\in\mathbb F_p:t^3=2\}-1,\qquad
 b_p=\begin{cases}
 \text{在 }\{-2,0,2\}\text{ 中唯一同余于 }a_E(p)\bmod3\text{ 的数},&p\equiv1\bmod3,\\
 0,&p\equiv2\bmod3 .
 \end{cases}
$$
则
$$
 N(p)=p^2+p\,a_p,\qquad a_p=d_p(1+b_p).                        \tag{65}
$$
全部素数的局部密度 $\sigma_p=\lim_{j\to\infty}p^{-2j}N(p^j)$ 如下
$$
 \sigma_2=3/4,\qquad \sigma_3=8/9,\qquad
 \sigma_p=1+a_p/p\quad(p>3).
$$
该式是关于固定右端 2 的精确计数，不是所有局部解均能提升到全局整数的断言。

## 1　好约化与两个小素数

仿射偏导为 $3x^2,2yz,2z+y^2$，$p>3$ 时同时为零只能在原点，原点不在水平上。每个解每升一级有 $p^2$ 个提升。$p=2$ 有四解，仅原点奇异，原点模 4 无提升。$p=3$ 有九解，仅 $(-1,0,0)$ 奇异，该点模 9 无提升。其余均以相同方式提升。若 $p\equiv2\bmod3$，立方置换给出 (65)。

## 2　Jacobi 和所给的短值表

以下 $p\equiv1\bmod3$。用 $u=-z$，令 $\chi,\phi$ 分别为三次及二次乘法特征，均在零处取零。写 $J(\alpha,\beta)=\sum_t\alpha(t)\beta(1-t)$。由 $x^3=2-u^2+u y^2$ 得
$$
 N(p)-p^2=2\operatorname{Re}\left\{p\chi(2)+
 J(\phi,\chi)\sum_u\phi(-u)\,(\phi\chi)(2-u^2)\right\}.          \tag{66}
$$
这里 $u=0$ 另给首项。对 $u\ne0,\ 2-u^2\ne0$，按 $y^2$ 求和，均匀部分为零，用变量 $-u y^2/(2-u^2)$ 得第二项。若 $u^2=2$ 则 $\sum_y\chi(uy^2)=0$，仍适用。若 $p\equiv3\bmod4$，第二项对 $u,-u$ 抵消，且 $a_E(p)=0$（$U,-U$ 配对），结论成立。

故设 $p\equiv1\bmod12$。取四次特征 $\psi$，$\psi^2=\phi$。对 $u^2=t$ 的纤维有 $\sum_{u^2=t}\phi(u)=\psi(t)+\bar\psi(t)$。用 $t=2s$ 得 (66) 的大括号除以 $p\chi(2)$ 后为
$$
 1+\phi(2)\big\{\psi(2)T_\psi+\bar\psi(2)T_{\bar\psi}\big\},
 \qquad
 T_\eta=\frac{J(\phi,\chi)J(\eta,\phi\chi)}p.
$$
**断言 $T_\psi\in\mu_4$。** 在 $\mathbb Q(\zeta_{12})$ 的任意 $p$ 上方素位模掉该素理想，非零元素的 $\phi,\chi,\psi$ 是幂函数。各自的指数依次是 $6$、$4$ 或 $8$、$3$ 或 $9$，此处各指数都须乘 $(p-1)/12$。若两正指数和小于 $p-1$，二项展开并求和可知 Jacobi 和在该素位为零。若 $\chi$ 指数为 4，取第一个 Jacobi 和；若为 8，则 $\phi\chi$ 指数为 2，取第二个。$p$ 无分歧，故 $T_\psi$ 是代数整数。两个 Jacobi 和及其共轭的绝对值均为 $\sqrt p$，因各特征以及每对之积均非平凡。具体可对加性 Gauss 和按商变量用正交性得平方模 $p$，再把两 Gauss 和的乘积按变量之和分组得到 $G(\alpha)G(\beta)=J(\alpha,\beta)G(\alpha\beta)$。

故 $T_\psi$ 的全部共轭皆在单位圆上，是单位根（所有正幂的整最小多项式次数及系数有界）。该域的单位根只有 $\mu_{12}$，因为若另有 $m$ 次本原根，则 $\varphi(\operatorname{lcm}(m,12))\le4$。在 2 上方任一素位，$\phi,\psi$ 在非零处均约化为 1，$\chi$ 仍是非平凡三次特征。两 Jacobi 和均约化为 $-1$，故 $T_\psi\equiv1$；这排除了非平凡三次部分。断言得证。

固定 $\chi$ 而反转 $\psi$ 的域自同构在 $\mu_4$ 上是复共轭，故 $T_{\bar\psi}=\overline{T_\psi}$。于是整数
$$
                 b=\phi(2)\,2\operatorname{Re}(\psi(2)T_\psi)
$$
只可能为 $-2,0,2$，且 $a_p=d_p(1+b)$。为了找出是哪一个值，按 $x\mapsto\zeta_3 x$ 的轨道计数。模三只剩 $x=0$ 的点，恰对应 $E$ 上除 $O,(0,0)$ 外的点，坐标为 $(u,uy)$。故
$$
  1+d_p(1+b)\equiv N(p)\equiv p-1-a_E(p)\pmod3.
$$
由 $d_p\equiv-1\bmod3$ 得 $b\equiv a_E(p)$，完成 (65)。

## 3　把系数拆为固定数域的两条特征

取 $K=\mathbb Q(\zeta_3),\ L=K(i)$，以 $\theta^3=2$ 定义 $G_K$ 上的三次特征 $\chi_0(g)=g(\theta)/\theta$。下文所有 Frobenius 用算术约定，嵌入复数后取特征值。$E[3]$ 是 $\mathbb F_3$ 上二维向量空间，$[i]:(U,V)\mapsto(-U,iV)$ 的平方为 $[-1]$，使它成为 $\mathbb F_9$ 上一维空间。$G_L$ 与 $[i]$ 交换，且因 Weil 配对的值在 $L$ 内，其行列式为 1，故作用值在 $\ker N_{\mathbb F_9/\mathbb F_3}=\mu_4$ 中。取这些四次单位根的一组复提升，得到特征 $\gamma$。共轭作用在 $\chi_0$ 上随 $\zeta_3$ 是否反转而反转或固定，在 $\gamma$ 上随 $i$ 是否反转而反转或固定。后一项因改变 $i$ 的 Galois 元在一维空间上是半线性的。

对 $p>3$，有下面的**一次素理想和**，无须将不同特征的部分和误作独立
$$
 a_p=\sum_{\substack{\mathfrak p\subset\mathcal O_K\\N\mathfrak p=p}}
             \chi_0(\mathfrak p)
     +\sum_{\substack{\mathfrak P\subset\mathcal O_L\\N\mathfrak P=p}}
             (\chi_0|_{G_L}\gamma)(\mathfrak P).                    \tag{67}
$$
各处均无分歧，取素理想 Frobenius 的特征值。第一项在 $p\equiv1\bmod3$ 时为一对共轭之和 $d_p$，其余为零。第二项仅在 $p\equiv1\bmod12$ 时非空。此时四个共轭给出 $(\chi_0+\bar\chi_0)(\gamma+\bar\gamma)$ 的值，因两个符号可独立选取。后一个括号为 $-2,0,2$ 中恰与 $a_E(p)$ 模 3 同余的数，因好约化椭圆曲线的 Frobenius 在三扭上的迹为 $a_E(p)\bmod3$。故 (67) 成立。两条特征均非平凡，第二条中的三次部分在二次扩域上仍非平凡。这将用于 [X.65](Singular_Series.md)。
