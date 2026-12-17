# 原始互素频率上的跨分母抵消

## 1. 结论

本页固定 $F=x^3+y^2z+z^2=2$，等价于 $w^2+4x^3-y^4=8$。使用 [XIII.6](../Minor_Arc_Analysis.md) 的原始完整弧、完全和 $G(q,h)$ 与积分
$$
 \Phi_T(s,\xi)=\int_{-1/s}^{1/s} e(-2t/T^{12})
       \left(\int W(X,V,Z)e(tF(X,V,Z)-\xi V)\,dX\,dV\,dZ\right)dt.
$$
W 为固定非零非负光滑紧支权，支于 $X<0,V>0,Z>0$。记
$$
 Q=T^{3+\delta},\quad H=Q/T^3=Q^\theta,\quad
 0<\delta<1,\quad \theta=\frac{\delta}{3+\delta}.
$$
每个既约分子保持原系数 1。先合并同分母的全部既约分子，积原弧，然后将 $y$ 对偶频率 h 固定。在这一层仍能利用不同 q 之间的抵消。以下只取 $(h,q)=1$，所以不使用 [大公因子](CommonDivisor.md) 的平均机制。

**命题。** 第 2 节给出仅由区间、素数的大小次序和同余类事先规定的平方自由模数族 $\mathcal Q_D\subset(Q/2,Q]$，其元素各有唯一表示 $q=a m r$。设
$$
 u_q(h)=q^{-1}\mathbf1_{(h,q)=1}G(q,h)
         \Phi_T(q/Q,hT^3/q).
$$
存在只依赖 $\delta$ 及下面固定参数的 $c\in(0,\theta)$，使得对全部允许的 D，有
$$
 \begin{aligned}
 \mathcal B_D&:=T\sum_{h\ne0}\sum_{a,r}
           \left|\sum_{m:\,amr\in\mathcal Q_D}u_{amr}(h)\right|
        \ll T H D^{1-k} Q^{-c},                                    \tag{C1}\\
 \mathcal A_D&:=T\sum_{h\ne0}\sum_{q\in\mathcal Q_D}|u_q(h)|
        \ \ge TH D^{1-k}(\log Q)^{-\kappa+o(1)}.                     \tag{C2}
 \end{aligned}
$$
这里和式中的 $a,m,r$ 始终按规定的唯一分解取值，不是所有因子分拆。$\kappa=1-\frac2\pi\int_{\mathrm U(4)}|\operatorname{Tr}U|\,dU$ 采用 [行列式附录](DeterminantLimit.md) 的 Haar 概率归一化。(C1) 也可在每个 q 加任意只依赖 q 的复系数 $\beta_q,\ |\beta_q|\le1$。去掉互素指示函数后 (C1)、(C2) 同样成立。

有两种不同用法。

- $D=1$ 时，(C2) 的对数指数与整个 $Q/2<q\le Q$ 区段逐项取绝对值的指数相同。(C1) 在这一族上提供固定幂次节省。它在取不同 h 的绝对值以前，已经只靠不同分母的求和得到。
- 取 $D=\lceil (H Q^{-c/2})^{1/(k-1)}\rceil$。则
$$
   \boxed{\quad\mathcal B_D\ll T Q^{-c/2},\qquad
       \mathcal A_D\ge T Q^{c/2}(\log Q)^{-\kappa+o(1)}.\quad}         \tag{C3}
$$
这是未改分子权、未改变右端的一批真实互素频率。选模数不需观察 G 的符号。对于整段原始弧，仍需控制其余模数，尤其含巨大素因子的 q。这个命题没有给出整段 $o(T)$，也没有推出整数点下界。

## 2. 互不重合的模数族

固定整数 $k>8/\theta$，再取 $0<\mu<1/(100k)$。设
$$
 1\le D\le 2Q^{\theta/(k-1)}
$$
为整数。分裂素数均指 $p>3,\ p\equiv1\bmod3$。定义
$$
 q=a m p_1\cdots p_{k-1}p_k,\qquad r=p_1\cdots p_k
$$
并作以下限制。

1. a 无平方因子，$a\le Q^{\mu/10}$，只含分裂素数。允许 $a=1$。
2. m 为任意 $Q^\mu<m\le Q^{2\mu}$ 的分裂素数。
3. 预先在 $(1/k,1/k+1/(10k^2))$ 内取 $k-1$ 个互不相交的固定正长度小区间 $(u_i,v_i)$。在每个 $(Q^{u_i},Q^{v_i}]$ 内将分裂素数从小到大排列，取第 $1,1+D,1+2D,\ldots$ 个作为 $p_i$ 的允许值。
4. 末素数 $p_k$ 为使 $Q/2<q\le Q$ 的任意分裂素数。

