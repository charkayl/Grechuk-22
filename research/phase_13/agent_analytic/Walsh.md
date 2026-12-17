# 任意分子权的零频障碍

本页加强 [XIII.10](../Multiplier_Test.md) 的零频检验。先给任意既约分母 $q\le Q$ 及每个既约分子精确配出所需 Fourier 系数的非负测试权，再用它检验主弧乘子。构造需要处理全部素数幂。只用 $G(p^\nu,0)=0$ 会漏掉同一模数下未合并分子的贡献。

## 1. 命题

设 $N=T^{12},\ 1\le Q\le T^{4-\epsilon}$，其中 $\epsilon>0$ 固定。对 $F=x^3+y^2z+z^2$，取非负光滑紧支权 W，使其沿 F 的推前密度 f 光滑紧支。记
$$
 I(t,0)=\int_{\mathbb R}f(v)e(tv)\,dv,\qquad
 C_q(a)=q^{-3}\sum_{\boldsymbol v\bmod q}e(a(F(\boldsymbol v)-2)/q).
$$
允许任意一致有界可测乘子 m，支于中心 $a/q,\ q\le Q,\ (a,q)=1$、半宽 $Q/(qN)$ 的弧并集，各弧的形状可依赖分子。记
$$
 c(n)=\int_{\mathbb R/\mathbb Z}m(\alpha)e(n\alpha)\,d\alpha,
 \quad Z(m)=\sum_{q\le Q}\sum_{a\bmod q}^{*} C_q(a)
 \int_{-Q/q}^{Q/q}m(a/q+t/N)e(-2t/N)I(t,0)\,dt .
$$
若 $\Re c(n)\le0$ 对所有满足 $n\ne0,\ f((n+2)/N)>0$ 的整数均成立，则
$$
 \boxed{\quad\Re Z(m)
 \le T^{o(1)}\max(0,\Re c(0))+O_A(T^{-A})
 \ll T^{o(1)}Q^2/N+O_A(T^{-A}) .\quad}                            \tag{W1}
$$
此处 $o(1)$ 可用依赖固定参数的某个对数幂代替。无需分母上的有界变差或分子一致性，也不依赖 Chebotarev 的误差。条件限制了整段中的整数，若只对实际可达差值规定符号，本命题不直接适用。$TZ(m)$ 是三变量 Poisson 的零频，其他频率需要另外控制。即使 (W1) 成立，若用 $c(0)$ 再作归一化，也不能从本命题直接判定所得真解下界的大小。

## 2. 每个素数幂的局部增量

定义
$$
 D_{p^e}(n)=p^{-2e}\#\{\boldsymbol v\bmod p^e:F(\boldsymbol v)\equiv2+n\bmod p^e\},\quad
 B_{p^e}=D_{p^e}-D_{p^{e-1}},\qquad D_1=1 .
$$
由正交性
$$
 B_{p^e}(n)=\sum_{a\bmod p^e}^{*} C_{p^e}(a)e(-na/p^e),\qquad
 B_m(n)=\prod_{p^e\parallel m}B_{p^e}(n)
       =\sum_{a\bmod m}^{*} C_m(a)e(-na/m).                        \tag{W2}
$$
记 $B_1=1$。第二等号使用中国剩余定理，保留了分子的单位倍数。我们需要以下一致界
$$
 \|B_{p^e}\|_\infty\le C_0 p^{-\lceil e/12\rceil}\quad(p>3),\qquad
 \|B_{p^e}\|_\infty\ll p^{-e/12}\quad(p=2,3).                        \tag{W3}
$$

对 $p>3$，用 $4(F-2)=4x^3+(2z+y^2)^2-y^4-8$。对单位 u 记
$$
 U_j(u,e)=p^{-e}\sum_{x\bmod p^e}e(ux^j/p^e),\qquad j=2,3,4.
