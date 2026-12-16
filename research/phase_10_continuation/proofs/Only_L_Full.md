# X.137　只保留 L 的极阶

**项目内两轮复审通过。** 采用 [X.130](Double_Curves.md) 参数曲线上的特征零必要条件，允许任意 3 进系数扩域。假设
$$
 eJ^2=4X^3+8+cL^4,\quad J\mid X^2,\quad |e|_3=|c|_3=1.
$$
单端三者的 $L,X,J$ 次数为 $n,4n/3,w$，双端为各极点处同样的阶。取 $5n/6\le w\le n$，单端 $w<n$，$n>0$。若经参数换元后**仅 L** 系数整且各指定端系数为单位，则不可能。X 与 J 均不预设整或满阶。以下普通导子和对数导子分别用于单端和双端。

## 1　首项与大范数分支

取 $D=8+cL^4$。若 $\|J\|\le1$，X 也整，因 $2w<4n$ 在端点有 $4X_{\rm top}^3=-cL_{\rm top}^4$，所以 X 满阶，由 [X.133](Three_Small_J.md) 排除。以下设 $R=\|J\|>1$，则 $S=\|X\|=R^{2/3}$。将 J、X 分别除以同范数常数 $\eta,\xi$ 得 $Y=J/\eta,\ V=X/\xi$。J 根处 L 为单位，因此 Y 满阶 w，见 X.133 第一段。

记 $\ell=\bar L,\ j=\bar Y,\ x=\bar V$。由 $e\eta^2Y^2=4\xi^3V^3+D$，有 $j=T^3,\ x=aT^2$ 对某非零常数 a，在剩余代数闭包内吸收常数。T 满阶 $w/3$，因为平方与立方互素，双端单项式单位的指数也相容。又 $J^3\mid D^2$，故 $Y^3\mid D^2$ 且商整。因此
$$
                T^9\mid(8+c\ell^4)^2,\qquad (T,\ell)=1.        \tag{137a}
$$

## 2　导数比较

写 $\partial=d/dt$ 或 $t\,d/dt$，并置
$$
 F=3L\partial X-4X\partial L,\quad
 f=2w-5n/3-\rho,\qquad \rho=1\text{ 或 }0.
$$
X.130 第二节的纯代数推导给 $J\mid\partial L$ 且 F 各端极阶 f（若 f 负已矛盾）。记 $p_0=|3|_3,\ \mu=\|\partial V\|,\ \nu=\|\partial L\|$。若 $\nu>p_0\mu$，则 $F/\xi$ 按范数约化后为 x 与 $\partial L$ 归一化约化之积的非零常数倍。后者被 j 整除，因为 Y 范数一且 $Y\mid\partial L$。这与 $f\le w/3$ 矛盾。故 $\nu\le p_0\mu$。

对 $Y^2=(4\xi^3/(e\eta^2))V^3+D/(e\eta^2)$ 求导，得 $\|\partial Y\|\le p_0\mu$。取 $|\lambda|=\mu$，记
$$
             A=\overline{\partial V/\lambda},\qquad
             B=\overline{\partial L/(3\lambda)} .
$$
$A\ne0,\ T^3\mid B$。写 $V^2=Y Q$ 且 Q 整，微分后知 $\|\partial Q\|\le\mu$。除以 $\lambda$ 约化给 $T^3\mid x A$，即 $T\mid A$。

于是 $H=\ell A-xB$ 被 T 整除，且是 $F/(3\xi\lambda)$ 的约化。若 H 为零，则 $\ell\mid B$ 又 $T^3\mid B$，互素且总次数或宽度超过 $\partial L$ 的支撑，故 B 为零，再迫 A 为零，矛盾。若 $f<w/3$，则 H 非零也不可能。只余双端 $w=n$。

## 3　双端等阶

此时 $H=\kappa T,\ B=\lambda_1 T^3$ 为常数倍，其中 $\kappa\ne0$。故
$$
                 \ell\mid\kappa+a\lambda_1 T^4 .                \tag{137b}
$$
因 $\ell$ 非单位，$\lambda_1\ne0$。若 T 的非零根重数为 k，(137a) 迫使 $8+c\ell^4$ 至少有 $\lceil9k/2\rceil$ 阶零点。故 $\partial\ell$ 在该处至少有 $4k$ 阶零点，因 $\lceil9k/2\rceil-1\ge4k$。于是 $T^4\mid\partial\ell$，宽度比较迫使 $\partial\ell=0$。所以 $\ell$ 只含三倍指数。对 (137b) 中的整除式求导，得 $\ell\mid T^3\partial T$，因互素得 $\ell\mid\partial T$。由两端宽度 $\partial T=0$。将 $\ell,T$ 同时改以 $t^3$ 为参数，(137a)、(137b) 仍成立，两个商按模三拆分即可；两者极阶比仍为 $3:1$。反复使正极阶除以三，矛盾。

本页只排除能使 L 保留原来单端次数或双端两个满阶的模型。若在所有参数坐标中 L 都有端项丢失，仍需其他论证。

审查见 [R103](../certificates/review/R103.md) 和 [B52](../certificates/recheck/B52.md)。本项目里的系数和所选坐标都可在有限扩张中取到。一般带延拓绝对值的扩域也可采用 X.132–133 的证明，因为层次只取有限支撑上的最大值，归一化因子能用对应系数取得，根的分解在赋值代数闭包进行，不需要离散值群或极限。
