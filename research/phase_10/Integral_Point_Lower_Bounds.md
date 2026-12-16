# 正贡献来自哪里，怎样才足以证明无穷性

本篇把实尺度、三次根的短区间、增长的同余条件和最后一次整数平方检验放在同一个有限恒等式中。以下没有无条件地证明 $A(N)\to\infty$。

## X.3 一个随尺度增长的正频率块

固定 $0<\theta<\lambda=(3-\sqrt3)/6$，再固定 $0<\eta<\lambda-\theta$。令 $N$ 为充分大的整数，
$$
 U=N(\log N)^\theta,\quad Y=(N^3/U)^{1/2},\quad
 T=\lfloor\eta\log\log N\rfloor,\quad Q={\rm lcm}(1,\ldots,T),\quad
 M=Q\lceil32Y^2/Q\rceil .
$$
由素数定理，$Q=(\log N)^{\eta+o(1)}$。取正因子候选集
$$
 {\cal B}=\{(x,d):N\le x<2N,\ U\le d<2U,\ (d,Q)=1,\ d\mid x^3-2\},
 \quad w=d+(x^3-2)/d .
$$
则 $Y^2/3\le w\le9Y^2$，因 $U=o(Y^2)$。设 $0\le y<4Y$ 取整数。令
$$
 C_N=\sum_{{\cal B},y}{\bf1}_{w=y^2},\qquad
 B_N=\frac Q M\sum_{{\cal B},y}{\bf1}_{w\equiv y^2\bmod Q}.
$$
**无条件结论**
$$
 |{\cal B}|=N(\log N)^{o(1)},\qquad
 B_N=(\log N)^{\theta/2+o(1)}\longrightarrow\infty .\tag{5}
$$
这里指数中的 $o(1)$ 是双侧对数阶，不表示等价常数。另有准确分解
$$
 C_N=B_N+\mathcal E_N,\quad
 \mathcal E_N=\frac1M\sum_{\substack{0\le h<M\\(M/Q)\nmid h}}
       \ \sum_{{\cal B},y}e\left(\frac{h(w-y^2)}M\right).
 \tag{6}
$$
$B_N$ 是总和中所有约分后分母整除 $Q$ 的频率合计，包括每一个不超过 $T$ 的分母。只有这些频率的**合计**被证明为正。这个子群未包含全部低实频。

### 根数均值与去掉小素数

记 $K=\mathbb Q(\sqrt[3]2)$，$a_K(m)$ 为范数 $m$ 的整理想数。由 IX.8，类数一，实正单位由 $\varepsilon=1+\sqrt[3]2+\sqrt[3]4$ 生成。每个非零整理想有唯一实嵌入 $r>0$ 的生成元使
$1\le r/(r|z|^2)^{1/3}<\varepsilon$，这里 $z$ 是其复嵌入。界 $r|z|^2\le V$ 得到三维固定有界区域按 $V^{1/3}$ 伸缩。截面满足 $r/\varepsilon^{3/2}<|z|\le r$，边界由锥面及截断的光滑曲面组成。原点单列。按固定整环格的基本胞铺砌，仅边界厚度为常数的邻域有误差，其体积 $O(1+V^{2/3})$（有限张有界 Lipschitz 曲面可铺 $O(V^{2/3})$ 个单位盒）。故
$$
 \sum_{m\le V}a_K(m)=c_K V+O(V^{2/3}),\quad V\ge1,\quad c_K>0.
$$
由 $X^3-2$ 的根和一次素理想对应，在 $p>3$ 处下列商的一次项相消。令
$$
 \sum_{(d,Q)=1}\rho(d)d^{-s}=\zeta_K(s)\sum_{j\ge1}b_Q(j)j^{-s}
$$
先在 $\Re s>1$ 定义。在 $p\nmid 6Q$ 处右端第二因子的局部级数为
$(1+\rho(p) t/(1-t))\prod_{\mathfrak p\mid p}(1-t^{f_{\mathfrak p}})$，$t=p^{-s}$，其中 $f_{\mathfrak p}$ 是剩余次数。高次系数一致有界。在 $p\mid Q$ 只留乘积，2、3 亦为有界的固定局部修正。故
$$
 \sum_j|b_Q(j)|j^{-2/3}\ll\prod_{p\mid Q}(1+p^{-2/3})^3\ll Q^3.