$$
当 $e\ge2$，单位 x 的贡献由平移 $p^{e-1}$ 消掉。非单位部分若 $e\le j$ 得 $1/p$，若 $e>j$ 得 $p^{-1} U_j(u,e-j)$。素数层为非平凡 j 次幂特征的 Gauss 和展开，归一化后每项模长为 $p^{-1/2}$，系数只依赖 u 的模 p 值。故 $e=aj+r,\ 0\le r<j$ 时，$U_j$ 的大小为 $O(p^{-\alpha_j(e)})$，其中
$$
 \alpha_j(e)=a+\begin{cases}0&r=0,\\1/2&r=1,\\1&r\ge2.\end{cases}
$$
在 $e=1,\dots,12$，量 $\alpha_2+\alpha_3+\alpha_4-e$ 依次为
$$
 1/2,\ 1,\ 1/2,\ 1/2,\ 1,\ 1,\ 1,\ 1,\ 1,\ 3/2,\ 3/2,\ 1.
$$
每多 12 层上式增加 1。三种半次不足的情形中，乘积 $U_2(u,e)U_3(4u,e)U_4(-u,e)$ 对单位 u 的每个特征都非平凡。在余数 1 时有三次部分，在余数 3 时有二次部分，在余数 4 时有三次部分。若三次特征不存在，对应的素数层为零。故将这些特征与 $e(-4u(n+2)/p^e)$ 一起求和，高位正交后由一次 Gauss 和再省 $p^{1/2}$。其余层对单位数目作平凡界即可，证明首个不等式。特别地 e=1 时 $C_0$ 可取 6。

对 $p=2,3$，仍有 $U_j(u,e)\ll p^{-e/j}$。事实上对大于 $2v_p(j)+1$ 的 e，将单位 x 平移 $p^{e-1-v_p(j)}$ 后在每个模 p 类上以非平凡 p 次单位根相消，余者按非单位递推，有限首层吸收进常数。3 处直接配方。2 处把 $F-2$ 变成 $4(F-2)$，在模 $2^{e+2}$ 上平均，令 $w=2z+y^2$，代价是对 w、y 的平均乘因子 $1+(-1)^{w+y}$。第二项分离为两个带奇偶号的单项式和，上述平移保持奇偶，非单位部分奇偶号为正，仍有同样界。x 的系数多出 4，模数降两层只损失常数。因此每个 $C_{p^e}(a)\ll p^{-13e/12}$，累加得 (W3)。

还需要每个固定素数处 $D_{p^e}(n)\gg_p1$，一致于 e 与 n。对 2、3，模 p 取 $y=1,z=0,x^3=2+n$，因立方置换且 $F_z=1$ 可光滑提升。对 $p=5$ 立方置换，对 $p\ge7$ 用 $D_p(n)\ge1-6/p$，而原曲面的模 p 唯一可能奇点为原点。去掉至多一个点仍有光滑点。由 (W3)，各自极限同样一致正。

## 3. 大素数部分的有限正插值

取 $L=T^\gamma$，其中 $0<\gamma<\min(\epsilon/2,1/2)$ 固定。下文的 $T^{o(1)}$ 对 $1\le X\le Q$ 一致。取充分大的固定素数阈值 $P_0$。对每个 $p>P_0,\ p^e\le X$ 引入一个独立实变量 $x_{p,e}$，允许
$$
 |x_{p,e}|\le a_{p,e}=C_0 p^{-\lceil e/12\rceil}.
$$
变量指标的有限子集 S 的成本定义为 $q(S)=\operatorname{lcm}_{(p,e)\in S}p^e$，空集成本 1。每个素数只取所选最高指数。目标是构造多重线性多项式 $P_X(x)$，满足

1. 在上述实盒上 $L^{-1/48}\le P_X(x)\le(\log(3T))^{O(1)}$。
2. 只用成本不超过 $(XL)^2$ 的单项式。
3. 它在成本不超过 X 的每一单项式上的系数，恰与
$$
                 \prod_{p>P_0}\left(1+\sum_{e:p^e\le X}x_{p,e}\right)   \tag{W4}
$$
相同。实际代入 $x_{p,e}=B_{p^e}(n)$ 时，每个单项式的 Fourier 展开只含既约分母**恰为** $q(S)$ 的项。因为在每个 p 处最高指数只出现一次，由 (W2) 它对应单位分子，与所有较低层相加时仍为单位分子。不同 p 的分母由 CRT 相乘。这说明为何成本要按最小公倍数定义。
## 4. 截断与低项方程