由各尺度可知 $Q^{1/(2k)}<p_k<Q^{1/k}$ 对充分大 Q 成立。各角色在质因数分解中唯一可辨。尤其所有 $p\mid r$ 均满足
$$
                   Q^{1/(2k)}<p<Q^{2/k}<H^{1/4}.
$$
当 $m\ne m'$ 时，$0<|m^4-(m')^4|\le Q^{8\mu}<p$，不可能模 p 相等。

每个 $p_i,\ i<k$ 的允许集合满足
$$
                     \sum_{p_i}\frac1{p_i}\asymp_{\delta,k}1/D .
                                                                    \tag{C4}
$$
这是因为原区间的分裂素数倒数和趋于正数，由固定模 3 的素数定理即得。分块取首个，按倒数递减，所得和至少为原和的 $1/D$，至多为原和的 $1/D$ 加首项。首项 $O(Q^{-1/k})=o(1/D)$。同时 $\sum_m 1/m\asymp_\mu1$。

令 $N_{a,r}$ 为给定 a,r 时 m 的可选数目。按 $p_k\le Q/(am p_1\cdots p_{k-1})$ 和 (C4) 平凡计数，得
$$
 \sum_{a,r}N_{a,r}\ll QD^{1-k}\log Q,\qquad
 \sum_{a,r}\mathbf1_{N_{a,r}>0}\ll Q^{1-\mu}D^{1-k}\log Q .           \tag{C5}
$$
第二式只用 $m>Q^\mu$ 及 $p_k\le Q^{1-\mu}/(a p_1\cdots p_{k-1})$。这里与下文涉及的常数均允许依赖所选固定区间。

## 3. 同一平移下两个缩放的相关

沿用 [Fourier 层 §1–2](FourierMoments.md)。在充分大的分裂素数 p 上，
$G(p,x)=\xi_p K_p(x)+\overline{\xi_p K_p(x)}$，$|\xi_p|=1$。$K_p$ 为秩四、权零、在 $\mathbb G_m$ 光滑的层之迹，其几何群含 $\mathrm{SL}_4$。唯一有限奇点 0 的惯性为非标量伪反射。在无穷处限制到野惯性，层分裂为四条线性 Artin–Schreier 特征，系数集合为
$$
                  \mathcal Z=\{z:z^4+8=0\}
