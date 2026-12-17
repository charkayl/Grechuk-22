# 两条完整坐标轴、椭圆曲线倒数均值和移动除数

## 1. 结论与适用范围

令 $Y=T^3,\ X=T^4,\ Z=T^6=Y^2,\ C(y)=y^4+8$，采用原 z 格的 [$K_q(m,h)$](Cross_Modulus_Cancellation.md) 和 [精确平方核](Analytic_Review.md)。第 1–6 节处理 **$m=0,\ h\ne0$ 全轴**，包括所有合数、素幂和素数分母。第 7–8 节处理 **$h=0,\ m\ne0$ 全轴**，并给出两者合并后的公式。对固定光滑权 $V(v,t)$ 支于 $1/2<v<2,\ 1/2<t<2$，记
$$
 \mathcal B(Q)=T\sum_{q\ge1}\frac1q\sum_{h\ne0}K_q(0,h)
                          \widehat V_v(hY/q,q/Q).
$$
记 $\mathcal B_G$ 为以
$$
 V_*(v,t)=\int_{\mathbb R}\tau(u,v)
               G(t/\sqrt{v^4-4u^3})\,du,\qquad Q=Y^2
$$
替换 $V,Q$ 后所得的同一个和，其中 $\tau$ 如 [Analytic_Review §4](Analytic_Review.md)。因而 $\mathcal B_G$ 正是该稿 (10) 第一行的完整单轴部分，包含全部正整数 q。

**定理（分级条件）。** 用第 3 节的曲线族 GRH 和第 5 节的短同余类倒数均值假设 R。

* 只用 GRH，任意 $\epsilon>0$，一致于 $1\le Q\le Y^2$，有 $\mathcal B(Q),\mathcal B_G\ll_\epsilon T^{1+\epsilon}$。这里允许任意小正幂损失，未证明是小量。
* 用 GRH 和 R，任意固定 $0<\delta<1$，一致于 $1\le Q\le Y^{2-\delta}$，有 $\mathcal B(Q)\ll T^{1-c}$，其中 $c>0$ 可依赖 $\delta$ 及 R。特别包括预先指定的 $Q=\gamma T^4$，权和尺度均不须选择子列。
* 再用第 4 节明确列出的四次大素平方尾估计 P，则有 $\mathcal B_G\ll T^{1-c}$，且 $\mathcal B(Q)\ll T^{1-c}$ 一致于 $1\le Q\le Y^2$，某固定 $c>0$。

这里均为光滑分母权。R 是关于椭圆曲线族的特定新假设，未由 GRH 推出，也没有把任何一般 Ratios Conjecture 当成已证。主要技术差异在于控制所有分母时，显式公式中的 $-L'/L$ 要改成 $1/L$。一个平方自由模型在坏素数处会漏掉 $p^2\mid y^4+8$ 所引起的量级一项。下文给出这一问题的严格转移界。

## 2. 算术恒等式

令 $F=x^3+y^2z+z^2,\ D=C(y)-4x^3$。定义
$$
 B_q(y)=q^{-2}\sum_{a\bmod q}^{*}\sum_{x,z\bmod q}e_q(a(F-2))
       =\frac1q\sum_{x\bmod q}a_q(D),\qquad
 A_q=\frac1q\sum_{y\bmod q}B_q(y)=\frac{K_q(0,0)}q .
$$
这里 $a_q$ 用 [根数定义](Analytic_Review.md) 对任意正负判别式都成立。$B_q(y)$ 关于 q 乘性，关于 y 周期 q。由 y 方向 Poisson 反演，
$$
 \frac{\mathcal B(Q)}T=
 \frac1Y\sum_y\sum_q V(y/Y,q/Q)B_q(y)
          -\sum_q A_q\int V(v,q/Q)\,dv .                         \tag{1}
$$
同式适用于 $V_*$。等式源于 $\sum_{b\bmod q}B_q(b)e_q(hb)=K_q(0,h)$。未对整数右端取平均。

对 $p>3$ 且 $p\nmid C(y)$，记 $E_y:b^2=a^3+16 C(y)$，$a_p(y)=p+1-\#E_y(\mathbb F_p)$。代换 $a=-4x,\ b=4(2z+y^2)$ 得
$$
 B_p(y)=-a_p(y)/p,\qquad B_{p^k}(y)=0\quad(k\ge2).
