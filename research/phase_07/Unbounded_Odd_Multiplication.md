# VII.7–8　任意变化的单步倍数

## VII.7　固定复乘曲线上的统一实处估计

沿用 $s=(-x)^3/(2-t^2),\ t=z,z'$。写 $\mathrm h$ 为绝对对数高度。取
$$
 E_0:v^2=u^3+1,\qquad P=(u,v),\quad u^3=s,\quad v^2=1+s .
$$
任意选根，商映射给 $u([n]P)^3=R_n(s)$，与原纤维上 $n$ 倍点的商相同。域 $\mathbb Q(u,v)$ 次数至多 6。固定曲线的 Néron–Tate 高度记为 $\widehat h$，采用 $2\widehat h(P)=\mathrm h(u(P))+O(1)$ 的正规化。故当 $[n]P\ne O$ 时
$$
 \mathrm h(s)=6\widehat h(P)+O(1),\qquad
 \mathrm h(R_n(s))=6n^2\widehat h(P)+O(1).
 \tag{6}
$$
误差只依赖 $E_0$。在次数至多 6 的非扭点上，$\widehat h$ 有严格正的统一下界。因为 $\widehat h\le1$ 的这类点按 Northcott 定理只有有限个，非扭点的规范高度为正。相同次数限制下扭点也只有有限个。

还有常数 $C$，对所有 $|n|\ge2$ 和所有上述点，
$$
 \log^+|R_n(s)|_\infty\le C(1+\widehat h(P))\log(2|n|).
 \tag{7}
$$
此估计的关键是高度依赖为**一次**。给出原定理的参数核对以免将随曲线变化的常数当成一致常数。

曲线有复乘，因 $(u,v)\mapsto(\zeta_3 u,v)$ 给三阶自同构。固定模型 $(2v)^2=4u^3+4$ 和复周期基 $\omega_1,\omega_2$。选取远离零的一个有界平移基本平行四边形，在其内取 $P$ 的对数 $\lambda$。取最近格点 $a\omega_1+b\omega_2$ 于 $n\lambda$，则 $|a|+|b|=O(|n|+1)$，且
$$
 \Lambda=n\lambda-a\omega_1-b\omega_2\ne0.
$$
应用 [Ably–Gaudron 2003，定理 1.1，式 (6)](https://www.numdam.org/item/10.1016/j.crma.2003.09.018.pdf#page=3)，亦可对照[作者版本](https://lmbp.uca.fr/~gaudron/art3.pdf#page=3) 和 [Yap，推论 5.4](https://arxiv.org/pdf/2302.01562#page=22)。取三项对数、一条非零线性方程。系数 $n,-a,-b$ 是有理整数，属于复乘域。取数域 $\mathbb Q(u,v,\sqrt{-3})$，次数至多 12，包含复乘域。三个点为 $P,O,O$，允许为原点取非零周期作对数。参数 $E=e$ 固定。三个对数及其绝对值的倒数都有统一上界，超平面高度为 $O(\log(2|n|))$。三个点的高度参数之积（原文的 $\prod\log a_i$）可取为 $O(1+\widehat h(P))$，另两个周期的贡献为常数。原定理的非零情形给
$$
 \log^-|\Lambda|\le C_1(1+\widehat h(P))\log(2|n|).
$$
固定复环面上 $u^3$ 仅在原点有六阶极点，故 $\log^+|R_n(s)|_\infty\le6\log^-|\Lambda|+O(1)$，得 (7)。

## VII.8　跨全部纤维与所有倍数的有限性

考虑 $U(\mathbb Z)$ 上的所有输入，在 $t=z$ 或 $z'$ 纤维乘以任意整数 $|n|\ge2$，要求输出也是仿射整数点。所有可行的输入与输出合起来只有有限个点。并且在非扭情况下，倍数绝对值也统一有界。扭点可有无界的同余重复倍数。

证明如下。若 $y=0$，输入在固定亏格一曲线上，只有有限整点，且在当前纤维是二扭。其余情形令 $X=-x,\ g=\gcd(X^3,D)>0,\ a=X^3/g,\ b=D/g$。由 $g(a+b)=t y^2$ 和 $\gcd(g,t)\mid2$ 得 $t\mid2(a+b)$，且 $a+b\ne0$，故 $\mathrm h(t)\le\mathrm h(s)+O(1)$。若 $P$ 是扭点，(6) 及有理数有界高度的有限性给 $s$ 有限，随之 $t$ 和输入、输出均有限。

若非扭，输出横坐标整使 $R_n(s)$ 的既约分母整除 $|D|$。合用 (6)、(7) 得
$$
 6n^2\widehat h(P)\le C(1+\widehat h(P))\log(2|n|)+2\mathrm h(s)+O(1).
$$
非扭点统一正下界将其化为 $n^2\ll\log(2|n|)+1$。因此只剩有限多个固定倍数，各自可用 [V.4](../phase_05/Global_Arithmetic.md)。这处理了最小素因子任意大的奇数及所有其他倍数。此处不需假定整数 $t^3D$ 无六次方因子，也没有把逐曲线原始除数阈值当作统一阈值。
