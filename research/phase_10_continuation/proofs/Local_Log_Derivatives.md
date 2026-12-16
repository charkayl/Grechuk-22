# X.138　用两个对数导数控制约化时合并的根

**已补正并通过两轮审查。** 本页不要求 X、J 满阶，也不要求约化为可分多项式。取特征零非阿基米德代数闭域，剩余特征不为 2（在本项目取 3）。取参数闭盘，平移缩放到单位闭盘，导数表示对新参数的普通导数。设 X、J 为无盘内极点的非零有理函数，盘内有 $J\mid X^2$，即每处零阶 $s=\operatorname{ord}J\le2r=2\operatorname{ord}X$。假设 Gauss 范数满足
$$
          \tau=\|J'/J\|<\mu=\|X'/X\|.
$$
归一化 X、J 到范数一后记其约化为 $x,j$。取 $|\xi|=\|X\|,\ |\lambda|=\mu$，记 $A=\overline{X'/(\xi\lambda)}$，其中 x 是 $X/\xi$ 的约化。则
$$
                              j\mid A^3.                         \tag{138a}
$$
对 Laurent 单位圆以及 $t\,d/dt$ 同样成立，只需在所有非零剩余点检查，前提是函数在圆上无极点。

## 证明

固定剩余点 $\beta$，令 $i=\operatorname{ord}_\beta x,\ k=\operatorname{ord}_\beta j$，即专化到此的零点重数和。对 $d=1,2$ 取
$$
            R_d=\lambda^{-1}\left(d X'/X-J'/J\right).
$$
两个有理式范数均为一，约化是 $d A/x$。特征零中它们是 $X^d/J$ 的对数导数除以常数，故在该剩余类只能在 $dr\ne s$ 的点有一阶极点。这给出
$$
      i-\operatorname{ord}_\beta A
         \ \le\ \#\{a\to\beta: d r_a\ne s_a\}.
$$
确实将有理式写成最简分式并把分母归一化到范数一，分子范数同为一。分母分解成线性因子后，每个该类中的极点在约化分母贡献一次，其他极点在该点不贡献。约化相消只会降低极阶。单位圆内侧的零极点也只可能在剩余零点有贡献。

将两个界按 $1/3,2/3$ 取加权平均。每一个特征零点的贡献满足
$$
 \tfrac13{\bf1}_{r\ne s}+\tfrac23{\bf1}_{2r\ne s}\le r-s/3 .
$$
若 $s=0$，则 $r=0$ 或左侧为 $1\le r$。若 $s=r$ 或 $s=2r$ 也直接成立。余下 $r\ge2,\ s\le2r-1$，故 $3r-s\ge r+1\ge3$。求和得 $\operatorname{ord}_\beta A\ge k/3$，证毕。

## 在 X.130 的用法

这里取 3 进范数，X 非常数，所以 $\mu>0$。若 $\|L\|=1,\ \|X\|=S,\ \|J\|=R,\ S>0$，令 $\nu=\|L'\|$。对 $F=3LX'-4XL'$，如 $\nu>|3|\mu$，则 F 的归一化约化被 j 整除，因为 $J\mid L'$。若 $\nu\le|3|\mu$ 且 $\tau<\mu$，置
$$
      B=\overline{L'/(3\lambda)},\qquad
      H=\overline{F/(3\xi\lambda)}=\ell A-x B .
$$
有 $j\mid B$，由 (138a) 得 $j\mid H^3$。**只有 $H\ne0$ 时**这才直接给出 F 的零点数下界；若 H 消失，必须另算更低范数的项或利用 B 的整除式。对系数为 3 进单位的 $eJ^2=4X^3+8+cL^4$，当 $S^3\le\max(1,R^2)$ 时，对方程微分有
$$
        \tau\le |3|\mu\max(1,R^{-2}) \qquad(\nu\le |3|\mu).
$$
故 $R>|3|^{1/2}$ 自动满足严格小于。临界等号和更小范数不由这条估计覆盖。

[R104](../certificates/review/R104.md) 指出的 s 为零情形、剩余特征与非恒定条件均已补入。

另见 [B53](../certificates/recheck/B53.md) 的独立复核和审稿输入摘要。
