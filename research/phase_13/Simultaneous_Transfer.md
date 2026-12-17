# 实际平方根的成组抵消，同时控制所有引入的平方因子

本文将 [两层筛](Coupled_Sieve.md) 与 [试验组的四次矩方法](agent_analytic/Irving_Transfer.md) 结合。后一稿 (5) 的初版让所有试验在某处必为非平方。该稿 §7 的第一种修正可保证局部平方，但一般有大公因子。这里用一列不同的整数进制，保留两因子互素及所有强制位的单位性。

## 1. 结论

取 $\delta=1/321$，固定 $\delta<\lambda<2\delta,\ \theta=1+\lambda,\ 0<\nu<1/2$。记
$$
 Z=(\log X)^\nu,\quad M=120\prod_{5<p\le Z}p,\quad f=n^3+2.
$$
有一个只依赖 X 和所取常数的奇平方自由正整数 $D=X^{o(1)}$，$(D,M)=1$。对 $X^{1-o(1)}$ 个不同的 $n\in(X,2X)$，每个都能取一对 $u,w$ 和至少 $e^{4Z}$ 个不同的 $d\mid D$ 满足下列全部条件。写
$$
 f=2uwD^2,\qquad U=u d^2,\quad V=2w(D/d)^2,\quad \Delta_d=V-U .
$$

- $M\mid n,\ X^\theta<u<2X^\theta$。整数 $uw$ 无平方因子，且与 $2D$ 互素，没有小于 $X^{10^{-7}}$ 的素因子。存在 [两层筛 §1](Coupled_Sieve.md) 所述的大素数 k 和 l，分别整除 u 和 w。
- 对组内每个 d 有 $U\equiv1,\ \Delta_d\equiv1\bmod M$，$(U,V)=1$。对每个 $p\mid MDkl$，$\Delta_d\in\mathbf Z_p^{\times2}$。这包括为重分配而指定的**每个**素因子。
- 写 $\mathbb E_d$ 为本组的均匀平均。对 $C\in\{1,M\}$ 都有
$$
 \sup_{1\le |h|\le e^Z,\ h\in\mathbf Z}
 \left|\mathbb E_d\, e(h\sqrt{\Delta_d}/C)\right|\le e^{-Z}.            \tag{1}
$$
- 在同一个 n 上至少 $e^Z$ 个 d 有正整数 $y\equiv1\bmod M$ 满足
$$
              |\sqrt{\Delta_d}-y|<e^{-Z}.                            \tag{2}
$$
限差为 $(e^{-Z}/4,e^{-Z}/2)$ 或其相反数区间，各自仍有至少 $e^Z$ 个 d。限制差的版本直接排除真点。

尚未估计 (2) 中零差出现的次数。没有保证未指定的 $p\mid uw$ 处可解。取无理 $\theta$，若该类中无界地有真点，因 $\log U/\log n\to\theta$，则按 [XIII.24](Rough_Square_Test.md) 单项式分离立即稠密。

## 2. 不重复的素数和进制

采用 [试验组 §2](agent_analytic/Irving_Transfer.md) 的
$$
 0<\alpha<1,\quad 0<\beta<1/2,\quad \nu<\alpha\beta,\qquad
 0<\gamma<(1-2\beta)/10,\quad
 P=(\log X)^\alpha,\ k_0=\lfloor P^\beta\rfloor,\ Y=(2P)^{k_0}.
$$
令 L 为 $(P,2P]$ 内所有 $2\bmod3$ 素数的积。取其中 $k_0$ 个不同素数的积 a，保留模 M 最多的一类 $a_0$，得集合 $\mathcal A$，
$$
 a\mid L,\quad a\le Y,\quad N_0=\#\mathcal A\ge Y^{1-\beta-o(1)}.
$$
这是模 3 素数定理和组合下界。大 X 时 $P>Z$，且 $\log M=O(Z)=o(\log Y)$。

