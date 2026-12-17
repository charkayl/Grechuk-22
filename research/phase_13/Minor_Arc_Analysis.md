# 逐频率取绝对值的代价

## XIII.6　合并全部分子、积完整弧之后的双边估计

采用 [固定目标主弧](Fixed_Target_Counting.md) 及 [完全和](agent_analytic/FourierMoments.md) 的记号，令
$$
 I(t,\xi)=\int W(X,Y,Z)e(tF(X,Y,Z)-\xi Y)\,dX\,dY\,dZ,\qquad
 \Phi_T(s,\xi)=\int_{-1/s}^{1/s}e(-2t/T^{12})I(t,\xi)\,dt.
$$
W 为非零非负光滑紧支权，支于 $X<0,Y>0,Z>0$。记
$\kappa=1-\frac2\pi\int_{\mathrm U(4)}|\mathrm{Tr}\,U|dU$，概率 Haar 测度。以下是固定目标的结论。对任意固定 $0<\delta<1$，取 $Q=T^{3+\delta},\,H=Q/T^3$。有
$$
 \boxed{\ \mathcal A=
 T\sum_{Q/2<q\le Q}\frac1q\sum_{h\ne0}
 |G(q,h)\,\Phi_T(q/Q,hT^3/q)|
 = T H (\log Q)^{-\kappa+o(1)} .\ }                         \tag{1}
$$
这里等号只确定对数指数。两端均含每条实际弧的完整积分。即使在分母内先合并全部既约分子，若此后对每个频率、分母分别取绝对值，**实际总质量**已超过 T。仅改善单项绝对包络不能把整弧渐近推至这个区间。这不是有符号误差的下界，也不说明更大主弧必然失效。证明不适用于 $\delta$ 随 T 趋于零，对数过渡窗不在结论内。

上界由 [局部绝对矩](agent_analytic/DeterminantLimit.md) 与 [完全和 §5](agent_analytic/FourierMoments.md) 的截断求和，利用 s 在闭区间上且 $\Phi_T$ 对 $\xi$ 一致快速衰减即可。下面证明下界。实际还证明对任意固定 $1/2<\alpha<\beta<1,\,c>0$，
$$
 \sum_{\alpha Q<q<\beta Q}\ \sum_{1\le h\le cH}|G(q,h)|
 \ \ge QH(\log Q)^{-\kappa+o(1)} .                              \tag{2}
$$

### 1. 不同平移的独立性

对充分大 $p\equiv1\bmod3$ 令 $L_p(x)=G(p,x)^2-2$。有 $|G(p,x)|\le8$，含零点。对固定 $j\ge1$，$\lambda\ne0$ 及不同的 $d_1,\ldots,d_j\bmod p$，
$$
 p^{-1}\sum_{x\bmod p}\prod_{i=1}^j L_p(\lambda x+d_i)
 \ll_j p^{-1/2}.                                                 \tag{3}
$$
证明用 [Fourier 层第 2、3 节](agent_analytic/FourierMoments.md) 的几何单值群与导子界。在去掉各零点的公共开集上，每个秩四拉回的几何群含 $\mathrm{SL}_4$，且各自有限奇点惯性是三阶非标量伪反射。删更多点不缩小几何像。直和的几何群投影到每个因子满，在第 i 个零点的惯性元只在第 i 因子非平凡。其正规闭包在该因子包含 $\mathrm{SL}_4$。确实将它与 $\mathrm{SL}_4$ 对易得到仅支于该因子的非中心元素（取不同特征空间间的初等幺幂矩阵），再作共轭即可。故直和几何群含各 $\mathrm{SL}_4$ 的直积。

单因子的 $G^2$ 在非零处是 $K^2,\bar K^2, K\bar K$ 的线性组合，系数依次为 $\xi_p^2,\bar\xi_p^2,2$。减去 2 正好删去 $\mathrm{End}$ 的标量直和项。余下各表示在本因子 $\mathrm{SL}_4$ 下均无不变量，也无余不变量。展开 j 重积，每项在直积下无余不变量。秩与导子只依赖 j，应用迹公式及 Deligne 权界得 (3)，删去的 j 个值影响 $O_j(1/p)$。没有假定不同素数间随机独立。

### 2. 短区间中的光滑模数

取 $\theta=\delta/(3+\delta)>0$，故 $H=Q^\theta$。固定充分大整数 $k>8/\theta$，再取 $0<\eta<1/(20k)$。令
$$
 q=a p_1\cdots p_k=a b,\quad a\le Q^\eta,\quad
 Q^{1/(2k)}\le p_i\le Q^{2/k},\quad p_i\equiv1\bmod3,
