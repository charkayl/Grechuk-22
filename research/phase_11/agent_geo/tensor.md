# 单标记谱高度与两腿矩阵的能力边界

核对的是 [Absolute spectral height inequalities on the projective line](https://github.com/openai/math/blob/main/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/build/main.tex#L663-L858) 的指定单标记、单频带代入，以及 [Simultaneous adelic comparison 的裸矩阵比较](https://github.com/openai/math/blob/main/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L85-L111)。以下不需要援引两篇论文的主定理来建立该代入的不等式。

## 谱高度代入

取原始整坐标 $P=[a:b]$，$\gcd(a,b)=1$、$ab(a-b)\ne0$，$L=I$，在 $I=[r,2r)$ 上阶数为 1，其他处为 0。有限位旗标只取 $0,\infty,1$，权 $w_v\ge0$，允许任意有限 Galois 扩域。记 $R=R(I)=1/(2r)$。对任意素数 $p$，同一 $p^\mathbb Z$ 轨道至多一个频率落在 $I$，因为相邻频率之比至少 2，故 $C_p^0=0$，也没有多槽相互制约。把 $(a,b)=A_v\alpha_v+B_v\beta_v$ 写在有限位整幺模旗基底内，则 $A_v,B_v$ 均整且最小赋值为 0。单槽的枢轴是
$$
 \min\{\nu_v(A_v)+zw_v/2,\ \nu_v(B_v)-zw_v/2\}
 =\min\{zw_v/2,\ \nu_v(B_v)-zw_v/2\}.
$$
第二个等号在 $\nu_v(B_v)>0$ 时用 $A_v$ 是单位，在 $\nu_v(B_v)=0$ 时用第二项必占优。直接可见增益不超过 $zw_v/2$，也不超过 $\nu_v(B_v)/2$。若 $w_v=0$，增益为 0。

- 对旗标 1，$h(\alpha_v)=\log\sqrt2$，且 $\int_I(zw_v/2)\,dz/z^2=w_v\log\sqrt2$，故其积分贡献由本旗成本全部吸收。
- 对旗标 $0,\infty$，$h(\alpha_v)=0$，而 $B_v$ 分别等于 $\pm a,\pm b$。这两类的全部积分合计至多 $R\log|ab|/2$。对扩域也一样，因为 $\sum_{v\mid p}n_v=1$，且对有理整数 $d$ 有 $\nu_v(d)=\operatorname{ord}_p(d)\log p$。

原文对有理标记的高度为 $h(P)=\tfrac12\log(a^2+b^2)\ge\tfrac12\log|ab|+\log\sqrt2$。单区间比值为 2，原文 $C$ 中没有跨区间项，故
$$
 \frac{C}{R}=\frac{2\log2-\gamma-\log(2\pi)}{2}.
$$
有理标记的反射符号为 $-1$。因 $u+u'\ge2r$ 且 $B(I)=\log2$，得 $|D|/R\le(\log2)^2/4$。谱高度定理右侧 $R h(P)+(C+D)/2$ 减去上面得到的左侧上界 $R\log|ab|/2$，至少是
$$
 R\left[\log2-\frac{\gamma+\log(2\pi)}4-\frac{(\log2)^2}{8}\right]
 =R\cdot0.02931737099245\ldots>0 .
$$
例如用 $0.69<\log2<0.70,\ \gamma<0.58,\ \log(2\pi)<1.84$ 即能严格得正号。这里连稳定性条件也无需使用，因此适用于所有符合指定标记、旗标及频带的稳定数据。即使 $[a:b]$ 随原方程的解变化，点态吸收已经覆盖这种变化；同一估计没有覆盖多标记、同轨多槽、其他旗标或非恒等 $L$。

## 原方程的二腿矩阵

设
$$
 T=\begin{pmatrix}x&z\\ -z-y^2&x^2\end{pmatrix}.
$$
原方程给 $\det T=x^3+z^2+y^2z=2$。矩阵元素的公因数平方整除行列式，所以公因数为 1，Smith 因子恰为 $1,2$。二腿相距 1 时，原文裸矩阵比较左侧只有 $p=2$ 项：
$$
 \sum_p\log\frac{2}{|1|_p^\lambda+|2|_p^\lambda}
 =\log\frac{2}{1+2^{-\lambda}}\le \frac{\lambda}{2}\log2 .
$$
最后一步是算术几何均值。两个实奇异值的乘积等于 2，所以 $\|T\|_{\mathrm F}^2\ge4$，比较右侧 $\lambda\log\|T\|_{\mathrm F}\ge\lambda\log2$。因此这项二腿比较只给所有行列式为 2 的整数二阶矩阵已经满足的关系，无法区分本曲面的整数解。
