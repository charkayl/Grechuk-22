# 固定整数目标在远分母上的纯双非零频公式

这里给出与 [完整轴估计](Axis_Cancellation.md) 不同的方案。允许有符号计数权。无条件把两条坐标轴同时精确消掉，在短端保留可计算的正主项，在长端只留下双非零频。代价是把主要分母从 $T^6$ 推到 $T^{9+o(1)}$。并未证明新误差满足所需的单侧界。

## 1. 定理

采用原 z 格的 [$K_q(m,h)$](Cross_Modulus_Cancellation.md) 和 [解析核记号](Analytic_Review.md) §§3–5。取 $X=T^4,Y=T^3,Z=T^6$。固定非零非负紧支光滑函数
$U\in C_c^\infty((-1,-1/2)),\ V\in C_c^\infty((1/2,1))$，取 Gevrey 阶 2，即每个函数的 j 阶导数上界为 $C^{j+1}(j!)^2$。置
$$
 \phi(u,v)=-U'(u)V'(v),\qquad d_\infty=(v^4-4u^3)^{1/2},\qquad
 d=(v^4-4u^3+8/Z^2)^{1/2}.
$$
两函数 d 在整个支集附近光滑一致有正下界。记固定整数目标的有符号命中数
$$
 S_\phi(T)=\sum_{x,y\in\mathbb Z}\phi(x/X,y/Y)\mathbf1_\square(y^4-4x^3+8).
$$
下文给出固定偶实函数 g，$G_k(t)=\sum_{b\ge1}k(b^2t)$，$t>0$，$\widehat{\ }$ 取 $e(-tx)$ 约定。设
$$
 L=Y/(\log T)^6,\qquad Q=Z^2/L=T^9(\log T)^6,\qquad \alpha=L/Z .
$$
则对一切充分大 T 有
$$
 \begin{aligned}
 \frac{S_\phi(T)}T
   &= M_\phi+\mathcal E(T)+O_\epsilon(L^{-1/3+\epsilon}),\\
 M_\phi&=\mathfrak S\int\frac{\phi(u,v)}{d_\infty(u,v)}\,du\,dv>0,\\
 \mathcal E(T)&=2\alpha\sum_{q\ge1}\frac{G_{\widehat g}(q/Q)}q
   \sum_{mh\ne0} K_q(m,h)\widehat\phi(mX/q,hY/q).
 \end{aligned}                                                     \tag{1}
$$
$\mathfrak S>0$ 是 [X.65](../phase_10_continuation/proofs/Singular_Series.md) 原格按分母顺序的常数。对任何固定 $\eta>0,\ A>0$，可将最后的和限于
$$
 Q T^{-\eta}<q<Q T^\eta,\qquad
 0<|m|\le T^\eta q/X,\qquad 0<|h|\le T^\eta q/Y                   \tag{2}
$$
且误差 $O_{\eta,A}(T^{-A})$。除 $G_{\widehat g}$ 外的实变换完全分离为两个单变量变换。条件
$\limsup_{T\to\infty}\mathcal E(T)>-M_\phi$
足以解出无限性，且将给出无界子列上的线性下界。只为了一条新点，直接在 (1) 中压过带误差的负主项即可。无此条件的证明。

## 2. 实函数的选择及两尺度恒等式

选实偶二阶 Gevrey 紧支光滑函数 g 满足
$$
 g(0)=1,\qquad \int_0^\infty g(t)dt=0,\qquad
                       \int_0^\infty g(t)t^{-1/2}dt=0.             \tag{3}
$$
具体先用 $b(t)=\exp(1-1/(1-t^2))$ 于 $|t|<1$，外延零。再用两对关于零对称、正半轴支集严格分离且不含零的 b 的缩放平移，调整后两矩。因 $t^{-1/2}$ 严格递减，二阶线性系数阵可逆。Gevrey 界可直接用 Cauchy 导数估计，在距端点 e 的位置取半径 $e/4$，$\Re(1/(1-z^2))\gg1/e$，故 j 阶导数为 $O(j!(4/e)^j\exp(-c/e))$，优化 e 即得。U、V 也可取缩放平移的 b。

有 $\widehat g(0)=0,\ \int_0^\infty\widehat g(t)t^{-1/2}dt=0$。后式由
$\int_0^\infty s^{-3/4}e^{-\pi s t^2}ds=C|t|^{-1/2}$
及高斯变换得到，把 s 换为 $1/s$ 即可，两侧绝对积分有限。令 $\Phi_k(x)=k(x^2)$，对 $k=g,\widehat g$ 都是积分零的偶 Schwartz 函数。Poisson 给
$$
       G_k(t)=-k(0)/2+t^{-1/2}
                    \sum_{j\ge1}\widehat\Phi_k(j/\sqrt t).         \tag{4}
$$
故 $G_g+1/2,\ G_{\widehat g}$ 在零点平坦，两核在无穷处急降，$G_g$ 还有紧支集。每阶导数的结论由求导和绝对收敛同样成立。

