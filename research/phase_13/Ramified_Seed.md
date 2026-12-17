# 公共临界点和接触锥顶的统一有限性

**更新**　[全排除](Vertex_Exclusion.md) 用本稿 §§1–4 的证书与二进赋值排除了所有候选，以下保留首次有限性证明。

**结论（含计算辅助的无条件命题）。** 在有理数域上取光滑射影亏格零曲线 C 及两不同二次共轭端。设 $x,u,v$ 生成 C 的函数域，在端外正则，在两端分别有恰为 $2,3,3$ 的极阶，且
$$
 uv=x^3-2,\qquad P=u+v
$$
也在两端各有三阶极，P 的每个有限零点均为偶重。若 C 有有理有限点 o，满足
$$
 P(o)=0,\qquad dx(o)=du(o)=dv(o)=0,                               \tag{1}
$$
则这样的带标记曲线至有理参数同构只有有限多个。若 $x(o)=1$，则一个也没有。

从而 [X.34](../phase_10_continuation/proofs/Contact_Quadric.md) 的双端接触锥模型中，**锥顶在原三次曲面上的分支只有有限多条像曲线**。这里没有要求锥顶在双盖上有有理提升。有限性非有效。剩下一条曲线也可能产生无穷多个整点。

## 1. 从锥顶到 (1)

用 X.34 的坐标 $K=v-u$，有 $K^2+4x^3=P^2+8$。接触锥为
$$
              (K-C_0x-D_0-B_0 P)^2=P(a_0 x+b_0+\delta P).
$$
切出的除子恰是所求的六次像曲线。若 $a_0=0$，则 $b_0\ne0$，锥顶的齐次坐标满足 $P=T=0,\ K=C_0 X,\ X\ne0$，不在三次曲面上。因此考虑 $a_0\ne0$。锥顶的 $x=f=-b_0/a_0,\ K=k=C_0 f+D_0$ 有理，落在原三次曲面时 $k^2+4f^3=8,\ k\ne0$。

原三次曲面在该点光滑，切空间上锥的二次项不恒为零。因为它是三个独立线性型给出的非退化三元二次型，不能在二维子空间上恒为零。因此交曲线在该点重数为二。局部参数可取 $x-f,P$。每支上 P 的消失阶是正偶数。若 $x-f$ 阶为一，锥等式右边为奇阶，矛盾。于是每支重数至少二。由重数可加性（对一般直线取局部交数），只有一条几何支，正规化原像有理。此处 $dK=0$ 也从三次等式微分得出，故有 (1)。

## 2. 以临界点为原点作三次范数分解

有理参数 t 取 $o=0$，两端由 $J=1-h t^2$ 切出，其中 h 非零有理非平方。确实可取参数的极点为 o 关于两端的调和共轭点，或在固定原点后平移 $1/t$ 使端点的和为零。再缩放 t 仍保留此形式。

置 $x(o)=f,\ u(o)=s,\ v(o)=-s$，于是 $s^2=2-f^3$，且 $s\ne0$，$f\ne0,2$。设 $\theta^3=2,\ K_3=\mathbb Q(\theta),\ D=f-\theta$。由于 x 的次数四，每个 $x=\theta_i$ 的纤维中 u 的零点按重数恰为二，这是因为总数为六且三个嵌入传递。v 同理。允许同点分配给两边。取对应齐次二次型并将常数项归一为 1，得到
$$
 \begin{aligned}
 x&=f+t^2(A+B t+C t^2)/J^2,\\
 u&=s N(1+\alpha t+b t^2)/J^3,\quad
 v=-s N(1-\alpha t+c t^2)/J^3,\\
 (1+\alpha t+b t^2)(1-\alpha t+c t^2)&=J^2+t^2(A+B t+C t^2)/D .
 \end{aligned}                                                       \tag{2}
$$
这里 N 是三次域范数，$A,B,C\in\mathbb Q,\ \alpha,b,c\in K_3$。因子在 $t=0$ 处取 1，非有理零点由除子的 Galois 不变性下降到 $K_3$。若有根在 $t=\infty$ 仍按齐次式处理。反号和迹条件 $\operatorname{Tr}\alpha=0$ 分别来自 $dx=du=0$。

