# 真因子对的平方相位、主弧与精确矩的限制

取 $n^3+2=uv,\ x=-n,\ z=u,\ s=v-u$。目标为 $s=y^2$。删除所有距任意平方不超过一个小幂的真因子对后，只需对其余样本作趋零的相对重加权，就能**精确**保持下面所有指定统计量。这里保留的是原样本中的精确数值，包括其误差。另给固定目标的平方 theta 主弧公式和明确余弧门槛。以下是无条件推论，依赖第十三阶段全三元组分布证明中的分析估计，没有获得无界下界。

## 1. 设定与结论

固定 $0<\lambda<2/321$，令 $X\to\infty$，记
$$
 U=X^{1+\lambda}=A^3,\qquad Y=(X^3/U)^{1/2}=X^{1-\lambda/2},
\quad t=n/X,\quad r=u/U.
$$
取**未加权全体样本**
$$
 \mathcal C=\{P=(n,u,v)\in\mathbf Z^3:X<n\le2X,\quad U<u\le2U,\quad uv=n^3+2\}.
$$
于是 $s/Y^2=h_X(t,r)=t^3/r+2/(rX^3)-rU^2/X^3$，对大 X 有 $1/3<h_X<9$。令
$$
 D=\lfloor A^{.00011}\rfloor,\quad M=\lfloor A^{.00003}\rfloor,\quad
 J=\lfloor A^{.0004}\rfloor,\quad
 \mathcal B=\{P\in\mathcal C:\min_{y\in\mathbf Z}|s(P)-y^2|\le J\}.
$$

**定理 I（精确矩保持）。** 对充分大的 X，存在一组共同实权 $w_P$ 于 $\mathcal C\setminus\mathcal B$，满足
$$
 w_P=1+O(A^{-.00015})>0.
$$
对每个 $1\le q\le D$（包括 2、3 的幂）、每个三元剩余类 $\mathbf b\bmod q$、每个 $0\le i,j\le M$，同时有
$$
 \sum_{P\in\mathcal C,\,P\equiv\mathbf b(q)}t^i r^j
 =\sum_{P\in\mathcal C\setminus\mathcal B,\,P\equiv\mathbf b(q)} w_Pt^i r^j. \tag{1}
$$
还可将 $\mathcal B$ 换成任意不超过 $O(X A^{-.000604})$ 个样本，对应常数随该界的常数。故对
$$
 L(P)=\sum_{q\le D}\sum_{0\le i,j\le M}F_{qij}(P\bmod q)t^i r^j,
$$
系数可依赖 X 或完整数据且无大小限制，若只在 $\mathcal C\setminus\mathcal B$ 上有 $\Re L\le0$，则在全体 $\mathcal C$ 上总实部也非正。这包括任意 $d\le D$ 的截断 Liouville 除子权、$d^2\le D$ 的平方因子测试及其线性组合。整式
$\mathbf1_{\square}(s)=\sum_{d\mid s}(-1)^{\Omega(d)}$
由各素幂交错和即得，本定理没有控制全部大 d 的和，也不排除利用原权重为整数的非线性方法。

**定理 II（固定目标主弧）。** 设 $Q=\lfloor A^{.00002}\rfloor$，
$$
 \mathfrak M=\bigcup_{1\le q\le Q,\ (a,q)=1}
 \{\alpha\in\mathbf R/\mathbf Z:\ |\alpha-a/q|\le Q/Y^2\},
$$
每个既约类只取一次。取固定非负光滑函数 $\psi,\phi$ 紧支于 $(1,2)$，$\chi$ 紧支于 $(0,\infty)$。记
$$
 C_X(\alpha)=\sum_{P\in\mathcal C}\psi(t)\phi(r)e(\alpha s),\qquad
 \Theta_Y(\alpha)=\sum_{y\in\mathbf Z}\chi(y/Y)e(-\alpha y^2),\qquad e(u)=e^{2\pi iu}.
$$
则
$$
 \int_{\mathfrak M} C_X(\alpha)\Theta_Y(\alpha)\,d\alpha
 =\frac{X}{Y}\left(\mathfrak S\,\mathcal I+O_{\psi,\phi,\chi,\lambda}(Q^{-1/5})\right),
 \qquad
 \mathcal I=\int_1^2\int_1^2
 \psi(t)\phi(r)\frac{\chi(\sqrt{t^3/r})}{2\sqrt{t^3/r}}\,\frac{dt\,dr}{r}.
                                                                  \tag{2}
