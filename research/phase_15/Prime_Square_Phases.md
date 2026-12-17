# 素数平方加性相位与真平方的局部计数

## 1. 主结论

沿用 [Prime_Phases](Prime_Phases.md) 和 [Long_Bands](Long_Bands.md)。原格固定整数目标为 $D=y^4-4x^3+8$，$X=T^4,\ Y=T^3,\ Z=T^6$，在权支集上 $d=\sqrt D/Z>0$。$V(u,v)$ 是任意固定光滑紧支权，支于 $v^4-4u^3>0$，$W\in C_c^\infty((1,2))$ 实值，$I_W=\int_0^\infty W(t)\,dt$。取固定 $0<\rho<3/2$，
$$
 T^{9+\rho}\le Q\le T^{12-\rho},\quad L=Z^2/Q,\quad
 p\le T^{\rho/6},\quad p\equiv 2\bmod3,\quad p>3
$$
其中 p 为素数。记 $V_{xy}=V(x/X,y/Y)$，且
$$
 \begin{aligned}
 S(V)&=\sum_{x,y}V_{xy}\mathbf1_\square(D),\\
 S_p(V)&=\sum_{x,y}V_{xy}\mathbf1_\square(D)\mathbf1_{p^2\mid D},\\
 \mathcal H_R(V;W)&=\frac1{TR}\sum_{x,y}V_{xy}\sum_{n\ge1}
                                      \lambda_n(D)W(n/R),\\
 \mathcal H_{Q,p^2,b}(V;W)&=\frac1{TQ}\sum_{x,y}V_{xy}\sum_{n\ge1}
          \lambda_n(D)W(n/Q)\cos(2\pi bn/p^2).
 \end{aligned}
$$
这里 $\lambda_n(D)=\sum_{c^2q=n}a_q(D)$，$a_q$ 是 [原格根数的 Möbius 反演](Analytic_Review.md)。$\mathcal H_R$ 中 R 表长度。

**无条件定理。** 对任意 $A>0$，一致于上述参数及所有 $p\nmid b$，有
$$
 \boxed{\displaystyle
 \frac1p\sum_{k\bmod p}\mathcal H_{Q,p^2,b+kp}(V;W)
  =\frac1{p^2}\mathcal H_{Q/p^2}(V;W)
      +\frac{I_W}{Tp^2}\big(p S_p(V)-S(V)\big)
      +O_{A,\rho,V,W}(T^{-A}).}                                  \tag{1}
$$
特别地，取 [Mixed_Only](Mixed_Only.md) 的有符号权 $\phi=-U'V_0'$，其中 $U,V_0$ 分别非负、非零、光滑紧支于 $(-1,-1/2)$ 和 $(1/2,1)$，有
$$
 \boxed{\displaystyle
 \frac1p\sum_{k\bmod p}\mathcal H_{Q,p^2,b+kp}(\phi;W)
   =\frac{I_W}{p}\left(\frac{S_p(\phi)}T-\frac{M_\phi}{p}\right)
      +O_{\epsilon,\rho,\phi,W}\left(p^{-2}(p^2L)^{-1/3+\epsilon}\right).}
                                                                    \tag{2}
$$
$M_\phi=\mathfrak S\int\phi(u,v)(v^4-4u^3)^{-1/2}\,du\,dv>0$。这里不需要 Gevrey 假设。结论覆盖 $p\equiv5,11\bmod12$。分母 $p^2$ 是 n 的加性相位分母，原格合并分子的分母仍是 q。

对**单个 b**，(1) 右端必须额外加上第 4 节的显式修正项。它来自 $x=y=0\bmod p$ 的临界原像。第 5 节证明，对每个固定 p，(2) 的左端可直接换成单项 $\mathcal H_{Q,p^2,b}(\phi;W)$，常数允许依赖 p。平均式 (1)、(2) 不用额外的扭曲 L 函数输入。

## 2. 需要的局部事实

设 $\chi(a)=(a/p),\ \varepsilon_p=\chi(-1)$。对于正判别式 D，$\lambda_j(D)$ 在所有整数 j 上按 [Analytic_Review §3](Analytic_Review.md) 延拓，偶、周期整除 D，$\lambda_0(D)=\sqrt D\,\mathbf1_\square(D)$。当 $j\ne0$，只依赖 $D\bmod 4|j|$，且 $\ll_\epsilon |j|^{1/2+\epsilon}$。对负判别式用 [Prime_Phases (2)](Prime_Phases.md) 定义，周期整除判别式绝对值、奇且零项为零。若 $\Delta$ 为任一正负判别式，$p\nmid\Delta$，则
$$
           \lambda_{pm}(\Delta)=\chi(\Delta)\lambda_m(\Delta)
                \qquad(m\in\mathbb Z).
