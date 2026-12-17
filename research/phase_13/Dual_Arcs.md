# XIII.11　越过第二个变量长度的变权公式

**限定范围。** 这是 [XIII.9](Reweighted_Arcs.md) 的双频版。这里仍然改变了弧积分。结论不提供真实整数点下界，理由见末段。

设 $0<\delta<2/73,\ Q=T^{4+\delta}$，W 与 [XIII.5](Fixed_Target_Counting.md) 相同。则有只随 $T,\delta$ 选择的弧上正实常数，满足
$$
 \omega_{q,a}=\omega_{q,-a},\qquad |\omega_{q,a}-1|\ll T^{-c},\qquad
 \sum_{q\le Q}\sum_a^*\omega_{q,a}\int_{|\alpha-a/q|\le Q/(qT^{12})}
 S_T(\alpha)d\alpha=T\mathfrak S\mathfrak J(W)+O_{W,\delta}(T^{1-c})     \tag{1}
$$
其中 $c=c(\delta)>0$。证明也适用于 $\delta=0$。除了 z 非零的对偶频率，现在必须同时处理 x、y 的全部短频率，并保留同一个零频率。所有弧仍无交。

## 1. 素数、平方、立方模数上的列

用 $A_{q,j,h}(a)=q^{-2}\sum_{\boldsymbol v\bmod q}e((a(F(\boldsymbol v)-2)+jv_x+hv_y)/q)$，$G(q,j,h)=\sum^* A_{q,j,h}$。取固定充分大的 $p_0$。对 $p>p_0,\ e=1,2,3$ 令 $q=p^e$。跳过恒零列；对其余列允许除以正实因子 $D_e(j,h)$ 作归一化，得到列 V。结论为
$$
 \|V\|_2^2\asymp1,\qquad
 \|V\|_\infty\ll p^{-e/2},\qquad
 \left|\sum_a^* V(a)\right|\ll
 \begin{cases}1&e=1,2,\\(p,\mathcal D(j,h))^{1/2}&e=3.\end{cases}       \tag{2}
$$
若 $p\nmid\gcd(j^3-k^3,h^4-l^4)$，两归一化列 Hermitian 内积为 $O(p^{-\min(e/2,1)})$，其他情形 $O(1)$。无共轭的双线性内积无条件为 $O(p^{-\min(e/2,1)})$。

一次模数由 [两种 Airy 层](agent_analytic/Gram2.md) 给出，取 $D_1=1$。以下直接证 e=2、3。将 a 改为 $4a$ 并配方，用相位
$$
 a(w^2+4x^3-y^4-8)+jx+hy.
$$
固定 $a\bmod p$，高位求和使 x、y、w 只在
$$
 12ax^2=-j,\quad 4ay^3=h,\quad w=0\bmod p                         \tag{3}
$$
的剩余类上贡献。每个变量在每个这样的类中，若二阶导数是单位，则 e=2 的和模为 p，e=3 为 $p^{3/2}$。确实写变量为 $x_0+pr$，一次导数含 p，e=2 余相位恒定，e=3 留一个非退化二次 Gauss 和及一个 p 倍数。若 $p\mid j$，x 只能为零类，e=2 给 p，e=3 给 $p^2\mathbf1_{p^2\mid j}$。$p\mid h$ 时 y 同理。故 $D_2=1$，$D_3=p^{(\mathbf1_{p\mid j}+\mathbf1_{p\mid h})/2}$，整列消失的先删。每个 (3) 的根对归一化列给一个模恰 $p^{-e/2}$ 的项。

让 a 的最高位变动 $a\mapsto a+p^{e-1}v$。每项乘 $e_p(v(4x^3-y^4-8))$。对 v 求和时，单列求和要求 $4x^3-y^4=8$；Hermitian 内积要求两根对的 $4x^3-y^4$ 相等；无共轭内积要求两值和为 16。用至多六个陪集 $a=d t^6\bmod p$，(3) 根形如 $x=x_0 t^{-3},y=y_0 t^{-2}$。因此单列与无共轭两种情形只留 $O(1)$ 个 $a\bmod p$。Hermitian 也一样，除非两对的 $x_0^3,y_0^4$ 各相等，后者要求 $j^3=k^3,\ h^4=l^4\bmod p$。故两个内积的非例外界是 $O(1/p)$。对角时相同立方及四次方又配合 (3) 迫两根对相同。相同项贡献的平方和是 $1-1/p$：随 a 走单位，共有 $p-1$ 个 (3) 的三元组 $(a,x,y)$，非零 j,h 时在乘法循环群上由 2、3 互素得到，某坐标零时直接消去。不同项总误差 $O(1/p)$。

