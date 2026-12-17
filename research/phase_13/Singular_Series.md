# XIII.7　完整奇异级数的区间计算

**无条件的密度计算，含计算机辅助区间算术。** 沿用 [X.64](../phase_10_continuation/proofs/Local_Trace.md) 与 [X.65](../phase_10_continuation/proofs/Singular_Series.md) 的原三元格和有序乘积。所得
$$
 0.42173135261<\mathfrak S<0.42173136621,\qquad
 \boxed{\,5.8648180689<J\mathfrak S<5.8648182580\,}.               \tag{1}
$$
这里 J 为限 x、y 且按 $(x,y)$ 计的实积分。[有限截断复核](agent_analytic/DensityAudit.md) 给 $J\mathfrak S_{\le 2\,000\,000}=5.865149186178\ldots$。其最后几位不能用来表示无穷乘积。这两种常数均未被证明为真实渐近系数。

## 1. 消掉 Euler 乘积中一次项

取 $K=\mathbb Q(\zeta_3), L=K(i)$。取 X.64 的 $\chi_0,\gamma$；令
$\rho_2=\mathrm{Ind}_{K}^{\mathbb Q}\chi_0,\ \rho_4=\mathrm{Ind}_{L}^{\mathbb Q}(\chi_0\gamma)$。
它们是从非平凡有限阶一维特征诱导的自对偶表示，复共轭将诱导特征变为其逆。复共轭在两个表示中各有相等个数的正负特征值。X.64 给出在 $p>3$，$\mathrm{Tr}(\rho_2\oplus\rho_4)(\mathrm{Frob}_p)=a_p=d_p(1+b_p)$。下表记 $d=d_p,b=b_p$，取 $P_i(Z)=\det(1-Z\rho_i(\mathrm{Frob}_p))$。

| $p\bmod12$ | $P_2$ | $P_4$ |
|---|---|---|
|1|$1-dZ+Z^2$|$1-dbZ+(d+b^2)Z^2-dbZ^3+Z^4$|
|5|$1-Z^2$|$1+Z^4$|
|7|$1-dZ+Z^2$|$1+dZ^2+Z^4$|
|11|$1-Z^2$|$(1-Z^2)^2$|

验证如下。令 $\tau$ 为 $E:Y^2=X^3-2X$ 三扭上 $G_{\mathbb Q(i)}$ 的 $\mathbb F_9^\times$ 标量特征提升为复八次单位根后诱导到有理域所得的二维表示。限制到 $G_L$ 为 $\gamma\oplus\bar\gamma$，由两二次域线性无交和诱导公式，$\rho_4=\rho_2\otimes\tau$。分裂于 L 时四根为两对互逆特征值的两两积，二次项为 $d^2+b^2-2=d+b^2$。模 12 为 5 时三次部分平方为 1，八次根在模 3 的范数为 −1，故为原八次根。模 12 为 7、11 时 $\tau$ 中 Frobenius 互换两线，平方为标量，由三扭上的行列式得该标量分别为 −1、1。由此得后面三行。

