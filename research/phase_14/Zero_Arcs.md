# 同一组主弧上两个固定 Fourier 系数的分离

记 $F=x^3+z^2+y^2z,\ e(t)=\exp(2\pi i t)$。取任意固定非负光滑紧支权 W，支在 $X<0,Y>0,Z>0$，在 $F=0$ 的某点严格正。设
$$
 S_j(\alpha)=\sum_{x,y,z} W(x/T^4,y/T^3,z/T^6)e(\alpha(F-j)),\quad
 \mathfrak J=\int_{F=0}W\,dS/|\nabla F|>0,\quad Y_0=T^3 .
$$
按 [XIII.5 的定义](../phase_13/Fixed_Target_Counting.md)，$\mathfrak M(Q)$ 是圆周上绕 $a/q,\ q\le Q,\ (a,q)=1$ 的半宽 $Q/(qT^{12})$ 的弧之并。分数只取一次。

**定理。** 固定 $0<\delta<4$，当 $2\le Q\le T^{4-\delta}$ 时一致有
$$
 \int_{\mathfrak M(Q)} S_0(\alpha)\,d\alpha
 = C_0\mathfrak J T(\log Q)^6+
 O_{\delta,W}\!\left(T(1+\log Q)^5+T Q/Y_0\right),                 \tag{1}
$$
其中 $C_0>0$ 在下文显式给出。特别对 $Q=T^3(\log T)^\tau,\ 0\le\tau<6$ 固定，零水平主弧积分渐近于所列主项。当 $0\le\tau<\kappa$ 用历史 XIII.5，**同一批弧**上 $S_2$ 的有符号积分却渐近于 $\mathfrak S\mathfrak J T$，两者逐点绝对值完全相同。这里 $4F=w^2+4x^3-y^4$，所以 j=0 正是 [偏移八](Resonance.md) 的干扰水平。

## 一、零频与六个素数幂

定义
$$
 G_0(q,h)=q^{-2}\sum_{a\bmod q}^*\sum_{x,y,z\bmod q}e((aF+hy)/q),\qquad B(q)=G_0(q,0)/q .
$$
CRT 给 B 积性，G 的局部 h 要乘互素逆元。记 $E=\{2,5,6,8,9,12\}$。当 $p>3,\ k=12m+r,\ 1\le r\le12$，有
$$
 B(p^k)=
 \begin{cases}(1-1/p)p^{-m-1}&r\in E,\\0&r\notin E.\end{cases}          \tag{2}
$$

证明时把 z 配方成 $(z+y^2/2)^2-y^4/4$。对 $d=2,3,4$ 及单位 b，设 $L_d(k,b)=p^{-k}\sum_{t\bmod p^k}e(bt^d/p^k)$。若 $k\ge2$，单位 t 的和按平移 $p^{k-1}$ 为零，故 $2\le k\le d$ 时为 $p^{-1}$，$k>d$ 时为 $p^{-1}L_d(k-d,b)$。$k=1$ 时为
$$
 p^{-1}\sum_{\substack{\chi^d=1\\\chi\ne1}}\bar\chi(b)\tau(\chi),\qquad
 \tau(\chi)=\sum_{v\bmod p}\chi(v)e(v/p).
$$
因此模 12 一个周期内，只有 $k\equiv1\bmod d$ 的次数 d 会引入非平凡特征。B 是 $L_2(k,a)L_3(k,a)L_4(k,-a/4)$ 对单位 a 的和。立方特征出现时不可能被二次或四次特征抵消。无立方特征时，若二次与四次特征同时出现，只能在四次中选二次项，此时两 Gauss 和与常数扭因子合并为 p，因为 $\tau(\phi)^2=\phi(-1)p$。仅有一项出现则为零。
于是无特征项保留 $r=2,6,8,12$，两项配对保留 $r=5,9$。代入上列幂次各给 $(1-1/p)/p$，增加 12 后归一三和多出 $p^{-6-4-3}$，单位数多出 $p^{12}$，得 (2)。

所有素数及 $k\ge1$ 上均有
$$
 |G_0(p^k,h)|\ll p^{k/6}.                                         \tag{3}
$$
事实上固定 y,a，未归一 z 和绝对值至多 $(2p^k)^{1/2}$，平方后对差作正交性即可。x 和至多 $O(p^{2k/3})$，由上述递推及 Gauss 估计也适用于 2。若 $p=3,\ k\ge3$，对单位 x 按 $3^{k-2}$ 平移，二次及以上增量模 $3^k$ 消失，一次增量给非平凡三次根，仍可递推（$k=3$ 取 $L_3(0,a)=1$）。初始两项平凡估计即可。乘以 y 与 a 的个数再归一即证。故在 2、3 处 $\sum_{k\ge0}|B(p^k)|$ 收敛。其有符号和严格正，因逐级加总到 k 得 $p^{-2k}\#\{F=0\bmod p^k\}$，而 $(0,1,0)$ 在 z 方向光滑。

令
$$
 D_p(s)=\left(\sum_{k\ge0}B(p^k)p^{-ks}\right)
              \prod_{r\in E}(1-p^{-1-rs}),\quad
 C_0=\frac{\prod_pD_p(0)}{6!\prod_{r\in E}r}.
