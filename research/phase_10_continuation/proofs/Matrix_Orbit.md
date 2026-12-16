# X.62　覆盖所有整点的整数矩阵构造

令 $\theta^3=2,\ K=\mathbb Q(\theta)$，以正实根确定实嵌入。用 IX.8 的整数环、类数和单位群。整点的两个有号因子 $u=-z,\ v=z+y^2,\ uv=x^3-2$ 都不为零。存在
$$
 \alpha=a+b\theta+c\theta^2,\quad \beta=d+e\theta+f\theta^2
 \quad (a,b,c,d,e,f\in\mathbb Z)
$$
使 $\alpha\beta=x-\theta,\ N\alpha=u,\ N\beta=v$。确实，在 $x-\theta$ 的理想分解中按 $|u|$ 取出相应幂次的理想，选取生成元并用符号调整范数，商即为 $\beta$。

**可总使 $D=bf-ce\ne0$。** 以 $\epsilon=1+\theta+\theta^2$ 作 $(\epsilon^j\alpha,\epsilon^{-j}\beta)$。它们有同一积和同一对范数。三个嵌入下写 $\epsilon_i,\alpha_i,\beta_i$，以 $\theta_i=\zeta_3^i\theta$ 编号。Fourier 反演给
$$
 D_j=(9\theta^3)^{-1}\sum_{i\ne h}
   (\zeta_3^{-i-2h}-\zeta_3^{-2i-h})\alpha_i\beta_h(\epsilon_i/\epsilon_h)^j.
$$
六项系数全非零，六个底数互异。涉及实嵌入的比值按绝对值组成两个共轭对，不同于模长 1 的最后一对。若最后一对相等，$\epsilon_1/\epsilon_2=\pm1$，但 $\epsilon_1,\epsilon_2$ 为不同非实共轭，和 $3-\epsilon_0\ne0$。故 Vandermonde 保证任何连续六个 $j$ 中至少有一个 $D_j\ne0$。这个选择不会产生新的曲面点。

于是所有整点都可按以下方式反求。自由取 $b,c,e,f\in\mathbb Z,\ D=bf-ce\ne0$，置
$$
 a=\frac{c+2c^2 f-b^2 e}{D},\qquad
 d=\frac{be^2-f-2cf^2}{D},\qquad x=ad+2(b f+c e).                \tag{63}
$$
只留 $a,d\in\mathbb Z$。记
$$
 N(a,b,c)=a^3+2b^3+4c^3-6abc,\quad u=N(a,b,c),\quad v=N(d,e,f).
$$
恰在 $u+v$ 是非负整数平方时输出 $y=\pm\sqrt{u+v},\ z=-u$。这是双向构造，允许重复。因为 (63) 恰为
$af+cd=-be,\ ae+bd=-1-2cf$ 的唯一解，所以 $\alpha\beta=x-\theta$，再取范数即可。$D=\pm1$ 时不需任何整除检查。

## 一条改变底数的整变换

给定这样一组参数，写 $r=b-e,\ s=c-f$。取
$$
 B=b+rt,\quad C=c+st,\quad E=B-r,\quad F=C-s .
$$
这使 $BF-CE=Cr-Bs=D$ 恒定。用它们替代 (63) 中的四项，则 $a,d$ 是三次多项式。对全部 $t\in D\mathbb Z$ 它们均整。令 $L=r^3-2s^3\ne0$。最高系数为 $a_3=-L/D,\ d_3=L/D$，且
$$
        a+d=(s-rBE+2sCF)/D .
$$
从而 $x$ 次数六、首系数 $-L^2/D^2$，而
$$
               w=N(a,B,C)+N(d,E,F)
$$
次数八，首系数 $-3L^3/D^3$。后者由 $a^3+d^3=(a+d)(a^2-ad+d^2)$ 得到。所有整数 $t\in D\mathbb Z$ 都给出因子曲面上的点，底数无界。要得到原始问题的无穷性只缺使 $w$ 经常为真正平方。固定这条线的可能性由 [X.63](Matrix_Shear_Local.md) 考察。更换矩阵方向和变动 $D$ 不在那条线的断言内。

例如取 $b=1,c=0,e=0,f=1$，则 $a=0,d=-1,\ x=2,\ u=2,\ v=3$，初始和为 5。即使两方范数和均为正且 $D=1$，也不能省最后一步。
