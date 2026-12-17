# 两个一次式独立时的有效检验

本文只讨论 [XIII.50](agent_geo/Quartic_Contact_Review.md) 规定的双端商模型。$P=u+v=y^2,\ K=v-u,\ uv=x^3-2$。目的在于明确哪些参数仍值得检查。结论不限制不满足该假设的曲线或孤立整点。

## 1. 对照 X.34 和 X.35

将 XIII.50 (1) 乘四并配方，恰好得到 [X.34](../phase_10_continuation/proofs/Contact_Quadric.md) (35)
$$
 (K-C_0x-D_0-B_0P)^2=P(a x+b+\delta P),
$$
$$
  C_0x+D_0=2\ell,\quad B_0=(c-1)/\lambda,\quad
  a x+b=4\big(p_1+(c-1+\lambda)\ell\big)/\lambda,\quad
  \delta=((1+c+\lambda)^2-4c)/\lambda^2 .
$$
两次线性换元可逆，尤其两个一次以下多项式 $p_1,\ell$ 线性相关当且仅当 $C_0x+D_0,a x+b$ 线性相关。以双盖正规化的有理整种子为目标时，[X.37](../phase_10_continuation/proofs/Pure_Ends.md) 排除 $a=0$。若 $a\ne0$，依 [X.35](../phase_10_continuation/proofs/Laurent_Pair.md)，取
$$
 f=-b/a,\quad e=-4\delta/a,\quad d=C_0 f+D_0,\quad D=e^3d,\quad F=e^2f.
$$
上述线性相关当且仅当 $d=0$。因此 [XIII.55](Proportional_Obstruction.md) 正好排除 X.35 中整个 $D=0$ 的整种子分支。相对于选择乘法参数的 Laurent 公式，该判别无需指定种子位置。

有整种子时还必须满足
$$
             ij-9M^2\ne0,\qquad R_{00}=D^2+4F^3-8e^6\ne0,\qquad
             R_{20}R_{02}=4ACD^2\ne0.
$$
第一式是 [X.36](../phase_10_continuation/proofs/Rank_Drop.md)，第二式来自 [XIII.49](Vertex_Exclusion.md) 的锥顶排除，因锥顶有 $x=f,\ P=0,\ K=d$，第三式是 X.35 (40)，其中 $A,C$ 为非有理的共轭系数。X.36 的矩阵与三次数域中线性变换的秩无关。

## 2. 给定一般系数时的整种子判定

给定 X.35 中实二次域 $L=\mathbb Q(\sqrt m)$（m 是正无平方因子整数），$A,C=\bar A,p,\bar p,Q,\bar Q$ 及有理 $B,D,F,M,e$，其中 $pMe\ne0$。须先逐项核实 X.35 的参数假设和多项式恒等式 (38)。若只给 $e^6$，先检验有理六次幂并逐个处理两个符号。以下检验不需要给出任何范数方程的初始解。

置 $n=M/e^3$，由 X.35 的反向公式，将范数一的参数 t 吸收进 $r=r_0/t$ 后，全部待检点为
$$
 r\in L^\times,\quad r\bar r=n,\qquad U=p e^3\bar r^3+Q\bar r+r,\quad V=\bar U,
$$
$$
 y=U+V,\quad x=eUV+F/e^2,\quad
 K=A U^2+B UV+C V^2+D/e^3,\qquad z=(K-y^2)/2 .
$$
也可直接在 (38) 中代入 $S=e^{3/2}\bar r$。对每个 r，三坐标自动有理且满足原方程。任何给定 $r_0$ 及其所有范数一参数都落在上式中，反向可以取 $t=1$。

**用 x 控制分母。** 代入 $\bar r=n/r$，视 r 为变量。x 是 Laurent 多项式，最高项 $e^4\bar p\,r^4$，最低项 $e^4p n^4/r^4$。若 $x=x_0\in\mathbb Z$，则 $r^4(x(r)-x_0)=0$ 的系数可用与 $x_0$ 无关的正整数清到 $\mathcal O_L$，首项系数 $b_*$ 非零且固定。于是 $b_*r$ 为代数整数，因给原八次关系乘 $b_*^7$ 就得到关于 $b_*r$ 的首一关系。故 $H=2|N_{L/\mathbb Q}(b_*)|$ 满足
$$
                Hr=I+J\sqrt m,\qquad I,J\in\mathbb Z
$$
（使用 $2\mathcal O_L\subset\mathbb Z[\sqrt m]$）。因此只须判定
$$
             I^2-mJ^2=H^2n .
$$
右边非整数则无解。否则把 $r=(I+J\sqrt m)/H,\ \bar r=(I-J\sqrt m)/H$ 代回 U、V 和三坐标，得到 I、J 的有理系数多项式。取正公共分母 E，将三个乘 E 的多项式同时模 E 检验，包含 z 的除二条件。这是充要的整性检验。

按 [XIII.54 §4](Pell_Inverse.md) 的单位约化，取整数系数范数一单位 $\epsilon>1$，取幂 $j>0$ 使 $\epsilon^j\equiv1\bmod E$。只检验 $1\le |I+J\sqrt m|<\epsilon^j$，另一嵌入由固定非零范数控制。有限枚举完即得到有无种子的确切答案。找到任何一个后，乘以 $\epsilon^{jk}$（k 为任意整数）保留全部整性，且每个 x 只有至多八个 r。故 x 取无穷多不同整数值。更进一步，$|x|=O(\epsilon^{4j|k|}),\ |y|=O(\epsilon^{3j|k|})$，从而该模型单独给 $N(T)\gg\log T$。

此处的充分性只需要 (38) 恒等和上述参数条件。必要性针对这种有理参数化所给的种子。系数系统本身尚未解出，判定只对给定输入终止。

## 3. 可在一般输入上预先排除的一组 3 进系数

回到 XIII.50 记号。对多项式用 $\nu$ 表示所有系数 3 进赋值的最小值，零取正无穷。设 $A_*=1+c+\lambda$。若在某一方向满足
$$
\begin{gathered}
 \nu(A_*)=0,\quad \nu(c)\ge3,\quad \nu(\lambda)>0\text{ 且为奇数},\\
 \nu(p_1)\ge2,\quad \nu(p_1+2\lambda\ell)\ge3,\qquad
 \nu(6 A_*(x-1)^2-\lambda\ell^2)\ge3,
\end{gathered}
$$
则双盖正规化不可能有 3 进整种子。这里允许 $p_1,\ell$ 线性无关。理由是
$$
 y^2(u+p_1+(c+\lambda)v)=\lambda(v-\ell)^2
$$
同样强制 $3\mid u,\ x\equiv2\bmod3,\ \nu(u)=1$，在 $y=0$ 沿用正规化的单位论证。再将 Q 写为
$$
 u^2+A_*(x-2)^3+cv^2+p_1u+(p_1+2\lambda\ell)v+
                 (6 A_*(x-1)^2-\lambda\ell^2)=0
$$
便只剩 $u^2$ 赋值为 2。未证明每个独立模型都落入这些系数条件。