$$
这由基本判别式的特征公式直接给出，p 不整除其中任何缩放因子。两条分歧规则为
$$
 \begin{array}{ll}
 D=pD_1,\ p\nmid D_1:\quad&
       \lambda_m(D)=\chi(m)\lambda_m(\varepsilon_p D_1),\\[2mm]
 D=p^2D_2:\quad&
       \lambda_m(D)=\mathbf1_{p\nmid m}\lambda_m(D_2)
                +p\mathbf1_{p^2\mid m}\lambda_{m/p^2}(D_2).
 \end{array}                                                       \tag{3}
$$
后一式即 [Prime_Phases (3)](Prime_Phases.md)，p 的同余类别不影响证明。前式中 $\varepsilon_pD_1$ 确为判别式，因为 $p\equiv\varepsilon_p\bmod4$。D 的基本部分是 $\varepsilon_p p$ 乘上 $\varepsilon_pD_1$ 的基本部分，两个因子互素，且 $\chi_{\varepsilon_p p}(m)=\chi(m)$ 对全部整数成立。对特征公式中每个 $ac^2\mid m$，有 $p\nmid ac$，所以 $\chi(a)\chi(m/(ac^2))=\chi(m)$。这覆盖 $p\equiv3\bmod4$ 时的负判别式及负 m，m 为零也成立。

下文约定 $\mathbf E_p$ 为固定模数的非 p 部分后，对 D 的 p 部分取均匀均值。始终模四固定为判别式剩余类。非零 j 写成 $j=p^v j_0,\ p\nmid j_0$，允许 j 为负。先记录普通系数的精确均值
$$
             \mathbf E_p\lambda_j(D)
                     =\mathbf1_{2\mid v}\lambda_{j_0}(D).          \tag{4}
$$
右端只依赖 $D\bmod4|j_0|$。证明时 $v=0$ 直接成立。若 $v\ge1$，单位 D 上反复用未分歧规则，贡献为
$(1-1/p)\mathbf1_{2\mid v}\lambda_{j_0}(D)$。$p\parallel D$ 时为零。$p^2\mid D$ 时 v 为一则为零，$v\ge2$ 则给 $p^{-1}\mathbf E_p\lambda_{j/p^2}(D_2)$。因 $p\nmid j_0$，(3) 给 $\lambda_{j_0}(D_2)=\lambda_{j_0}(D)$。归纳得 (4)。$v=1$ 时只要知道 $D\bmod p$ 即可合并两种非单位情形。

## 3. 平移系数的周期、零项及均值

定义
$$
 F_j(D)=\mathbf1_{p^2\mid j+bD}\lambda_{(j+bD)/p^2}(D)
                      \qquad (j\in\mathbb Z),
$$
仅在整除条件成立时求值。则
$$
 F_0(D)=\frac{\sqrt D}{p}\,\mathbf1_\square(D)\mathbf1_{p^2\mid D}.
                                                                    \tag{5}
$$
若 $p^2\nmid D$ 即为零。否则 $D=p^2D_2$，当 $p\nmid D_2$ 时由 (3) 得 $\lambda_{bD_2}(D_2)=\lambda_0(D_2)$。若 $p\mid D_2$，则由 (3) 得 $pF_0(D_2)$，在 $p\parallel D_2$ 时也为零。按 $v_p(D)$ 递降即得 (5)。

对每个非零 j，$F_j$ 只依赖 $D\bmod 4p^2|j|$，且
$$
 |F_j(D)|\ll_\epsilon |j|^{1/2+\epsilon},\qquad
                 \mathbf E_p F_j(D)=p^{-2}\mathbf E_p\lambda_j(D). \tag{6}
$$
下面分别验证。系数中的非 p 部分统一固定在 $D\bmod4|j_0|$。

**第一层 $v=0$。** 只能 $D\equiv-j/b\bmod p^2$，此时 $p\nmid D$。未分歧规则两次及周期给
$$
     \lambda_{(j+bD)/p^2}(D)=\lambda_{j+bD}(D)=\lambda_j(D).
$$
所需均值因子 $\mu_0=p^{-2}$。

