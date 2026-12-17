# 远分母上的无条件抵消及剩余的一个均值

与 [双非零频](Mixed_Only.md) 使用同一固定目标 2、原 z 格、$X,Y,Z,\phi,d,d_\infty,M_\phi,S_\phi$。这里允许 U、V 为通常紧支光滑函数，因为改用长度留出固定幂的分母区间。令
$$
 0<\rho<3/2,\quad T^{9+\rho}\le Q\le T^{12-\rho},\quad
 L=Z^2/Q,\quad W\in C_c^\infty((1,2)),\quad I_W=\int_0^\infty W(t)\,dt.
$$
W 实值，不限符号。延拓为偶函数。用 [解析核](Analytic_Review.md) §3 的 $\lambda_n(D)=\sum_{b^2q=n}a_q(D)$。定义
$$
 \mathcal H_Q(W)=\frac1{TQ}\sum_{x,y}\phi(x/X,y/Y)
               \sum_{n\ge1}\lambda_n(D)W(n/Q),\qquad
 D=y^4-4x^3+8 .
$$

**定理。** 一致于上述 Q，有
$$
 \begin{aligned}
 \mathcal H_Q(W)
   &=\frac ZQ\sum_{q\ge1}\frac{G_W(q/Q)}q
                   \sum_{mh\ne0} K_q(m,h)\widehat\phi(mX/q,hY/q) \\
   &= I_W\left(\frac{S_\phi(T)}T-M_\phi\right)
                             +O_{\epsilon,\rho,W,\phi}(L^{-1/3+\epsilon}).
 \end{aligned}                                                      \tag{1}
$$
其中 $G_W(t)=\sum_{b\ge1}W(b^2t)$。若 $I_W=0$，有**无条件**的
$$
                    \mathcal H_Q(W)\ll T^{-\rho/3+\epsilon},        \tag{2}
$$
不依赖真点个数。若 $I_W$ 相同，不同 Q、不同 W 的两式左边相差也满足 (2)。若再有 $\int_0^\infty W(t)t^{-1/2}dt=0$，则第一行可限制在 $QT^{-\eta}<q\le 2Q$，对任意固定 $\eta,A>0$ 损失 $O(T^{-A})$。两个矩同时为零的 W 存在无穷维选择，且 $W\ne0$ 时 $G_W$ 在 $1<t<2$ 正好等于 W，故非零。若只要求 n 在真正的倍区间，第二个矩条件不需要。

**证明。** 先将 $\lambda_n$ 按 $b^2q=n$ 展开，按 [Analytic_Review (9)](Analytic_Review.md) 对 $x,y$ 逐 q 作 Poisson，即得第一行。两坐标轴均逐项为零。第二个矩为零时，[Mixed_Only (4)](Mixed_Only.md) 给 $G_W$ 在零点平坦，所需下截断由频率绝对和即得。

反过来设 $g=\widehat W$。对每个支集内 D 使用整数系数自对偶公式，原侧函数 $W(\sqrt D\,t/Q)$ 的零点值为零，对偶函数为 $(Q/\sqrt D)g(Qt/\sqrt D)$，且 $g(0)=2I_W$。于是逐个 D 有
$$
 \frac1Q\sum_{n\ge1}\lambda_n(D)W(n/Q)
   =I_W\mathbf1_\square(D)+
        \frac1{Zd}\sum_{q\ge1}a_q(D)G_g(q/(Ld^2)).                  \tag{3}
$$
对第二项乘 $\phi/T$ 求和。因 $G_g$ 急降，$q>LT^{\rho/3}$ 可用 $|a_q|\ll q^{1/2+\epsilon}$ 去掉至任意精度。对更小的 q，实权
$\phi d^{-1}G_g(q/(Ld^2))$ 的所有固定阶导数均为 $O_j(1+\sqrt{L/q})$。这是对 $b^2q\le L$ 逐项估计，余下项用 g 及其导数急降后求和的结果。非零频率有一坐标至少 $Y/q\ge T^{2\rho/3}$，故经 Poisson 后的非零频率总和为 $O_A(T^{-A})$。零频可补回所有 q，无穷处急降仍适用。

记 $\Phi_g(x)=g(x^2)$。普通 Poisson 在此不要求其积分为零，给
$$
 G_g(t)=\frac{\widehat\Phi_g(0)}{2\sqrt t}-I_W
               +t^{-1/2}\sum_{j\ge1}\widehat\Phi_g(j/\sqrt t).
$$
表面上第一项会造成 $\sqrt L$ 的污染。它在
$J_T(s)=\int\phi\,d^{-1}G_g(s/d^2)\,du\,dv$
中逐 s 精确消失，因为系数为 $\widehat\Phi_g(0)\int\phi/(2\sqrt s)=0$。于是 $J_T(0)=-I_W\int\phi/d$，导数在零点一致平坦，原始表达式保证无穷处一致急降。和双非零频稿 §3 同样用 [XIII HardTail H1](../phase_13/agent_analytic/HardTail.md) 对 $\sum_q A_q J_T(q/L)$ 部分求和，得到 (1) 及 (2)。证毕。

**可独立比较的尺度。** 非零 W 和 $\phi$ 下，若先在自然 n、x、y 项上取绝对值，归一后的和至少 $\gg T^6/\log T$。因 W 在某子区间有固定绝对下界，n 取其中的素数时 $\lambda_n(D)=(D/n)$，每个 D 至多有一个大于 Q 的素因子，再用素数定理及 $\sum|\phi|\asymp T^7$。此对比没有断言按 q 合并后同样有这么大的绝对质量。

**剩余问题。** 对 $I_W=1$ 的任一固定 W，若无新点，(1) 强制 $\mathcal H_Q(W)=-M_\phi+O(T^{-\rho/3+\epsilon})$。零均值方向的抵消允许这个共同的负偏差。故 (2) 的节省无论多强都不能只靠相减证明真点存在。第一个条件仍是需要对某个非零均值测试给出独立的单侧界。