$$
$\mathfrak S$ 恰为原整格的 [X.65](../phase_10_continuation/proofs/Singular_Series.md) 有序奇异级数，未另乘立方根平均密度。若 $\psi,\phi$ 非零、$\chi$ 在 $[1/2,3]$ 正，则 $\mathcal I>0$。同一公式在左侧**直接无权删除** $\mathcal B$ 后仍成立。

**更一般的主弧限制。** 任取复测度 $\nu_X$ 支于 $\mathfrak M$，总变差至多 $X^{O(1)}$，定义
$$
 K(P)=\psi(t)\phi(r)\int e(\alpha s)\,d\nu_X(\alpha).
$$
若对所有实际出现的 $P\in\mathcal C\setminus\mathcal B$ 有 $\Re K(P)\le0$，则对任意固定 $H>0$
$$
                 \Re\sum_{\mathcal C}K(P)\ \le O_H(X^{-H}).       \tag{3}
$$
可把 $\Theta_Y$ 及依赖各分子和 X 的任意多项式有界乘子并入测度。条件只在真实非近平方上提出，不要求其余整数水平上有符号。

## 2. 同余输入，包括分歧素数

历史依赖为 [XIII 全三元组分布](../phase_13/Full_Triple_Distribution.md)，特别是其 §§2–5、7 的带周期权倒数和证明，以及 [相同输入的参数重分配](../phase_13/agent_analytic/Triple_NoSquares.md) §2。下文给出模数含 2、3 时的修改和随 X 变化的实权预算。

令 $\mathcal V^*(q)$ 为模 q 满足 $uv=n^3+2$ 的三元组，对任意 $p\in\{2,3\}$ 整除 q 时额外禁止 $u\equiv v\equiv0\bmod p$。记 $\mathbf E_q$ 为在该集上的均匀平均。实际样本一定满足限制，因为 $p\mid n^3+2$ 时 $p\parallel n^3+2$。这些恰为各素数处逐级光滑提升的剩余类，投影保持均匀分布。写 $d_p=\#\{n:n^3+2=0\bmod p\}-1$。直接先计 $p\nmid u$，再计 $p\mid u$，得到
$$
 \#\mathcal V^*(q)=q^2\prod_{p\mid q}\beta_p,\qquad
 \beta_p=\begin{cases}1-p^{-2}&p=2,3,\\1+d_p/p&p>3.\end{cases}      \tag{4}
$$

**引理。** 在 $m\le A^{.00022}$ 及 $|F|\le1$ 定义于 $\mathcal V^*(m)$ 时，令 $W_X(t,r)$ 支于 $1\le t\le2$，满足
$$
 |\partial_t^k\partial_r^\ell W_X(t,r)|\ll_{k,\ell}A^{.00006(k+\ell)}
 \quad(k\ge0,\ \ell=0,1,\ 1\le r\le2).
$$
对 t 取全实轴光滑延拓，对 r 只要求在闭区间光滑。则
$$
 \sum_{\mathcal C} W_X(t,r)F(P\bmod m)
 =c_K X\left(\int W_X(t,r)\,\frac{dt\,dr}{r}\right)\mathbf E_mF
   +O(XA^{-.001}).                                              \tag{5}
$$
$c_K>0$ 为 [三次根平均计数 (10)](../phase_13/agent_analytic/Cubic_Weyl.md)。隐常数可依赖导数界而与 m、F 无关。

**分歧处的局部平均。** 历史证明取 $\theta=\sqrt[3]2,\ \mathcal O=\mathbf Z[\theta]$，局部本原元 $\alpha$ 满足伴随元 $\alpha^\#\not\equiv0\bmod p$，置 $u=N\alpha$。对 $R=\mathbf Z/p^e,\ \mathcal O_R=\mathcal O\otimes R$，需计算在本原 $\alpha\bmod p^e$ 上均匀取值且 $j\bmod p^e$ 均匀时
$$
 n=n_0+uj,\qquad b=(n_0+\theta)/\alpha+\alpha^\#j,\qquad v=Nb.
