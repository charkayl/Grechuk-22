# 移动的纯三次范数与整数二次型

## 1. 变换覆盖原方程，含符号

设 $n=-x,\ u=z,\ v=z+y^2$，则 $uv=n^3+2,\ s=v-u=y^2$。本节先不要求 s 是平方，且 u,v 任取符号。两因子均非零。取 $\theta^3=2,\ \theta>0$，$N(a+b\theta+c\theta^2)=a^3+2b^3+4c^3-6abc$。在指数 $|v|$ 的格
$$
                \Lambda_{n,v}=\{(b,c)\in\mathbb Z^2:b+nc\equiv0\bmod v\}
$$
取任意非零向量。定义
$$
 t=(b+nc)/v,\qquad k=(2c^3-b^3)/v,\qquad a=(n b^2+2c^2)/v .
$$
均为整数，直接以 $b\equiv-nc\bmod v$ 验证，且 $k\ne0$。有
$$
 ac=t b^2+k,\quad k n=2tc^2-ab,\quad
 (a+tb\theta+tc\theta^2)(c\theta-b)=k(n+\theta).                \tag{1}
$$
写 $M=a^3+2t^3 b^3+4t^3c^3-6at^2bc$。对 (1) 取范数得 $u=M/k^2$。于是
$$
             k^2s=-a^3+(4t^3-k)b^3+(2k-4t^3)c^3+6kt^2 b .       \tag{2}
$$
反之，任取整数 $a,b,c,t,k,\ k\ne0,\ ac=t b^2+k,\ (b,c)\ne(0,0)$。若
$$
 k\mid 2tc^2-ab,\qquad k\mid 2c^3-b^3,\qquad k^2\mid M
$$
且 (2) 右端为整数平方，就有一组原方程解。定义 $n=(2tc^2-ab)/k,\ v=(2c^3-b^3)/k,\ u=M/k^2$，直接乘法给 (1)，故 $uv=n^3+2$，且 $b+nc=tv$。平方根可被 k 整除，因为平方含 $k^2$。恢复 y、x、z 即可。不要求 $(u,v)=1$。

在 [XIV 因子提升 §1](../phase_14/Blind_Fibers.md) 及 [V.1](../phase_05/Cubic_Field_Approach.md) 的类数一模型中取 $\beta$ 生成 $(v,n+\theta)$，$N\beta=v$。则 $c\theta-b\in(\beta)$，$k=N((c\theta-b)/\beta)$。改变生成元的范数一单位不改变 k、u、v、n。相反，移动 $(b,c)$ 改变 k 和 t，固定这些参数后做逆构造才可能改变原解。上面的等价不依赖类数定理。

## 2. 一个统一的移动参数计数定理

在 [真实因子盒](Genuine_Divisor_Hits.md) 内令 $0\le\lambda\le2/321,\ Y=X^{1-\lambda/2},\ R=X/Y=X^{\lambda/2}$。则 $v\asymp Y^2$。每个样本均可取
$$
                  |b|,|c|\le 4Y,\quad 0\le t\ll R,\quad |k|\ll Y.
                                                                    \tag{3}
$$
把整数 $0\le c\le\lceil\sqrt v\rceil$ 的 $nc\bmod v$ 作差，由抽屉原理可取非零向量使 $|b|,|c|\le\sqrt v+1\le4Y$。取符号使 $t\ge0$。若 $t=0$，则 $b=-nc$ 给 $|b|\ge n$，固定 $\lambda>0$ 时最终不可能。t、k 的界由定义得。

**定理。** 对任意 $K\ge1$、$\epsilon>0$，满足 $|b|,|c|\le4Y,\ 0<|k|\le K$ 的全部样本及其表示（每个向量分开计）数至多
$$
                       O_\epsilon(X^\epsilon R^2 K^2).             \tag{4}
$$
这对 $\lambda$ 一致，允许参数随 X 变化。

**证明。** 对 $t=0$ 直接有 $|k|=|u c^3|\ge X$，且每个样本至多 8 个这样的向量，逐 n 除子界即足够。对 $t\ne0$ 可反号使 $t>0$。$c=0$ 将迫使 $v\mid b$，不可能。分二进区间 $T\le t<2T,\ J\le|k|<2J$。有
$$
 1\le T\ll R,\qquad c=(tv-b)/n\asymp C=YT/R,\qquad
 |b-\theta c|\ll JY^2/C^2=L .
$$
最后一步来自 $(\theta c)^3-b^3=kv$，另一个二次因子 $\gg c^2$。