$$
后式因光滑模 p 根在每层恰有 p 个提升。若 $p\mid C(y)$，奇异三次的仿射点数为 p，故 $B_p=0$。更精确地，对 $p>3$ 有
$$
 \begin{split}
 B_{p^2}(y)&=\mathbf1_{p^2\mid C(y)}-p^{-1}\mathbf1_{p\mid C(y)},\\
 |B_{p^3}(y)|&\ll\mathbf1_{p^2\mid C(y)},\\
 |B_{p^k}(y)|&\le 2p^{k/6}\mathbf1_{p^{k-1}\mid C(y)}\quad(k\ge4).
 \end{split}                                                      \tag{2}
$$
对第一式，奇异点提升数依 $p^2\mid C$ 与否为 $p^2$ 或零，其他 $p-1$ 点各有 p 个提升。一般地 $B_{p^k}$ 等于第 k 层根数除以 $p^k$ 减去上一层归一化根数。

对其余界，配方后分子和中的因子为 $e_{p^k}(-aC/4)$ 乘二次与三次单项式和。按 [X.67](../phase_10_continuation/proofs/First_Harmonic.md) 的高位求和，两单项式和乘积只依赖于 $a\bmod p$，绝对值至多 $2p^{7k/6}$，故有最后一界。$k=3$ 时三次和恒 $p^2$，二次和为常数模 $p^{3/2}$ 乘 Legendre 符号。高位求和后剩下模 p 的特征 Gauss 和，额外节省 $\sqrt p$，给第二界。对 $p=3$，同一历史证明在固定 y 上给
$$
 |B_{3^k}(y)|\ll3^{k/6}\mathbf1_{3^{\max(0,k-2)}\mid C(y)}.
$$
对 $p=2$ 仍在原格，层 $k\ge5$ 全部消失。所有这些公式仅使用模根数和完整和。


## 3. 倒数及其局部修正

令 $L_y^\sharp$ 为 $E_y$ 的非归一化 Hasse–Weil L 函数，删除 $p\mid6C(y)$ 的全部因子（即使某处最小模型好约化也删除）。写
$$
 D_y(s)=\frac1{\zeta(1+2s)L_y^\sharp(1+s)}
       =\sum_n d_n(y)n^{-s},\qquad
 \sum_q B_q(y)q^{-s}=D_y(s)\sum_r\gamma_r(y)r^{-s}.               \tag{3}
$$
暂在 $\Re s>1/2$ 或作形式 Euler 乘积理解。令 $u=p^{-s}$。在保留素数处 $D_y$ 的局部因子是
$$
 (1-u^2/p)(1-a_p(y)u/p+u^2/p).
$$
其一次项与 $1+B_pu$ 相同，二次项为零。于是该处修正因子等于
$$
 \frac{1-a_p(y)u/p}{(1-u^2/p)(1-a_p(y)u/p+u^2/p)} .
$$
对 $0\le b\le1/100$，除常数项外所有绝对系数乘 $p^{bk}$ 之和为 $O(p^{-3/2+3b})$。这是把两个多项式相减再乘绝对值收敛的逆级数，后者由 Hasse 界和两根的模长保证一致有界。在删除素数处，修正因子为
$$
                   (1-u^2/p)^{-1}\sum_{k\ge0} B_{p^k}(y)u^k .
$$
特别 $d_n,\gamma_n$ 都只依赖 $y\bmod n$，且由 (2) 有 $|\gamma_n(y)|\ll_\epsilon n^{1/6+\epsilon}$。局部卷积至多增加 $O(k+1)$ 因子。这里使用非本原 L 的原因就是让平方以上的非最小模型完全留在修正项内。

**GRH 的用法。** 假设每个上述 $E_y$ 的非平凡零点都在 $\Re s=1$。于是对于任意固定 $\sigma>0,\epsilon>0,\ |y|\le 2Y$，
$$
 |D_y(s)|\ll_{\sigma,\epsilon}
             (Y(2+|\Im s|))^\epsilon,\qquad \Re s\ge\sigma.       \tag{4}
