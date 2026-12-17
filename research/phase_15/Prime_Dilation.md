# 真实因子上的素平方缩放与短分母检验

## 一、结论

取 [XIV 真实盒](../phase_14/Divisor_Square_Arcs.md) 的 $\mathcal C,X,U,Y,t,r,s$，固定 $0<\lambda<2/321$。固定非零非负 $\omega\in C_c^\infty((1,2)^2)$。令
$$
 \delta=\min(10^{-6},\lambda/8),\quad L=X^\delta,\quad
 \mathcal P=\{L<p\le L^2:p\equiv2\bmod3,\ p\text{ 素}\},\quad
 J=\int\frac{\omega(t,r)}{2\sqrt{t^3/r}}\frac{dt\,dr}{r}>0 .
$$
本页 $J$ 是实积分。用 [核恒等式](Analytic_Review.md) §3 的 $a_q,G$，记
$b_q(h)=a_q(4h)=\sum_{d\mid q}\mu(q/d)\#\{y\bmod d:y^2\equiv h\bmod d\}$。
此式对所有 d 成立，因为根 w 必偶，写作 $2y\bmod 2d$。
设
$$
 V(P)=\omega(t,r)\frac{Y}{2\sqrt{s}},\qquad
 C_p(q)=\sum_{\substack{P\in\mathcal C\\ p^2\mid s}} V(P)
     b_q(s/p^2)G\!\left(\frac{pq}{2\sqrt s}\right),\qquad
 E_p=\sum_{L<q\le (Y/p)\log X} C_p(q).
$$

**定理。** 设 $\mathfrak S>0$ 为原 z 格按分母顺序的奇异级数。一致对每个 $p\in\mathcal P$，有
$$
 \begin{split}
 \#\{P\in\mathcal C:p^2\mid s\}&\asymp X/p^2,\\
 \sum_{q\le L} C_p(q)&=\frac X{p^2}\left(\mathfrak S J+O(L^{-1/4})\right),\\
 \sum_{\substack{P\in\mathcal C\\s=y^2,\ y>0,\ p\mid y}}\omega(t,r)
 &=\frac X{pY}\left(\mathfrak S J+\frac{p^2}X E_p+O(L^{-1/4})\right).
 \end{split}                                                       \tag{1}
$$
因而对第三行按 p 求和，主项为
$(\tfrac12\log2+o(1))\mathfrak S J X/Y$，无幂次损失。左边每一真点至多重复 $O_\lambda(1)$ 次，有些点会漏掉。本页仅寻求子族下界。各 p 的实际 q 长至多 $Y X^{-\delta}\log X$，节省固定幂。模 $p^2$ 的条件不可免去。特别不能把此结论读成只需原 s 的模数不超过此界。

**待证的单侧目标。** 只须沿无界 X 有
$$
 \limsup_{X\to\infty}\ \max_{p\in\mathcal P}\frac{p^2}X E_p>-\mathfrak S J . \tag{2}
$$
即使最大值只在一枚 p 上达到，也给 $\gg_{\omega,\lambda} X^{\lambda/2-2\delta}$ 个不同因子对的子列下界，固定 $\lambda$ 无理时可用 [增长斜率](Irrational_Slope.md)。式 (2) 是门槛，还没有建立。下文把需要的单侧改进分解到算术相关和上。

## 二、证明

当 $p>3,\ p\equiv2\bmod3$，立方在模 p 上是置换，故 $uv=n^3+2$ 有 $p^2$ 个解。指定 $s=0$ 有 p 个解。在每个这样的解上，$uv-n^3-2,\ v-u$ 的梯度独立，因为退化将要求 $n=0,\ v=-u$，结合 $s=0$ 违背原同余。每次升一阶前一个方程有 $p^2$ 种提升，两个方程同时提升有 p 种。故 $\Pr(p^2\mid s)=p^{-2}$ 恰好成立。由 XIV §2 (5) 在模 $p^2$ 上用 [Prime_Root_Balance §2](Prime_Root_Balance.md) 的内截断，边带 $O((1+X A^{-.00005})X^{.000001})=o(X/p^2)$，这里 $A=U^{1/3}$。得第一行。

若 $q\le L$，则 $p\nmid q$，故在 $p^2\mid s$ 上 $b_q(s/p^2)=b_q(s)$，根乘 p 是双射。用 CRT 后 $p^2 q\le L^5\le A^{.00022}$。历史 §4 的 $B(q)$ 正是 $b_q(s)$ 的期望，因先对全部根计数再作 Möbius 反演。实权 V 的固定阶导数一致有界，且其积分为 $J+O(X^{-1+2\lambda})$，因为 $s/Y^2=t^3/r+2/(rX^3)-rX^{-1+2\lambda}$。G 在这些分母上一致为 $1+O_H(X^{-H})$，任意 H 有效。用 $|b_q|\ll_\epsilon q^{1/2+\epsilon}$ 归一化，得
$$
 C_p(q)=c_K X(J+O(X^{-1+2\lambda})) B(q)/p^2
               +O_\epsilon(X A^{-.001}q^{1/2+\epsilon}).