**第二层 $v=1$。** 令 $j=pr$，则 $p\nmid r$，只涉 $D=pD_1$ 且 $D_1\equiv-r/b\bmod p$ 为单位。写 $m=(r+bD_1)/p,\ \Delta=\varepsilon_pD_1$。由 (3)、未分歧规则与周期，
$$
 \begin{aligned}
 F_j(D)&=\chi(m)\lambda_m(\Delta)
         =\chi(m)\chi(\Delta)\lambda_{r+bD_1}(\Delta)\\
       &=\chi(m)\chi(\Delta)\lambda_r(\Delta)
         =\chi(m)\chi(\Delta)\chi(r)\lambda_r(D).
 \end{aligned}
$$
这是在上述整除条件下的表达式。给定 $D_1\bmod p$，最后的 $\chi(m)$ 在 $D_1\bmod p^2$ 的 p 个提升上均值零，余下三因子固定，故 $\mu_1=0$。注意这里只用 $|\Delta|=D_1$ 是周期，负 r 时没有改动其符号。此处所需的 D 的 p 部分是模 $p^3$。

**递降 $v\ge2$。** 写 $j=p^2r$，只涉 $D=p^2D_2$。精确等式为
$$
 F_j(D)=\mathbf1_{p\nmid r+bD_2}\lambda_r(D_2)+pF_r(D_2).         \tag{7}
$$
第一项用周期，第二项由 (3) 给出，注意后一项相位分母依然是 $p^2$。先在 $D_2$ 上求第一项的均值。$p\nmid r$ 时，$\lambda_r(D_2)=\lambda_r(D)$ 固定，指示函数舍去一类。当 $p\mid r$，指示函数要求 $D_2$ 为单位，故 $\lambda_r(D_2)=\chi(D_2)^{v-2}\lambda_{j_0}(D_2)$。两者统一为
$$
       (1-1/p)\mathbf1_{2\mid v}\lambda_{j_0}(D).
$$
写 $\mathbf E_p F_j(D)=\mu_v\lambda_{j_0}(D)$。由 $p^2\mid D$ 的概率以及 (7)，
$$
 \mu_v=p^{-2}\big((1-1/p)\mathbf1_{2\mid v}+p\mu_{v-2}\big)
       =p^{-2}\mathbf1_{2\mid v}.
$$
与 (4) 比较即得 (6) 的均值。递降所需 $D_2\bmod4p^2|r|$ 可由 $D\bmod4p^2|j|$ 确定。大小界在两初始层由普通非零系数界给出，(7) 每层另加 $\ll |r|^{1/2+\epsilon}$，递归项乘 p、指标除 $p^2$。以 $|j|^{1/2+\epsilon}$ 归一后递归系数 $p^{-2\epsilon}\le5^{-2\epsilon}<1$，故常数一致。这也排除了 $j+bD=0$ 时误将零项按非零下标估计的风险。


## 4. 临界原像的修正和对偶式

前节的 $\mathbf E_p$ 对 D 均匀，而 $D=y^4-4x^3+8$ 在模 $p^2$ 处并非全部均匀。记
$$
 \delta_b(j)=\mathbf1_{j\equiv-8b\bmod p^2}
                        -p^{-1}\mathbf1_{j\equiv-8b\bmod p},
 \qquad
 \Lambda_j=\sum_{c^2q=j} A_q,\quad A_q=K_q(0,0)/q\quad(j>0).
$$
则对 $j\ne0$，按 $x,y\bmod 4p^2|j|$ 取均值有
$$
 \mathbf E_{x,y}F_j(D)=p^{-2}(1+\delta_b(j))\Lambda_{|j|}.          \tag{8}
$$

**证明。** 立方置换使 D 模 p 均匀，每个类有 p 个原像。唯一的临界原像是 $x=y=0\bmod p$，对应 $D=8\bmod p$。非临界原像对指定的 D 每增加一位均恰有 p 个坐标提升。特别 $D=0\bmod p$ 上可任意提升且均匀。只要 $p\mid j$，(6) 中 $F_j$ 只需 D 的零类及其提升，普通 $\lambda_j$ 在单位 D 处也只需 $D\bmod p$。故 (6) 的均值关系在该情形直接适用。

当 $p\nmid j$，$F_j$ 只读 $D\equiv-j/b\bmod p^2$ 和固定的 $\lambda_j(D)$。设 $a\equiv8\bmod p$，它在模 $p^2$ 上的原像数恰为 $p(p-1)+p^2\mathbf1_{a\equiv8\bmod p^2}$，因为临界原像的所有提升都等于 8。其余 a 的原像数均为 $p^2$。除以 $p^4$ 后正是 (8) 中的修正概率。非 p 部分始终用 CRT 独立平均。普通 $\lambda_j$ 的全均值为 $\Lambda_{|j|}$，因定义中的 $a_q(D)$ 按 $x,y\bmod q$ 的平均是 $A_q$。证毕。