$$
各素数互异。固定 $h\equiv r\bmod a$，写 $h=r+a n$，在 $1\le h\le cH$ 内 n 走长度 $N\asymp H/a$ 的区间。按 CRT，
$$
 G(b,h\bar a)^2=\prod_{i=1}^k\left(2+L_{p_i}(\lambda_i n+d_i)\right)
$$
其中 $\lambda_i\ne0\bmod p_i$，参数允许随 a,b,r 变化。此式只需在 h 上平均。断言均匀地
$$
 N^{-1}\sum_n G(b,h\bar a)^2=2^k+o(1).                          \tag{4}
$$

展开任一非空子积，重排其素数为 $p_1,\ldots,p_j$。逐次去掉前 $j-1$ 个周期。具体地若 $|A|,|B|\ll_k1$、A 的周期为 p，在长度 N 的整数区间上，取 $D=\lfloor Q^{1/(8k)}\rfloor$，则
$$
 |\mathbb E_n A(n)B(n)|^2\ll_k Dp/N+1/D+
 D^{-1}\sum_{d=1}^D|\mathbb E_n B(n+dp)\overline{B(n)}|.
$$
这是先把总乘积平移 $mp$ 并在 $1\le m\le D$ 平均、舍去端点 $O_k(Dp/N)$，再对 n 用 Cauchy，展开二次式并平移回原区间。各阶段函数均在全整数定义，绝对上界仅随 k。每步对余因子作相同的相关差分。最后在 $p_j$ 上有 $2^{j-1}$ 个平移，偏移为前面 $d_i p_i$ 的子集和再乘同一单位。发生碰撞的差分向量比例为 $O_k(1/D)$，因任一非平凡碰撞式固定其他变量后至多一个 $d_i$，且 $D<p_j$。其余由 (3) 加区间补全，末项至多 $O_k(p_j^{-1/2}+p_j/N)$。以上误差均趋零，逐级用 Cauchy 或 Jensen 返回即得 (4)，$j=1$ 直接补全。CRT 扭转从未做乘性简化。

由 $|G(b,h\bar a)|\le8^k$，(4) 给平均绝对值 $\gg_k1$。故
$$
 \sum_{1\le h\le cH}|G(q,h)|\gg_{k,c}H\,m(a),
\quad m(a)=a^{-1}\sum_{r\bmod a}|G(a,r)|.
$$
这里对 a 的每个剩余类分别估计，$\bar b$ 置换全部剩余类。对无平方因子 a，$m(a)=\prod_{p\mid a}m(p)$。

### 3. 保留正确对数指数

限制 a 只含 $3<p\le Q^\rho$ 的分裂素数且无平方因子，$\rho>0$ 充分小于 $\eta$。对每个 a，先独立取 $p_1,\ldots,p_{k-1}$ 在
$[Q^{1/k},Q^{1/k+1/(10k^2)}]$，再取 $p_k$ 使 $\alpha Q<q<\beta Q$。由固定模 3 的素数定理，最后区间给 $\gg Q/(a p_1\cdots p_{k-1}\log Q)$ 个选择，均在上节尺度内。前面每个区间的分裂素数倒数和有正的固定下界，去掉重合不影响。每个 q 重复至多 $k!$ 次，a 可从小素因子唯一恢复。

仅余证明小因子能贡献所需对数幂。[行列式附录 (L1)](agent_analytic/DeterminantLimit.md) 用非零剩余类平均，和 m(p) 仅差 $O(1/p)$，故
$$
 \prod_{3<p\le Q^\rho,\ p\equiv1(3)}(1+m(p)/p)
   =(\log Q)^{1-\kappa+o(1)}.
$$
以展开式的 $m(a)/a$ 归一化为概率，$\mathbb E\log a\le8\sum_{p\le Q^\rho}\log p/p\le 9\rho\log Q$ 对充分大 Q 成立。取 $20\rho<\eta$，Markov 给至少半数权在 $a\le Q^\eta$。与前节相乘即 (2)。

最后 $\Phi_\infty(s,0)=\int_{-1/s}^{1/s}I(t,0)dt$ 作为 $1/s$ 的整函数在零的导数为 $2\int W>0$。故可在 $(1/2,1)$ 内取固定闭子区间使其模远离零。取 c 充分小，则在此区间且 $1\le h\le cH$ 时 $\Phi_T(q/Q,hT^3/q)$ 的模一致有正下界。由 (2) 即证 (1)。
