# X.20–21 · 覆盖所有整点的三阶类加权界

不要求任何互素性、主理想条件、固定素因子支撑或同源前驱。定义 $B(y)$ 为原方程在该整数 $y$ 上的全部有序整数对 $(x,z)$ 数量，不限 $x$。令
$$
 \Delta=y^4+8=f^2D_K,\qquad K=\mathbb Q(\sqrt\Delta),\qquad
 h_3(y)=|\mathrm{Cl}(\mathcal O_K)[3]|.
$$
此处用极大序的普通类群。若 $\Delta$ 为平方则另设 $B(y)/h_3(y)=B(y)$，即 $h_3(y)=1$。这种例外只有 $y=\pm1$，因为 $(\sqrt\Delta-y^2)(\sqrt\Delta+y^2)=8$。在非例外情形 $f$ 为正奇整数。若 $y$ 偶，则 $\Delta=8(2(y/2)^4+1)$ 的二进阶为 3，域判别式的二进阶也为 3；$y$ 奇时 $\Delta\equiv1\bmod4$。以下使用 $\tau$ 为正约数个数。

## 二元三次型辅助引理

整二元三次型 $F(U,V)$ 判别式非零，$d>0$。则 $F(U,V)=d$ 的有序整数解数至多
$$
 10\,\tau(d)\,3^{\omega(d)}.                                     \tag{21}
$$
先去掉两坐标的正公因子 $g$，共有至多 $\tau(d)$ 种 $g^3\mid d$。再将型与右端同除型的内容（不整除则无解）。故只须估计本原型、右端 $m\mid d$、本原向量。以下给出从一般右端到右端 1 的格论证。

对 $p^e\parallel m$，在 $\overline{\mathbb Q}_p$ 中将型分为单位乘三个线性式 $L_1,L_2,L_3$，各系数整且至少一个单位。常数是单位由 Gauss 范数相乘。对每个本原解 $v$ 选一个赋值最大的 $L_i(v)$，固定规则处理并列。对同一标签 $i$，若此组非空，取使该最大值最小的本原解 $v_0$，记该赋值 $\lambda$。这是可能的，因为线性式系数在某固定有限扩张内，赋值离散，且最大值不超过 $e$。格
$$
 \Lambda_{pi}=\{v\in\mathbb Z_p^2:v_p(L_i(v))\ge\lambda\}
$$
含这一组全部解，也含 $p^e\mathbb Z_p^2$。取 $v_0,v_1$ 为 $\mathbb Z_p$ 基，则 $\lambda>0$ 意味 $L_i(v_1)$ 为单位。于是 $v=a v_0+b v_1\in\Lambda_{pi}$ 必有 $v_p(b)\ge\lambda$。每个 $L_j(v)$ 的赋值至少 $v_p(L_j(v_0))$，因为该值不超过 $\lambda$。这是对格内所有向量的界，故任何格基代入后的三次型每个系数都被 $p^e$ 整除（各线性式的两个系数均满足上述下界，相加为 $e$）。