先只在角点 $x_i=a_i\sigma_i,\ \sigma_i\in\{-1,1\}$ 工作，其中 $i=(p,e)$。函数写作 Walsh 展开 $f=\sum_S f_S\sigma_S$，$\sigma_S=\prod_{i\in S}\sigma_i$，乘法对应对称差卷积，且 $q(S\triangle D)\le q(S)q(D)$。取大固定常数 B，定义
$$
 v_{p,e}=B e^2 a_{p,e},\quad v_S=\prod_{i\in S}v_i,\qquad
 \|f\|_*=\max_S |f_S|/v_S .
$$
先取 B 使 $\sum_{e\ge1}(B e^2)^{-1}\le10^{-3}$，再取 $P_0$ 充分大使 $0<v_i<1$。下列三个界将反复使用
$$
 \sum_S v_S\le(\log(3T))^{O(1)},\qquad
 \sum_S v_S^2 q(S)^{1/24}\ll1,\qquad
 \max_{q(S)\le Q}2^{|S|}\le L^{1/1000}.                            \tag{W5}
$$
第一式用 $\sum_e v_{p,e}\ll1/p$ 和素数倒数和。第二式用 $q(S)\le\prod_{i\in S}p^e$ 以及 $\sum_e v_{p,e}^2 p^{e/24}\ll p^{-3/2}$。第三式用 $|S|\le\log Q/\log P_0$，再次扩大固定阈值，使 $4\log2/\log P_0\le\gamma/1000$。这一步允许阈值依赖固定的 $\epsilon,\gamma$。

记 $\Pi_Y$ 为只保留 $q(S)\le Y$ 的 Walsh 系数。由
$$
 \frac{v_D v_{S\triangle D}}{v_S}=v_{D\setminus S}^2
$$
及 (W5)，
$$
 \begin{aligned}
 \|\Pi_X(fg)\|_*&\ll L^{1/1000}\|f\|_*\|g\|_*,\\
 \|\Pi_X((f-\Pi_{XL}f)g)\|_*&\ll
              L^{1/1000-1/24}\|f\|_*\|g\|_* .                       \tag{W6}
 \end{aligned}
$$
第二式中 $q(D)>XL,\ q(S)\le X$ 强制 $q(D\setminus S)>L$，而 $D\cap S$ 至多 $2^{|S|}$ 个选择。两式均不要求 f、g 已截断。

在角点取正平方根
$$
 s=\prod_p s_p,\qquad s_p=\left(1+\sum_e a_{p,e}\sigma_{p,e}\right)^{1/2}.
$$
对 $\nu=1,-1,-2$，有 $\|s^\nu\|_*\ll1$。为见此，固定 p，局部系数范数 $\sum_S |f_S|/v_S$ 对乘法次乘，因为 $v_{S\triangle D}\ge v_Sv_D$。线性部分在此范数至多 $10^{-3}$，故二项级数绝对收敛，$s_p^\nu-1$ 的该范数小于 $1/100$。因此非空局部系数除以 $v_S$ 后均小于 1。空项则为 $1+O(p^{-2})$，因一次项无常数，且 $\sum_e a_{p,e}\ll1/p$。逐素相乘得到所称界。

为了在全盒上留出一个正下界，令
$$
 \delta=L^{-1/48},\quad z=s-\tfrac12\delta s^{-1},\quad z_0=\Pi_{XL}z .
$$
故 $z^2=s^2-\delta+\delta^2 s^{-2}/4$。欲取仅支于成本 $\le X$ 的实 Walsh 多项式 u，使
$$
       \Pi_X((z_0+u)^2+\delta-s^2)=0.                               \tag{W7}
$$
由 (W6) 及上面各范数界，初始残差 $E=\Pi_X(z_0^2+\delta-s^2)$ 满足
$\|E\|_*\ll L^{1/1000-1/24}$。Jacobian 的主部为 $2\Pi_X M_s\Pi_X$，其中 $M_s$ 表示点乘 s。第 5 节证明它在低项空间上可逆，逆的 $\|\cdot\|_*$ 算子范数为 $T^{o(1)}$。实际线性项 $J=2\Pi_X M_{z_0}\Pi_X$ 与主部相差
$O(L^{1/1000}(\delta+L^{-1/24}))$，由 (W6) 得到。因此 J 也可逆，对充分大 T 有 $\|J^{-1}\|\le L^{1/1000}$。

