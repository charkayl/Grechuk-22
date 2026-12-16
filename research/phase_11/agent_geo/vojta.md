# 重纤维审查与有理点 Vojta 证法

所用外部前提是带一次截断计数的 Vojta 不等式。有理点证明只用固定点域 $\mathbb Q$ 的版本，再以 Siegel 处理有限多个例外纤维。以下给出固定 $x,y,z,z'=-y^2-z$ 时整纤维大小的统一上界。它不决定全曲面的整点总数。

## 固定点域的三次方模型

记 $u=-z,\ v=y^2+z$，于是 $uv=x^3-2$，$u+v=y^2$。对给定整数基底 $s$，分别赋予每个整点一个 $q\in\mathbb Q$。每种方程中的 $g$ 均为正数。

| 基底 $s$ | $A(s)$ | $q=p/r$ 取互素分子分母（允许共同换号） | $p-r$ |
|---|---|---|---|
| $x$ | $x^3-2$ | $p=-u/g,\ r=v/g,\ g=\gcd(u,v)$ | $-y^2/g$ |
| $y$ | $y^4+8$ | $p=4x^3/g,\ r=A/g,\ g=\gcd(4x^3,A)$ | $-w^2/g,\ w=2z+y^2$ |
| $z$ | $2-z^2$ | $p=x^3/g,\ r=A/g,\ g=\gcd(x^3,A)$ | $-z y^2/g$ |

三种 $A$ 在整数参数上均不为零。$z=0$ 要求 $x^3=2$，无整数解。$x=0$ 时 $z\mid2$，从而整点有限。$y=0$ 时由 Siegel 定理，$z^2+x^3=2$ 仅有有限多个整点。$w=0$ 没有整点，因为 $4\mid y^4+8$ 要求 $y$ 偶，继而 $x^3=4(y/2)^4+2\equiv2\pmod4$，与立方余数冲突。先将这些有限集合并入最终常数，剩余点均有 $q\notin\{0,1,\infty\}$。

固定 $s$ 后任意取两个参数 $q_1,q_2$，可相等。在 $X=(\mathbb P^1)^3$ 上用 $(s,q_1,q_2)$ 作坐标。约化边界 $D$ 是基底的 $A=0,\infty$，$z$ 型额外加 $s=0$，以及每个 $q$-因子的 $0,1,\infty$。特征零根互异，三坐标分别取不同纤维，因此 $D$ 在几何上为 SNC。令 $H=h(s), h_i=h(q_i)=\log\max(|p_i|,|r_i|)$，记 $(d,\iota)=(3,0),(4,0),(2,1)$ 分别为三型的 $A$ 次数和是否含 $s=0$。直接按每一 $\mathbb P^1$ 的次数计算，
$$
 h_{K_X+D}=(d-1+\iota)H+h_1+h_2+O(1).
$$
带一次截断的 Vojta 固定点域版本给，在一个固定真闭集外，
$$
 (d-1+\iota)H+h_1+h_2
 \le N^{(1)}(D,P)+\epsilon(H+h_1+h_2)+O(1).