另取 $\lceil P^3\rceil$ 个不同素数，各为 $-1\bmod M$，且每个对数为 $O(\log M+\log P)=o(\log Y)$。取 $2^t\ge P^4$ 的最小此幂，在模 $2^t M$ 的 $-1\bmod M$ 各个提升类分别用 [Linnik 定理](https://www.math.ksu.edu/~cvs/le_spencer-intersective.pdf#page=8)，各类都与模数互素。不同类所得素数不同，均 $\ge M-1>2P$，且为 $2\bmod3$。

令 $R=\lceil P\log P/\log Y\rceil$。以这些新素数不放回地逐段相乘，各段首次乘至 $Q_i^3\ge1000Y^{3+2\gamma}$ 为止，取 $1\le i\le R$。每段用 $O(\log Y)$ 个，数量充足。设
$$
 T_0=1,\quad T_i=\prod_{r=1}^i Q_r,\quad D=L T_R.
$$
于是 $Q_i=Y^{1+2\gamma/3+o(1)}$ 一致，$T_i^2=1\bmod M$，D 无平方因子，$\log D=O(P\log P)=o(\log X)$。试验为 $d=aT_j,\ a\in\mathcal A,\ 0\le j<R$。对任意一个 j 都有 $d^2\equiv a_0^2\bmod M$。

## 3. 实相位的统一好集

置 $S_h(s,t)=N_0^{-1}\sum_{a\in\mathcal A}e(h((L/a)s-a^3t))$。在 $\mathbf R/\mathbf Z$ 上有测度 $1-o(1)$ 的好集 G，由长 $T_R^{-3}$ 的整格组成，使得对每个 $t\in G$ 及**每个实数** F，存在一个 $0\le j<R$ 满足
$$
 \max_{1\le h\le Y^\gamma}|S_h(F/(L T_j),T_j^3t)|\le Y^{-\gamma}.      \tag{3}
$$

固定 s 和非零 h，对 t 的四次矩积分至多 $N_0^{-2}Y^{o(1)}$，因为正整数两立方和的表示重数由其因子个数的两倍控制，见 [试验组 §3](agent_analytic/Irving_Transfer.md)。在第 j 步，把 $t'=T_j^3t\bmod1$ 的首位按 $Q_{j+1}^3$ 等分。若左端有任一 h 的模值大于 $Y^{-\gamma}/2$，全格同一 h 的模值都大于 $Y^{-\gamma}/3$，由 $2\pi hY^3/Q_{j+1}^3<Y^{-\gamma}/100$。故坏位比例至多
$$
 \pi_*=Y^{-2+2\beta+5\gamma+o(1)}.
$$
令 $H=\lceil1000LY^{2\gamma}\rceil$，以 $HT_{R-1}$ 个等距值逼近终端 $F/(LT_{R-1})\bmod1$，向前乘 $T_{R-1}/T_j$ 恢复每步 s，圆周误差至多 $1/H$。指数和误差小于 $Y^{-\gamma}/100$。固定一条网格路径，各步检查的是 t 的相继不同位，依次以 $Q_1^3,\ldots,Q_R^3$ 为基数，每个数字串对应长度恰为 $T_R^{-3}$ 的半开格。所以至少一条路径全坏的 t 的测度至多
$$
 HT_{R-1}\pi_*^R
 \le \exp\{O(P)+R\log Y(-1+2\beta+17\gamma/3+o(1))\}=o(1).
$$
取补集得 (3)。此处只对实圆的格子计数，下一节才把真实 n 送入 G。

## 4. 把筛和好集相交

指定
$$
 n\equiv0,\ u\equiv a_0^{-2}\pmod M,\qquad
 n^3+2\equiv-D^2,\ u\equiv-1\pmod {D^3}.                          \tag{4}
$$
因为 D 的素因子均大于 3 且为 $2\bmod3$，立方同余在每个处所都有唯一单根并可提升。故这是模 $m=MD^3=X^{o(1)}$ 的 n,u 各一个固定类，u 可逆。

以下用 [两层筛](Coupled_Sieve.md) 的全部记号时，生成元的 $a,b,c$ 与本文上节的 a 无关，筛除子写成 b'，多项式 $D=a^2+bc$ 改记为 $D_1$，筛阈值写成 $Z_1=X^{10^{-7}}$。选一组允许的模 m 生成元类即可，存在性由 [同余证明 §2](agent_analytic/Irving_AP.md) 保证。两次筛都只用 $p<Z_1,\ p\nmid m$。最小被筛素数仍趋于无穷，分块证明逐字有效。第一次筛保留 $q$ 粗且无平方因子，因为其模 m 已为单位。第二次只筛 $p\mid n^3+2$，无需筛试验差值。两处大素数仍取正号，暂用原来的 $v=f/u$。

用 $r=n/u,\ x=X^\lambda r,\ t=(2M r^{3/2})^{-1}$。取非负光滑权 $\Phi(x)=\psi(x)G_1(X^{3\lambda/2}/(2M x^{3/2}))$，其中 $\psi$ 非零，支于 $(1.2,1.4)$，$G_1$ 为在 G 各好格内仿射缩放同一非零光滑紧支函数所得周期权，两者均介于 0 和 1。原盒有 $X^\theta<u<1.1X^\theta$，权支集强制 $X<n<2X$。同 [试验组 §4](agent_analytic/Irving_Transfer.md)，按完整周期积分及求导得
$$
 \widehat\Phi(0)\gg1,\qquad
 \|\Phi^{(i)}\|_\infty\ll_i X^{3i\lambda/2+o(1)} .
$$
这里用 $T_R^3=X^{o(1)}$ 与 $X^{3\lambda/2}/M\to\infty$。

对每个模 $W=mkl b'$ 的允许类对，(4) 式相位指 [两层筛 §5 式 (4)](Coupled_Sieve.md) 的 Poisson 相位。该相位保持原样，实权 Fourier 系数变为 $\widehat\Phi(h/H_0)/H_0,\ H_0=WX^\lambda$，与生成元无关。故零频中每条 c 级数的积分 $I(a,b)$ 换为长度 $.01A$，取整误差变为 $O(1)$，原 $X/W$ 换为 $1/H_0$。因 $A^3=X^{1+\lambda}$，主项及误差数量级均与两层筛 (5) 相同。单模 m 类的主项下界仍为 $X/(m^4(\log X)^{18})$ 乘正常数。

非零频取 $H_1=H_0 X^{3\lambda/2+\epsilon_0}$ 截断，余下按任意多次分部积分为任意幂小。实相位的 c 总变差为 $O(H_1/(WA^3))=o(1)$。[HB 定理 2 的四项界](agent_analytic/Irving_AP.md) 在公因子处只需保留 $(q,h)^{1/8}$，故用
$$
 \frac1{H_0}\sum_{0<|h|\le H_1}|\widehat\Phi(h/H_0)|(q,h)^{1/8}
 \ll X^{3\lambda/4+\epsilon_0/2+o(1)}.
$$
证明是 Cauchy 不等式，系数平方和由长 $H_0$ 的周期化为 $H_0\int|\Phi|^2$，公因子四分之一次幂之和 $\le2H_1\sum_{e\mid q}e^{-3/4}$。所以两层筛 (7) 的总账只需增加 $3\lambda/4$ 的指数，单一 m 类还可省去 .0004。总误差指数至多
$$
 \frac{1+2\delta}{3}(3-1/14+\delta/2)+1.5(.0071+.0002+.0001)+3\lambda/4+\epsilon
 <.999+\epsilon .
$$
先取足够小的 $\epsilon_0$ 吸收到任意 $\epsilon>0$。这严格小于主项指数。

给定 n，u 不含 D 的素数，只能由 $f/(2D^2)$ 的粗素因子组成，重数仍有绝对界。由 (4) 在每个 $p\mid D$ 处 f 的赋值恰为 2，其余 $p\mid m$ 只有 $2\parallel f$。在 m 外按两层筛 §6 删除大平方因子，损失 $O(X^{1-10^{-7}}+X^{.9993})$ 仍小于主项。故 $f/(2D^2)=uw$ 粗且无平方因子，与 $2D$ 互素。实权正意味着 $t\bmod1\in G$。

## 5. 真正的局部条件和相位

在 $p\mid D$ 处，(4) 给 $2w=f/(uD^2)\equiv1\bmod p$。若 $p\mid d$，则 $\Delta_d\equiv(D/d)^2\bmod p$，因 D 无平方因子而为单位。若 $p\nmid d$，则 $\Delta_d\equiv d^2\bmod p$。在 k 处 $V=v/d^2$ 保持平方符号，在 l 处 $-U=-u d^2$ 亦然。模 M 有 $U\equiv1,\ V\equiv2$。这证完全部强制素位的单位平方结论。所有 d 上 $(U,V)=1$，由素因子分配直接得出。

令 $A_*=\sqrt{f/u}$。对所有试验 d 一致有
$$
 \frac{\sqrt{\Delta_d}}M
 =\frac{A_*}{Md}-d^3 t+O(X^{-1+7\lambda/2+o(1)}).
$$
展开余项来自 $u^2d^7/A_*^3$ 和 $(1+2/n^3)^{-1/2}$ 的替换，见 [试验组 §5](agent_analytic/Irving_Transfer.md)。在 (3) 取 $F=A_*/M$，固定得到的 j，使用全部 $d=aT_j$。真实相位乘 $h\le Y^\gamma$ 时替换误差仍为固定幂小，故其归一化和绝对值至多 $2Y^{-\gamma}$。由 $M e^Z=Y^{o(1)}$，取 h 或 Mh 得 (1)。

最后在圆上对 $(\sqrt{\Delta_d}-1)/M$ 加一光滑窗，宽度 $e^{-Z}/M=Y^{-o(1)}$，可限在该宽度的 $1/4$ 至 $1/2$ 或负区间。Fourier 系数绝对和有界，$Y^\gamma$ 以上尾任意幂小，其余非零项 $O(Y^{-\gamma})$，而常数项为正且与宽度同阶。因而命中数 $\gg N_0 e^{-Z}/M>e^Z$，证明完毕。

**精度边界。** 这些 y 的误差只保证 $|\Delta_d-y^2|\ll X^{1-\lambda/2+o(1)} e^{-Z}$，而由 $y\equiv1\bmod M$ 只自动得到 M 整除该差。单凭两者离强迫零值还隔着一个固定正幂。局部根的存在也没有给这个特定 y 增加其它模数。