对支集内的每一对整数 x,y 取 $D=Z^2d^2$，其为正判别式。用 [Analytic_Review §3.2](Analytic_Review.md) 证明的自对偶系数 $\lambda_n(D)$ 和 $\lambda_0=\sqrt D\,\mathbf1_\square(D)$，对实函数 $g(t/(\alpha d))$ 作该处的 Poisson 变换。变换函数为 $\alpha d\widehat g(\alpha d t)$，其零点为零。由于 $d$ 依赖 x,y，此处在每个 D 上分别使用恒等式。分离零项再按 $n=b^2q$ 合并，有
$$
 \mathbf1_\square(D)=\frac2Z\sum_{q\ge1} a_q(D)
 \left[\alpha G_{\widehat g}(q/Q)-d^{-1}G_g(q/(Ld^2))\right].       \tag{5}
$$
这里 $a_q$ 是原格 z 根数作 Möbius 反演得到的系数。最关键的缩放是长端实核**完全不依赖 d**。给定 T，所有换序均由急降和系数的多项式上界保证。

## 3. 频率消除与短端的定量主项

将 (5) 乘 $\phi$，对 $x,y$ 求和，按 [Analytic_Review (9)](Analytic_Review.md) 逐 q 作二维 Poisson。长端中 $\int U'=\int V'=0$，故只要 $mh=0$ 就逐项为零，恰得 (1) 的 $\mathcal E(T)$。因 $G_{\widehat g}$ 在两端的任意幂衰减及 $\widehat\phi$ 快速衰减，配合 $|K_q|\le q^2$，绝对值求和即可得 (2)。具体任取 $B>2$，每一维的整数频率绝对和由 $O_B(1+q/X)$ 或 $O_B(1+q/Y)$ 所界，删去超过 $T^\eta$ 倍带宽的部分再额外得到任意固定幂 $T^{-\eta B}$；q 两侧同样任取衰减幂即可。

短端的二维权是 $-2\phi d^{-1}G_g(q/(Ld^2))$，只需 $q\ll L$。为保证一致的高阶导数估计，不用 (4) 的余项求导。把 $G_g$ 直接拆成 $O(\sqrt{L/q})$ 个 $g(b^2q/(Ld^2))$ 的和。每一项连同 $-2\phi/d$ 的任一单坐标 j 阶导数都为 $O(C^{j+1}(j!)^2)$，常数一致。事实上 $b^2q/L=O(1)$，在支集附近 $d^{-1},d^{-2}$ 有固定复邻域解析界。链式法则中，外函数 r 阶导数除 $r!$ 至多 $C^{r+1} r!$，乘内函数增量的 r 次幂在 j 次的系数至多 $C^{j+r}\binom{j-1}{r-1}$。求和再乘 $j!$ 即得。有限乘积和 U、V 的一次导数只需放大 C。分部积分 j 次，在较大频率 $\xi$ 上取 $j\asymp c\sqrt{|\xi|}$，c 充分小，给
$$
          \ll \sqrt{L/q}\exp(-c'\sqrt{\max(|m| X,|h|Y)/q}).
$$
非零频上 $Y/q\gg(\log T)^6$，抽出半数指数后余下频率绝对和有界。故整个短端非零项为 $O_A(T^{-A})$。

记
$$
 J_T(s)=-2\int\frac{\phi}{d}G_g(s/d^2)\,du\,dv,\qquad
 A_q=K_q(0,0)/q.
$$
短端零频给 $\sum A_q J_T(q/L)$。由 (4)，$J_T(0)=\int\phi/d$，其导数在零点一致平坦，支集有统一上界。用 [XIII HardTail H1](../phase_13/agent_analytic/HardTail.md) 的有序尾和界和分部求和，得到
$\mathfrak S J_T(0)+O_\epsilon(L^{-1/3+\epsilon})$。又 $J_T(0)=\int\phi/d_\infty+O(Z^{-2})$。最后两次分部积分给
$$
        \int\phi/d_\infty
        =-\int UV\ \partial_u\partial_v(d_\infty^{-1})
        =36\int UV\, u^2 v^3 d_\infty^{-5}>0 .
$$
这证明 (1)。若只用 X.65，尾项指数可换成 $1/6$，仍足够保证主项正性。若 (1) 的实数左端有正下界，由 $\phi$ 有界及支集，$N(T)\gg T$ 沿该子列，且 $|x|>T^4/2$ 保证新点。

## 4. 不能误读的代价

1. 这里对同一个目标和同一个 T 证明 (1)。没有对右端作平均，也没有控制原来指定光滑正权下的两条轴。换权和改变检测尺度都是必要步骤。若 $\phi$ 要求非负且非零，就不能同时有行列积分为零。
2. (2) 中实际频率长度达到 $T^{5+o(1)}, T^{6+o(1)}$。假使只用 $|K_q|\ll q^{o(1)}$ 这样的逐项界，归一后绝对质量上界仍在 $T^{8+o(1)}$ 量级。这里仅为估算，未假设该点值界对每个 q 都成立。不能从消去双轴断言指数缺口已缩小。普通 $q\asymp T^4$ 单片的结果也无法控制新的远分母段。
3. 这是一个把目标置于新频段的精确检测公式。仅将 (5) 倒用就会回到原判定问题，不能作为独立的正性证据。对没有先验真实命中下界的情形，下一步必须估计 (2) 中仍含 $F-2$ 的双非零频率。
