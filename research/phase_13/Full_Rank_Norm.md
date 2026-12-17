# 双端 $(4,3,6)$ 变号商的满秩范数模型

## 1. 目标与规范化

沿用 [X.25](../phase_10_continuation/proofs/Norm_Conic.md)。在有理定义的光滑平面二次曲线 $\mathcal C$ 上，令 J 的零点为两个不同实二次共轭点，
$$
 K=\mathbb Q(\theta),\quad\theta^3=2,\qquad x-\theta=\alpha\beta/J^2,\qquad
 u=dN\alpha/J^3,\quad v=d^{-1}N\beta/J^3,\quad d\in\mathbb Q^\times .
$$
其中 $\alpha,\beta$ 为 K 系数的线性型。x 在两端各有二阶极，u,v 和 $u+v$ 各有三阶极，$uv=x^3-2$。要求 $u+v$ 的有限零点均为偶重。若在双盖 $y^2=u+v$ 的正规化上再有有理整种子，就能由 X.25 的二次域单位得到无穷多个整数解。

X.25 与 [X.26](../phase_10_continuation/proofs/Contact_Elimination.md) 在函数域生成条件下已限制到两个型的三个有理分量各自独立。本文直接取此满秩条件。得到一个构造模型并证明 **平面三次式 $dN\alpha+d^{-1}N\beta$ 必须几何不可约**。不使用整种子，不排除不可约奇异三次式。

写 $\alpha\beta=B_0+B_1\theta+B_2\theta^2$。$B_2$ 在 $\mathcal C$ 上为零，却不是零多项式。否则“取乘积的 $\theta^2$ 系数”的非退化配对复合两个可逆变换后给出三阶可逆斜对称矩阵，矛盾。故 $B_2=0$ 就是 $\mathcal C$。又 $B_1+J^2=r B_2$，$r\in\mathbb Q$。因此
$$
 \lambda=\frac{r-\theta}{3\theta^2},\quad
 \operatorname{Tr}(\lambda\alpha\beta)=-B_1+rB_2=J^2 .
$$
取 $l\in K^\times$ 使 $J=\operatorname{Tr}(l\alpha)$。下标表示三个嵌入，按循环顺序排列。令
$$
 q_i=l_i\alpha_i,\qquad p_i=\lambda_i\beta_i/l_i,\qquad Q_i=q_i p_i .
$$
有 $J=\sum q_i,\ \sum Q_i=J^2$。以 q 为平面坐标有
$$
  p=Mq,\quad M=\mathbf1\mathbf1^{\mathsf t}+S,\quad S^{\mathsf t}=-S,\qquad
  p_i=q_i+(1+c_i)q_{i+1}+(1-c_{i-1})q_{i-1}.                       \tag{1}
$$
$S_{i,i+1}=c_i$。Galois 群同时置换 q,p 的指标。群为 $S_3$，因三次不可约且判别式 $-108$ 非平方。M 可逆，行列式 $(\sum c_i)^2$。所有非对角项都非零，因二重传递性使一个为零迫全部为零，违反 $M_{ij}+M_{ji}=2$。