$$
（统一换负号不影响该集合）。无穷处局部描述来自 [Laumon 局部稳相分解，第 161–166 页](https://www.numdam.org/item/PMIHES_1987__65__131_0.pdf#page=32)，上述 Fourier 层稿已逐条核对使用条件。

取 $\lambda,\lambda'\in\mathbb F_p^\times,\ \lambda^4\ne(\lambda')^4$，以及可任选其一的
$$
 A_p(x)=G(p,\lambda x)G(p,\lambda' x)
 \quad\text{或}\quad
 A_p(x)=\mathbf1_{x\ne0}G(p,\lambda x)G(p,\lambda' x).
$$
对不同的 $t_1,\dots,t_j\bmod p$，任意 $\alpha\ne0$，有
$$
        \frac1p\sum_{x\bmod p}
             \prod_{i=1}^{j}A_p(\alpha x+t_i)\ll_j p^{-1/2}.         \tag{C6}
$$
以下给出同一奇点下的论证。仅知道不同平移彼此独立，还不足以自动拆开每个平移下的两个缩放。

展开选取每个因子对应的层或其对偶，略去至多 j 个有限奇点。设 $\mathcal G$ 是所有选中层直和的几何群。在第 i 个平移的有限奇点处，惯性只在相应两因子上可能非平凡。令 $\mathcal N_i$ 为这支惯性在 $\mathcal G$ 中的正规闭包。它在其他因子上恒等，在第 i 对的每个投影均包含 $\mathrm{SL}_4$。事实上投影是对应几何群中的正规子群，含非标量伪反射。取其与跨越两特征空间的初等幺幂矩阵的交换子得到非平凡初等幺幂元，再由 $\mathrm{SL}_4$ 共轭生成全部 $\mathrm{SL}_4$。对偶层同理。删去额外有限点不缩小每个因子的几何像。

若这一对的张量积在 $\mathcal N_i$ 下有非零余不变量，取对偶便有两个不可约表示间的非零交织，交织线由 Schur 引理唯一。因为 $\mathcal N_i$ 正规，这条线在 $\mathcal G$ 下稳定。于是两个缩放拉回在整个公共开集上相差一条秩一几何扭曲，允许其中一侧取对偶。

限制到无穷处的野惯性，两边的特征集合为 $\alpha\lambda\mathcal Z$ 及 $\alpha\lambda'\mathcal Z$。取对偶只将集合变负，平移只改变无分歧常数。若两集合经同一个秩一扭曲相合，比较任意一条匹配的特征即可知该扭曲在野惯性上为线性加性特征，因此对应系数集之间的平移。不同系数给不同野惯性特征，因为非零差给斜率 1 的分歧层。两系数集的和均为零，且 $p>3$，平移只能为零。这迫使 $\lambda^4=(\lambda')^4$，矛盾。故张量无所述余不变量，而其他平移在 $\mathcal N_i$ 下恒等，全张量亦无几何余不变量。秩、奇点数和 Swan 总和只依赖 j，紧支迹公式及 Deligne 权界给 (C6)。删点损失 $O_j(1/p)$。

## 4. 固定 a,r 而让 m 变化

记 $L\ge H$，I 为长度至多 L 的任意整数区间。对不同的可取 $m,m'$，有
$$
 \left|\sum_{h\in I}
   \mathbf1_{(h,amm'r)=1}\,G(amr,h)\overline{G(am'r,h)}\right|
     \ll L Q^{-\rho}                                                \tag{C7}
$$
其中 $\rho>0$ 仅依赖固定参数。去掉指示函数也成立。各 G 均实，因为 $y\mapsto-y$ 与分子反号同时保持完整和。

若 $|I|<LQ^{-\theta/4}$，点值 $|G(amr,h)|\le8^{\omega(amr)}\ll_\varepsilon Q^\varepsilon$ 已足。否则按 $b=amm'$ 的剩余类写 $h=h_0+b n$。CRT 分解为
$$
 G(amr,h)=G(am,h\bar r)
         \prod_{p\mid r} G\!\left(p,h\,\overline{am(r/p)}\right).
$$
前一因子及 m' 对应因子均固定。对每个 $p\mid r$，后两因子的缩放比为 $m'/m\bmod p$，满足第 3 节条件。每类 n 的区间长度 N 至少为常数乘
$LQ^{-\theta/4-41\mu/10}$，故 $N\gg Q^{\theta/2}$。在各 $p\mid r$ 上，n 的斜率 b 为单位。若有互素约束，先删与 b 不互素的剩余类，再将各 $p\mid r$ 的非零指示吸收入 $A_p$。

为保留固定幂次，在 [XIII.6 §2](../Minor_Arc_Analysis.md) 的反复差分中取 $D_0=\lfloor Q^{1/(8k)}\rfloor$。对周期 p 的 A 及有界 B，使用
$$
 |\mathbb E_n A(n)B(n)|^2
 \ll_k D_0p/N+D_0^{-1}
 +D_0^{-1}\sum_{d=1}^{D_0}|\mathbb E_n B(n+dp)\overline{B(n)}|.
$$
先按 $mp,\ 1\le m\le D_0$ 平均平移，再对 n 用 Cauchy 展开即可。逐次去掉前 $k-1$ 个素数的周期。末素数 $p_k$ 处留下 $2^{k-1}$ 个平移，其偏移为先前 $d_i p_i$ 的子集和乘共同单位。发生碰撞的差分向量比例为 $O_k(1/D_0)$，因为每个非平凡碰撞式固定其余变量后至多取一个 $d_i$，且 $D_0<p_k$。其余由 (C6) 和补全到整周期给均值 $O_k(p_k^{-1/2}+p_k/N)$。

所有这些误差均为 $O_k(Q^{-1/(8k)})$。逐级使用 Jensen 返回给出固定幂次，例如 n 上的归一化和可用 $O_k(Q^{-1/(8k\,2^{k-1})})$。按 h 的剩余类求和，外面固定的 G 因子损失 $Q^{o(1)}$，得 (C7)。以下只用某个固定 $\rho>0$，可缩小到 $\rho=1/(32k\,2^k)$。

## 5. 加回原弧权并跨分母求和

先取正 h。在 $1\le h\le H$ 用 $L=H$，其余在二进区间 $L<h\le2L,\ L=2^jH$ 上分别处理。设 $\Psi_q(h)=\Phi_T(q/Q,hT^3/q)$。因为 $1/2<q/Q\le1$，且 W 光滑紧支，区间上 $\Psi_q$ 的大小和总变差对每个固定 B 均为 $O_{B,W}((1+L/H)^{-B})$，由 V 分部积分及对第二个变量求导得到。对于任意只依赖 q 的 $|\beta_q|\le1$，(C7) 与部分求和给出
$$
 \sum_{h\ \text{在区间中}}
      \left|\sum_m \beta_{amr}u_{amr}(h)\right|^2
 \ll_{\varepsilon,B,W}
 \frac{L(1+L/H)^{-2B}}{Q^2}
       \left(Q^\varepsilon N_{a,r}+Q^{-\rho}N_{a,r}^2\right).
$$
对角项用单项大小界，非对角项逐对用 (C7)，其中 $1/(q q')\ll Q^{-2}$。这是一条不同分母的相关估计。先在 h 上用 Cauchy，再在 a,r 上用 (C5)，特别是
$$
 \sum_{a,r}\sqrt{N_{a,r}}\ll Q^{1-\mu/2}D^{1-k}\log Q ,
$$
得到该段对 (C1) 的贡献
$$
 \ll T L(1+L/H)^{-B}D^{1-k}\log Q
                 \big(Q^{-\mu/2+\varepsilon}+Q^{-\rho/2}\big).
$$
取 $B>2$，求和各段并同样处理负 h，故 (C1) 可取
$$
                 c=\tfrac14\min(\rho,\mu).
$$
这里没有对 $\Psi_q$ 改形，也没有用不同 h 的符号互相抵消。

## 6. 同一族逐项绝对值的真实下界

选 $(1/2,1)$ 内的闭区间 $[\alpha,\beta]$ 和常数 $c_0>0$，使对充分大 T 有
$$
      |\Phi_T(q/Q,hT^3/q)|\gg_W1\quad
       (\alpha Q<q<\beta Q,\quad 1\le h\le c_0 H).
$$
与 XIII.6 相同，$\Phi_\infty(s,0)$ 为 $1/s$ 的整函数，在 0 处导数为 $2\int W>0$，故可取这样的区间，再用连续性。下界只使用其中的分母。

记 $b=mr$。对固定 a 和与 a 互素的任一剩余类，$1\le h\le c_0H$ 内沿此类有
$$
 \sum_{\substack{h\text{ 在该类}\\(h,b)=1}}
       |G(b,h\bar a)|\gg H/a .                                     \tag{C8}
$$
为见这一点，按 [XIII.6 §1–2](../Minor_Arc_Analysis.md) 展开 $\prod_{p\mid b}(2+L_p(\lambda_p h))$，其中 $L_p=G(p,\cdot)^2-2$。此处含 $k+1$ 个素因子，每个都在 $Q^\mu$ 与 $Q^{2/k}$ 之间。对应 n 区间长度 $\asymp H/a$，可取差分步数 $\lfloor Q^{\mu/3}\rfloor$，使该数小于每个末素数且其与任一步长素数之积远小于区间长度。由原文的不同平移相关界，每个非空子积平均均为 $o(1)$。二次均值为 $2^{k+1}+o(1)$。去掉与 b 不互素的 h 损失的比例至多 $(k+1)(Q^{-\mu}+O(a/H))=o(1)$，且单项 $\le8^{k+1}$。这给 (C8)。

令 $m^\times(a)=a^{-1}\sum_{x\bmod a}^{*}|G(a,x)|$，$m^\times(1)=1$。对于平方自由 a，该函数按 CRT 乘性。因 $G(q,h)=G(a,h\bar b)G(b,h\bar a)$，(C8) 经各单位类求和给
$$
 \sum_{\substack{1\le h\le c_0H\\(h,q)=1}}|G(q,h)|
                   \gg H\,m^\times(a).
$$
固定 $a,m,p_1,\ldots,p_{k-1}$ 时，令 $p_k$ 跑过 $\alpha Q<q<\beta Q$ 的分裂素数。由尺度下界及固定模 3 的素数定理，选择数至少为常数乘
$Q/(am p_1\cdots p_{k-1}\log Q)$。按 (C4) 求和得
$$
 \mathcal A_D\gg
     \frac{TH D^{1-k}}{\log Q}
           \sum_a \frac{m^\times(a)}a .                            \tag{C9}
$$
最后的 a 和至少为 $(\log Q)^{1-\kappa+o(1)}$。具体地取 $\zeta>0$ 充分小于 $\mu/10$，只用 $p\le Q^\zeta$ 的分裂素数。由 [行列式附录式 (L1)](DeterminantLimit.md)，因 $m^\times(p)$ 与单位类归一化均值只差 $O(1/p)$，
$$
          \prod_p(1+m^\times(p)/p)=(\log Q)^{1-\kappa+o(1)}.
$$
用展开项归一化作概率，$\mathbb E\log a\le8\sum_{p\le Q^\zeta}(\log p)/p\le9\zeta\log Q$，取 $18\zeta<\mu/10$，至少半数权保留在允许区间。这证明 (C2)。若只求 (C3) 的两侧幂次分离，直接取 $a=1$ 即有 $\mathcal A_D\gg TH D^{1-k}/\log Q$，完全不用精确的一阶绝对矩。

## 7. 适用边界

允许对 q 乘任意逐分母有界系数，因而绝对值外仍可任选分母子集，估计仅使用 m 变化时的两列强制不同缩放。$D=1$ 不能从 (C1) 推出该族贡献为 $o(T)$，因为 $c<\theta$。取 D 如 (C3) 则得到带固定幂次节省的真子族，原始未选分母仍未求和。尤其不能把这些子族的上界对所有划分类逐一相加后继续保留 (C3) 的幂次。这里得到的是互素频率上跨模数求和的局部进展，尚无固定目标整数点下界。