$$
详述所需推论。标准椭圆曲线 L 的解析性质、导子 $N_y\ll (1+|y|)^8$ 见 [跨分母稿 §8](Cross_Modulus_Cancellation.md)。函数方程、Stirling 和竖带 Phragmén–Lindelöf 给固定竖带多项式上界。取 $\sigma<1/4$ 即可。在 $2+it$ 为中心、半径 $1-\sigma/4$ 的圆盘上取 $\log L_y$ 的解析支，使中心值由绝对收敛 Euler 乘积给出。实部上界 $O(\log(Y(2+|t|)))$。Borel–Carathéodory 在半径 $1-\sigma/2$ 上给模的同阶界。半径 $1/4$ 上由绝对收敛有常数界。Hadamard 三圆定理在半径 $1-\sigma$ 上遂给 $O_\sigma((\log(Y(2+|t|)))^{1-c_\sigma})$，其中 $c_\sigma>0$。取指数即得完整倒数界。删除素因子至多增加 $\prod_{p\mid6C}(1-p^{-1/2-\sigma})^{-2}\ll_\epsilon Y^\epsilon$，zeta 倒数由绝对收敛处理。

## 4. 大平方因子的确切代价

用 $\mathbf E$ 表示对所有素数处独立均匀的 $y\in\widehat{\mathbb Z}$ 取期望；对有限个周期函数的运算就是共同模数上的均值。对 $b=1/100$ 有
$$
                \mathbf E\sum_r|\gamma_r(y)|r^b\ll1.             \tag{5}
$$
事实上奇素数上 $C$ 的根均简单，故 $p^k\mid C$ 的概率至多 $4/p^k$。在坏素数上 (2) 的平方项期望 $O(p^{-2})$，立方项同阶，更高层的加权期望和为 $O(\sum_{k\ge4} p^{(1/6+b)k-k+1})$。额外的 $(1-u^2/p)^{-1}$ 以概率 $O(1/p)$ 出现，非常数项期望是 $O(p^{-2+2b})$。三进尾同样收敛。乘上好处修正项得 (5)。

**整数平均引理。** 对任意固定 $\delta>0$ 及 $R\le Y^{2-\delta}$，有
$$
 \frac1Y\sum_{Y/2<y<2Y}\sum_{r\le R}|\gamma_r(y)|r^b
                        \ll_{\delta,\epsilon}Y^\epsilon          \tag{6}
$$
对某 $b=b(\delta)>0$ 和每个 $\epsilon>0$ 成立。若只需 $b=0$，则 $R\le Y^{2+\nu}$ 时右端可用 $O_\epsilon(Y^{\nu/2+\epsilon})$，对固定 $0\le\nu\le1$ 均成立。这两句无条件。

另列四次尾假设 **P**。存在 $e_0,e_1>0$，使
$$
 \#\{Y/2<y<2Y:\ p^2\mid y^4+8
                   \text{ 对某素数 }p>Y^{1-e_0}\}\ll Y^{1-e_1}.
$$
则 (6) 还有某个固定 $b,\nu>0$ 可取 $R=Y^{2+\nu}$。