单列求和仅靠最高位对 e=3 不足。若 $p\mid j,h$，(3) 无法满足原水平，G 为零。其余情况 [高次素幂引理](agent_geo/DualPrime.md) 给 $O(p^{e/2-1})$，当 $e=2$ 或 e=3 且某坐标模 p 为零时，已足 (2)。当 e=3 两个频率都是单位时，可能在 $x^3=-16,y^4=-72$ 处有退化，故保留 (2) 的公因子损失。$\mathcal D$ 在两频率非零时是上述引理中的非零判别整数，轴上定义为 1。它来自固定比值 $(h/j)^{12}$，因而可取齐次的，在同时乘同一模 p 单位时是否消失不变。

## 2. 变权与异常部分的计数

写 $q=mb,\ b=b_1 b_2^2 b_3^3$，其中 $b_e$ 恰收集 $p>p_0$ 在 q 中指数正好为 e 的全部素数。剩余 m 只有固定小素数或指数至少四的素数。以小常数 $\eta>0$ 定义矩形
$$
 |j|\le T^\eta Q/T^4,\qquad 0\le h\le T^\eta Q/T^3,\qquad
 D=\#\{\text{矩形整频率}\}\asymp T^{1+2\delta+2\eta}.
$$
将 b 上列按 CRT 张量积，并按 (2) 除以局部因子，零列删去。扭转在每一素幂同时给两个坐标乘同一个单位。记两不同指标的
$n=\gcd(j^3-k^3,h^4-l^4)>0$，采用 $\gcd(0,x)=|x|$。非对角 Hermitian 内积模平方至多
$$
 \ll_\epsilon T^\epsilon
 \frac{(b_1,n)}{b_1}
 \frac{(b_2,n)^2}{b_2^2}
 \frac{(b_3,n)^2}{b_3^2}.
$$
无共轭内积包括对角均可把各分子换成 1。取任一盒 $b_1\asymp A,b_2\asymp B,b_3\asymp C$，这里 A,B,C 是二进下端点。因
$\sum_{v\asymp V}(v,n)^i/v^i\ll\tau(n)\ (i=1,2)$，各矩阵误差的 Frobenius 范数平方在该盒共 $O_\epsilon(D^2T^\epsilon)$。最后一个因子若 n=0 不使用，故必须合并 h 的正负并保留 j 的正负。所有对角的 Hermitian 主项有下界 $c_0^{\omega(b)}$，其中 $0<c_0<1$ 固定。取上述两种误差的显式上界，若任一 Frobenius 范数超过下界四分之一则标坏。对剩余 b，[Gram2 §5](agent_analytic/Gram2.md) 的实行组 Gram 逆算子范数 $\ll_\epsilon T^\epsilon$。这一步将实部、虚部分成两组同时求解。

另置 $L(b_3)=\sum_{j,h} (b_3,\mathcal D(j,h))$，和限矩形。由 $\mathcal D\ne0$ 且高度是固定幂，$\sum_{b_3\asymp C}L(b_3)\ll_\epsilon CD T^\epsilon$。若 $b< D L(b_3)T^{2\eta}$ 也标坏。后类个数至多
$$
 \ll_\epsilon \frac{D T^{2\eta}}{AB^2 C^3}
            AB\cdot CD T^\epsilon
 \ll_\epsilon D^2 T^{2\eta+\epsilon}.
$$
两种排除均可用与 m 无关的上界。故每盒坏 b 数至多
$$
 \ll_\epsilon \min(ABC,D^2 T^{2\eta+\epsilon}).                    \tag{4}
$$
对好 b，在归一化行上给零频设目标增量零，其余行设为原行和的相反数。右端二范数 $\ll_\epsilon T^\epsilon\sqrt{L(b_3)}$。以实虚 Gram 解出实列系数后，对每个分子用 (2) 及 Cauchy，权的变化至多
$$
 \ll_\epsilon T^\epsilon \sqrt{D L(b_3)/b}\ll T^{-\eta/2}.
