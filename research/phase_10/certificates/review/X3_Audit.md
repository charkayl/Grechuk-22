# Phase X 独立审稿 · X.3 增长模数与正的频率块

审稿对象为 [Integral_Point_Lower_Bounds.md](../../Integral_Point_Lower_Bounds.md) 的 X.3。使用同任务已审的 X.1、X.2，并检查 IX.8 中该数域的参数。

**结论。** X.3 的两个双侧对数阶、增长 $Q$ 下的平方同余计数、有限 Fourier 分解及真命中到整点的不等式均成立。本轮验证的正量是指定分母子群的频率合计。其余频率只验证了总和为实数，原文关于完整抵消的说明准确。未发现需要修正主张的漏洞。

## 量词与尺度

固定 $0<\theta<\lambda=(3-\sqrt3)/6$，固定 $0<\eta<\lambda-\theta$，$N$ 为充分大的整数。令 $L=\log\log N,\ T=\lfloor\eta L\rfloor,\ Q=\operatorname{lcm}(1,\ldots,T)$，其质因子恰是 $p\le T$。由 $\log Q=\psi(T)\sim T$，有 $Q=(\log N)^{\eta+o(1)}$。按原定义 $U=N(\log N)^\theta,\ Y^2=N^3/U=N^2/(\log N)^\theta$。所以 $U=o(Y^2),\ Q=o(Y)$，且 $M=32Y^2+O(Q)$ 是 $Q$ 的正整数倍。始终在 $N\le x<2N,\ U\le d<2U,\ (d,Q)=1,\ d\mid x^3-2$ 的盒内，平方根变量是整数 $0\le y<4Y$。这给
$$
 (N^3-2)/(2U)\le w=d+(x^3-2)/d\le 2U+8Y^2,
$$
故 $Y^2/3\le w\le9Y^2$ 对充分大 $N$ 一致成立。

## 根数均值及其一致性

数域输入 IX.8〔原档〕 给 $K=\mathbb Q(\sqrt[3]2)$ 类数一，正实单位群由 $\varepsilon=(\sqrt[3]2-1)^{-1}=1+\sqrt[3]2+\sqrt[3]4$ 生成。其类数论证可用 Minkowski 界 $<3$ 与唯一范数二理想 $(\sqrt[3]2)$ 核对。单位论证把假设 $1<e<\varepsilon$ 的单位用三次 Fourier 反演，约束三个整数系数各为 0 或 1；范数为 1 的两种系数组合正是端点 $1,\varepsilon$。

每个整理想有整生成元，可唯一在正实嵌入 $r>0$ 下归一化到 $1\le r/(r|z|^2)^{1/3}<\varepsilon$，其中 $z$ 为复嵌入。乘正单位保范数且按 $\varepsilon$ 缩放左式。对 $r|z|^2\le V$，闭包在 $\mathbb R\times\mathbb C$ 里满足 $r/\varepsilon^{3/2}\le |z|\le r,\ r\le\varepsilon V^{1/3}$。用两个锥面和远离原点的截断面可给固定区域边界有限个 Lipschitz 图。尺度 $V^{1/3}$ 下，常厚边界邻域覆盖 $O(1+V^{2/3})$ 个单位盒。固定整环格的基本胞覆盖内部，半开边界与原点只影响该误差。区域内部非空，故 $\sum_{m\le V}a_K(m)=c_K V+O(V^{2/3})$，$c_K>0$。

对 $p>3$，根数 $\rho(p^j)=\rho(p)$ 且 $\rho(p)$ 是一次素理想数。写
$$
 R_p(t)=1+\rho(p)t/(1-t),\qquad A_p(t)=\prod_{\mathfrak p\mid p}(1-t^{f_{\mathfrak p}}).
$$
未剔除的局部商 $R_p(t)A_p(t)$ 无一次项，每项系数绝对值有统一上界。因为 $\deg A_p\le3$、原根数系数至多 3，乘积每项只含固定个加项。对 $p\mid Q$ 局部改为 $A_p(t)$；这一有限局部积在绝对收敛范数中至多 $\prod_{p\mid Q}(1+p^{-2/3})^3\le Q^3$。2、3 不作为一般 p 使用，可统一吸收到绝对常数。于是 $\sum_{j}|b_Q(j)|j^{-2/3}\ll Q^3$。

把理想计数代入卷积后，误差至多 $O(V^{2/3}\sum_{j\le V}|b_Q(j)|j^{-2/3})$。主项扩成全和的尾端也受同一界控制，因为 $V/j\le(V/j)^{2/3}$ 对 $j>V$。未删素数时，各 $R_p(1/p)A_p(1/p)>0$，其积收敛到严格正数。剔除 $p\mid Q$ 仅使主项乘 $1/R_p(1/p)$，此处 $p=2,3$ 的 $R_p$ 取其实际局部根数列。根数 Mertens 给 $\prod_{p\le T}R_p(1/p)\asymp\log T$。两个累积和相减、端点以 $\rho(d)\ll_\epsilon d^\epsilon$ 处理，得
$$
 \sum_{\substack{U\le d<2U\\(d,Q)=1}}\rho(d)
 \asymp U/\log T
$$
及原文误差 $O(U^{2/3}Q^3)=o(U/\log T)$。乘 $N/d$ 后主项 $D_0\asymp N/\log T$。

对不指定同余类的 $|\mathcal B|$ 用 X.2 式 (3) 的 $q=1$、区间长度 $N$，且只保留 $(d,Q)=1$ 的 $d$。X.1 可放宽这层 $d$ 限制来上界绝对误差。故 $|\mathcal B|=D_0+O_\delta(U(\log U)^{-\delta})$，对固定 $\theta+\eta<\delta<\lambda$，误差相对 $D_0$ 节约一个对数幂。特别地 $|\mathcal B|\asymp N/\log T=N(\log N)^{o(1)}$。[X.1–X.2 审稿](X12_Audit.md)。