关于 P 的资料，见 [OpenAI 四次方自由值预印本第 5、46–47 页](https://raw.githubusercontent.com/openai/math/main/preprints/Squarefree-values-of-quartics-and-power-free-values-of-polynomials-September-24-2026/manuscript.pdf#page=46)。其命题 1.4 对一般四次不可约多项式的字面范围为 $p>N$，命题 12.2 的下端 $N^{1-10^{-6}}$ 字面针对 $n^4+1$。$n^4+8$ 本原不可约，因为任一根的二进赋值是 $3/4$，有理因子常数项要求根数为四的倍数。第 47 页的扩区间理由只用 $p^2>N$、避开固定坏素数及同一个四次参数格，看来适合该多项式。鉴于尚未逐节复核新预印本和跨多项式的扩展，本文明确保留 P 为条件，尤其不由单纯的平方自由密度推断幂次尾界。

**证明 (6)。** 可先把好素数修正和坏处的 $(1-u^2/p)^{-1}$ 卷积取绝对值全和，损失
$\ll\prod_{p\mid6C(y)}(1-p^{-1+2b})^{-1}\ll_\epsilon Y^\epsilon$。2、3 的低层同样可吸收。坏素数 $p>3$ 的二次系数中 $p^{-1}\mathbf1_{p\mid C(y)}$ 的绝对卷积代价也至多 $Y^\epsilon$。因此余下只须考虑
$$
              r=d^2 n,\quad d^2\mid C(y),\quad(d,n)=1,           \tag{7}
$$
其中 d 平方自由、素因子大于 3，n 的各非零指数 $k\ge3$，只含奇素数。每个 $p^k\parallel n$ 附带条件 $p^{k-1}\mid C(y)$，在 3 处改为 $3^{k-2}\mid C(y)$。合并模数记为 $l(n)$。对应权的绝对值至多乘性 $M(n)$，其在 $p>3$ 处可取 $M(p^3)=2,\ M(p^k)=2p^{k/6}$（$k\ge4$），在 3 处取 $O(3^{k/6})$。由 Euler 乘积
$$
 \sum_n \frac{M(n)4^{\omega(n)}}{n^{.45}}<\infty,\qquad
 \sum_n\frac{M(n)4^{\omega(n)} n^{.01}}{l(n)}<\infty .            \tag{8}
$$
首式最紧的高层是 $4(.45-1/6)>1$，三次层为 $3\cdot .45>1$。

对每个 $d,n$，实区间内 (7) 和 $l(n)\mid C$ 的频率至多
$O(4^{\omega(dn)}((d^2l(n))^{-1}+Y^{-1}))$。第一项乘 $r^b M(n)$ 后由 (8) 及 d 上绝对收敛得 $O(1)$。第二项总计
$$
 \ll_\epsilon Y^{-1+\epsilon} R^{1/2+b}
                  \sum_n M(n)4^{\omega(n)}n^{-1/2}
 \ll_\epsilon Y^{-1+\epsilon} R^{1/2+b}.                          \tag{9}
$$
取 $b<\min(.01,\delta/10)$ 或 $b=0$ 得前两句。

用 P 时，取 $0<\lambda<\min(.01,e_0/10,e_1/10)$。在 $n>Y^\lambda$ 上 (9) 还节省 $Y^{-.05\lambda}$，由 (8) 即得。若 $n\le Y^\lambda,\ d\le Y^{1-2\lambda}$，第二项直接为
$$
 \ll_\epsilon R^bY^{-2\lambda+.45\lambda+\epsilon}.
$$
余下 $d>Y^{1-2\lambda}$。或者有素因子 $p>Y^{1-4\lambda}$，用 P；或者顺次相乘到首次超过 $Y^{2\lambda}$ 得一个除数 $Y^{2\lambda}<D\le Y^{1-2\lambda}$。对 $D^2\mid C(y)$ 作上述区间根计数并求和，例外 y 的比例 $\ll_\epsilon Y^{-2\lambda+\epsilon}$。每个 y 有 $Y^\epsilon$ 量级上界的 d,n 选择，因为 d 和 $l(n)$ 都是 $C(y)$ 的除数，且 n 可由 $l(n)$ 恢复。每项 $M(n)\ll_\epsilon Y^{\lambda/6+\epsilon}$。故总损失至多 $O_\epsilon(R^b Y^{-2\lambda+\lambda/6+\epsilon})$。取 $\nu,b>0$ 充分小使 $\nu/2+(2+\nu)b<.04\lambda$，即得 (6) 的末句。


## 5. 只涉及曲线倒数的条件和推论

对整数 $l\ge1$ 及模 l 的类 a，令
$$
       \mathcal D_{l,a}(s)=
       \sum_{n\ge1}\frac{\mathbf E[
                 \mathbf1_{y\equiv a\bmod l}d_n(y)]}{n^s}.
$$
这里先对系数作有限平均，未假设随机 Euler 乘积存在。在 $\Re s\ge\sigma>0$ 此级数绝对收敛，且
$$
                   |\mathcal D_{l,a}(s)|
                          \ll_{\sigma,\epsilon}l^{-1+\epsilon}.    \tag{10}
$$
事实上 $p\nmid 6l$ 处的一次项均值为 $A_p\ll1/p$，见 [X.65](../phase_10_continuation/proofs/Singular_Series.md)。二次项为 $-1/p$ 乘坏素数事件，均值 $O(p^{-2})$，更高项 $O(p^{-3/2})$，次数至多四。$p\mid l$ 处条件化后用局部绝对系数和 $1+O(p^{-1/2})$，乘积 $\ll_\epsilon l^\epsilon$。最后乘类概率 $1/l$。

**假设 R。** 存在固定 $0<\eta<1$，使对每个充分小的固定 $\sigma>0$，有非负常数 $A=A(\sigma)$，对 $\Re s=\sigma,\ l\le Y^\eta$，任一类 a，任一实区间 $J\subset(1/2,2)$，一致满足
$$
 \left|\frac1Y\sum_{\substack{y/Y\in J\\y\equiv a\bmod l}}D_y(s)
              - |J|\mathcal D_{l,a}(s)\right|
          \ll_\sigma Y^{-\eta}(1+|\Im s|)^A .                     \tag{R}
$$
这里 $D_y$ 是 (3) 里的椭圆曲线倒数，实部小于绝对收敛线时由解析延拓定义。R 不含平方标签、原格整数点、加性频率或分母区间。其右侧允许小模数非均匀性，$\eta$ 必须在 $\sigma\downarrow0$ 时保持正下界。与相关研究背景可比较 [David、Huynh 和 Parks 的椭圆曲线族比值猜想应用](https://link.springer.com/article/10.1007/s40993-015-0005-7)。R 指定了本题等 j 不变量的六次扭曲族、非本原局部项、短同余条件及误差，不能直接引用该文得到。

作为校验，若将 R 的线改为任意固定 $\sigma>1/2$，则可无条件取依赖 $\sigma$ 的正 $\eta$。因为 $|d_n(y)|\ll_\epsilon n^{-1/2+\epsilon}$，对 $n\le Y^{1/4}$ 用周期 $[l,n]$ 的区间平均误差 $O([l,n]/Y)$ 乘系数上界，对余项绝对求和即可。R 的难处正是移到靠近中心的线仍保有固定幂次节省。

## 6. 从 R 转到完整单轴

以下固定 $Q\ge1$，先证明光滑段。写
$\widetilde V(v,s)=\int_0^\infty V(v,t)t^{s-1}dt$。
在任何固定竖带内它和 v 的一阶导数均快速衰减。由 (3)，(1) 第一项等于
$$
 \sum_{r\le 2Q}\frac1Y\sum_y\gamma_r(y)
               \sum_n d_n(y)V(y/Y,rn/Q).
$$
对内和 Mellin 反演，先在 $\Re s=1$ 上，再由 (4) 移至 $\Re s=\sigma>0$，得
$$
 \sum_{r\le 2Q}\frac1{2\pi i}\int_{(\sigma)}(Q/r)^s
    \frac1Y\sum_y\gamma_r(y)\widetilde V(y/Y,s)D_y(s)\,ds.        \tag{11}
$$
对 (1) 第二项，先用 $\mathbf E B_q=A_q$ 作相同展开，按 $\gamma_r$ 的周期分组。由 (10)，其表达式正是 (11) 中的内均值替换为
$$
 \sum_{a\bmod r}\gamma_r(a)\mathcal D_{r,a}(s)
                           \int\widetilde V(v,s)\,dv.             \tag{12}
$$
这里所有移线均只在 $\Re s>0$ 内进行，未越过椭圆曲线中心零点。

先只用 GRH。对 (11) 取绝对值，由 (4)、(6) 后关于 $b=0$ 的界，在 $2Q\le Y^{2+\nu}$ 时得 $\ll_{\epsilon,\sigma} Q^\sigma Y^{\nu/2+\epsilon}$。对 (12) 用 (10)、(5) 得 $\ll_{\epsilon,\sigma}Q^\sigma Y^\epsilon$。任取 $\sigma,\nu$ 小即给第一条的分段界。

若 (6) 在 $R=2Q$ 有某固定 $b>0$，取 $0<\kappa<\eta/10$。对 $r>Y^\kappa$，用 (4)、(6) 及 (10)、(5) 直接控制两项，合计
$$
                     \ll Q^\sigma Y^{-\kappa b+\epsilon}.
$$
对较小 r 利用 $\gamma_r$ 的周期，逐类套用 R，区间权由一次分部求和换成 $\widetilde V$。其任意阶竖向衰减吸收 R 中的多项式。因 $\sum_{r\le Y^\kappa}\sum_{a\bmod r}|\gamma_r(a)|\ll Y^{3\kappa}$，两项之差至多
$$
                     \ll Q^\sigma Y^{-\eta+3\kappa}.
$$
取足够小的固定 $\sigma,\epsilon$，在 $Q\le Y^3$ 内上述界均节省固定正幂。对 $Q\le Y^{2-\delta}$ 可在 (6) 中用 $\delta/2$，对 $Q\le Y^2$ 扩展到 $Q\le Y^{2+\nu/2}$ 用 P，分别得到两条条件结论。

最后 $V_*$ 用光滑二进分割。对尺度 Q，权为
$\varphi(t)V_*(v,tQ/Y^2)$，其中 $\varphi$ 是固定支于 $(1/2,2)$ 的分割函数。所有所需光滑半范对 Q 一致，因为 G 在原点光滑且无穷处连同各阶导数快速衰减。对 $Q>Y^{2+\nu/2}$ 用 (1) 及平凡界 $|B_q|\le q$，可压到任意负幂。其余至多 $O(\log Y)$ 段，吸收入任意小幂损失。仅用 GRH 时 $\nu$ 依所求 $\epsilon$ 取得足够小。证毕。

## 7. 另一轴为何不能直接照搬

对 $h=0$ 连续化 y，固定 x。令 $B'_p(x)=p^{-1}\sum_{y\bmod p}(\frac{y^4+8-4x^3}{p})$ 于 $p>3$。好素数处光滑射影四次模型在无穷有两个点，故 $B'_p=-(1+a'_p)/p$，其中 $a'_p$ 是该亏格一曲线的迹。若 $p\mid x^3-2$，则恰有
$$
                           B'_p(x)=1-1/p .
$$
即使只考虑平方自由分母，一次项也包含 $p\mid x^3-2$ 的整除事件。在 $p>3,\ p\equiv2\bmod 3$ 中该事件概率恰为 $1/p$，其和发散。因此照搬 (5) 而只改一两个固定 zeta 因子无法得到同样的绝对收敛。具体地，取任何不随 x 变化的局部一次修正 $O(1/p)$，再加有界个椭圆曲线标准倒数局部一次项 $O(1/\sqrt p)$，在该事件上剩余仍至少 $1/2$，故其绝对期望不可和。这一轴需另行处理移动除数结构。

**第一轴的结论边界。** 本文没有得到无条件的 $o(T)$。GRH 对完整 $m=0$ 轴给出的首个界消除了固定正幂的指数差，R 和 P 提供一个可独立检验的进一步门槛。建议作为 B 级方法结果，独立反向审查待完成。

## 8. 另一轴的处理与精确的移动除数条件

第 7 节的障碍可以通过**分离一项明确的除数和**处理。记 $\mathcal B'(Q)$ 为以 $h=0,\ m\ne0$、$mX/q$、第一实变量 $u\in(-2,-1/2)$ 代替第 1 节对应变量的和。相应的 $\mathcal B'_G$ 使用
$$
 V'_*(u,t)=\int\tau(u,v)G(t/\sqrt{v^4-4u^3})\,dv,\quad
 Q=Z=X^{3/2}.
$$
置 $c(x)=2-x^3$，用曲线 $E'_x:V^2=U^3-16c(x)U$，其非本原 L 函数同样删除 $p\mid6c(x)$ 的所有局部因子。

**补充定理。** 假设这一曲线族的 GRH。任意 $\epsilon>0$，一致于 $1\le Q\le X^{3/2}$，有
$$
             |\mathcal B'(Q)|+|\mathcal B'_G|\ll_\epsilon T^{1+\epsilon}.
$$
若再用下述 R'，则右侧可改为 $O(T^{1-c})$，某个固定 $c>0$，无需 P。

**局部项。** 定义 $B'_q(x)=q^{-2}\sum_{a\bmod q}^{*}\sum_{y,z\bmod q}e_q(a(F-2))$。在 $p>3,\ p\nmid c(x)$ 处，令 $w=2z+y^2,\ U=2(w+y^2),\ V=2Uy$，可逆地把 $w^2=y^4+4c(x)$ 送到 $E'_x$ 的 $U\ne0$ 仿射部分。这也给第 7 节好素数的点数公式。好素数高层为零。对 $p>3$ 其余局部项有
$$
 \begin{split}
 B'_{p^2}&=\mathbf1_{p^2\mid c}-p^{-1}\mathbf1_{p\mid c},\\
 |B'_{p^3}|&\ll\mathbf1_{p^2\mid c},\\
 |B'_{p^k}|&\ll p^{k/4}\mathbf1_{p^{k-1}\mid c}\qquad(k\ge4).
 \end{split}                                                       \tag{13}
$$
第一式仍由唯一奇异点的提升给出。配方后的二、四次单项式和只依赖单位 $a\bmod p$，因为 $1+p\mathbb Z_p$ 上四次幂映射可逆。四次和对 $k\ge2$ 在单位变量处由高位平移消失，非单位处 $k=2,3$ 给 $p^{k-1}$，$k\ge4$ 给 $p^3$ 乘 $k-4$ 层，首层 Weil 界 $\le3\sqrt p$，故四次和 $\ll p^{3k/4}$。二次和模为 $p^{k/2}$，在 $k=3$ 时再对 $a\bmod p$ 作二次 Gauss 和得额外 $\sqrt p$ 节省。其余指数及支撑由高位求和给出。

$p=3$ 亦可配方，且立方模九只能为 $0,\pm1$，故 $v_3(c)\le1$，在 $k\ge3$ 为零。$p=2$ 时 $v_2(c)\le1$。当 $k\ge6$，奇 y 由 z 平移 $2^{k-1}$ 消失，偶 $y=2v$ 后有 $z^2+y^2z=(z+2v^2)^2-4v^4$。二、四次单项式和只依赖 $a\bmod16$，因为 $1+16\mathbb Z_2$ 中均有四次根（对 $((1+4t)^4-1)/16$ 用 Hensel）。按 a 的高位求和要求 $2^{k-4}\mid c$，不可能。

**有选择地保留一次项。** 写
$$
 D'_x(s)=\frac{1}{\zeta(1+s)\zeta(1+2s)L_x^{\prime\sharp}(1+s)},
 \qquad H_l(x,s)=\sum_{\substack{d\mid c(x)\\(d,6l)=1}}\mu^2(d)d^{-s}.
$$
对每个素数用变量 $u=p^{-s}$，把 $\sum_k B'_{p^k}u^k$ 除以 $D'_x$ 的局部因子，得到局部级数
$$
     1+\mathbf1_{p>3,\ p\mid c(x)}u+\sum_{k\ge1}\gamma'_{p^k}(x)u^k .
$$
对 $p>3$ 有 $\gamma'_p=0$，坏素数处因 $B'_p=1-1/p$ 且 $D'_x$ 一次项为 $-1/p$。乘性延拓 $\gamma'$。展开时，每个 p 或选前两项，或选一次修正级数，故
$$
 \sum_q B'_q(x)q^{-s}
      =D'_x(s)\sum_{r\ge1}\gamma'_r(x)r^{-s} H_r(x,s).             \tag{14}
$$
若直接把 $\prod_{p\mid c}(1+p^{-s})$ 除出去，其倒数在 $\Re s<0$ 失去绝对收敛。式 (14) 中与 r 互素的限制避免了这一错误。

**修正项界。** 有 $|\gamma'_r(x)|\ll_\epsilon r^{1/4+\epsilon}$，并对 $b=.005$ 有
$$
 \mathbf E\sum_r|\gamma'_r|r^b\ll1,\qquad
 \frac1X\sum_{-2X<x<-X/2}\sum_{r\le X^{1.6}}|\gamma'_r(x)|r^b
                                           \ll_\epsilon X^\epsilon. \tag{15}
$$
详证如下。好素数的分母多项式为
$(1-u/p)(1-u^2/p)(1-a'_p u/p+u^2/p)$。常、一次项与分子相同，二次系数 $\ll p^{-3/2}$，更高项加权后也为 $O(p^{-3/2+3b})$ 或更小量级。好处绝对收敛。坏处先考虑 $p>3$，用 $A=(1-u/p)(1-u^2/p)$。修正级数是
$$
          A^{-1}\left(\sum_k B'_{p^k}u^k-(1+u)A\right).
$$
括号内常数和一次项消失，从二次至四次除去 $B'_{p^k}$ 的系数均为 $O(1/p)$。在 $p\mid c$ 的事件上这几项及 $A^{-1}$ 仅损失 $\prod_{p\mid c}(1+O(p^{-1+4b}))\ll_\epsilon X^\epsilon$，这里可以将每个局部绝对值级数上界用非负系数卷积扩张。对有限的 2、3 同理，因高层原系数终止且 $A^{-1}$ 在 $|u|\le p^b$ 上绝对收敛。剩余恰是 (7) 的模型，其中 $d^2\mid c(x)$，奇素数 $p>3$ 的 $p^k\parallel n$ 满足 $k\ge3,\ p^{k-1}\mid c(x)$，权 $M(p^3)=O(1),\ M(p^k)\ll p^{k/4}$ 于 $k\ge4$。$c$ 模 $p>3$ 至多三个单根。第一期望项仍收敛，因为
$$
 \sum_n M(n)3^{\omega(n)}n^b/l(n)<\infty .
$$
额外 $O(1/p)$ 的局部项也因坏事件概率 $\le3/p$ 而期望可和。第二项照 (9) 估，注意此时 $\sum_n M(n)3^{\omega(n)}n^{-.51}<\infty$，在 $k=4$ 最紧处 $4(.51-1/4)>1$。故误差至多 $X^{-1+\epsilon}(X^{1.6})^{.51+b}$，仍有幂次余量。这就证明 (15)。

**假设 R' 及证明收尾。** 将 (R) 中 $Y,y,J$ 换成 $X,x,J\subset(-2,-1/2)$，$D_y$ 换成 $D'_x(s)H_l(x,s)$。以此乘积的 Dirichlet 系数定义相应的 $\mathcal D'_{l,a}$，仍先对各个系数取周期均值。所得到的假设称为 R'，要求相同的量词，常数不必相同。它只多出一个可明确求值的平方自由除数和。

对 $p\nmid6l$ 处该乘积的一次项均值为 $A_p$，因为 (14) 中 $\gamma'_p=0$。高次项的均值绝对值之和 $\ll p^{-3/2}$：好处用刚才的多项式，坏处除了一次项外所有项皆 $O(1/p)$，事件概率 $\ll1/p$。对 $p\mid l$，$H_l$ 恰无局部因子，故条件绝对和 $1+O(p^{-1/2})$ 一致成立。得到与 (10) 完全相同的结论。又 $|H_l|\le\tau(c(x))\ll_\epsilon X^\epsilon$ 在 $\Re s>0$ 一致成立，导子仍为 X 的有界次幂，故这一族 GRH 给出 (4) 的对应界。

现在 (11) 中的 $D_y$ 换为 $D'_xH_r$，(12) 中使用 $\mathcal D'_{r,a}$。因为 r 正是 (14) 的除数排除模数，R' 恰好适用。用 (15) 处理 $r>X^\kappa$；小 r 上 $\sum_{r\le X^\kappa}r^{1+1/4+\epsilon}\ll X^{3\kappa}$。其余逐项同第 6 节，二进分割可一直取到 $2Q\le X^{1.6}$，大于此范围的高斯尾为任意负幂。得到补充定理。

**两轴合并。** 只用两族 GRH，在原格精确主项公式中两个非零单轴部分合计 $O_\epsilon(T^{1+\epsilon})$。再用 R、R'、P 时，存在 $c>0$ 使
$$
 \mathcal N_T=T\mathfrak S\int\tau+
     T\sum_{q\ge1}\frac1q\sum_{mh\ne0} K_q(m,h)
       \widehat H_{q,T}(mX/q,hY/q)+O(T^{1-c}),
$$
$H_{q,T}$ 沿用 [Analytic_Review §5](Analytic_Review.md)，与本节除数和 $H_l$ 无关。没有对双非零频和作符号断言。本稿的两条有条件结论、(6)、(15) 均待独立反向审查。

## 9. 原弧簇的硬分母截断

第 1、8 节的 **GRH 条件 $O_\epsilon(T^{1+\epsilon})$** 界还允许在 q 上另加任意一个区间的硬截断，甚至在 $G$ 版本中也允许。特别可用于 [Analytic_Review (7)](Analytic_Review.md) 的 $I_T(KZ)$，取权为 $\tau$ 沿对应连续坐标的积分，然后按 q 光滑分段再保留 $q\le KZ$。$K>0$ 固定。两轴的幂次节省若也要保持此硬截断，则下述证明需 R、R' 中 $A$ 可取任意小正数，并保持 $\eta$ 不变，常数允许依赖 A。

只证一个光滑段。$Q\ge2$ 时将截断的两个端点移至最近合适的半整数，使所含整数不变。在 $t=q/Q$ 上与半径 $1/(4Q)$ 的固定缩放光滑概率密度卷积，得到 $\chi_Q(t)$。在整数 q 上其值与原截断精确相同。取 $V(v,t)\chi_Q(t)$ 代替 V。其 t 的 j 阶导数的一范数在 $j\ge1$ 时为 $O_j(Q^{j-1})$，对 v 再求一次导数亦然，零阶为 $O(1)$。因 t 支于固定正紧集，Mellin 变换及其 v 一阶导数在 $\Re s=\sigma$ 上均为
$$
      \ll_{\sigma,B}(1+|\Im s|)^{-1}(1+|\Im s|/Q)^{-B}
$$
对每个固定 B 成立。使用 (4) 或同类 GRH 界时，积分只多付 $O_\epsilon(Q^\epsilon)$。若 R、R' 中 A 可以任意小，则同样处理小 r，损失吸入原有幂次余量。$Q<2$ 时只有有界个 q，可直接用 Poisson 快速衰减。对于 $\tau$ 权的 $I_T(KZ)$，所有二进段满足 $Q\ll_K T^6$，仍在 (6)、(15) 允许的扩充范围内。证毕。

此处强化对大虚部的均值要求有实际代价，不能从固定的多项式增长指数 A 自动取得。也没有把全部整数分母区间的结论换成只保留素分母时的结论。