$$
按分子反号取平均仍保留各约束，因为反号对应 $j\mapsto-j$ 并共轭。权仅使用 b 上的 CRT 坐标 $a\bar m$，以前述扭转后的行求解。故 q 上所有短非零频率同时精确消失，零行保持。坏 b 仍取原权。

## 3. 高次幂尾和

对单个 $(j,h)\ne(0,0)$，用 $M(m;j,h)$ 记 [高次素幂引理](agent_geo/DualPrime.md) 的逐素幂估计乘积，取足以覆盖 CRT 共同单位扭转的上界。对所有矩形内指数，
$$
 \sum_m M(m;j,h)m^{-s}\ll_\epsilon T^\epsilon,\qquad
 s=\begin{cases}9/20& h\ne0,\\ 51/100 &h=0.\end{cases}             \tag{5}
$$
理由如下。

- $h=0$ 时，高次幂估计 $O(p^{\nu/2-\lceil\lfloor\nu/2\rfloor/9\rceil})$ 在 $\nu\ge4$ 给绝对可和的局部尾。
- $h\ne0,\ j=0$ 用 [X.67](../phase_10_continuation/proofs/First_Harmonic.md) 的 $O(p^{\nu/6})$，有 $4(9/20-1/6)>1$。
- $jh\ne0$ 时 $p\nmid \mathcal D$ 的高次幂均 $O(1)$。其余各 p，用
$\lceil\lfloor\nu/2\rfloor/9\rceil/\nu\ge 1/19$ 对 $\nu\ge2$ 成立，$1/19>1/20$。所以每个例外素数的局部和有绝对常数界，其乘积是 $O_\epsilon(T^\epsilon)$。固定小素数的一次项可平凡估。

零频保持故不需要 (5) 在双零时成立。b 部分的原始未归一化和对单个频率至多 $O_\epsilon(T^\epsilon C^{1/2})$，因为平方模数为 $O(1)$，立方模数为 $O(\sqrt p)$，素数用 [Gram2](agent_analytic/Gram2.md)。

## 4. 弧积分的总误差

因 $F_Z=2Z+Y^2$ 离零，保留实变量 X,Y 而以 F 替 Z 后，积分对三个频率联合 Schwartz。z 非零对偶频另由 $Q/T^6$ 节省任意次。故在 $X_0\le q<2X_0\le2Q$ 中只需计
$$
 |j|\ll T^\eta X_0/T^4,\qquad |h|\ll T^\eta X_0/T^3
$$
及全局矩形截断。超出任一界时以任意次分部积分压过全部平凡代价。$h\ne0$ 部分频率个数至多常数乘 $D X_0/Q$，而 $h=0,j\ne0$ 部分至多常数乘 $D_0 X_0/Q$，其中 $D_0=T^{\delta+\eta}$。

固定一个频率。由 (4)、(5)，在指定三元盒内坏 b 对应的 q 上的原始完全和绝对和为
$$
 \ll_\epsilon T^\epsilon C^{1/2}
 \min(ABC,D^2 T^{2\eta})
 \left(\frac{2X_0}{AB^2 C^3}\right)^s
 \ll_\epsilon T^\epsilon X_0^s (D^2 T^{2\eta})^{1-s}.
$$
最后一步用 $\min(u,v)\le u^sv^{1-s}$，余因子 $B^{-s}C^{1/2-2s}\le1$。每条有 $T/q$ 因子。合计所有盒并除以 T，至多
$$
 \ll_\epsilon T^\epsilon\, D_*\,Q^{s-1}(D^2 T^{2\eta})^{1-s},
 \qquad D_*=D\ \text{或}\ D_0.
$$
在 $\eta=\epsilon=0$ 的指数分别为 $-1/10+73\delta/20$ 与 $-0.98+2.47\delta$。定理范围内二者严格负，故按 $\delta$ 选充分小正的 $\eta,\epsilon$ 仍有幂次节省。零频使用与 XIII.5 相同的有序奇异级数，证毕。

## 5. 结果与目标的距离

总弧长 $O(Q^2/T^{12})$，而 $\mathcal N_W\ll_\epsilon T^{4+\epsilon}$，后者由逐 x 除数计数即得。故真解对 (1) 的贡献只有 $O_\epsilon(T^{2\delta+\epsilon})=o(T)$。整个线性主项仍由其他整数水平贡献。不允许将 (1) 作为原题下界。