$\alpha=0$ 会令三个函数都属于 $\mathbb Q(t^2)$。若 $B=0$ 则 $\alpha(c-b)=0$，故 $c=b$，P 在 0 处是奇函数，不可能非零且零阶为偶。于是 $\alpha B\ne0$。按 t 的有理缩放可取
$$
          \alpha=\theta+l\theta^2\quad(l\in\mathbb Q)
          \quad\text{或}\quad \alpha=\theta^2 .
$$

## 3. 只剩 $f,l,A$

写 $d=\alpha^2D,\ W=B^2$。比较 (2) 的系数，
$$
 p=\frac{\alpha^2-2h+A/D}{2},\quad q=\frac{1}{2\alpha D},\qquad
 b=p-Bq,\quad c=p+Bq,\qquad
 4h d+W/d\equiv(d+A)^2/D\pmod{\mathbb Q}.                         \tag{3}
$$
最后一式来自 $bc=h^2+C/D$，两边相差 $4(C+Ah)$。给定 $\alpha,f,A$ 后它唯一确定 h 与 W。事实上 d 不可能有理，否则 $\alpha^2$ 与 $f^2+f\theta+\theta^2$ 成比例。第一种情形比较系数得 $4l=f^2,\ 2l^2=f$，迫 $f=0$ 或 2。第二种情形 $\alpha^2=2\theta$ 显然不行。于是 $1,d,d^{-1}$ 有理线性无关。

