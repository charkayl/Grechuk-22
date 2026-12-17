# 原始硬盒中的整数相位检验与小判别式余区

## 一、结论

设 $D=y^4-4x^3+8,\ H(x,y)=\max(|x|^{1/4},|y|^{1/3})$。取任意固定 $0<\sigma<1/6$，令
$$
 \gamma=\sigma/100,\qquad P=L=T^\gamma,\qquad B_0=T^{2+\sigma}.
$$
用原始带号硬壳 $T<H(x,y)\le 2T$，T 为充分大的实数。对 $B=2^k B_0,\ k\ge0$ 切取
$$
        \mathcal D_B=\{(x,y)\text{ 在壳内}:B^2\le D<4 B^2\}.
$$
只需 $B\le 200T^6$，共 $O(\log T)$ 段。取 $Q_B=B^2/L$，$P<p\le2P,\ p\equiv2\bmod3$ 的任意素数，$p\nmid b$。对满足 $W\in C_c^\infty((1,2)),\ \int W=1$ 的固定实权，记
$$
 \begin{split}
 R_p&=\sum_B\frac{p^2}{Q_B}\sum_{(x,y)\in\mathcal D_B}
      \sum_{n\ge1}\lambda_n(D)
   \left[W(n/Q_B)\mathbf1_{p\mid n}\cos(2\pi bn/p^2)-W(p^2n/Q_B)\right],\\
 S&=\#\{(x,y)\text{ 在壳内}:D=w^2,\ w\ge B_0\},\\
 S_p&=\#\{(x,y)\text{ 在壳内}:D=w^2,\ w\ge B_0,\ p\mid w\}.
 \end{split}                                                       \tag{1}
$$
$w$ 只取正根。定义 R 时只用原多项式值、大小截断和 [合并模根系数](Analytic_Review.md)，没有读入整数解清单。p 只作用于 n 的相位，其量级与原格 $T^4$ 素弧不同。

**无条件定理。** 一致于上述 p,b，
$$
                     R_p=pS_p-S+O_{\sigma,W}(T^{-\sigma/2}).       \tag{2}
$$
特别，在大 T 上，$S>0$ 当且仅当至少一枚这样的 p 有 $|R_p|>1/2$。正向中除了 $O_\sigma(1)$ 个 p，其他都超过 $1/2$。只要前者在任意无界序列上发生，原题即有无穷多解。此处没有假设解数有固定幂次增长。对这些 R 仍没有独立的非零下界。

令 $E(T)=\#\{T<H(x,y)\le2T:0<D<B_0^2,\ D\text{ 为平方}\}$。无条件有
$$
              N(2T)-N(T)=S+E(T),\qquad E(T)\ll_{\sigma,\epsilon} T^{2+\sigma/3+\epsilon}.
                                                                    \tag{3}
$$
这里使用 [五列行列式](Near_Cusp.md) 的式 (1)，得到的只是全部小判别式候选的上界，绝不能作为真点稀少到可忽略的证明。若另假设整数 abc 猜想，则充分大 T 有 $E(T)=0$。本稿不使用 abc 来证明 (1)–(3)。这给出两个独立的未决问题，即 (2) 的非零性和无条件排除或利用小判别式余区。

## 二、硬边界上的完全剩余类

对 $B_0\le B\le200T^6$，取子区间 $I\subset[B^2,4B^2]$，指定端点的开闭。令 $\Omega_I$ 为同一个壳及 $D\in I$ 的实区域。对 $m\le T^{1/10}$ 和每个模 m 的二元类 $(a,c)$，有
$$
 \#\{(x,y)\in\Omega_I\cap\mathbb Z^2:(x,y)\equiv(a,c)\bmod m\}
   =\frac{{\rm area}(\Omega_I)}{m^2}
      +\begin{cases}
          O(T^{7/3}),&B\le T^{4+1/5},\\
          O(T^4),&B>T^{4+1/5}.
       \end{cases}                                                 \tag{4}
$$
第一行也适用于 $0<D<B_0^2$。只用经典的一维 Erdős–Turán 区间差异不等式和 van der Corput 二阶导数估计，具体用法如下。

大 B 采用逐行取整。将壳分成有界个坐标矩形，再按 y 的正负号切开。每个 y 上的 x 区间由常数和两条 $((y^4+8-s)/4)^{1/3}$ 的实立方根图形截成，端点单调，长度的总变差 $O(T^4)$。逐行取整费用 $O(1+T^3/m)$，对长度函数以步长 m 求和再除 m 的面积误差 $O(T^4/m)$。这包含空区及边界重合的误差。