固定 t,k，计整数对称矩阵
$$
      G=\begin{pmatrix}a&tb\\tb&tc\end{pmatrix},\qquad
             \det G=t k,\qquad
      G[(q,-p)]=t(bq-cp)^2/c+k q^2/c .                           \tag{5}
$$
若 $L\ge C$，由 $|b|^3\ll C^3+JY^2\ll C^2 L$，有 $|a|\ll T L,\ |tb|+|tc|\ll T L$。若 $L<C$，令 $D=\sqrt{C/L}$。可取 $\theta$ 相邻的连分数收敛分数 $p_i/q_i\ (i=1,2)$，使
$$
 q_i\ll_\nu D X^\nu,\qquad |q_i\theta-p_i|\ll D^{-1},\qquad
                  |q_1p_2-q_2p_1|=1
$$
对每个固定 $\nu>0$ 成立。取横跨 D 的两个相邻分母。误差由收敛分数界给出，上界用 [Roth 定理](https://pub.math.leidenuniv.nl/~evertsejh/Subspace.pdf#page=1)，因 $\theta$ 为代数无理数，后一分母 $\ll_\nu q_1^{1+\nu}$，且 $D\ll X$。有界 D 可调整常数。此步不声称有效搜索阈值。

由 $|bq_i-cp_i|\ll_\nu (LD+C/D) X^\nu\ll\sqrt{CL}X^\nu$，在上述两个整格基向量下 (5) 的对角项和交叉项绝对值均为 $O_\nu(T L X^{2\nu})$。交叉项由双线性形式同样估出，且 $J\ll L$。换基在当前 T,J 内固定，行列式不变。

给定变换后的非对角项 w，两对角项的积为 $w^2+tk$，若非零则由除子界至多 $X^{o(1)}$ 种。若为零则 w 至多两种，两个对角项至少一个为零，仍合计 $O_\nu(T L X^{2\nu})$ 种。固定 t,k 总数 $\ll_\epsilon T L X^{\epsilon/2}$。由 (1) 和 v 的公式，原矩阵唯一决定原样本。再乘 $O(TJ)$ 种 t,k，因 $T^2 J L=J^2R^2$，合并正负号和所有倍区间即可。证毕。

**实际含义。** 在 $0<\lambda<2/321$ 固定时，全部真实样本 $\asymp X$。例如小范数 $|k|\le X^{(1-\lambda)/2-\delta}$ 的全部短表示只能覆盖 $O_\delta(X^{1-\delta})$ 条，$0<\delta<(1-\lambda)/2$。这没有排除真点集中于其中。特别令 $k=2t^3$，即 (2) 中 $c^3$ 消失。此时 (3) 给 $K\ll R^3$，故整支在此盒内至多 $O_\epsilon(X^{4\lambda+\epsilon})$ 个短表示。固定 k 但保留全部 t，界为 $O_{k,\epsilon}(X^{\lambda+\epsilon})$。未低到允许推断真点有限。

## 3. 退化参数 $t=1,\ k=2$

这里 $v=(2c^3-b^3)/2$ 整迫使 b 偶。由 $ac=b^2+2$ 可知 a,c 中恰有一个是偶数。若 a 奇，则 M 奇，与 $4\mid M$ 矛盾。取 $a=2A,\ b=2B$，得到
$$
    Ac=2B^2+1,\quad y^2=4B^3+6B-2A^3,\qquad
    n=c^2-2AB,\quad v=c^3-4B^3,\quad u=v-y^2 .
$$
反过来只要前两式成立，即满足第 1 节的三个整除条件和平方条件。于是 A,c 奇，y 偶，B 必奇（右侧模 4）。写 $y=2D$，则
$$
              D^2\equiv B\bmod |A|,\qquad
                  2D^4\equiv-1\bmod |A|.
$$
前式用 $2B^2\equiv-1\bmod |A|$ 并约去 2，后式取平方。沿任一无界的 $|B|$ 序列若有解，就能产生无界原点。因为固定 n,v 时 $b=v-nc$ 代回 $2c^3-b^3=2v$ 是首项系数 $2+n^3\ne0$ 的三次式，只有有限多个 c。

在 $|B|\le1500$ 中枚举 $2B^2+1$ 的全部带号因子，仅有 $(A,B,c)=(-3,1,-1)$，对应 $(-7,\pm8,-69)$。在全参数上取 $B\mapsto-B$、交换 A,c 或沿二次型换基都不自动保持平方。例如交换该点的 A,c，平方候选变为 12。一个已知点不建立无限轨道。程序及独立整性核验见 [moving.py](scripts/moving.py)。