$$
按自然顺序求和，历史 (8) 给 $c_K\sum_{q\le L}B(q)=\mathfrak S+O(L^{-1/4})$。误差除以 $X/p^2$ 至多 $O_\epsilon(A^{-.001}L^{11/2+\epsilon})$，有余量。

对 $4s/p^2$ 使用精确核 (2)，乘 $\omega$，再求和得第三行，其上端以后的项由 G 高斯衰减及上述点值界压至任意负幂。由固定模 3 的素数定理和部分求和，$\sum_{\mathcal P}1/p\to(\log2)/2$。而 $0< y\le3Y$ 至多有 $\log(3Y)/\log L$ 个此类素因子。证毕。

## 三、小分母外的放大权

令 $R=L^{1/2}$，$\mathcal R=\{\ell\in(R,2R]:\ell\equiv2\bmod3,\ \ell\text{ 素}\}$，$D_0=\#\mathcal R\asymp R/\log R$。在 $p^2\mid s$ 上置
$$
 F_P=\frac1{D_0}\sum_{\ell\in\mathcal R}\left(\frac{s}{\ell}\right).
$$
每个平方上 $1-O_\lambda(1/D_0)\le F_P\le1$，因不同 $\ell\mid s$ 仅有有界个。把 $C_p(q),E_p$ 中 V 同时换成 $V F_P$ 得 $C_p^F(q),E_p^F$。

**定理。** 一致对上述 p，
$$
\begin{aligned}
 \sum_{q\le R} C_p^F(q)&=O(Xp^{-2}X^{-.0002}),\\
 \sum_{R<q\le L} C_p^F(q)&=\frac{X}{p^2}\left(\mathfrak S J+O(L^{-1/8})\right),\\
 \sum_{p^2\mid s} V(P) F_P^2
 &=\frac{X}{p^2}\frac{c_K J+o(1)}{D_0}.                            \tag{3}
\end{aligned}
$$
第二行主项只来自 $q$ 有一个被选择的 $\ell$ 作一次因子。低频平均权为零的同时，全部被 p 选中的真点保留 $1-o(1)$ 的权重。式 (2) 中可用 $E_p^F$ 代替 $E_p$，原左端换成乘 $F_P$ 的命中和。此和非负且不超过原左端。

**证明。** 对模 $\ell$ 的乘积解，任意 u,v 唯一给 n，故 s 均匀，特征平均为零、平方平均为 $1-1/\ell$。不同素位由 CRT 独立，给 (3) 末行，模数至多 $4p^2R^2$，误差 $O(XA^{-.001})$ 足够。对前两行按每一 $\ell$ 应用 XIV (5)，模数至多 $2p^2 R L$，小于 $A^{.00022}$，总归一化误差 $\ll p^2 A^{-.001}L^{3/2+\epsilon}\ll X^{-.0002}$。若 $\ell\nmid q$ 则期望为零。若 $\ell^2\mid q$ 则 $q>L$。其余 $q=\ell d\le L,\ (\ell,d)=1$，对应期望为 $p^{-2}(1-1/\ell) B(d)$，因为 $b_\ell(s)=(s/\ell)$。于是每一 $\ell$ 都给
$$
 c_K(1-1/\ell)\sum_{d\le L/\ell} B(d)
      =\mathfrak S+O(L^{-1/8}).
$$
没有交换无穷和。按 (1) 的相同核公式即得结论。