记 $z^\#=N(z)/z$ 为二次伴随，零处延拓。令 $t=B t'$，用 $2B t^2$ 除去 (2) 两个范数之差，得到四次式 $\sum_{j=0}^4 f_j t'^j$，其中
$$
\begin{aligned}
 f_0&=-\operatorname{Tr}q,\\
 f_1&=N\alpha-\operatorname{Tr}(\alpha p),\\
 f_2&=W(\operatorname{Tr}(pq)-\operatorname{Tr}p\operatorname{Tr}q-\operatorname{Tr}(\alpha^\# q)),\\
 f_3&=W\operatorname{Tr}(\alpha(p^\#+Wq^\#)),\\
 f_4&=-W^2(\operatorname{Tr}(p^\# q)+W Nq).
\end{aligned}
$$
P 的零点条件使这个二元四次型全偶。于是必有
$$
 j=4f_0f_2-f_1^2,\quad U=8f_0^2 f_3-f_1j=0,\qquad V=64 f_0^3 f_4-j^2=0. \tag{4}
$$
这是首项配方，若 $f_0=0$ 则 $f_1=0$，两式仍然必要。更重要的是，对每个固定的有理 $f,\alpha$，U 作为 A 的多项式不恒零。因为
$$
          U\equiv f_1^3\pmod{W},\qquad
          f_1=-\tfrac12(N\alpha+A\operatorname{Tr}(\alpha/D)).
$$
上式使用 $\operatorname{Tr}(\alpha^3)=3N\alpha$。W 的二次项非零且判别式非零，详见下节。因此 W 不可能整除非零一次或常数的立方。

## 4. 消元的精确证书

以下给出足以重算的规格。[通用脚本](scripts/vertex_general.py) 用 python-flint 0.9.0 的整数多元多项式。写 $[z,v]=z_1v_2-z_2v_1$，下标取 $\theta,\theta^2$ 系数。令
$$
 H=(d+A)^2D^\#,\quad g=4N(D)[d,d^\#],\quad
 h=[H,d^\#]/g,\qquad W=w/g,\quad w=4N(d)[d,H].
$$
这是 (3) 的 Cramer 法则，g 非零。记
$$
 R=4l^6f^3+8l^6-24l^5f^2+36l^4 f-32l^3+6l^2f^2-f^3,\qquad n=2l^3+1 .
$$
第一图 $\alpha=\theta+l\theta^2$ 有 g 为常数倍 $(f^3-2)R$，n 非零。展开 w 得
$$
 [A^2]w=16(f^3-2)(4l^2 f-4l-f^2)n^2,\quad
 \operatorname{disc}_A w=-2048(2l^2-f)R(f^3-2)^3 n^4.
$$
首式若为零，解关于 l 的二次式迫 $1+f^3$ 为有理平方。加上 $s^2=2-f^3$ 得 3 为两有理平方和，模 3 无限递降否定之。次式若为零，$f=2l^2$ 使 $s^2=2-8l^6$ 的右侧 2 进赋值为奇数，亦不可能。第二图 $\alpha=\theta^2$ 对应首项与判别式为 $256 f(f^3-2), -262144(f^3+2)(f^3-2)^3$，也都非零。

程序令 $L=2gN(\alpha)N(D)$，先把所有 $f_i$ 同乘 $g^3L^3$ 再约去多项式公因子。此步没有删去可能解，因未约时的 $f_0$ 只含 $l,f$，而未约时的 $f_1$ 在 $A=0$ 处为非零的 $-g^3 L^3 N(\alpha)/2$。按 (4) 计算后 U、V 的公因子在第一图是常数乘 $n^3R^{10}$，在第二图是常数乘 $(f^3+2)^{10}$。在许可值均非零。约去后对 A 取结果式。

- [第二图](checks/vertex_exception.expected.txt) 得次数 147 的非零一元式，只可能有有理根 $f=0$，已经排除。
- [第一图](checks/vertex_general.expected.txt) 得关于 l 和 f 的双次数 $(282,174)$ 的非零多项式。忽略非零常数，分解为
$$
 n^{20}R^{24}(f^3-2)^6\, T_0^{10}T_1 T_2 T_3 T_4^4 .
$$
$T_0=2l^2-lf^2+f$，$T_1=4l^2f-4l-f^2$，后二者中的 $T_1$ 已可排除。$T_1,\ldots,T_4$ 由输出末四行给出，每个三元组 $(i,j,v)$ 代表单项式 $v l^i f^j$，以双次数辨认。若 $f=1$，各 $T_i(l,1)$ 保持次数、不可约且次数至少二，故无有理 l。这就证明特别结论。

## 5. 分歧迫使有限

[分歧脚本](scripts/vertex_ram.py) 先把每个 $T_i$ 看成 l 的多项式，验证系数在 $\mathbb Q[f]$ 上互素，并验证 $f=1$ 特化不可约且不降次。故 $T_i$ 在有理数域上不可约。它还给出以下小证书，最后两列均对 p 取模。

| i | 双次数 | p | f | l | $\partial_f T_i$ | $\partial_l^2 T_i$ |
|---|---|---|---|---|---|---|
|0|(2,2)|5|0|0|1|4|
|1|(2,2)|5|4|2|3|2|
|2|(12,6)|31|6|16|23|26|
|3|(36,36)|17|16|9|16|8|
|4|(2,5)|11|1|9|8|8|

各行 $T_i=\partial_l T_i=0\bmod p,\ f^3\ne2\bmod p$。故方程组的二阶 Jacobian 矩阵（两个方程对两个变量的一阶导数）可逆，Hensel 提升给出特征零的一个光滑点，向 f 直线的投影在那里分歧指数恰为 2。提升点为代数点，因为系统在那里零维。分歧值不是 $f^3=2$ 或无穷远。

若基曲线 $T_i=0$ 非几何整，有理点只可能在共轭分量交点，已经有限。否则取其光滑射影正规化，与 $E:s^2=2-f^3$ 在 f 直线上作纤维积，再正规化。E 光滑亏格一。上表分歧值处 E 到直线无分歧，所以若纤维积几何整，则到 E 的映射有分歧。若几何上分裂，因 E 到直线是二次扩张，两个分量被 $s\mapsto-s$ 交换，均有分歧。每个分量由 Riemann–Hurwitz 有亏格至少二。对定义这些分量的某个数域用 Faltings 定理，得有理三元组 $(l,f,s)$ 有限。应用正规化遗漏的奇点和分支交点本就有限。

每个三元组只允许有限个 A，由 §3 的 U 非零。再由 (3) 恢复 h、W，至多两种 B，进而定出 b、c 和 C，故 (2) 的参数化只有有限多种，证毕。用到非有效定理，未给出所有剩余曲线的清单。

## 6. 重放

~~~powershell
python -B scripts/vertex_general.py 0 > vertex0.txt
python -B scripts/vertex_general.py 1 > vertex1.txt
python -B scripts/vertex_ram.py vertex1.txt
~~~

另有 [直接固定 f 为 1 的程序](scripts/vertex.py) 及 [第一图](checks/vertex1.expected.txt)、[第二图](checks/vertex0.expected.txt) 作交叉检查。这里的公共临界点条件和 [奇异范数三次式](Singular_Norm.md) 中的平面奇点条件不同。
