# X.127　一次二倍回整的统一大小限制

本页仅采纳 [X.79 的整数 abc](Radical_Transfer.md)。所给渐近式和有限例外在采用有效整数 abc 时有效。记 $z'=-z-y^2$。点对均为任意有理仿射输入到原曲面的仿射整输出。这里取正负二倍，保留 $y,z,z'$ 三者之一。固定 x 的全部非平凡倍数已由 X.81 处理。

## 统一坐标

按 [VIII.9–10](../../phase_08/Four_Fiber_Dynamics.md)，固定 y 时 $L=y,\ e=c=1,\ J=2z+y^2$，输入全整。固定 $t=z$ 或 $z'$ 时 $t=eL^2,\ e\in\{1,-2\},\ c=-4e^2,\ L>0,\ J=2L y_{\rm in}$。此处 t 取 z 的符号，与 X.125 的因子相反。后一情形 L 奇且 $3\nmid L$，因为整输出有 $v_2(t)\le1$，且 $x_{\rm out}^3\not\equiv 2\bmod 9$。$J/2$ 为整数，与 L 互素（VIII.9 对 $p\mid L$ 的局部论证，且 2 处 $y_{\rm in}$ 为单位）。

记 $X=-x_{\rm in}$、$X_2=-x_{\rm out}$，有
$$
 eJ^2=4X^3+8+cL^4,\quad J\ne0,\quad X,J,X_2\in\mathbb Z,\qquad
 X_2=\frac{9X^4}{eJ^2}-2X,\qquad J\mid 3X^2.                     \tag{127a}
$$
对每个有界 L，整输出在固定纤维上由 X.79 (1) 未约分的估计有界，每一输出至多四个二倍原像，允许两种符号。以下限 $B=|L|$ 足够大。

## 两侧不等式

设 $D=8+cL^4\ne0$。固定坏素数以外，$a=v_p(J)>0$ 强制 $v_p(X)\ge\lceil a/2\rceil$，故
$$
 v_p(D)\ge\min(2a,3\lceil a/2\rceil)\ge a+1.
$$
对 2 也可用此式。在 3 用 $v_3(X)\ge\lceil(a-1)/2\rceil$，当 $a\ge5$ 同样足够，小 a 至多损失 $3^4$。所以 $\operatorname{rad}|D|\ll |D|/|J|$。对 $D=8+cL^4$ 用整数 abc，公共因子有界，给 $\operatorname{rad}|D|\gg_\epsilon B^{3-\epsilon}$。由此
$$
 |J|\ll_\epsilon B^{1+\epsilon},\qquad X^3=-(c/4)L^4+O_\epsilon(B^{2+\epsilon}),\qquad
 |X|\asymp B^{4/3}.
$$
重选容差吸收平方。反向写 $4X^3+cL^4=E=eJ^2-8\ne0$。若 $g=\gcd(4X^3,cL^4)>0$，约分后三项根基至多 $O(|XL|\cdot |E|/g)$。确实前两项素因子来自 $6XL$，最后一项用整值 $|E|/g$ 自身。于是
$$
 B^{4/(1+\delta)}\ll_\delta |XL E|g^{-\delta/(1+\delta)}\le |XL E|.
$$
任意小 $\delta>0$ 给所需下界，且不需要假定 g 有界。综合得
$$
 B^{5/6-\epsilon}\ll_\epsilon |J|\ll_\epsilon B^{1+\epsilon},\qquad
 B^{10/3-\epsilon}\ll_\epsilon |X_2|\asymp B^{16/3}/J^2\ll_\epsilon B^{11/3+\epsilon}. \tag{127b}
$$
最后一步第一项远大于 $2X$。这些常数跨全部输入分母和三种纤维。

## 两个后果

1. 对固定 $e,c,L$，上式给 $X$ 到唯一实立方根 $\sqrt[3]{-c L^4/4}$ 的距离为 $O_\epsilon(B^{-2/3+\epsilon})$，对大 B 至多一个整数选择。给定 X 只有两种 J，至多常数个符号及坐标选择。因此 [VIII.12 的点对](../../phase_08/Four_Fiber_Dynamics.md) 满足 $\#{\cal E}_2(N)\ll_\epsilon N^{3/10+\epsilon}$。用到了 [X.126](All_Higher_Multiples.md) 跨所有更高倍的有限性，不要求 VQ 或 HA₄。
2. 固定 y 的此类二倍输入除有限例外以外都不能是四方向中任何 $|n|\ge2$ 的有理倍点输出。这里允许基本对称和 x 方向的 T 平移，不含其他同源。确实，其 $|y|\asymp |x|^{3/4}$，且 $|z|,|z'|\asymp |x|^{3/2}$，因为两因子是 $(L^2\pm J)/2$。若前一步为 y 二倍，(127b) 迫使 $|y|\ll |x|^{3/10+\epsilon}$。若为 z 或 $z'$ 二倍，迫使 $\min(|z|,|z'|)\ll |x|^{3/5+\epsilon}$。两者均不相容。其余倍数和 x 步由 X.126 及 X.81 排除到有限集。故以 y 二倍结束的两个连续非平凡倍点步骤，只可能产生有限多个不同整终点，即便起点任意有理，允许两步间基本对称。这里的非平凡是标签绝对值至少二。

若最后一步保留 z 或 $z'$，其中间点可以非整。上述第二个推论没有覆盖该情形。
