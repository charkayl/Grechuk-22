# 原目标的绝对值积分恰为 $T^{13/2}$ 量级

## 定理及意义

设 $A,B,C$ 是三个任意固定非零光滑函数，分别紧支于正半轴，实或复均可。令 $L=T^4,\ M=T^3,\ P=T^6,\ e(t)=e^{2\pi i t}$，
$$
 U(\alpha)=\sum_n A(n/L)e(-4\alpha n^3),\qquad
 V(\alpha)=\sum_y B(y/M)e(-\alpha y^4),\qquad
 H(\alpha)=\sum_w C(w/P)e(\alpha w^2).
$$
取 $S=e(-8\alpha)UVH$。对圆周上任意一族满足 $|E_T|=o(1)$ 的可测集，
$$
 \boxed{\quad\int_{\mathbb T\setminus E_T}|S|\,d\alpha
             \asymp_{A,B,C} T^{13/2}.\quad}                         \tag{1}
$$
更强地，存在 $\eta,c>0$ 仅依赖这三权，使充分大 T 时 $|S|\ge c T^{13/2}$ 的集合测度至少 $\eta$。系数中的 $-4,-1$ 可分别换为任意固定非零整数，目标 8 换为任何实常数时绝对值也不变。

取非负权且在 $w^2=4n^3+y^4$ 的某正实内点为正。全圆有符号积分即 $x=-n$ 的一片原题计数，因 w 正，用模四条件复原 z 没有折半。对这组真正的乘积权，无论选何种趋于零测度的主弧，逐点取绝对值的补弧代价和预测的 T 主量级之比**恰为** $T^{11/2}$ 量级。这是对实际绝对质量的双边估计。不能把它解释为有符号误差下界，亦不排除先按有理点、算术权或稀疏尺度组合再取绝对值的办法。

## 1. 两个高次因子的交叠

置 $a=\int_{\mathbb T}|U|^2,\ b=\int_{\mathbb T}|V|^2$，由正支集和正交性分别渐近于 $L\int |A|^2,\ M\int|B|^2$。以下用 $\mathbb E$ 表示归一 Lebesgue 积分。记 $X=|U|^2/a,\ Y=|V|^2/b$，则
$$
 \mathbb E X=\mathbb E Y=1,\quad
 \mathbb E X^2=2+o(1),\qquad \mathbb E Y^2=2+o(1),\qquad
 \mathbb E XY=1+o(1).                                             \tag{2}