于是映射
$$
                 u\longmapsto-J^{-1}(E+\Pi_X(u^2))
$$
在闭球 $\|u\|_*\le L^{-1/32}$ 内自映且严格压缩。自映由 $2/1000-1/24<-1/32$ 及 $2/1000-2/32<-1/32$ 看出，Lipschitz 常数为 $O(L^{2/1000-1/32})$。得 (W7) 的实解。定义角点函数 $P_X=(z_0+u)^2+\delta$，其值介于 $\delta$ 和某固定对数幂之间，因 (W5) 首式控制系数绝对和。其 Walsh 支集成本至多 $(XL)^2$，由 (W7) 低项精确匹配。最后将 $\sigma_S$ 替换为 $\prod_{i\in S}x_i/a_i$，即为多重线性插值，盒内任一点的值是角点值的凸组合。于是第 3 节三条性质成立。

## 5. 压缩矩阵的逆界

关键在于使用适合成本的基顺序。在整个 Walsh 基中，矩阵 $M_s$ 是各素数局部正定矩阵
$$
 (A_p)_{S,D}=(s_p)_{S\triangle D}
$$
的张量积，S、D 在此只含同一素数的指标。局部子集按最高指数从小到大排序，空集最先，同一最高指数内任排。令 $A_p=C_p C_p^{\mathsf t}$ 为下三角 Cholesky 分解，以下证明其逆满足统一界。

对单个素数的矩阵 A 取范数
$$
 \mathcal N(A)=\max\left(
   \max_S\sum_D |A_{S,D}|/v_{S\triangle D},
   \max_D\sum_S |A_{S,D}|/v_{S\triangle D}\right).
$$
由 $v_{S\triangle D}\ge v_{S\triangle U}v_{U\triangle D}$ 该范数次乘，转置保持范数。第 4 节的局部级数估计给 $\mathcal N(A_p-I)<1/100$。设 $\mathcal T$ 取下三角并将对角减半。对 $\mathcal N(B)\le1/20$，映射 $B\mapsto\mathcal T(A_p-I-BB^{\mathsf t})$ 自映且 Lipschitz 常数至多 $1/10$。其不动点给 $C_p=I+B$，正对角自动成立。由 Neumann 级数 $\mathcal N(C_p^{-1})\le2$。

在系数加权最大范数下，矩阵作用的行和为 $\sum_D |A_{S,D}|v_D/v_S$。因 $v_D/v_S\le1/v_{S\triangle D}$，$C_p^{-1}$ 及其转置在任一行的此行和都至多 2。空行有更好界。首对角元的倒数为 $(s_p)_\varnothing^{-1/2}=1+O(p^{-2})$，空行其余项的加权绝对和至多
$2\max_{D\ne\varnothing}v_D^2=O(p^{-2})$。
令 $C=\bigotimes_p C_p$。在 $C^{-1}$ 或其转置中，第 S 行的加权绝对和因此至多
$$
             O(1)\,2^{\omega(q(S))}=T^{o(1)}\qquad(q(S)\le X),
$$
这里 $\omega$ 计不同素因子。最后一步只需素数乘积至少为相应的阶乘。

若 $C_{S,D}\ne0$，则每个 p 上 D 的最高指数不大于 S 的最高指数，故 $q(D)\mid q(S)$。$C^{-1}$ 也有这一性质。于是将行列同时限制在 $q(S)\le X$ 后，
$$
     \Pi_X M_s\Pi_X=C_X C_X^{\mathsf t},\qquad
     C_X^{-1}=(C^{-1})_X ,
$$
其中下标 X 表示相应主子矩阵。第一式的中间求和指标自动满足成本限制，第二式由三角性直接得出。逆矩阵是 $C_X^{-\mathsf t} C_X^{-1}$，所以所需算子范数确实为 $T^{o(1)}$。这一步避免了从无权二次范数转最大范数时可能损失的维数因子。