两表示在 2、3 处均无惯性不变量，导子分别为 $108,2^{16}3^6$。一种核法是 $\rho_2$ 为纯三次域的置换表示减平凡表示，其导子为[域判别式绝对值 108](https://www.lmfdb.org/NumberField/3.1.108.1)，2 和 3 均全分歧。在 2 处 $\tau$ 的导子指数与 [E 的指数 8](https://www.lmfdb.org/EllipticCurve/Q/256/b/1) 相同。事实上三除多项式 $3X^4-12X^2-4$ 所有根的二进阶为 $1/2$，故无非零惯性固定点。三进 Tate 模若有不变向量可取本原再约化。野惯性各子群在模 3 约化时不损失像，因约化核是 pro-3 群，野惯性是 pro-2 群。非平凡子群在行列式 1 的二维表示中无不变量，在三扭上可用半单性，在复诱导表示中固定 $i$ 时看两逆特征，反转 $i$ 时矩阵平方为 −1。故各野惯性余维相同。$\tau$ 在 3 处至多驯分歧，因像的阶整除 16。在 2、3 处 $\rho_4$ 仅有一个张量因子在野惯性上非平凡且无不变量。Swan 指数各为 $2(8-2),2(3-2)$，再加 4 得所需指数。

对 $p>3$ 令 $R_p=(1+a_p/p)P_2(1/p)P_4(1/p)$。由一次项消失及 X.65 的有序收敛，从 $\Re s>1$ 的 Euler 乘积沿实轴取极限给出
$$
 \mathfrak S=\tfrac23 L(1,\rho_2)L(1,\rho_4)\prod_{p>3}R_p .
$$
这里 $2/3=(3/4)(8/9)$，剩余乘积绝对收敛。

## 2. 两个 L 值

令 $d=1,2$ 分别对应 $\rho_{2d}$，N 为其导子，$A=\sqrt N/(2\pi)^d$，$L(s)=\sum c_n/n^s$。由 [Artin 诱导、完备化及函数方程](https://www.math.iitb.ac.in/~dprasad/artin.pdf#page=8) 与非平凡有限阶 Hecke 特征的整性，略去常数后
$\Lambda(s)=A^s\Gamma(s)^dL(s)=\varepsilon\Lambda(1-s)$ 整，$\varepsilon=\pm1$。不需要假设一般 Artin 整性。取
$$
 f_1(x)=e^{-x},\qquad
 f_2(x)=\int_0^\infty e^{-u-x/u}\,du/u=2K_0(2\sqrt x),\qquad
 \Theta(t)=\sum_{n\ge1}c_n f_d(nt/A).
$$
Mellin 变换依次为 $\Gamma(s)^d,\Lambda(s)$。由 Mellin 反演和函数方程，$\Theta(1/t)=\varepsilon t\Theta(t)$。移线可用有限阶 Hecke L 函数在固定竖条的多项式增长与 Stirling 指数衰减。下述区间核验在 $t=1$ 的值均正，故两符号均为正。令 $V_i(x)=\int_x^\infty f_d(u)u^{i-1}du$。将 Mellin 积分在 1 分开得
$$
 L(1)=\sum_n c_n\{V_1(n/A)/n+V_0(n/A)/A\}.                       \tag{2}
$$

**系数及截断。** 按素数递增做形式除法。若 $P(Z)=1+\sum_j a_jZ^j$，则对 p 的倍数按 n 递增置 $c_n=-\sum_{p^j\mid n}a_j c_{n/p^j}$，初始仅 $c_1=1$，跳过 2、3。上限依次为 200、200000。绝对值系数被 $d_{2d}(n)$ 控制，故 $\sum |c_n|/n^2\le\zeta(2)^4<8$。因 $V_0\le V_1/x$，截断误差依次至多 $8\sup n^2 f_d(n/A)$ 和 $16\sup nV_1(n/A)$，上确界取尾部。$d=1$ 时 $V_1=f_1$；$d=2$ 用 $u=\sqrt x e^v$ 和 $\cosh v\ge1+v^2/2$ 得
$$
 f_2(x)\le\sqrt\pi x^{-1/4}e^{-2\sqrt x},\qquad
 V_1(x)\le\sqrt\pi(\sqrt x+1/2)e^{-2\sqrt x}\quad(x\ge1).
$$
代入两个截点即得各误差小于 $10^{-15}$（上界在尾部递减，$A_1<1.66,A_2<176$）。

**核函数计算。** $d=1$ 的 $V_0$ 用 Arb 的指数积分 $E_1$。令 $b_j=(j!)^{-2},\,g_j=2H_j-2\gamma_{\rm Euler},\,l=\log x$。[Bessel 级数 DLMF 10.31.2](https://dlmf.nist.gov/10.31#E2) 与逐项积分给
$$
\begin{aligned}
 f_2(x)&=\sum_{j\ge0} b_j x^j(g_j-l),\\
 V_1(x)&=1-\sum_{j\ge0}b_j x^{j+1}(g_j-l+1/(j+1))/(j+1),\\
 V_0(x)&=(l+2\gamma_{\rm Euler})^2/2+\pi^2/6-
           \sum_{j\ge1} b_j x^j(g_j-l+1/j)/j .
\end{aligned}
$$
第三行常数来自 $\Gamma(s)^2$ 在 0 的 Laurent 常数项，等价于将积分的 $j=0$ 奇异项显式扣除。计算取 $j<160$。在 $0.005<x<1200$，首个舍去项的公共幂 $1200^{160}/(160!)^2<10^{-75}$，后续比率小于 0.047，乘对数和调和数（可用 $2j+11$）及积分因子后每一核的误差小于 $10^{-68}$。即使用 $\sum_{n\le200000}|c_n|\le8(200000)^2$ 亦充分。程序对 $\Theta(1),L(1)$ 各另加 $10^{-14}$ 半径，涵盖以上解析截断。其余由 95 位十进精度的 Arb 实球计算并保留外包误差。结果约为
$$
 (\Theta_1(1),\Theta_2(1))=(0.53137666,\ 1.67047055),\qquad
 (L(1,\rho_2),L(1,\rho_4))=(0.814624059261,\ 0.888990152736).
$$

## 3. 校正乘积的严格余量

以 $M\ge2\,000\,000$ 为截点。对 $p>M$，$\log R_p$ 的二次项按模 12 的四行分别为
$$
 C_p/p^2,\quad C_p\in[-21,1],\quad -1,\quad -1,\quad -3
$$
（第一行取值由 $d=2,-1,\ b=-2,0,2$ 代入）。三次及以上总模至多 $75/p^3$，因为 $|a_p|\le6$ 且六个倒根皆单位模。对 $r=1,5,7,11$，置
$$
 U_r=\tfrac14\sum_{\chi\bmod12}\chi(r)\log\left(
 L(2,\chi)\prod_{3<p\le M}(1-\chi(p)/p^2)\right).
$$
四个实特征的 L 值由 $\sum_{j=1,5,7,11}\chi(j)\zeta(2,j/12)/144$ 计算。正交性给 $U_r=\sum_{p>M,k\ge1,\ p^k\equiv r(12)}1/(kp^{2k})$。故尾部对数位于以
$-10U_1-U_5-U_7-3U_{11}$ 为中心、半径 $11U_1+100/M^2$ 的区间。额外余量同时支付 $\sum 75/p^3$ 和对数展开 $k\ge2$ 所引入的误差，直接改用所有整数求和即可。

[程序](scripts/singular.py) 使用 python-flint 0.9.0 和 [独立实积分及迹实现](agent_analytic/verify_density.py)。运行 python -B scripts/singular.py 10000000 得 [千万截断复算](checks/singular10m.expected.txt)。同法 [二百万截断](checks/singular.expected.txt) 亦排除旧截断值作为全乘积。两个截断共用 L 值计算，不能据此宣称完全独立。

## 4. 独立输入与交叉核验

[解析代理的局部核算](agent_analytic/ArtinLocal.md) 另用分歧群直接计算导子。[独立数值核算](agent_geo/Singular_Review.md) 改用 Cornacchia、最小素因子递推和 Bessel 函数，四维截点改为 140000，[独立输出](agent_geo/check_series.expected.txt) 包含区间 (1) 内的再次外包。两条重算共享实积分的严格界。