$$
前两项四次矩分别用 [Wooley 定理 2](https://www.math.purdue.edu/~twooley/publ/1995%20T3P.pdf#page=1) 以及 [Browning 与 Heath-Brown 第 2 页式 (5) 所引 Hooley 界](https://arxiv.org/pdf/math/0506497#page=2)。对 $d=3,4$，上界 R 内的正整数 $r_1^d+r_2^d=r_3^d+r_4^d$，去掉排列后仅 $O_\epsilon(R^{5/3+\epsilon})$ 组。权有界，两种排列的交叠只计 $O(R)$，故归一后得 2。混合矩的对角正好为 ab。固定不等的 $y_1,y_2$，若立方差由四次幂差决定且为非零整数，则 $n_1-n_2$ 是该整数的带号因子，每个差给至多两个解。因此非对角贡献至多 $O_\epsilon(M^2 T^\epsilon)=o(LM)$。这里使用 $M<L$，不要求任何相位独立假设。

由 Cauchy–Schwarz，
$$
 \mathbb E\min(X,Y)=1-\tfrac12\mathbb E|X-Y|
 \ \ge\ 1-1/\sqrt2-o(1).
$$
而 $\mathbb E\min(X,Y)^2\le \mathbb E XY=1+o(1)$。因此可取固定 $c_1,\eta_1>0$，使得 $\min(X,Y)\ge c_1$ 的集合至少有测度 $\eta_1$。比如取 $c_1=1/10,\eta_1=1/100$ 即可，因删去小值部分的期望至多 $1/10$，其余部分的期望至多为对应测度平方根乘 $1+o(1)$。

## 2. 二次因子的统一小值界

证明
$$
 \lim_{\lambda\downarrow0}\limsup_{P\to\infty}
 \left|\{\alpha:|H(\alpha)|\le\lambda\sqrt P\}\right|=0.             \tag{3}
$$
此处 P 只需为趋于无穷的正实数，权 C 必须固定。证明不借助三因子联合极限分布。

Dirichlet 逼近使每个 $\alpha$ 落在某既约 $a/q,\ 1\le q\le\lfloor P\rfloor$ 的 $2/(qP)$ 邻域中。固定 $0<\rho<1$。所有 $q<\rho P$ 的区间之并长至多 $4\rho$。其余写
$$
 s=q/P\in[\rho,1],\quad \alpha=a/q+t/P^2,\quad |t|\le 2/\rho,\quad
 c_k(s,t)=\int C(u)e(tu^2-ku/s)\,du .
$$
按 q 分班 Poisson 得
$$
 H=(P/q)\sum_{k\in\mathbb Z} c_k(s,t)\,\mathcal G(a,k;q),\qquad
 \mathcal G(a,k;q)=\sum_{r\bmod q}e((ar^2+kr)/q).
$$
下表等式在求和中取模长前允许提出一个不依赖 k 的单位复数。记 $\bar b$ 为相应分母下的乘法逆元。

|情形|非零的 k|共同的模长|剩余相位|相位参数 $\theta$|
|---|---|---|---|---|
|q 奇|全部|$\sqrt q$|$e(\theta k^2)$|$-\overline{4a}/q$|
|$4\mid q$|$k=2l$|$\sqrt{2q}$|$e(\theta l^2)$|$-\bar a/q$|
|$q=2d,\ d$ 奇|奇数|$\sqrt{2q}$|$e(\theta k^2)$|$-\overline{8a}/d$|

第一行配方。第二行平移 $q/2$ 删去奇 k，其余平移 $\bar a l$ 配方。第三行用 CRT，模二和在奇 k 时为 2，在偶 k 时为零，模 d 的二次与一次系数均乘 $\overline2$，配方得到所列相位。模长亦可把和取模平方，先按两变量之差求和，仅 $q\mid2(r-r')$ 有贡献。三行中 a 遍历既约类，$\theta$ 在分母 $D=q,q,d$ 的均匀网格中无重复，第三行用模 $2d$ 单位与模 d 单位的双射。

对每一行定义
$$
 F(s,t,\theta)=\sum_{k\ {\rm allowed}}c_k(s,t)e(\theta j_k^2),
$$
其中第二行 $j_k=k/2$，其余 $j_k=k$。因 C 光滑紧支，$c_k$ 关于 k 一致快速衰减。故 F 在上述紧参数集连续，并且 $|H|/\sqrt P\ge |F|$。固定 s，F 在 $(t,\theta)$ 上的零集面积为零。证明如下。

* 前两行的常数项 $\int C(u)e(tu^2)du$ 是非恒零的整函数。第三行一次项为 $2\int C(u)\cos(2\pi u/s)e(tu^2)du$，同样是非恒零的整函数。由 $u>0$ 换元 $u^2$ 和 Fourier 变换单射即知，因为非零光滑 C 不可能只支在余弦的离散零点上。
* 对除零测集外的每个 t，代 $e(\theta)$ 为圆盘变量，所得幂级数非零且在闭圆盘连续，内部解析。其边界零集测度零。事实上可先除去原点零因子，使常数项非零，圆周上 $\log|F|$ 的径向均值由 Jensen 公式从下有界，正部一致有界。若边界零集有正测度，负部积分由 Fatou 引理趋于无穷，矛盾。再用 Fubini。

还须检验 s 随 q 变动的均匀性。取连续递减截断 $0\le\gamma\le1$，在 $[0,1]$ 上为一，在 $[2,\infty)$ 上为零。于是
$$
 \Delta_\lambda(s)=\int_{|t|\le2/\rho}\int_0^1
    \gamma(|F(s,t,\theta)|/\lambda)\,d\theta\,dt
$$
为 s 的连续函数，随 $\lambda\downarrow0$ 逐点单调趋零。紧性与 Dini 定理给一致趋零，三行取最大即可。固定 $\rho,\lambda$，把内层换为 D 点等距平均，因一致连续只增 $o_{P\to\infty}(1)$，一致于 $D\ge\rho P/2$。故对每个 q，所有 a 的小值集长度之和至多
$$
 \frac{D}{P^2}\left(\sup_s\Delta_\lambda(s)+o(1)\right).
$$
用的是非负大权，可以把逆元子集补为全网格，完全不需要分母上素数分布。由于 $\sum_{q\le P}D/P^2=O(1)$，先让 P 趋无穷、再令 $\lambda\downarrow0$，最后令 $\rho\downarrow0$，得 (3)。

## 3. 合并

取充分小的固定 $\lambda>0$，由 (3) 使二次小值集测度最终小于 $\eta_1/2$。和第 1 节的交叠集相减，余下至少 $\eta_1/2$ 上三个模长之积至少为 $c_1\lambda\sqrt{abP}\gg T^{13/2}$。删 $o(1)$ 测度仍保留正比例。上界由 $\int|UV|^2=ab(1+o(1))$ 和 $\int |H|^2\asymp P$ 的 Cauchy–Schwarz 立得。证毕。

**适用范围。** 这是独立 w 整格的乘积权结论，积分取到目标 8 时自动满足奇偶。它同样适用于原 z 格限制 y 为偶数，取 $y=2r,\ m=z+2r^2$，在 $n,r,m>0$ 上给乘积权，因 $F=m^2-n^3-4r^4$。没有将结论自动移至非乘积权或带任意高阶同余掩码的积分。参阅 [反审](Audit_Absolute_Mass.md)。
