# 三次值的实际因子对在整个过渡区间的同余分布

## 1. 定理

记 $f(n)=n^3+2,\ A^3=U,\ U<V_0\le2U$。假设
$$
 A^{3-.0187}\le X\le 2 A^3,\qquad 1\le m\le A^{.0003},\quad(m,6)=1.
$$
特别包括全部 $U=X^{1+\lambda},\ 0\le\lambda\le 2/321$，因 $3\lambda/(1+\lambda)\le6/323<.0187$。令
$$
 \mathcal V(m)=\{(n,u,v)\bmod m:\ uv=n^3+2\}.
$$
对任意固定光滑紧支函数 $\psi:\mathbf R\to\mathbf C$，任意依赖 m 和 X 的 $|F|\le1$ 定义在 $\mathcal V(m)$，有
$$
 \begin{split}
 &\sum_{\substack{n,u,v\in\mathbf Z\\ U<u\le V_0,\ uv=n^3+2}}
    \psi(n/X) F(n,u,v)\\
 &\qquad =
 c_K X\,\widehat\psi(0)\log(V_0/U)
      \frac{1}{\#\mathcal V(m)}
          \sum_{\mathbf t\in\mathcal V(m)} F(\mathbf t)
       +O_\psi(X A^{-.001}).                                      \tag{1}
 \end{split}
$$
$c_K$ 是 [全模数三次根 §10](agent_analytic/Cubic_Weyl.md) 的正常数。模 1 按单个剩余类处理。这里 u 跑过全部因子，不限粗度、平方自由性或辅助模数。每对 $(n,u)$ 仅计一次。这是**原分解的真实整数三元组**分布。它没有要求 $v-u$ 为整数平方。

数域记 $\theta=\sqrt[3]2,\ \mathcal O=\mathbf Z[\theta]$。后文依赖 [三维乘子方差](agent_analytic/Gamma_Three.md)、[循环理想参数](agent_analytic/Cubic_Weyl.md) 和带周期权的倒数和。取 $\widehat\psi(t)=\int\psi(x)e(-tx)\,dx,\ e(t)=e^{2\pi it}$。

## 2. 保留样本量的加权

用循环理想 $J=(u,n+\theta)$ 的唯一规范生成元 $\alpha$ 参数化模 u 的根 $n_0\bmod u$。即 $\alpha$ 属于 [全模数三次根 (2)](agent_analytic/Cubic_Weyl.md) 的区域 $\mathcal R$，且其伴随元 $\alpha^\#=u/\alpha$ 三系数的最大公因子 ${\rm ct}(\alpha^\#)$ 为 1。记这些 $\alpha$ 为本原点。每个本原点的 n 构成一条 $n_0+u\mathbf Z$，支集内只有 $O_\psi(1)$ 项。

令 $G\asymp A^{.021}$ 是 [三维覆盖](agent_analytic/Gamma_Three.md) 的乘子个数，$Z_\gamma,\mu$ 取该页的定义，写
$$
                 L(\alpha)=\frac1{\mu G}\sum_\gamma Z_\gamma(\alpha).
$$
则 $0\le L\ll1$，且在包含 $\mathcal R$ 的整盒中 $\sum |L-1|^2\ll A^{3-.021}$。取一个固定非负光滑紧支函数 $\psi_0$，在 $\psi$ 的支集上至少为 1。设 S 为 (1) 左边将测试函数换作 $\psi_0$ 并令 $F=1$ 的量。对原和及 S 各自插入权 L，误差均为
$$
                         O_\psi(\sqrt{S A^{3-.021}}).             \tag{2}
$$
因为每个 $\alpha$ 上的总权绝对值有界，且其平方受该 $\alpha$ 上 $\psi_0$ 之和的常数倍控制。此处先不把 S 换成盒的总大小。

对每个本原点令
$$
 \overline F_\alpha=\frac1m\sum_{t\bmod m}
 F\big(n_0+ut,u,f(n_0+ut)/u\big).
$$
平移 $n_0$ 不改变这个平均。我们先证明加权后 (1) 左端等于
$$
 X\widehat\psi(0)\sum_{\alpha\text{ 本原}} \frac{L(\alpha)\overline F_\alpha}{u}
                 +O_\psi(A^{2.98025}).                            \tag{3}
$$
同一估计用于 S 就给 $S\ll X+\sqrt{S A^{3-.021}}$，因为盒内 $O(A^3)$ 项，每项 $O(X/A^3)$。解得 $S\ll X$，所以 (2) 为 $O(X A^{-.00115})$。右端主项再去掉 L，按整盒方差和 Cauchy 不等式损失 $O(X A^{-.0105})$。因 $2.98025<3-.0187-.001$，只剩未加权主项的局部计算。

## 3. 固定乘子的例外计数

固定 $\gamma$，令 $g=N\gamma\asymp A^{.021}$，
$$
 \beta=\gamma\alpha=a+b\theta+c\theta^2,\quad q=a^3-2b^3,\quad
 |a|,|b|,|c|\ll B_0=A^{1.007}.
$$
由 g 奇且无平方因子，给定 a,b 后 $\beta\in(\gamma)$ 恰限制 c 于一个模 g 的类，长度 $O(B_0/g)=O(A^{.986})$。只计 $Z_\gamma>0$，故 $q\ne0$，有素数 $p_1,p_2\mid q$ 分别在 $(A^{.60},A^{.6025}],(A^{.61},A^{.6125}]$。置
$$
 Q=\prod_{p\parallel q,\ p\nmid6gm}p,\qquad b_0=|q|/Q.
$$
将 $p\mid m$ 的整个 q 分量放入 $b_0$，即使 q 含该素数的高次幂也这样做。于是 $(Q,b_0gm)=1$。

可删掉每个 $\gamma$ 下至多 $O(A^{3-.0215})$ 个 $\alpha$，保证
$$
              |q|\ge A^{2.8},\qquad b_0\le A^{.231}.            \tag{4}
$$
首先小 q 对数 $\ll B_0(1+A^{2.8/3})$。若 $b_0>A^{.231}$，q 的方满部分至少 $b_0/(6gm)\gg A^{.2097}$。令 $t=(a,b)$，对 $t>A^{.023}$ 直接删去 $O(B_0^2 A^{-.023})$ 对。否则 q 的最大平方因子之根 $l\gg A^{.0699}$，$l'=l/(l,t^2)\gg A^{.0239}$，且 $l'^2\mid(a/t)^3-2(b/t)^3$。对每个 t，令 $B=B_0/t$。固定 $l'\ll B^{3/2}$，本原二元组至多
$O_\epsilon(A^\epsilon(1+B^2/l'^2))$ 个，因三次根类里不同方向的行列式是 $l'^2$ 的非零倍数，详见 [全模数三次根 §4](agent_analytic/Cubic_Weyl.md)。对 $l',t$ 累加至多 $O_\epsilon(A^\epsilon(B_0^{3/2}+B_0^2 A^{-.0239}))$ 对。以上均乘 $O(A^{.986})$ 即得 (4) 所需损失。每个被删点在 (3) 两侧成本 $O_\psi(1)$，各 $\gamma$ 后取平均。

留下的 $p_1,p_2$ 均整除 Q，且 $(ab,Q)=1$。令
$$
                q_0=Q/(p_1p_2),\qquad
                A^{1.354}\le q_0\ll A^{1.811}.                 \tag{5}
$$

## 4. 精确周期权

置
$$
 \begin{gathered}
 C=b^2-ac,\quad A_0=a^2-2bc,\quad E=2a^2c+4bc^2-4ab^2,\\
 T=-2b^2+(a^2+2bc)\theta-ab\theta^2,\quad \sigma=\operatorname{sgn}q .
 \end{gathered}
$$
按 [过渡段上界 §5](Transition_Square_Sieve.md) 的相同代数，$q\theta+E=\beta T$。对本原点和合法 n 有
$$
 j=(qn-E)/u\in\mathbf Z,\quad j C\equiv abg\bmod q,\qquad
            j\alpha^\#+\gamma T=q(n+\theta)/\alpha.             \tag{6}
$$
上次证明只用到 $\beta=\gamma\alpha$，并不需要 $\gamma=r+\theta$。

本原性精确等价于
$$
              (C,Q)=1,\qquad ({\rm ct}(\alpha^\#),b_0)=1.       \tag{7}
$$
必要性由 (6) 和 $(abg,Q)=1$ 给出。若有 $p\mid{\rm ct}(\alpha^\#)$，则 $p\mid\beta^\#=\gamma^\#\alpha^\#$ 的全部坐标，尤其 $p\mid A_0,C$，故 $p\mid q=aA_0-2b C$，与 (7) 矛盾。这个判据避免在短和中再付出本原性截断代价。

固定 a,b，令 $c=c_*+g i$。记
$$
                        L_0=b_0m .
$$
式 (6) 使 $j$ 在模 Q 被唯一确定为 $abg\bar C$。而模 $b_0$ 上由
$$
                 j\alpha^\#\equiv-\gamma T\bmod b_0\mathcal O
$$
得到唯一标量解 $j_b$，因为 $({\rm ct}(\alpha^\#),b_0)=1$，存在性由本原点上有合法 n 保证。实际 j 构成一整条模 $|q|$ 的级数，因 n 可按 u 增减，故以上 CRT 没有引入伪点。

在模 $L_0$ 上，j 须取遍 $j_0=j_b+b_0 t,\ 0\le t<m$ 的 **m 个提升类**。每个 $j_0$ 与模 Q 的条件合并成模 $|q|m$ 的一条级数。由 (6)，该类上的
$$
 R_0=(n+\theta)/\alpha\bmod m\mathcal O
       =\sigma\overline Q\,(j_0\alpha^\#+\gamma T)/b_0
                                \bmod m\mathcal O.               \tag{8}
$$
右端先在整数环内除 $b_0$，再乘 Q 的模 m 逆元。于是 $n\bmod m$ 从 $\alpha R_0-\theta$ 的常数项取得，$u=N\alpha\bmod m,\ v=NR_0\bmod m$。这些值及 $j_b$ 都由 $i\bmod L_0$ 决定，因为沿 i 的一步，$\alpha$ 增加 $\gamma^\#\theta^2$。公式 (8) 特别允许 $p\mid m$ 同时整除 $u,q,g$。

按这一类的 n 级数做 Poisson 变换，设 $H=mu/X$，得到
$$
 \frac1H\sum_{h\in\mathbf Z}\widehat\psi(h/H)
   e\left(\frac{hE}{qmu}\right)
   e_Q(h\sigma\overline{L_0}\,abg\bar C)
   e_{L_0}(h\sigma\overline Q\,j_0).
                                                                   \tag{9}
$$
这是级数步长 mu 及 $n=E/q+uj/q$ 的直接代入。乘上该类的 F 后加总 m 个提升类。零频正是 $X\widehat\psi(0)\overline F_\alpha/u$。其余 h 上，对每个固定的 $0\le t<m$，末模相位、F、(7) 的第二条件都是 i 上模 $L_0$ 的有界周期权。延拓到全部 i 时，如有无解、无法读取合法三元组等情形令权为零。第一条件 $(C,Q)=1$ 单独留给倒数和的定义域。故延拓不需要把它掺入周期权。

## 5. 非零频

固定 a,b，其余关于 $\mathcal R$ 的限制沿 i 只有有界个区间，因为规范条件可立方成固定次数的多项式不等式。每段长 $B\ll A^{.986}$。截断 $|h|\le (m A^3/X)A^\eta\ll A^{.019+\eta}$，$\eta>0$ 可任意小，光滑尾任意幂小。去掉模相位后的实权在这些区间上的上确界加变差
$$
                      \ll_\psi X/(m A^3).
$$
这是因为 u 在有界个单调段上位于固定倍区间，$\widehat\psi$ 快速衰减，且 $E$ 的大小及变差为 $O(A^{3.021})$，故末实指数变差至多 $O(A^{3.021+\eta}/(|q|X))=o(1)$。

由 [周期权两层差分 §7](agent_geo/Cubic_Weyl_Review.md)，对任一子段，(9) 的 Q 模相位与上述周期权的乘积之和至多
$$
 \ll_\epsilon A^\epsilon
 \big(B q_0^{-1/8}(q_0,h)^{1/8}
       + B^{3/4}q_0^{1/8}
       + B^{3/4}p_1^{1/4}
       + (B p_2 L_0)^{1/2}\big).
$$
因为 $C=b^2-a(c_*+gi)$ 在每个 $p\mid Q$ 上斜率为单位，$(L_0,Q)=1$，只有 h 会在系数上与 $q_0$ 有公因子。由 (4)–(5)，四项在外加任意小幂前的指数上界为
$$
 .986-(1.354-.019-\eta)/8,\quad
 .7395+1.811/8=.965875,\quad
 .7395+.6025/4,\quad
 (.986+.6125+.2313)/2 .
$$
于是部分求和后，合计所有 h 只损失 $A^{O(\eta)}$，再合计 m 个提升及 $O(A^{2.014})$ 个 a,b 对，得
$$
                  O_\epsilon(A^{2.014+.0003+.965875+\epsilon})
                      =O_\epsilon(A^{2.980175+\epsilon}).
$$
$Z_\gamma$ 只依赖 a,b 且一致有界。取 $\epsilon<.000075$，加上 §3 的剔除，再对 $\gamma$ 取平均即证 (3)。

## 6. 局部三元组为何等权

对 $p^e\parallel m,\ R=\mathbf Z/p^e$，记 $\mathcal O_R=\mathcal O\otimes R$。只考虑 $\alpha\bmod p^e$ 中满足 $p\nmid{\rm ct}(\alpha^\#)$ 的类。因 $p>3$，该代数为未分歧局部环的积。模 p 的乘法矩阵秩至少 2，故恰有如下两类。

**u 可逆。** $\alpha$ 可逆，在固定 u 上有
$$
                         H_p=\#\mathcal O_R^\times/\#R^\times
$$
种选择。这里单位范数满射，模 p 由有限域范数满射，逐步提升时迹映射满射（标量的迹为三倍）。当 $n=n_0+ut$ 中 t 遍历 R 时，n 也遍历 R，v 唯一。故每个允许三元组来自 $H_p$ 个 $\alpha$ 类，每类出现一次。

**$p\mid u$。** 模 p 恰好有一个一次分量为零。分解 $\mathcal O_R=R\times B'$，在该一次分量写 $\theta=(\theta_i,\theta')$，$\alpha=(d,b)$，$p\mid d,\ b\in(B')^\times$。给定三元组，由 $n\equiv-\theta_i\bmod p$ 唯一确定这个分量。令 $N'$ 为余下两维的范数。$N'(n+\theta')$ 是单位。给定任意 b，必有
$$
 d=u/N'b,\quad
 \zeta=v\,N'b/N'(n+\theta'),\qquad
 d\zeta=n+\theta_i.
$$
最后一个等式用 $uv=f(n)=(n+\theta_i)N'(n+\theta')$ 得到。对实际本原点，$(n+\theta)/\alpha$ 的第一分量随 t 加 $tN'b$，故恰遍历 R；取为 $\zeta$ 的唯一 t 就恢复指定的 n 和 v。另一个分量由 $(n+\theta')/b$ 定出。反之每个 b 均给出合法的局部类，共 $\#(B')^\times=H_p$ 种。这个论证没有除以 d，也适用于 $d=0$ 在 R 中成立。

因此 $\overline F_\alpha$ 只依赖于 $\alpha\bmod m$。上面两类的配方也给出对每个局部本原类的定义，即使暂时没有选定整体提升也能取平均。由 CRT，在所有局部本原类上的均匀平均恰为 F 在 $\mathcal V(m)$ 上的均匀平均。

## 7. 主项

设 $\mathcal P(m)$ 为上述局部本原三元组类（此处三元组指 $\alpha$ 三系数）。对 $U<u\le T\le V_0$ 先计未乘 $1/u$ 的和。在 §6 的局部本原类上，用 [全模数三次根 §10](agent_analytic/Cubic_Weyl.md) 的格点计数对 $(k,m)=1$ 作 Möbius 截断，取 $k\le A^{.1}$。记 $r(k)$ 为模 k 使伴随元全零的类数，平方自由 k 上 $r(k)\ll_\epsilon k^{1+\epsilon}$。每个合并类计数为区域体积除 $(mk)^3$，误差 $O((A/(mk))^2)$。故即使对至多 $m^3$ 个局部类和所有 k 取绝对值，格点误差仍为 $O_\epsilon(m A^{2+\epsilon})$。截尾因 $k^2\mid u$ 及每个 u 有 $O_\epsilon(A^\epsilon)$ 个规范生成元，至多 $O_\epsilon(A^{2.9+\epsilon})$，主项乘积尾亦如此。所得加权计数为
$$
 \mathcal V_\infty(T-U)
 \prod_{p\nmid m}(1-r(p)/p^3)
 \frac1{m^3}\sum_{\mathbf a\in\mathcal P(m)}\overline F_{\mathbf a}
    +O_\epsilon(A^{2.9+\epsilon}),
$$
其中 $\mathcal V_\infty$ 是规范区域 $0<N\alpha\le1$ 的体积。用
$\#\mathcal P(m)/m^3=\prod_{p\mid m}(1-r(p)/p^3)$
和 §6，系数恰为 $c_K$ 乘 F 的局部平均。按 $1/u$ 部分求和并乘 $X\widehat\psi(0)$，误差 $O_\epsilon(X A^{-.1+\epsilon})$，证完 (1)。

## 8. 对原题的直接后果

1. 对平方自由 m，若每个素因子均 $>3$ 且 $2\bmod3$，则 $v-u\bmod m$ 在 (1) 主项中严格均匀。事实上每个 $(u,v)$ 对应唯一 n。对一个指定差值类主项比例 $1/m$。对任意 $m$ 与 6 互素，
$$
 \#\mathcal V(m)=m^2\prod_{p\mid m}(1+(\rho(p)-1)/p),\quad
 \rho(p)=\#\{t\bmod p:t^3=-2\}.
$$
模 p 的数目是 $p(p-1)+p\rho(p)$，各点光滑，逐幂提升每步 $p^2$ 个。故在完整倍区间和固定正积分权时，(1) 对**单个**允许类也是渐近公式。

2. 在上述无平方因子、各素因子均为 $2\bmod3$ 的模数上还可用 $v-u d^4$ 代替 $v-u$，d 任意。对每个 u 模 p，v 仍自由。取 $P=A^{.00014}$，在 $(P,2P]$ 上取该素数群。只要 $d=X^{o(1)}$ 且 $X\le |n|\le2X$，$|v-u d^4|$ 为非零整数且至多为 X 的固定次幂。这里 $|v|\gg X^3/u\gg u d^4 X^{.9}$，从而差值不为零。两种符号分别处理，若 $\sigma(v-u d^4)$ 为平方，$\sigma\in\{1,-1\}$，则 $\sum_p\chi_p(\sigma(v-u d^4))$ 至少为素数个数减少一个常数。对非负光滑大权展开二次矩，不同素数的乘积小于 $A^{.0003}$，所以异素数项用 (1) 零主项，单项 $O(X A^{-.001})$。对角用 F 为 1 的情形。故平方条件下
$$
       \#(n,u)\ll X A^{-.00014}\log A .
$$
任意取 $X^{o(1)}$ 个这样的 d 仍有固定幂节省。计数对任意固定一族的一致亚幂上界成立。取 $d=1$ 及两种符号，结合 [过渡段证明 §2](Transition_Square_Sieve.md) 和其覆盖 $u\le X$ 的结论，得到整个较小因子
$$
 \min(|z|,|z+y^2|)\le X^{1+2/321}
$$
上的原式整点 $O(X^{1-10^{-8}})$ 上界。使用 (1) 时 $U=X,2X,4X,\ldots$ 至最后一段右端截断均可。

3. 这些同余计数在真实因子对上成立。没有证明平方符号在无限多素数上同时相容，也没有证明任何原方程解的无界下界。自然高度上的主范围 $u\asymp X^{3/2}$ 没有被该上界覆盖。