偶延拓 W，取 $g=\widehat W$，$\widehat f(t)=\int f(s)e(-st)\,ds$。设
$$
 \begin{aligned}
 J_T(s)&=\int_{\mathbb R^2}\frac{V(u,v)}{d(u,v)}
                         g\!\left(\frac{s}{d(u,v)^2}\right)\,du\,dv,\qquad
 d(u,v)=\sqrt{v^4-4u^3+8/Z^2},\\
 \mathscr C_b&=\frac1{2p^2}\sum_{j\ge1}\Lambda_j
          \big(\delta_b(j)+\delta_b(-j)\big)J_T(j/(p^2 L)).
 \end{aligned}                                                      \tag{9}
$$
这里是对 g 本身求值，尚未按平方因子合并成 $G_g$。则单相位的公式为
$$
 \mathcal H_{Q,p^2,b}(V;W)
   =p^{-2}\mathcal H_{Q/p^2}(V;W)
       +\frac{I_W}{Tp^2}(pS_p(V)-S(V))
       +\mathscr C_b+O_A(T^{-A}).                                 \tag{10}
$$

事实上，对支集内每个 D，按 [Prime_Phases (6)](Prime_Phases.md) 使用自对偶系数于 $W(t\sqrt D/Q)e(bt\sqrt D/p^2)$。变换后令 $j=p^2m-bD$，得
$$
 2\sum_{n\ge1}\lambda_n(D)W(n/Q)\cos(2\pi bn/p^2)
   =\frac Q{Zd}\left(F_0(D)g(0)+
      \sum_{j\ge1}(F_j(D)+F_{-j}(D))g(j/(p^2Ld^2))\right).
$$
由 $g(0)=2I_W$ 和 (5)，零项给 $I_W S_p(V)/(pT)$。对 $\mathcal H_{Q/p^2}$ 作无相位变换，零项为 $I_W S(V)/T$，非零项中 $F_j+F_{-j}$ 换成 $2\lambda_j$，其余权相同。

两式可统一删去 $j>p^2LT^{\rho/6}$ 至任意负幂，由 (6) 与 g 的急降即可。余下的周期
$$
           4p^2j\le4p^4LT^{\rho/6}\le4Y T^{-\rho/6}.
$$
对每个 j 在 x、y 上作 Poisson。实权 $V d^{-1}g(j/(p^2Ld^2))$ 的任意固定阶导数一致有界，非零频至少一坐标 $\gg T^{\rho/6}$，光滑衰减吸收所有多项式代价。零频归一化后 $XY/(TZ)=1$。用 (8) 相减，再补回急降尾得 (10)。因对每个 j 有 $\sum_{k\bmod p}\delta_{b+kp}(j)=0$，得到 (1)。这个平均等价于在 n 上乘
$\mathbf1_{p\mid n}\cos(2\pi bn/p^2)$，只使用同一非零模 p 类中的 p 个分子。

最后 $Q/p^2$ 落在 [Long_Bands](Long_Bands.md) 允许的范围内，可用 $\rho/2$ 作参数，因为 $Q/p^2\ge T^{9+2\rho/3}$。其短端长度为 $p^2L$，故有
$$
 \mathcal H_{Q/p^2}(\phi;W)
     = I_W\big(S(\phi)/T-M_\phi\big)
                       +O_\epsilon((p^2L)^{-1/3+\epsilon}).
$$
代入 (1)，$S(\phi)$ 完全消去，得到 (2)。一般 V 不具备 $\int V=0$ 时，不能忽略长段公式里可能出现的 $\sqrt{p^2 L}$ 项，故保留 (1) 的写法。

## 5. 固定 p 的单相位修正有幂次节省

对每个固定 $p>3,\ p\equiv2\bmod3,\ p\nmid b$，任意固定 V、W 与 $0<\epsilon<1/2$ 有
$$
              |\mathscr C_b|
                     \ll_{p,\epsilon,V,W} p^{-2}(p^2L)^{-1/2+\epsilon}.
                                                                    \tag{11}
$$
本文不在此估计中要求对 p 的常数一致。故对单个 b，固定 p 时 (11) 可吸收入 (2) 的误差。

**证明。** 在单位群上用 Dirichlet 特征分解：
$$
 \delta_b(j)=\frac1{\varphi(p^2)}
        \sum_{\theta\bmod p^2\ {\rm primitive}}
                \overline{\theta(-8b)}\,\theta(j).