小 B 时只需看 $|y|>T^3,\ |y|\le8T^3$。因为若 $|y|\le T^3$ 而在壳内，$|x|>T^4$ 使 D 为负或至少 $4T^{12}$，不可能。下文只写正 y，负 y 取相反的剩余类。此时两条图形
$f_s(y)=((y^4+8-s)/4)^{1/3}$ 均在 $0<x<16T^4$，因 $8^{4/3}/4^{1/3}<16$。且对 $0\le s\le 4T^{8.4}$，一致有
$$
 f_s''(y)\asymp T^{-2},\quad
 |f_s-f_{s'}|\ll T^{.4},\quad |f_s'-f_{s'}'|\ll T^{.4-3}.
$$
直接在 $y/T^3\in[1,8]$ 上微分可证，极限形 $4^{-1/3}(y/T^3)^{4/3}$ 的二阶导数严格正。长度函数的总变差与上确界都 $O(T^{.4})$，故步长求和的面积误差可忽略。

对 $y=c+mk$ 的 $O(T^3/m)$ 个 k，取模一序列 $\xi_k=(f_s(y)-a)/m$。对 $1\le h\le K=\lfloor T^{2/3}\rfloor$，相位 $h\xi_k$ 二阶导数 $\asymp hm/T^2$。用二阶导数界
$$
   \Big|\sum_k e(h\xi_k)\Big|
       \ll T^2\sqrt{h/m}+T/\sqrt{hm}.
$$
于是每个端点的取整锯齿误差和为
$$
 \ll\frac{T^3}{mK}
   +\sum_{1\le h\le K}\frac1h
              \left(T^2\sqrt{h/m}+T/\sqrt{hm}\right)
 \ll T^{7/3}.
$$
这是 Erdős–Turán 给的未归一化区间差异界后，对区间指示积分得到锯齿估计。端点恰为整数的个数也由缩至一点的区间控制，故任取开闭均成立。得 (4)。取 $0<D<B_0^2,m=1$，面积至多 $O(T^3 B_0^2/T^8)=O(T^{-1+2\sigma})$。在这一端用 [五列行列式](Near_Cusp.md) 给出的更强界即得 (3)，且 $D=0$ 不可能。事实上 y 偶时将等式除以 4 再模 4，得到 $x^3\equiv2\bmod4$，y 奇时模四直接不可能。

## 三、逐层消去与取整

使用 [Prime_Square_Phases §§2–4](Prime_Square_Phases.md) 的 $F_j$ 及 x,y 完全周期均值。令
$$
 H_j(D)=p^2\frac1p\sum_{k\bmod p}F_j(D;b+kp)-\lambda_j(D).
$$
按该稿 (8) 的临界项公式，非零 j 时它在 x,y 模 $m=4p^2|j|$ 上的均值精确为零。且 $|H_j(D)|\ll_\epsilon p^2|j|^{1/2+\epsilon}$。令 g 是 W 偶延拓的 Fourier 变换。由自对偶式得 (1) 每一段恰为
$$
 \sum_{(x,y)\in\mathcal D_B}
           \frac1{2\sqrt D}\sum_{j\in\mathbb Z}
                   H_j(D) g(Q_Bj/(p^2D)).
$$
这是逐个 D 的恒等式，未将光滑权 Poisson 误差直接用于硬盒。$j=0$ 给该段的整数差。余下只需 $1\le |j|\le T^{4\gamma}$，因 $p^2D/Q_B\le 16T^{3\gamma}$，尾部由 g 急降至任意负幂。所需 $m\le16 T^{6\gamma}<T^{1/10}$。

函数 $D\mapsto B D^{-1/2}g(Q_Bj/(p^2D))$ 在 $[B^2,4B^2]$ 上的上确界和总变差均一致有界，因为 $g$ 和 $t g'(t)$ 一致有界。若 $B\le T^{5/2}$，可直接对全部非零 j 用 [五列界](Near_Cusp.md)，这部分的每段总误差为
$$
 \ll_\epsilon T^{(8+4\epsilon)\gamma+\epsilon}
                 (T^2/B+T^{4/3}B^{-2/3})
 \ll_\epsilon T^{(8+4\epsilon)\gamma+\epsilon-2\sigma/3}.
$$
若 $B>T^{5/2}$，对每一类用 (4) 分部求和，面积项在完全平均中消掉。每段总误差
$$
 \ll_\epsilon
 \sum_{1\le j\le T^{4\gamma}} m^2 p^2 j^{1/2+\epsilon}
       \begin{cases}
           T^{7/3}/B,&T^{5/2}<B\le T^{4+1/5},\\
           T^4/B,&B>T^{4+1/5}
       \end{cases}
 \ll_\epsilon T^{(20+4\epsilon)\gamma-\sigma}.
$$
因 $\sigma<1/6$，取 $\epsilon<\sigma/100$，对数个区间求和后仍满足 (2)。取整时 $S\le O(T^7)$，若 S 正，至多 $O_\sigma(1)$ 枚所选 p 能整除 S。由固定模三的素数定理，可选 p 数趋于无穷。由 (2) 即得判别。还可对若干个 p 作最近整数、变号再用 CRT 直接恢复 S。

## 四、反向检验和所余的 abc 条件

在小判别式余区，$x\asymp T^4>0,\ |y|\asymp T^3$，$e=w^2-8\ne0$。由 $y^4=4x^3+e$，置 $d_0=\gcd(4x^3,y^4)$。除去 $d_0$ 后三项互素，按符号移动到两侧。若假设标准整数 abc，即任意 $\epsilon>0$ 下互素正整数 $a+b=c$ 有 $c\ll_\epsilon{\rm rad}(abc)^{1+\epsilon}$，则
$$
   T^{12}/d_0\ll_\epsilon
        (2|xy|\,|e|/d_0)^{1+\epsilon}
           \ll_\epsilon (T^{7+4+2\sigma}/d_0)^{1+\epsilon}.
$$
因 $7+4+2\sigma<12$，取足够小的固定 $\epsilon$，与 $d_0\ge1$ 矛盾。此处仅为假设下的推论。并没有从 abc 得到 (1) 的非零性。

不同于需要正主量的逼近问题，(2) 在没有命中时允许所有 R 同时接近零。删去点后，硬盒完整周期均值的误差会受影响，不能只凭低模直方图恢复 (1)。这个检验未表明长分母测试比直接穷举经济。

## 五、全壳的无条件合并及代价

若希望把整个 $N(2T)-N(T)$ 写成同一整数检验，可把 (1) 延伸到 $k<0$ 且 $2B>1$ 的所有段，**只在这些小段**改取
$$
                            Q_B=B^2 T^{4\gamma}.
$$
设 $R_p^\star$ 为延伸和，$S^\star=N(2T)-N(T)$，$S_p^\star$ 为其中正根被 p 整除的个数。则无条件有
$$
               R_p^\star=pS_p^\star-S^\star+O_{\sigma,W}(T^{-\sigma/2}).
                                                                    \tag{5}
$$
确实，在新增段 $Q_B/(p^2D)\gg T^{2\gamma}$，对每个非零 j 分别由 g 的急降，连同 $H_j$ 的多项式界，第三节的自对偶和在每个整数对上的非零频贡献都是任意负幂小。零项仍然完全相同，合计至多 $O(T^7)$ 对。正的 D 至少为 1，分段没有遗漏，故 (5) 成立。新增段所用长度至多 $T^{4+2\sigma+4\gamma}$，不会超过主盒的最大长度。

由同一取整及固定模三素数定理，对任意固定 $0<\sigma<1/6$ 可写出如下**等价检验**，取 $T=2^k$，
$$
 \#S(\mathbb Z)=\infty
 \quad\Longleftrightarrow\quad
 \limsup_{k\to\infty}\frac1{\#\mathcal P_T}
                 \sum_{p\in\mathcal P_T}|R_p^\star|^2>0 .
$$
其中 $S(\mathbb Z)$ 指原曲面整点，$\mathcal P_T$ 是 (1) 的素数集，可固定 $b=1$。事实上右侧 limsup 若正则至少为一。每个二元点只有两种 z 且壳有限，故无限恰为无穷多壳非空。

这一步的局限须单列。小段的第一种下标长度相对判别式周期已经更长，第二种长度 $Q_B/p^2$ 也比 D 长。这里逐样本取出了周期均值，本身只是重写检验，不能作为存在性依据。大段中有独立的短周期分布和行列式估计，也没有独立证明新的二阶量非零。因而不把 (5) 的等价关系列为实质性降难定理。