每个 $p\mid m$ 选一标签，所有格条件在 $\mathbb Z^2$ 上的交含 $m\mathbb Z^2$，故取整基给非奇异矩阵 $M$。每个本原解在至少一个这样的格中，$F(Mv)/m$ 是整二元三次型，判别式非零。由 [Bennett，定理 1.4](https://personal.math.ubc.ca/~bennett/B-Cubic.pdf#page=2)，表示 1 的整数对至多十，亦含可约型。共有至多 $3^{\omega(m)}$ 个标签组合，证明 (21)。这一格选择是数学上界，不是声称已有效找出所有标签。

## X.20 固定纤维的全高度界

非例外时
$$
 B(y)\le 30\,h_3(y)\,\tau(f)\,9^{\omega(f)}.                    \tag{22}
$$
置 $k=2z+y^2$，
$\alpha=(k+f\sqrt{D_K})/2\in\mathcal O_K$，其范数为 $-x^3$。整性由 $k$ 与 $\Delta$ 的奇偶和二次整数基给出。这里 $x\ne0$，因 $x=0$ 会迫使 $\Delta$ 为平方。写
$$
 (\alpha)=\mathfrak a\mathfrak b^3,
$$
各素理想在 $\mathfrak a$ 中的指数为其原赋值模三的最小非负代表。惰性素数和分歧素数处只可能是零，因为剩余次数是 2 或 1，范数为立方的绝对值。分裂素数两指数若不全零，只有 $(1,2),(2,1)$，而且两素理想都除 $(\alpha)$，从而 $p\mid\alpha-\bar\alpha$ 于极大序。该处 $p\nmid D_K$，故 $p\mid f$。所以 $\mathfrak a$ 至多 $3^{\omega(f)}$ 种。

固定 $\mathfrak a$ 后，$[\mathfrak b]^3=[\mathfrak a]^{-1}$ 至多有 $h_3(y)$ 种普通类。固定一类，取代表整理想 $I$，令 $\mathfrak a I^3=(\theta)$。则 $\mathfrak b=\gamma I,\ \gamma\in I^{-1}$，且 $\alpha=\eta\theta\gamma^3$ 其中 $\eta$ 是单位。由实二次数域单位定理，模立方仅三种；其余吸收入 $\gamma$。选 $I^{-1}$ 的整数基 $u,v$，令 $L=uX+vY$。必要条件为
$$
 F(X,Y)=\frac{\eta\theta L^3-\overline{\eta\theta}\bar L^3}{\sqrt{D_K}}=f.
$$
这是整二元三次型，因为 $\theta(I^{-1})^3=\mathfrak a$ 整，对每个整数环元素 $b$，$(b-\bar b)/\sqrt{D_K}\in\mathbb Z$。两个几何线性式 $L,\bar L$ 独立（否则 $u/v$ 为有理数），三次差有三个不同因子，故判别式非零。应用 (21)，每个参数对至多决定一个 $\alpha$，再由 $-x^3=N\alpha,\ k=\mathrm{Tr}\alpha$ 恢复原坐标，得 (22)。当 $y=\pm1$ 时用 $k^2=9-4x^3$ 的光滑仿射亏格一曲线，Siegel 给有限个，可计入以下隐常数。

**同一证明的有序类版本。** X.17 的非极大序上固定 $D$ 及一个可逆有序三阶类，参考理想 $I_0^3=(\theta)$。同样用 $I_0^{-1}$ 和单位模立方三种选择，但分母改为 $2\sqrt D$，右端为 1。因此固定此类只有至多 30 个不同 $x$。这一点由 Sol 独立给出同类推导；不把共轭类合并成一类。

## X.21 无条件的加权各阶矩与全局推论

对任意固定实 $r\ge1$，
$$
 \sum_{|y|\le H}\left(\frac{B(y)}{h_3(y)}\right)^r\ll_r H\quad(H\ge2).       \tag{23}
$$
证 (22) 中的损失被 $\tau(f)^{5}$ 控制（$9^{\omega(f)}\le\tau(f)^4$）。给定 $s=5r$，对 $f\ll H^2$ 可取充分大 $H$ 使 $f\le H^{9/4}$。将 $f$ 含重数地拆为大于 $H^{1/4}$ 的素数及其余素数。前者不超过九个，贡献有界。其余依次装入乘积至多 $H^{1/2}$ 的块，若再加入将超限则开新块。除最后一块外每个乘积大于 $H^{1/4}$，至多十块。由 $\tau(ab)\le\tau(a)\tau(b)$，
$$
 \tau(f)^s\ll_s\sum_{\substack{d\mid f\\d\le H^{1/2}}}\tau(d)^{10s}.
$$
这些奇 $d$ 满足 $d^2\mid y^4+8$。奇素数上至多四根且都单，计数至多 $4^{\omega(d)}(1+2H/d^2)\ll4^{\omega(d)} H/d^2$。由于 $\sum 4^{\omega(d)}\tau(d)^{10s}/d^2<\infty$，交换求和得 (23)。没有假设四次多项式取平方自由值的密度。

取 $\lambda_0=(3-\sqrt3)/6$，利用 14X.2 的小因子筛，**无条件地**
$$
 \sum_{\substack{(x,y,z)\text{ 为原方程整点}\\ |x|\le N}}\frac1{h_3(y)}
 \ll_\epsilon N(\log N)^{-\lambda_0/5+\epsilon}.                  \tag{24}
$$
因为权重至多 1，在 $\min(|u|,|v|)\le N(\log N)^{2\lambda_0/5}$ 上用 14X.2；其余 $|y|\ll N/(\log N)^{\lambda_0/5}$，用 (23) 的一次矩。进一步，对于 $0\le\gamma<\lambda_0/2$，只计 $h_3(y)\le(\log N)^\gamma$ 的整点时，选阈值指数 $\theta=2(\lambda_0+3\gamma)/5$，得**不加权**上界
$$
 \ll_\epsilon N(\log N)^{-(\lambda_0-2\gamma)/5+\epsilon}.
$$
故若 $A(N)$ 或 $M(N)$ 沿无界序列至少为 $cN,\ c>0$，则这批点除去 $o(N)$ 个外，纤维域必须有超过该阈值的三阶扭子群。IX.5 的固定阶 Hölder 论证也把任一这样的不加权节省传给限制后的全部固定阶矩。

**可检验的缺口。** 若存在某固定 $\delta>0$ 使
$\sum_{|y|\le H}h_3(y)^{1+\delta}\ll H$，则由 Hölder 和 (23) 得 $\sum B(y)\ll H$，继而复用 14X.5 的分段证明，在大因子一段直接用这里的 $\sum B(y)\ll H$，小因子一段仍用 14X.2。这不要求证明 14X.5 所记整条椭圆曲线的均值假设 (H)。于是得到全体 $M(N)\le A(N)\ll_\epsilon N(\log N)^{-\lambda_0/5+\epsilon}$。这是充分条件，不是已知结论。对所有二次域按判别式排序的均值不能直接替换为 $y^4+8$ 的稀疏子族。即使能去掉权重，得到的也仍然是计数上界。