$$
确实，去掉模 p 诱导的特征，就是减去 $p^{-1}\mathbf1_{j\equiv-8b\bmod p}$。非单位两侧皆零。对 $\delta_b(-j)$ 多一个 $\theta(-1)$。任一这样的 $\theta$ 在 $1+p\mathbb Z/p^2\mathbb Z$ 上非平凡，故 $\theta^2$ 亦为本原且非主，同时是偶特征。

对 $\Re s>1/2$，有绝对收敛的恒等式
$$
 \sum_{j\ge1}\Lambda_j\theta(j)j^{-s}
         =L(2s,\theta^2)\sum_{q\ge1}q A_q\theta(q)q^{-(1+s)}.    \tag{12}
$$
说明第二因子在 $\Re s>-1/2$ 全纯并在每个固定闭竖带有多项式增长。使用 [XIII 公因子拆分 §2](../phase_13/agent_analytic/CommonDivisor.md)、[ArtinLocal](../phase_13/agent_analytic/ArtinLocal.md) 和 [HardTail §2](../phase_13/agent_analytic/HardTail.md) 的局部恒等式与 Hecke 解析性质。$q A_q$ 的 Dirichlet 级数是两个有限阶 Hecke L 函数乘一个在 $\Re z>1/2$ 绝对收敛的修正级数，此处 $z=1+s$。这两个函数分别在 $\mathbb Q(\zeta_3)$ 与 $\mathbb Q(\zeta_3,i)$ 上。每个系数乘完全乘性的 $\theta(q)$ 后，修正级数仍绝对收敛，两个 Hecke 特征分别乘 $\theta\circ N$，其中 N 是相应理想范数，p 处删因子，2、3 处仍只有有限多项式修正。

这两个新特征都非主。原特征在 $p>3$ 无分歧，限制在 p 处各单位群上平凡。把 $1+p$ 同时嵌入 p 上各局部域，局部范数的乘积为 $(1+p)^d$，其中 $d=2,4$ 是域次数。因 $p\nmid d$，新扭曲在这个单位上的值非一，取逆的局部约定也不影响结论。因此可用 [HardTail §2 引用的 Hecke 函数方程及增长性质](https://arxiv.org/pdf/1502.05679#page=6)，无须任何一般 Artin 全纯性假设。有限个欧拉多项式和绝对收敛的修正不影响结论。这里要扭曲的是三部分的 Dirichlet 系数，不能把未扭曲的硬尾界直接当成同余类上的统一尾界。

设 $\widetilde J_T(s)$ 是 $J_T$ 在正半轴的 Mellin 变换。由于 $d$ 在固定支集上一致远离零，$J_T$ 在零处光滑、无穷处急降，所有固定阶导数界一致。因而 $\Re s>-1$ 中只有 $s=0$ 处至多一个简单极点，在离开此点的固定竖带快速衰减；由 $-s^{-1}\int_0^\infty J'_T(t)t^s dt$ 及分部积分即得。式 (12) 的 $L(2s,\theta^2)$ 在零处有平凡零点，因为 $\theta^2$ 非主且偶，亦可直接由 $L(0,\theta^2)=-p^{-2}\sum_{a=1}^{p^2}a\theta^2(a)=0$ 验证。故 (12) 乘 $\widetilde J_T$ 没有零点处留数。对 (9) 各特征项 Mellin 反演后从 $\Re s=1$ 移至 $\Re s=-1/2+\epsilon$，竖向快速衰减吸收所有固定多项式，即得 (11)。

## 6. 实际含义和边界

(2) 从一个非主相位族中分离出真解的可除性统计，等价于在原方程命中时要求 $p\mid 2z+y^2$。例如 $I_W=1$，若固定 p 时有无界 T 序列使
$$
           p^2\mathcal H_{Q,p^2,b}(\phi;W)>-M_\phi+\delta
$$
对固定 $\delta>0$ 成立，则 $S_p(\phi)\gg T/p$，产生无穷多个不同真点。允许 p 变化时用 (2) 的提升平均代替单个 b 也足够。反之，若大 T 没有真点，(2) 的归一化相位均值必趋于 $-M_\phi$。所以仅控制同一模 p 类中不同提升的差，仍不能排除此偏差。

原来的素数加性相位在 $p\equiv11\bmod12$ 时为任意负幂小量。平方层出现一个新的零项以及临界原像修正，前者没有被相位抵消，后者可由提升平均精确消去。本文未证明任何固定的非零均值测试具有所需单侧下界。无条件推导，依赖所列历史证明和本阶段前置稿，待独立反审。