$$
使用 ample 类 $\mathcal O(1,1,1)$。在好素位，一次截断指在所得三维点遇到任一边界分量时至多计一次，常数允许舍去固定有限素位。参考 [Vojta，A More General ABC Conjecture](https://swc-math.github.io/aws/1998/98Vojta.pdf)。

## 好素位的截断与 gcd

通用记号 $\operatorname{rad}(m)=\prod_{\ell\mid m}\ell$，以下含负数时取绝对值。基底 $\infty$ 对整 $s$ 无有限素位贡献。$A=0$ 贡献至多 $\log\operatorname{rad}|A|$，$z$ 型附加的 $s=0$ 贡献至多 $H$。在这些素位以外，

- $x$ 型的 $p_i,r_i$ 都是单位，故只有 $p_i-r_i$ 可贡献。它若在素位非单位，消失阶为正偶数，因为 $g_i$ 是单位。该组素位合计至多 $\frac12\log|p_i-r_i|\le\frac12 h_i+O(1)$。
- $y,z$ 型的 $r_i$ 为单位，$p_i$ 只从立方（及 $y$ 型的固定素位 2）取得贡献，合计至多 $\frac13\log|p_i|\le\frac13h_i$。$y$ 型的 $p_i-r_i$ 只从平方取得贡献，合计至多 $\frac12\log|p_i-r_i|\le\frac12h_i+O(1)$。
- $z$ 型在 $zA$ 之外因 $z,g_i$ 都是单位，同样只从平方取得贡献，并可减去 $\frac12\log|z|$。精确说，令 $M=(p_i-r_i)/z=-y_i^2/g_i$。由于 $p_i-r_i$ 是整数，只有 $\ell\mid z$ 时 $v_\ell(M)$ 可能为负。负赋值还要求 $\ell\mid g_i\mid A$，而 $\gcd(z,A)\mid2$ 且 $v_2(A)\le1$，故 $M$ 的分母至多为 2。选定素位上正赋值合计不超过 $\log|M|+\log2$。于是该项至多 $\frac12h_i-\frac12H+O(1)$。两份 $q_i$ 的减项总和消掉基底 $s=0$ 的费用 $H$。

综合有
$$
 N^{(1)}(D,P)\le
 \begin{cases}
 \log\operatorname{rad}|A|+\frac12(h_1+h_2)+O(1), &s=x,\\
 \log\operatorname{rad}|A|+\frac56(h_1+h_2)+O(1), &s=y,z .
 \end{cases}
$$
使用了如下两个 gcd 补偿。
$$
\begin{array}{ll}
s=x:& h_i\ge \tfrac12\log|A|-\log g_i,\quad
\log\operatorname{rad}|A|+\tfrac12\sum_i\log g_i\le\log|A|;\\[2pt]
s=y,z:&h_i\ge\log|A|-\log g_i,\quad
\log\operatorname{rad}|A|+\tfrac16\sum_i\log g_i\le\log|A|+O(1).
\end{array}
$$
第一高度式由 $\max(|u|,|v|)\ge\sqrt{|A|}$ 得到。每个 $\ell^m\Vert A$ 有 $v_\ell(g_i)\le\lfloor m/2\rfloor$。第二高度式用 $r_i=A/g_i$。在 $y$ 型，奇素数 $\ell\mid g_i$ 意味着 $\ell\mid x$，由 $w^2=A-4x^3$ 知 $m=1$ 将强迫 $v_\ell(w^2)=1$，不可能。在 $z$ 型，奇素数 $\ell\mid g_i$ 意味着 $\ell\mid x,\ \ell\nmid z$，从 $zy_i^2=A-x^3$ 得同一矛盾。故仅在 $m\ge2$ 时 $g_i$ 才有该素因子。用 $v_\ell(g_i)\le m$ 可逐素核对 $\frac16\sum_i v_\ell(g_i)\le m-1$。$y,z$ 型分别有 $v_2(A)\le3,1$，所以素位 2 的 gcd 补偿误差有界。

把 $\epsilon h_i$ 保留在对应系数里，再将上述下界代入。由 $\log|A|=dH+O(1)$，固定真闭集外必须分别满足
$$
 \begin{array}{c|c}
 s &(h_{K_X+D}-N^{(1)}-\epsilon h_{\mathcal O(1,1,1)})\text{ 的下界}\\ \hline
 x &(1/2-4\epsilon)H-O(1)\\
 y &(1/3-9\epsilon)H-O(1)\\
 z &(2/3-5\epsilon)H-O(1).
 \end{array}
$$
这里 $\epsilon$ 可取 $1/100$，每个正系数都给 $H$ 有界。特别是 $s=y$ 时无需预先从 ABC 或其他结果得到 $x$ 关于 $y$ 的高度上界。

## 固定闭集的网格计数

将有界 $H$ 的有限多个基底纤维加入闭集。这样所有剩余整点的成对坐标都在一个固定真闭集合中。其仿射图上取任一非零消失多项式 $F(s,Q_1,Q_2)$。除有限多个 $s$ 外，$F_s$ 非零。固定这样的 $s$，设 $Q_s$ 是该纤维所有保留的 $q$ 值，则 $Q_s\times Q_s\subset(F_s=0)$。若 $\#Q_s>\max(\deg_{Q_1}F,\deg_{Q_2}F)$，先固定 $Q_1\in Q_s$ 数 $Q_2$ 根，得 $F_s(Q_1,Q_2)$ 关于 $Q_2$ 各项系数为零。再数 $Q_1$ 根，得 $F_s$ 恒零，矛盾。解释这一推论不需要将例外集本身的每个曲面压缩到曲线。

$x$ 型给定 $s,q$ 时 $u^2=-Aq$，至多两种 $u$，接着 $v=A/u$、$z=-u$ 与 $y^2=u+v$，所以最多四个原整点。$y$ 型的 $q$ 唯一确定 $x$，至多两种 $w$。$z$ 型的 $q$ 唯一确定 $x$，至多两种 $y$。在有限多个例外基底中，固定 $x$ 用 $uv=A$ 的因子数；固定 $y$ 或固定非零 $z$ 的纤维是非退化 Mordell 型曲线，属 $1$，Siegel 保证每个纤维整点有限。取有限例外的最大值即可。最后用 $z\longleftrightarrow z'=-y^2-z$ 的整自同构覆盖 $z'$ 型。Vojta 的闭集与 Siegel 只提供存在性的统一常数。

## 早期 $C\times E^2$ 方案的核对

取 $C:t^4=x^3-2$，$E:V^2=U^3+U$，$U_i=u_i/t^2,\ V_i=u_i y_i/t^3$。这满足 $E$ 方程，且 $U_i^2=u_i/v_i$。$C$ 的光滑完备化属 $3$。在一点 $\infty$ 处，$x,t$ 的极阶为 $4,3$。$\operatorname{div}(t)=\sum P_j-3\infty$，$\operatorname{div}(dx)=3\sum P_j-5\infty$，其中 $P_j$ 是三个有限分歧点。故 $K_C+D_C\sim8\infty$，高度 $2h(x)+O(1)$。对 $D_E=O+(0,0)$，其类由 $U:E\to\mathbb P^1$ 给出，高度 $h(U_i)=\frac12 h(u_i/v_i)$。

点域为 $K=\mathbb Q(t)$，次数至多 4。在任一奇好素位，四次根扩张在非分歧单位部分不贡献判别式；在 $\ell\mid A$ 处，每个局部扩张均温和。归一化的根判别式与截断计数在当地共同花费至多 $\log\ell$，因为每个素理想的分歧指数项 $1-1/e$ 与截断项 $1/e$ 相加为 1，再按局部次数加权；无需假定各局部 $e$ 相同。在 $\ell\nmid A$ 处，$U_i$ 为单位且 C、E 不碰边界；坏素位的贡献有界，因为扩张次数有界，固定有限 $\mathbb Q_\ell$ 在有界次数中只出现有限个局部域。于是该方案也给固定真闭集。其正斜率由
$$
 \log\operatorname{rad}|A|+\tfrac12\sum_i\log\gcd(u_i,v_i)\le\log|A|
$$
保证。

若仍沿这条方案追踪某个占优于 $C\times E_i$ 的例外面 $W$，在其解消上令 $B_W$ 是环境边界的约化原像，化为 SNC。满秩的对数顶微分拉回给
$$
 K_{\widetilde W}+B_W\ \ge_{\rm eff}\
 p_C^*(K_C+D_C)+p_i^*(K_E+D_E).
$$
在两种投影均占优时取 $a=\min h(U_i), b=\max h(U_i)$。由 $a\ge\frac14\log|A|-\frac12\log g$ 和 $\log\operatorname{rad}|A|\le\log|A|-\log g$ 得
$$
 \log\operatorname{rad}|A|\le\tfrac12\log|A|+2a.
$$
所以 $H/2+b-2a\ge\eta H$ 的范围能在第二次 Vojta 后落入面内真闭集。将 $\eta$ 固定为正常数时，$\epsilon$ 项可被吸收，因为解消一固定稠密开集上的任一 ample 高度为 $O(H)$，由原坐标高度有界于 $O(H)$ 及有理映射的高度上界得到。例子是 $P_2=[m]P_1+T_0$，其中 $T_0$ 是固定挠点且 $|m|\ge2$，有 $b=m^2a+O(1)$。然而一般 $W$ 上顶对数形式无法同时使用两份 $E$ 高度。对角面或 $P_2=P_1+(0,0)$ 的面，约化边界在两份 $E$ 中重合，故只留一份；后者正反映交换 $u,v$。这一障碍是对任意例外面统一降维的缺口。上面的有理点网格法已经无需这一步。