记 $d'=d/Nl,\ \eta_i=1/(r-\theta_i)$。接触问题变成
$$
 \mathcal C:\ \sum_i\eta_i Q_i=0,\qquad
 H=\prod_i p_i+D\prod_i q_i,\qquad D=(d')^2\,\frac{r^3-2}{108}.      \tag{2}
$$
前式即 $B_2=0$，H 除以 $d'N\lambda$ 即 $J^3(u+v)$，沿 $\mathcal C$ 所有零点均偶且不与 J 同时为零。

反过来给出 Galois 等变的 (1)、有理 r 和非零 $d'$，把 q 的有理坐标取为 $q=A+B\theta+C\theta^2$ 的三个分量，取 $\alpha=q,\ \beta=p/\lambda,\ d=d'$。沿 (2) 的二次曲线有 $B_2=0,\ B_1=-J^2$，可取 $x=B_0/J^2$。还要检验光滑性、有理点、两端、偶交和整种子。

## 2. 排除有理直线分量

H 非零，否则乘积分解迫使某行 p 仅一个非零系数。若某有理直线 $\ell=0$ 是 H 的分量，三个 $q_i$ 在其上零点互异。否则它含有一个坐标顶点，进而含全部共轭，矛盾。p 同理。两组三点的匹配与 $S_3$ 交换，故为恒等置换。于是
$$
 \beta=\gamma(\alpha+2\mu\ell),\quad \gamma,\mu\in K^\times,\qquad N\gamma=-d^2 .
$$
附加项不能为零，否则 H 恒为零。写 $\alpha=\mu(A-\ell)$，得
$$
    \operatorname{Tr}(\xi A^2)-\operatorname{Tr}(\xi)\ell^2=J^2,
                \qquad \xi=\lambda\gamma\mu^2\ne0 .
$$
A 的秩至少二。若为三，则第一项为非退化三元型，不能为两个秩一型之和。故 A 的秩为二，与 $\ell$ 一起张成全部。第一项不可能为零，因三维非退化型没有二维全迷向子空间。由直和分块必有 $\operatorname{Tr}\xi=0$，且 J 在 A 分量的张成内。

由 $\alpha\beta=\gamma\mu^2(A^2-\ell^2)$，$B_2$ 为 A 两分量的二元二次式加 $\ell^2$ 的倍数。光滑性迫使可写 $\ell^2=Q(A)$，二元型 Q 可分。另一方面 $J^3(u+v)$ 是非零常数乘
$$
                  \ell(\ell^2+\sum_{i<j}A_i A_j).
$$
在 $\ell=0$ 的两点，$\ell$ 各有一阶零，括号拉回自二元变量，在二次覆盖的分歧点零阶必偶。故各有奇重交，矛盾。

## 3. 排除非有理的三线分解

若 H 几何可约而无有理线，则为三条不同共轭线的并。否则按次数或重数已有一条有理线。对任一分量 L，坐标型 $q_i,p_i$ 在 L 上不恒零，因 M 无零项。L 不过 q 坐标顶点，因为在那里三个 p 全非零，H 不为零。三个 $q_i$ 的零点互异，故三个 $p_i$ 的零点亦然。存在唯一匹配 $\sigma$，线上 $p_i$ 与 $q_{\sigma(i)}$ 成比例。

不同线的匹配不同。事实上从 M 中删去 $(i,\sigma(i))$ 三个位置，余下六项必须能补为秩一矩阵，且其行方向为 L 的系数。六个保留位置在行列二分图中构成长六的环，均非零，故秩一补全若存在必唯一。Galois 群以共轭作用于匹配，三元素的共轭类只能是三个换位。

取固定 1 的换位，秩一条件给
$M_{12}M_{21}/M_{22}=M_{13}M_{31}/M_{33}$，即 $c_1^2=c_3^2$。循环得三个平方相等。三循环作用 $c_1\mapsto c_2=\pm c_1$，负号迭代三次不可能，故
$$
            c_1=c_2=c_3=c\ne0,\qquad c\in\sqrt{-3}\,\mathbb Q.
$$
最后一步用奇置换反转循环，c 在判别式二次域内且迹零。由秩一补全可取
$$
 L_1=(1-c^2)q_1+(1+c)q_2+(1-c)q_3,\qquad L_2,L_3\text{ 循环所得}.
$$
在 $L_1=0$ 上
$$
 p_1=c^2q_1,\qquad p_2=\delta_2 q_3,\qquad p_3=\delta_3 q_2,\qquad
 \delta_2=\frac{c(c+3)}{1+c},\quad \delta_3=\frac{c(c-3)}{1-c}.
$$
由 H 在此消失，
$$
             D=-c^2\delta_2\delta_3=\frac{c^4(9-c^2)}{1-c^2}>0 .
$$
因此 $r^3>2$。向量 $(\eta_1,\eta_2,\eta_3)$ 的三组循环移位线性无关，因为
$\eta_i=(r^2+r\theta_i+\theta_i^2)/(r^3-2)$ 在三个循环特征方向均有非零分量。

若三条线均不与 $\mathcal C$ 相切，每线两个不同交点都须还在另一条线上。因此三线不可能共点，且三个顶点全在 $\mathcal C$。这些顶点按坐标循环置换，故在一个顶点上 $(Q_i)$ 同时与 $\eta$ 的三组循环移位正交。于是所有 $Q_i=0$。若 q 的非零支撑为 I，则 $M_{I,I}q_I=0$，而一、二、三阶主子式为 $1,c^2,9c^2$，矛盾。

若有一条相切，则三条共轭线全相切，无须假设直线不共点。将 $\mathcal C$ 限制于 $L_1=0$ 得
$$
  c^2\eta_1\left(\frac{q_2}{1-c}+\frac{q_3}{1+c}\right)^2
                  +(\delta_2\eta_2+\delta_3\eta_3)q_2q_3 .
$$
判别式为零要求
$$
 \delta_2\eta_2+\delta_3\eta_3=0
 \quad\text{或}\quad
 \delta_2\eta_2+\delta_3\eta_3=-4c^2\eta_1/(1-c^2).
$$
取三循环共轭，任一选项都给出同一非零向量与三组循环移位全正交，矛盾。故所有可约情形排尽。