## 增长 $Q$ 的同余检验

对 $p^j\parallel Q$，令 $V_{d,p^j}$ 为 $(s,y)\bmod p^j$ 满足 $d y^2=s^3+d^2-2$ 的解对数。因为 $p\nmid d$，模 $Q$ 平均
$$
 \overline W_d=\prod_{p^j\parallel Q}\frac{V_{d,p^j}}{p^j}
$$
由 CRT 精确成立。这里的局部因子针对同一整数 $d$。

- $p\ge5$，若 $d^2\not\equiv2\bmod p$，缩放后为光滑 Mordell 曲线，模 $p$ 仿射解数在 $p\pm2\sqrt p$ 内，且都光滑。若 $d^2\equiv2\bmod p$，二次特征和 $\sum_s\chi(d^{-1}s^3)=0$，有 $p$ 个解，唯一奇异点为 $(0,0)$。所以不论奇异与否，至少 $p-2\sqrt p$ 个光滑解。每个光滑解从模 $p^e$ 到模 $p^{e+1}$ 有恰 $p$ 个提升，因为两个提升位给一个至少有一个单位系数的线性方程。于是 $V_{d,p^j}/p^j\ge1-2/\sqrt p>0$。在 $j=1$ 上界是 $1+2/\sqrt p$。在 $j\ge2$ 上界可用 $2p^{\lfloor j/2\rfloor}$ 控制每个 $s$ 的平方根数：右端为零时要求 $p^{\lceil j/2\rceil}\mid y$，非零时只有偶赋值 $2a$ 可开方，且化到单位后至多两根，每根再带 $p^a$ 个提升。[Hasse 定理](https://math.mit.edu/classes/18.783/2019/LectureNotes8.pdf)。
- $p=2$，奇数 $d$ 时 $(s,y)=(1,0)$ 是模 2 的光滑解，关于 $s$ 的导数为单位。$p=3$，立方是模 3 的置换，故可挑 $s$ 使右端除以 $d$ 后为 1，取 $y=1$，关于 $y$ 的导数为单位。两素数各给 $V_{d,p^j}/p^j\ge1/p$，上界 $p^j$ 已足够。
- 对这些局部因子取对数。下界总损失 $O(1+\sum_{p\le T}p^{-1/2})=O(\sqrt T)$。上界中 $j\ge2$ 的素数不超过 $\sqrt T$，且 $j\log p\le\log T$，所以总损失 $O(\sqrt T\log T)$。两界一致于允许的 $d$，且 $T\asymp L$，故 $\overline W_d=(\log N)^{o(1)}$ 是双侧估计。

对每个 $d$ 将 X.2 式 (3) 的 $q=Q$ 得到的类计数逐类乘非负 $W_d(s)$。主项为 $N\rho(d)\overline W_d/d$，误差至多
$$
 O\!\left(D_d(Q)\sum_{s\bmod Q}W_d(s)\right)
 =O\!\left(D_d(Q)Q\overline W_d\right).
$$
关键是取 $Q$ 固定（虽随 $N$ 增长）再在 $d$ 上用 X.1，其常数一致于 $Q$。加总误差为 $O(N(\log N)^{\theta+\eta-\delta+o(1)})$，严格小于主项的 $N(\log N)^{o(1)}$ 下界。因每个许可 $y$ 类在半开区间内占 $4Y/Q+O(1)$ 个整数，
$$
 B_N=\frac{4Y}{M}\big(1+O(Q/Y)\big)\sum_{(x,d)\in\mathcal B}W_d(x)
 =(\log N)^{\theta/2+o(1)}\longrightarrow\infty .
$$
这里的相对误差写法合法，因为原始绝对误差至多常数乘 $\sum W_d(x)$，而 $Q/Y\to0$。

## 有限频率恒等式和真命中

所有候选满足 $|w-y^2|<16Y^2<M$，所以模 $M$ 相等当且仅当整数相等。对每个整数 $m=w-y^2$，
$$
 \frac1M\sum_{h=0}^{M-1} e(hm/M)=\mathbf1_{m=0},\qquad
 \frac1M\sum_{\substack{0\le h<M\\M/Q\mid h}}e(hm/M)
 =\frac Q M\mathbf1_{Q\mid m}.
$$
第二式来自写 $h=(M/Q)j,\ 0\le j<Q$。条件 $M/Q\mid h$ 也等价于 $h/M$ 约分后的分母整除 $Q$。因此这部分包含分母不超过 $T$ 的所有频率，同时还包括整除 $Q$ 的较大分母。余频集合在共轭 $h\mapsto-h\bmod M$ 下封闭，所以 $\mathcal E_N$ 实。该恒等式只给 $C_N=B_N+\mathcal E_N$，无余频节约。尤其若某盒没有命中，则精确地 $\mathcal E_N=-B_N$；不能由 $B_N\to\infty$ 排除。

真命中时 $y>0$，且 $v=(x^3-2)/d>d$ 对足够大 $N$ 一致成立，因为 $(N^3-2)/(4U^2)\to\infty$。较小因子 $d$ 与正根 $y$ 是每个解轨道的唯一代表。$z=-d,-v$ 两种有序方向各配 $y,-y$，给四个互异整点。不同真命中不会重复这四点，所以 $A(2N)-A(N-1)\ge4C_N$。若能在无界的一组 $N$ 上证明 $\mathcal E_N>-B_N$，就会有任意大的 $x$；本轮没有采用任何假设来控制该余频和。