## 6. 小素数补齐

以下 m 的下标位置改用整数 b，避免和主弧乘子混淆。令 $\mathcal B$ 为仅含 $p\le P_0$ 的正整数，含 1。由 (W3) 及固定素数集合上的几何级数，
$$
 \sum_{b\in\mathcal B}b^{1/24}\|B_b\|_\infty\ll_{P_0}1,\qquad
 \sum_{b\in\mathcal B} B_b(n)=\prod_{p\le P_0}\lim_{e\to\infty}D_{p^e}(n)
                   \gg_{P_0}1 .
$$
对 $P_X$ 一律代入 $x_{p,e}=B_{p^e}(n)$，记实值结果为 $P_X(n)$。取
$$
 \nu(n)=P_Q(n)\sum_{\substack{b\in\mathcal B\\ b\le L}}B_b(n)
          +\sum_{\substack{b\in\mathcal B\\L<b\le Q}} B_b(n)P_{Q/b}(n).
                                                                    \tag{W8}
$$
第一项至少 $c_{P_0} L^{-1/48}$，第二项绝对值至多 $L^{-1/24}(\log(3T))^{O(1)}$。对充分大 T，故有
$$
                 0\le\nu(n)\le(\log(3T))^{O(1)}.
$$
第一项中小素数部分允许 $b>Q$，此时不会出现低频污染，因为两组素数不交。所有出现的既约分母均 $\le R=Q^2 L^3$，分别由 $b(QL)^2$ 及 $b(QL/b)^2$ 界得。

现在把有限三角多项式 $\nu(n)$ 的频率约分后合并。每个 $q\le Q$ 唯一写为 $q=bd$，其中 $b\in\mathcal B$，d 的素因子均大于 $P_0$。在 (W8) 中只有小素数部分为 b 的项能贡献这个分母。所配的 $P_X$ 总有 $X\ge d$。第 3 节的最高指数性质和精确低项条件说明，成本 d 的项全部与 (W4) 相同，亦即合计 $B_d(n)$。故既约频率 $e(-na/q)$ 在 $\nu$ 中的系数**恰为** $C_q(a)$。所有其他频率的单个系数均不超过 $\|\nu\|_\infty$，因为是在某有限公周期上的平均。证明并不要求公周期本身小。

## 7. 对主弧乘子的结论

用非负权 $\nu(n) f((n+2)/N)$ 检验符号条件，有
$$
 \Re\sum_n \nu(n) f((n+2)/N)c(n)
 \le \|\nu\|_\infty\|f\|_\infty \max(\Re c(0),0).
$$
展开 $\nu$ 后，在中心 $a/q$ 的一项中使用 Poisson
$$
 \sum_n f((n+2)/N)e(n(\alpha-a/q))
   =N\sum_{\ell\in\mathbb Z}e(-2\beta)I(N\beta,0),
 \qquad \beta=\alpha-a/q-\ell.
$$
不同中心相距至少 $1/(q q')$，其中 $q\le R,\ q'\le Q$ 为展开频率和主弧分母。由于
$$
                  RQ/N=Q^3L^3/N\le T^{-3(\epsilon-\gamma)},
$$
在所测弧上，除同中心主项外，各项的 $N|\beta|$ 都至少为 $N/(2RQ)$。Schwartz 衰减任意次，频率总数 $O(R^2)$，各系数为固定对数幂以内，故不匹配项合计 $O_A(T^{-A})$。匹配项由第 6 节的精确系数正好给 $Z(m)$，证明 (W1)。

## 8. 边界

这个障碍允许任意有界分子权，所用弧宽和 $Q\le T^{4-\epsilon}$ 的固定幂次间隙仍是条件。它没有排除 $Q\ge T^4$ 上的其他可能，也没有处理乘子使非零 Poisson 频率本身提供正向主要贡献的情况。测试覆盖整段整数，不能将其替换成只测试真能取到的 F 值。对 [双频投影](Gram2.md) 所针对的更大范围，以上基于 $RQ<N$ 的证明不直接适用。