$$
写 $\prod_pD_p(s)=\sum c(d)d^{-s}$。则 $\sum|c(d)|d^{1/100}<\infty$，因为 (2) 的六个一次项被消去，余下的每个好素位非恒项绝对和为 $O(p^{-2+24/100})$，再加 12 的几何尾公比至多 $p^{-1+12/100}$。坏素位用 (3)。这同时证明 $C_0>0$。

六重调和和
$$
 \sum_{\prod_{r\in E}m_r^r\le X}\frac1{\prod m_r}
 =\frac{(\log X)^6}{6!\prod r}+O((1+\log X)^5),\qquad X\ge1
$$
由逐次对递减函数 $t^{-1}(\log(X/t^r))^j$ 积分比较，单次误差不超过首项，归纳即得。与 c 卷积，利用 $\sum |c(d)|(1+\log d)<\infty$ 及尾界，得 $\sum_{q\le Q}B(q)= C_0(\log Q)^6+O((1+\log Q)^5)$。在任一二进壳 $Q/2<q\le Q$ 上，$\sum|B(q)|\ll(1+\log Q)^5$，因为将 c 换为绝对值，上述调和和在两端的差满足同界。这一步不需要对有符号误差求导。

## 二、全部 y 非零频的一致平均

对于 $p>3$，有
$$
 |G_0(p,h)|\le 2\mathbf1_{p\equiv1\bmod3},\qquad h\in\mathbf Z.
$$
立方置换时和为零。否则先完成 x,z 两和，各 Gauss 因子乘积模长 p，a 权为两个六阶特征之一。再对 a 求和，$y=0$ 时为零，$y\ne0$ 时产生模长 $\sqrt p$ 的 Gauss 因子和一个作用于 y 的非平凡三次特征（六阶的四次幂或其逆）。最后的 y 和模长至多 $\sqrt p$。归一和两项相加即得。

记 $\chi_3$ 为模三非主特征，$d_3=1*\chi_3$ 非负，$\sum_{m\le X}d_3(m)\ll X$ 由先求 $\sum_{b\le X/a}\chi_3(b)$ 立得。把 q 写为互素的 $mn$，m 是所有恰一次出现的好素数之积。对 m 的上界为 $d_3(m)$。对 n 用 (3) 逐素幂乘积形成上界 $g(n)$，在其他 n 上置零。则 $\sum g(n)/n<\infty$，因好素位只含 $k\ge2$ 且 $\sum_{p,k\ge2}p^{-5k/6}<\infty$，坏素位仅有两个。故
$$
 \sum_{q\le Q}\sup_h|G_0(q,h)|\ll Q.                             \tag{4}
$$
这一界允许 CRT 中 h 的单位变化，不需逐 h 分别作平均。

## 三、弧积分

设 $I(t,\xi)=\int W(X,Y,Z)e(tF(X,Y,Z)-\xi Y)dX\,dY\,dZ$。
模 q 分班作三维 Poisson，换元 $\alpha=a/q+t/T^{12}$。只留 x,z 零频，得
$$
 \int_{\mathfrak M(Q)} S_0
 = T\sum_{q\le Q}\frac1q\sum_{h\in\mathbf Z}G_0(q,h)
     \int_{-Q/q}^{Q/q} I(t,hY_0/q)\,dt +O_{\delta,W}(T^{-20}).
$$
详细地，三维对偶频向量 $\nu=(h_x T^4,h_y T^3,h_z T^6)/q$。若 $h_x,h_z$ 至少一项非零，$|\nu|\ge T^4/q\ge T^\delta$，且 $|t|\le T^{-\delta}|\nu|$。以最大坐标分部积分任意次得 $O_N((1+|\nu|)^{-N})$。对所有频率求和时留四次衰减，成本至多 $O((1+q/T^3)^3)$；其余频率的幂节省可取任意大，足以胜过分母、分子、体积及平凡完全和界。各弧不交由有理间距直接可见。

在当前实支集 $F_X$ 离零，所以 $I(t,\xi)\ll_N(1+|t|+|\xi|)^{-N}$，当 $|\xi|$ 远大于 $|t|$ 用 Y 偏导，其余用 X 偏导。因而非零 h 的积分绝对值和 $\ll q/Y_0$，乘 (4) 及 $T/q$ 给 $O(TQ/Y_0)$。在 $h=0$ 处延长 t 积分到实轴得 $\mathfrak J$，傅里叶反演可先在 X 换元 $X\mapsto F$。截尾按二进壳及第一节绝对值界，误差至多
$O(T\sum_{j\ge0}2^{-2j}(1+\log Q)^5)$。得到 (1)。

## 四、实际边界

这给出一个能检验邻近右端、权重和相位选择的严格基准。它既没有算出齐次**全局**计数的首项，也没有证明 j=2 余弧有足够抵消。两套独立来源的六个对数在幂次上相合，尚无理由断言常数相等。一级水平的局部计算与 [独立推导](Zero_Series_Audit.md) 交叉，非零频核查见阶段签核。此证明只用有限和正交性、Gauss 和、Poisson、积分比较及固定实权的光滑性；j=2 的对照另依赖历史 XIII.5。