$$
式中 $n_0$ 可取实际整体根，或先在局部整环选择一组初值再约化。$p>3$ 沿用历史 §6。现在 $p=2,3$。局部扩张全分歧，均匀元分别为 $\theta,\theta+1$，由 Eisenstein 判据即可。本原等价于局部赋值 $v_\pi(\alpha)\le1$，因为 $v_\pi(\alpha^\#)=2v_\pi(\alpha)$，而 $v_\pi(p)=3$。单位范数 $\mathcal O_R^\times\to R^\times$ 满射，p 为 2 时标量立方在奇单位上可逆，p 为 3 时 $N\theta=2$ 在模 $3^e$ 上生成单位群，由 $v_3(4^{3^k}-1)=1+k$ 即得。

若 $\alpha$ 为单位，每个给定三元组有 $H_p=\#\mathcal O_R^\times/\#R^\times$ 个原像，因固定 u 后每个 $\alpha$ 对给定 n 恰有一个 j。若 $v_\pi(\alpha)=1$，关系 $\alpha b=n+\theta$ 有 $p^{e-1}$ 个可能 n，每个 n 有 p 个 b，且 b 一定为单位，因为 $n+\theta$ 恰有赋值一。故一共 $p^e$ 个 $(n,b)$，全由 j 遍历且无重复，因 $\alpha^\#$ 本原。于是对给定 $p\mid u$ 的允许三元组，v 是单位，可反向先选 $Nb=v$ 的单位 b，再唯一取 $\alpha=(n+\theta)/b$，有 $N\alpha=u$。仍恰好有 $H_p$ 个原像。局部 j 平均只依赖 $\alpha\bmod p^e$，且全体均匀平均给 $\mathbf E_{p^e}F$。这解释了为什么不能在此处使用含奇点的全体模 p 解。

**其余算术步骤。** 历史 §§2–5 的 $Q_{\rm good}=\prod_{p\parallel q_0',\,p\nmid6gm}p$ 已把 2、3 放在坏部分，其中 $q_0'=a^3-2b^3$ 是历史证明内部的二元三次式。模 $b_0m$ 的提升先整除 $b_0$，再只需要 $Q_{\rm good}$ 在模 m 上的逆。没有用到 6 与 m 互素。坏部上界 $b_0\le A^{.231}$、模 $b_0m$ 周期权的两轮差分、格点计数中的 $(k,m)=1$ 均原样适用。只有历史 §6 用到局部非分歧性，已由上段补足。

**实权预算。** 历史 (2) 的 Cauchy 去权只需一致有界及固定支集，可用固定光滑大权控制总量。历史 (9) 取关于 t 的变换 $\widehat W_X(\xi,r)$，此处 $\xi=h/H_0,\ H_0=mu/X$。截至 $|h|\le (m A^3/X) A^{.00007}$。更高频因任意次分部积分有 $\ll_k (A^{.00006}/|\xi|)^k$，过渡处比值 $O(A^{-.00001})$，取足够大的固定 k 支付任意固定幂。截断内 $\widehat W_X,\partial_\xi\widehat W_X$ 一致有界，$\partial_r\widehat W_X\ll A^{.00006}$。按历史有界个单调段，r 总变差有界，$\xi$ 变差 $O(A^{.00007})$。原末实相位的变差仍 $o(1)$。故变差估计增加 $A^{.00007}$，频数再增加 $A^{.00007}$。$|h|\ll A^{.0187+.00022+.00007}<A^{.019}$ 对大 A 足够。历史两轮差分的最大项指数仍是 $.965875$。总和误差指数至多
$$
 2.014+.00022+.965875+2(.00007)+\epsilon=2.980235+\epsilon .
$$
取 $\epsilon<.00005$，此项为 $O(XA^{-.001})$，因 $X\ge A^{3-.0187}$。去权及例外项只用上确界，无此额外损失。零频项把历史 $\widehat\psi(0)$ 换为 $\int W_X(t,r)dt$，第 7 节部分求和只额外消耗 $A^{.00006}$，相对 $A^{-.1+\epsilon}$ 的余量充分。由此得到 (5)。

## 3. 精确保留矩

先证 $\#\mathcal B\ll XA^{-.000604}$。对每个 $|j|\le J$ 用 [XIII 全假样本 §2–3](../phase_13/agent_analytic/Triple_NoSquares.md) 的平方筛，把 s 换为 $s-j$。具体地取 $P_0=A^{.001005}$，取 $(P_0,2P_0]$ 中全部 $p\equiv2\bmod3$ 素数，个数 $L\gg P_0/\log P_0$。若 $s-j$ 为平方，对该组素数的 Legendre 符号和至少 $L-O(1)$，因 $s-j\asymp Y^2$ 且仅有有界个此量级素因子。对两个不同素数 $p,p'$，$pp'\le A^{.00202}$ 对大 A 成立。该历史参数版估计作用于固定大权及两符号乘积，平均为零，因模每个 p 的 v、u 自由，n 唯一，s 在主项中均匀，平移 j 不改变这一点。故二次矩除以 $L^2$ 后给 $O(X/L+XA^{-.001004})=O(XA^{-.001004})$，求和即得所需界。

**正交空间。** 对 $m_*=\operatorname{lcm}(1,\dots,D)$，在 $\mathcal V^*(m_*)$ 取均匀概率。按 CRT 分解为各素数的独立因子，利用 (4) 的逐层一致性。在每个素位，把依赖模 $p^a$ 的实函数空间分解为上一层与其正交补，零层为常数。取这些正交补的张量积，令 $\mathcal H_q$ 表示层指标为各 $v_p(q)$ 的子空间。不同 q 互相正交，模 m 函数恰为 $\bigoplus_{q\mid m}\mathcal H_q$。每个 $f\in\mathcal H_q$ 满足
$$
 \|f\|_\infty\le \sqrt{\#\mathcal V^*(q)}\,\|f\|_2.
$$
这个界不依赖巨大模数 $m_*$。

取 $[1,2]$ 上正交归一 Legendre 多项式 $P_i$，有 $\|P_i\|_\infty\le\sqrt{2i+1}$，由标准 Legendre 积分表示即得。取第 1 节的全体实测试，唯一写为抽象直和空间中的元素
$$
 F(t,r,\omega)=\sum_{q\le D,\ i,j\le M}P_i(t)P_j(r) f_{qij}(\omega),
 \quad f_{qij}\in\mathcal H_q,\qquad
 \|F\|^2=\sum_{qij}\|f_{qij}\|_2^2.
$$
范数是 $dt\,dr$ 与上述概率的乘积范数。Cauchy 不等式给
$$
 \sum_{qij}\sqrt{(2i+1)(2j+1)\#\mathcal V^*(q)}\,\|f_{qij}\|_2
 \le K_0\|F\|,\quad
 K_0^2=(M+1)^4\sum_{q\le D}\#\mathcal V^*(q)\ll_\epsilon A^{.00045+\epsilon}. \tag{6}
$$
这里 (4) 给 $\#\mathcal V^*(q)\ll_\epsilon q^{2+\epsilon}$。左端也支配 $\sup|F|$。

**真实样本上的 Gram 下界。** 取 $0\le b(t)\le1$ 光滑支于 $[1,2]$，除去两端各 $\delta=1/(100(M+1)^2)$ 的区间外等于 1，k 阶导数为 $O_k(\delta^{-k})$。固定 $r,\omega$ 后，一元多项式的平方上确界至多 $(M+1)^2\int_1^2|F|^2dt$，由 Legendre 展开即得。因此
$$
 \int b(t)\mathbf E_{m_*}|F(t,r,\omega)|^2\,dt\,dr/r\ \ge\ .49\|F\|^2.
$$
展开 $bF^2$。每对项的实权除去四个多项式上确界因子后满足 (5) 的导数条件。因为 Markov 多项式导数不等式在长度一上每次最多损失 $2(2M)^2$，而 b 的每阶导数也符合相同幂次。对应的同余权除去两项 $\sqrt{\#\mathcal V^*(q)}\|f_{qij}\|_2$ 后上确界至多 1，模数是两 q 的最小公倍数，最多 $D^2$。故 (5) 的总误差绝对值由 (6) 至多 $O(X A^{-.001} K_0^2\|F\|^2)$。删去 $\mathcal B$ 再损失至多 $\#\mathcal B K_0^2\|F\|^2=o(X\|F\|^2)$。于是对大 X 及全部 F 有
$$
 \sum_{P\in\mathcal C\setminus\mathcal B}F(P)^2\ge .4c_K X\|F\|^2.       \tag{7}
$$

**精确调整。** 以左侧为二次型的算子 G 可逆。记 b' 为线性泛函 $F\mapsto\sum_{\mathcal B}F(P)$ 的 Riesz 向量，范数至多 $\#\mathcal B K_0$。令 $H=G^{-1}b'$，则对所有 F，
$$
 \sum_{\mathcal C\setminus\mathcal B}H(P)F(P)=\sum_{\mathcal B}F(P),\qquad
 |H(P)|\ll K_0^2\#\mathcal B/X\ll_\epsilon A^{-.000154+\epsilon}.
$$
取 $\epsilon<.000004$，$w_P=1+H(P)$ 得到 (1)。整个步骤在实有限维空间完成，未把近似平均等式当作精确计数。

**证明 (3)。** 对弧上 $\alpha=a/q+\xi/Y^2,\ |\xi|\le Q$，分离 $e_q(as)$，实权为 $\psi(t)\phi(r)e(\xi h_X(t,r))$。在 $[1,2]^2$ 上以 $t=(3+\cos u)/2,\ r=(3+\cos v)/2$ 展开为双偶周期函数，其任意固定 k 阶偏导数为 $O_k((1+Q)^k)$。截至两方向各 M 次，尾绝对和为 $O_k(M^2((1+Q)/M)^k)$，由对较大频率方向分部积分得到。取足够大 k 即可达到任意固定幂精度。余弦多项式是 t、r 的代数多项式，故 (1) 对截断部分精确成立。真样本数 $\ll X$，由固定光滑大权及 XIII 全三元组分布得，测度的多项式大小也由该误差吸收。积分后有
$\sum_{\mathcal C} K(P)=\sum_{\mathcal C\setminus\mathcal B}w_P K(P)+O_H(X^{-H})$，由正权及假设得 (3)。

## 4. 主弧系数与完整乘积

记 $e_q(b)=e(b/q)$，定义
$$
 B(q)=\sum_{a\bmod q}^{*}
 \mathbf E_q e_q(a(v-u))\,q^{-1}\!\sum_{y\bmod q}e_q(-ay^2),\qquad B(1)=1 .
$$
CRT 给乘性，逐层一致性使
$$
 \sum_{d\mid q} B(d)=
 \frac{\#\{(n,u,y)\bmod q:\ (n,u,u+y^2)\in\mathcal V^*(q)\}}
      {\#\mathcal V^*(q)}.
$$
对 $q=p^e$ 分子恰为原曲面在模 $p^e$ 上的光滑可提升类数，因 $x=-n,z=u$，2、3 处被删的恰是 $u=y=0\bmod p$ 的奇点。因此依 [X.64 局部迹](../phase_10_continuation/proofs/Local_Trace.md)，该比值为 $\sigma_p/\beta_p$ 而与 e 无关。特别
$$
 B(2)=B(3)=0,\qquad B(p)=\frac{d_p b_p}{p+d_p}\ (p>3),\qquad
 B(p^e)=0\ (e\ge2),
$$
其中 $b_p\in\{-2,0,2\}$ 是 X.64 的椭圆曲线三扭迹提升。

**分母顺序。** 由 X.64 式 (67)，对 $p>3$，$d_pb_p$ 是四次域 $L=\mathbf Q(\zeta_3,i)$ 上非平凡有限阶理想特征在范数 p 的素理想上的和。记 $c_L(n)$ 为对所有范数 n 的整理想的相应系数，去掉 2、3。由 [X.65 (69)](../phase_10_continuation/proofs/Singular_Series.md)，$\sum_{n\le Z} c_L(n)\ll Z^{3/4}$。令 $g(q)=qB(q)$。在实部大于一处其 Dirichlet 级数是上述理想特征级数乘校正积，校正局部多项式由 $1+pB(p)z$ 乘理想特征逆 Euler 因子给出。一次系数 $pB(p)-d_pb_p=O(1/p)$，更高项次数与系数一致有界，所以校正系数在实部大于 $1/2$ 绝对可和。卷积得 $\sum_{q\le Z}g(q)\ll Z^{3/4}$。部分求和给
$$
 \sum_{q\le Q} B(q)=\prod_p^{\rm ord} \frac{\sigma_p}{\beta_p}+O(Q^{-1/4}).     \tag{8}
$$
有序积与级数相等用 Abel 极限。素数一次项 $d_p b_p/p$ 按素数顺序收敛由 X.65 所用固定域 Chebotarev 估计，$B(p)-d_pb_p/p=O(p^{-2})$。因此不需任意重排条件收敛级数。

**系数规范。** 设 $\rho(u)=\#\{n\bmod u:n^3+2\equiv0\bmod u\}$。[历史三次根 (10)](../phase_13/agent_analytic/Cubic_Weyl.md) 按倍区间合并给 $\sum_{u\le V}\rho(u)\sim c_K V$。由部分求和，
$\lim_{s\downarrow1}\zeta(s)^{-1}\sum_u\rho(u)u^{-s}=c_K$。
逐素算该商，大于三的素数为 $1+d_p p^{-s}$，2、3 因根不升二级为 $1-p^{-2s}$。同样的有序 Abel 极限所以给
$$
 c_K=\prod_p^{\rm ord}\beta_p,\qquad
 c_K\prod_p^{\rm ord}(\sigma_p/\beta_p)=\mathfrak S .
$$
这里是按同一个素数截点相乘。两个小素位在比值中消去，仍保留在 $c_K$ 中。

## 5. 主弧积分和真实缺口

对 $\alpha=a/q+\xi/Y^2,\ |\xi|\le Q$，(5) 逐弧给
$$
 C_X(\alpha)=c_K X \mathbf E_q e_q(as)
   \int\psi(t)\phi(r)e(\xi h_X(t,r))\,dt\,dr/r +O(X A^{-.001}).
$$
因为 $Q\le A^{.00002}$，权的导数符合 (5)。对 y 按模 q 用 Poisson，零频给
$$
 \Theta_Y(\alpha)=Y q^{-1}\sum_{y\bmod q}e_q(-ay^2)
       \int \chi(w)e(-\xi w^2)\,dw + O_H(X^{-H})
$$
对任意固定 H 成立，因非零频积分反复分部积分每次节省 $\gg Y/(q(1+Q))$ 倍。弧互不相交且总长度 $O(Q^3/Y^2)$。前式总积分误差为 $O((X/Y)Q^3A^{-.001})$。即使无权删除 $\mathcal B$，增加的积分误差也仅 $O((X/Y)Q^3 A^{-.000604})$。

将 $h_X$ 换为 $t^3/r$ 的成本除 $X/Y$ 后为 $O(Q^4(X^{-3}+U^2/X^3))$，由 $\lambda<2/321$ 可略。合并后实积分只剩 $\xi\in[-Q,Q]$，算术因子为 $c_K\sum_{q\le Q}B(q)$。关于 w 的积分任意阶速降，因支集远离零，故实积分可延至全实轴，误差任意幂小。令 $b=w^2$ 后用 Fourier 反演即得 $\mathcal I$。结合 (8) 证完 (2)。

**对原题的贡献和局限。** 全圆积分由正交性计数真平方，在 $\chi$ 支集上每点至多一个正 y。若记 $\mathcal R(X)$ 为其补弧积分，则
$$
 \limsup_{X\to\infty}\mathcal R(X)/(X/Y)>-\mathfrak S\,\mathcal I
$$
足以沿无界尺度产生 $\gg X/Y=X^{\lambda/2}$ 个加权真命中。非零权有界，且给定 n、y 时正 u 唯一。取 $T\asymp Y^{1/3}$ 可覆盖坐标，换为 $N(T)\gg T^{3\lambda/(2-\lambda)}$ 的子序列下界。固定无理 $\lambda$ 时，任意无穷多不同 n 的真命中还由 [XIII.24 单项式分离](../phase_13/Rough_Square_Test.md) 推出稠密。以上充分条件尚无证明。直接删除 $\mathcal B$ 后全圆积分为零，主弧却仍然给同一正主项，所以不能从该主弧估计取得所需单侧不等式。

**反向自查。** (1) 对参数高度、模数和权重均写明范围，等式成立于重新加权的正实测度，没有声称删除后原计数仍精确相等。检验的非正性只需在实际出现的远离平方样本上；若改为仅在几乎所有假样本上成立，必须重估例外。模 $2,3$ 时用可提升三元组，以免错误地把奇异剩余点计入分母。主弧指数是历史分析误差允许的明确小幂，$\mathfrak M$ 总长度仍趋零。对 $s$ 的平方根原相位 $e(h\sqrt s)$ 没有得到单频抵消估计，所证是直接检测 $s-y^2=0$ 的相位。本文作者自查，独立反审状态以阶段签核为准。
