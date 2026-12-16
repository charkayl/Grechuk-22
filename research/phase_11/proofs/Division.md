# XI.5　任意次数的二倍曲线必须有足够多的分母零点

本期新推导。局部与几何命题只用特征零。全体整数倍点推论保留 X.130 的全局输入，未使用 XI.1–3。

## 命题与假设

在特征零代数闭域上的射影直线去掉 $s=1,2$ 个点，取非零正则函数 $L,X,J$，满足
$$
 eJ^2=4X^3+8+cL^4,\qquad J\mid X^2,\qquad ec\ne0.
$$
设它们在每一端的极阶分别是 $n,m=4n/3,w$，$n>0,\ 5n/6+\rho/2\le w\le n-\rho$，其中单端 $\rho=1$，双端 $\rho=0$。这些是 [X.130 §2](../../phase_10_continuation/proofs/Double_Curves.md) 的几何必要条件。以端点为无穷或 $0,\infty$，取导子 $\partial=d/dt$ 或 $t\,d/dt$。记
$$
 a=\sum_{\text{内点}}\max\{0,\operatorname{ord}J-\operatorname{ord}X\}.
$$
则
$$
 \boxed{ a\ge s(w-7n/9+\rho/3)\ \ge sw/15. }                  \tag{8}
$$
特别地，J 不能整除 X，J 必有重根。

## 一个在好根处多消失一倍的式子

设 $D=8+cL^4,\ G=\partial L/J,\ F=3L\partial X-4X\partial L$。在 J 根处写 $j=\operatorname{ord}J>0,\ i=\operatorname{ord}X\ge j/2$。L 为单位，且 $d=\operatorname{ord}D\ge\min(2j,3i)\ge j+1$，故 G 正则，$\operatorname{ord}G=d-1-j$。由 $4X^3/L^4=-c+(eJ^2-8)/L^4$ 的首个非常数项算出 F 的每端极阶为 $f=2w-5n/3-\rho$，G 的为 $g=n-w-\rho$。要点是
$$
 W=eFJ+48GX .
$$
在 $j\le i$ 的根附近置 $U=X/J$，它局部正则。将 $D=J^2(e-4JU^3)$ 微分并除以 $2J$，得
$$
 2cL^3G=e\partial J-6J(\partial J)U^3-6J^2U^2\partial U.
$$
所以 $eF\equiv3eL(\partial J)U\equiv6cL^4GU\equiv -48GU\bmod J$。故 W 至少消失 $2j$ 阶，包括非单根。

若 $k=j-i>0$，则 $j\ge2k$，$\operatorname{ord}F=i-1$。W 两项的阶分别为 $j+i-1$、$d-1-j+i$。故
$$
 \operatorname{ord}W\ge 2j-k-1-\max(0,3k-j)\ge 2j-3k
$$
用到 $k\ge1$。

## 非零性，尤其两端等阶

W 的两个名义极阶为 $f+w,\ g+m$，后者比前者大 $4(n-w)$。若 $w<n$ 则 W 非零。若 $w=n$，必为双端，G 是非零常数。若 $W=0$，则 $U=X/J=-eF/(48G)$ 正则，在两端均有 $n/3$ 阶极点，必有一个内点零，记其阶为 $r>0$。考察 $eF=-48GU$。

* 若 J、L 均不为零，F 在此阶 $r-1$，矛盾。
* 若 L 为零，J 为单位且 $eJ^2=8$，$\partial L=JG$ 给 L 单根。用局部参数比较 $eF/U$ 的常数项得 $8(3r-4)G=-48G$，无正整数解。
* 若 J 为零，L 为单位。上面微分式给 $e\partial J=2cL^3G$ 在此非零，故 J 单根。此时 $\partial X/U$ 的极限为 $(r+1)\partial J$，从而 $-48(r+1)G=-48G$，仍矛盾。

于是 W 非零。全体内点 J 零的总重数为 sw。将 W 的消失阶下界相加，与总极阶对照，
$2sw-3a\le s(7n/3-w-\rho)$。这正是第一式，第二式用 $w\ge5n/6$。此处未假设 J 平方自由。

## 算术推论

采纳 [X.127](../../phase_10_continuation/proofs/Double_Window.md)、X.130 归约所需的整数 abc、四项 HA、Siegel 和相应历史引理。对保留 y 的单次正负二倍，从任意有理仿射输入到普通整输出，写 $X=-x_{\rm in}, J=2z_{\rm in}+y^2$。这里 X,J 为整数，$J\ne0$。则有一致下界
$$
 \frac{|J|}{\gcd(|J|,|X|)}\gg |J|^{1/15}.                         \tag{9}
$$
在 X.130 的任一固定无限贡献曲线上，函数 $J/X$ 的零除子次数为 $a+s(m-w)$，因为端点另给 $m-w$。归一化为有理直线，同次数除子线性等价，故
$$
 h(J/X)=\frac{a+s(m-w)}{sw}h(J)+O(1),\qquad
 h(X)=\frac{m}{w}h(J)+O(1).
$$
这是高度在归一化有理点上的等式。因 $m>w$，对大 J 有 $|X|>|J|$。所以约分后分子的对数恰为
$$
 h(J/X)-h(X)+h(J)=\frac{a}{sw}\log |J|+O(1).
$$
有限个异常点及 $X=0$ 可并入隐常数。只有固定有限条曲线，故 (9) 对并集成立。

又 $J\mid3X^2$，故 $\operatorname{rad}|J|\le3\gcd(|J|,|X|)$。于是 $\operatorname{rad}|J|\ll |J|^{14/15}$。尤其 J 平方自由，或 $|J|/\operatorname{rad}|J|$ 一致有界的此类点对总共有限，因 J 已有界，X.127 的下界迫使 y 有界，固定纤维仅有限。任何固定 $\eta<1/15$ 时，$|J|/\operatorname{rad}|J|\le |J|^\eta$ 也只给有限多点对。此结论不限参数次数，并未排除高度向重因子集中的分支。