**条件性二阶检验。** 分 $L<q\le(Y/p)\log X$ 为从 L 开始的二进段 I，末段可截短。写
$T_{Pq}=V(P)F_P b_q(s/p^2)G(pq/(2\sqrt s))$，只取 $p^2\mid s$。若沿无界 X 有
$$
 \frac1{\#\mathcal P}\sum_{p\in\mathcal P}\frac{p^4}{X^2}
       \sum_I\ \sum_{(P,q)\ne(P',q')\atop q,q'\in I}
                   T_{Pq}T_{P'q'}\ \le\ o(1/\log X),               \tag{4}
$$
则有无穷多个不同真点。此处右边表示单侧上界。每个段只使用该段信息，不能把全部 q 先合为平方判别式来验证 (4)。

事实上完全相同指标的项可无条件去掉。对任意 $h\asymp (Y/p)^2,\ Q\ge1$ 有
$$
                 \sum_{q\le Q}|b_q(h)|^2\ll_\epsilon Q (Qh)^\epsilon .       \tag{5}
$$
设 $d=\prod_{\ell^a\parallel q}\ell^{\min(\lfloor a/2\rfloor,\lfloor v_\ell(h)/2\rfloor)}$。
模 $\ell^a$ 根数至多 $4\ell^{v_\ell(d)}$，因为公平方除去后，单位有至多四个根，奇赋值低于 a 时无根，赋值至少 a 时根数为 $\ell^{\lfloor a/2\rfloor}$。同一上界也适用于低一层。乘性给 $|b_q(h)|\le 8^{\omega(q)}d$，而 $d^2\mid(q,h)$，故把 $d^2$ 上界为 $\sum_{j^2\mid(q,h)}j^2$，交换求和即得 (5)，含偶模数。

由 $V^2\ll V$、G 有界和 (3)、(5)，各 p 的归一化对角总和
$$
 \frac{p^4}{X^2}\sum_{P,q}T_{Pq}^2
     \ll_\epsilon X^\epsilon\frac{pY}{XD_0}
     \ll_\epsilon X^{-\lambda/2+3\delta/2+2\epsilon}.
$$
指数有严格负余量。加回 (4)，按段用 Cauchy 不等式，得到 $p^2 E_p^F/X$ 关于 p 的均方为 $o(1)$，即有 (2) 的加强。反向若没有真点，(3) 强制每个 p 的总误差归一后趋于 $-\mathfrak S J$。于是 (4) 左边至少为 $c/\log X$，某固定 $c>0$。这同样适用于只在本区域无点的情形。没有建立 (4)。原 XIV 的删除反例只允许小模数，它仍能复制 (3) 的主项，不能据此推出 (4)。

## 四、换回原变量的精确代价

对所有奇素数 p、正整数 q 有
$$
 p\,\mathbf1_{p^2\mid s} b_q(s/p^2)
  =b_{p^2 q}(s)+\mathbf1_{p\mid s,\ p\nmid q} b_q(s).               \tag{6}
$$
左边在 $p^2\nmid s$ 时按零理解。模 $p^2$ 的根数减模 p 的根数在 $p\nmid s$ 时为零，在 $p\mid s$ 时为 $p\mathbf1_{p^2\mid s}-1$。对更高层，若 $p^2\nmid s$，差恒零。若 $p^2\mid s$，根数在 $p^{j+2}$ 上等于 p 乘除去平方后在 $p^j$ 上的根数。再由乘性即得 (6)。在 (3) 的低模主项中，$b_{p^2q}$ 这支局部平均为零。对大 q 没有证明该支可忽略。式 (6) 在顶部产生 $p^2q\asymp pY$ 的算术模数，放大权还涉及 $\ell$。因此本页只节省除平方后的分母长度且减小对角上界，不能宣布总体指数缺口已减小。

## 五、二阶检验低端的无条件抵消

由 blind 反查时提出，主稿作者复算。设 $L\le M\le X^{.00006}$。则一致有
$$
 \frac{p^2}X\sum_{q\le M} C_p^F(q)
 =\frac{c_KJ}{D_0}\sum_{\ell\in\mathcal R}(1-1/\ell)
                 \sum_{d\le M/\ell}B(d)+O(X^{-.0002}).             \tag{7}
$$
这里 $p\mid q$ 时用模 $p^{a+2}$，其中 $a=v_p(q)$。给定模 p 的 $s=0$ 点，由 §2 梯度条件，逐级指定 s 的每个新数位，均有 p 种提升。因此在 $p^2\mid s$ 下 $s/p^2\bmod p^a$ 均匀，模 $p^j$ 的根数均值一，故 $b_{p^a}$ 均值零。又 $B(p^a)=0$。若 $\ell^2\mid q$，则 $(s/\ell)b_{\ell^e}(s/p^2)$ 对 $e\ge2$ 点态零，因为单位根平滑提升，非单位特征为零。此项对应 $B(d)=0$，因 $B(\ell)=0$ 且所有更高次系数为零。余下情况如 (3)。模数至多 $2p^2 R M\le 2X^{.0000645}$，误差归一后 $O_\epsilon(A^{-.001}p^2 M^{3/2+\epsilon})$ 够用。

故每个完整段 $(M,2M]$ 终点不超过 $X^{.00006}$ 时，归一化段和为 $O((R/M)^{1/4})$，按 (7) 两端相减，常数项精确抵消。先作段内有符号加总，再对段取绝对值，由几何级数和对角界，这些段对 (4) 左边的总贡献为
$O_\epsilon(L^{-1/4}+X^{-\lambda/2+3\delta/2+2\epsilon})$。这是 (4) 的局部结论，高端仍缺。

## 六、删除检验的量词

对 XIV 中删点后加权样本，只要删去原定近平方集且权仍 $1+O(A^{-.00015})$，上述低端 (7) 的**全段累积**误差需要重新核算，不能把 (5) 的有界测试误差直接移植。仅就 (3) 和至 L 的主项，直接由删点数 $O(XA^{-.000604})$、补权幅度及逐项模界，扰动至多 $O_\epsilon(p^2 L^{3/2+\epsilon} A^{-.00015})=o(1)$（按 $p^2/X$ 归一）。故删后若重复 (4)，不可能有该小量上界。该检验不依赖整数权，保留真实乘积分解。只有低端和同指标项已有独立估计。