$$
卷积、截断主项的尾和及区间相减给
$$
 \sum_{\substack{U\le d<2U\\(d,Q)=1}}\rho(d)
 =c_* U\prod_{p\mid Q}\left(\sum_{j\ge0}\rho(p^j)/p^j\right)^{-1}
 +O(U^{2/3}Q^3),\qquad c_*>0 .
$$
常数为 $c_K$ 乘未删素数时收敛的正局部商，式中 $\rho(1)=1$。端点取整由 $\rho(d)\ll_\epsilon d^\epsilon$ 吸收。由 X.1 根数 Mertens 公式，主项 $\asymp U/\log T$。于是
$$
 D_0:=\sum_{U\le d<2U,(d,Q)=1}N\rho(d)/d\asymp N/\log T .
$$
对每个 $d$ 使用 X.2 式 (3) 的长度 $N$ 版本及 X.1，得到 $|{\cal B}|=D_0+O_\delta(U(\log U)^{-\delta})$，其中固定 $\theta+\eta<\delta<\lambda$。这里 $D_0$ 表主项总量，与 X.1 的 $D_d(q)$ 无关。

### 同一因子上的全部小模数

令 $W_d(s)=\#\{y\bmod Q:y^2\equiv d+(s^3-2)/d\bmod Q\}$，取整数 $s\bmod Q$。记 $\overline W_d$ 为模 $Q$ 平均。对 $p^j\parallel Q,\ p\ge5$ 计模 $p$ 解对。若 $d^2\not\equiv2\bmod p$，光滑椭圆曲线的仿射点数在 $p\pm2\sqrt p$ 内，全部非奇异。若 $d^2\equiv2$，三次单项式给 $p$ 点，去掉原点后 $p-1$ 点非奇异。因此模 $p^j$ 的点数至少 $(p-2\sqrt p)p^{j-1}$。为取得一致上界，即使奇异也可对 $s$ 固定时的平方根数作平均。更简单地，模 $p^j$ 的 $y$ 对每个右端至多 $2p^{\lfloor j/2\rfloor}$ 个（按赋值分零与非零）。对 $j=1$ 用上面的点数。对 $p=2$ 取 $s=1,y=0$ 模 2，$s$ 偏导为单位。对 $p=3$ 总可选择使右端为 1 的 $s$，取 $y=1$，因立方是置换。二者均有至少 $p^{j-1}$ 个提升，粗上界 $p^{2j}$ 足够。

CRT 得到一致双侧界 $\overline W_d=(\log N)^{o(1)}$。详细说，下界的对数损失为 $O(1+\sum_{p\le T}p^{-1/2})=O(\sqrt T)$。上界对 $j=1$ 同样处理，对 $j\ge2$ 用 $p\le\sqrt T,\ j\log p\le\log T$，损失至多 $O(\sqrt T\log T)$，均为 $o(\log\log N)$。对 (3) 逐类乘 $W_d(s)$，误差至多 $D_d(Q)Q\overline W_d$。从而
$$
 \sum_{\cal B} W_d(x)=\sum_d\frac{N\rho(d)}d\,\overline W_d
 + O\!\left(Q(\log N)^{o(1)}U(\log U)^{-\delta}\right)
 =N(\log N)^{o(1)} .
$$
主项求和保留原区间及互素条件，误差严格比其下界小一个对数幂。每个许可的 $y$ 类有 $4Y/Q+O(1)$ 项，乘 $Q/M$ 即证 (5)。无需不同整因子分配的独立性。

### 恰好缺少的一步

因 $|w-y^2|<M$，模 $M$ 检验精确等于整数相等。有限 Fourier 正交性及截取 $h\equiv0\bmod M/Q$ 给 (6)。余项为实数。每个真命中给 $z=-d$，另一个因子比 $d$ 大，$y>0$，故 $A(2N)-A(N-1)\ge4C_N$。若对无界的 $N$ 能证 $\mathcal E_N>-B_N$，即使没有固定比例的余量，便已足够。另一方面，若该盒无真命中，必有 $\mathcal E_N=-B_N$。不能仅凭 (5) 排除精确抵消。这个盒是充分构造目标，不能反推原题的无穷性必须在这些盒中发生。
