# B22 独立复审 X.65、X.66 及附录 X.69

**签署意见。** Singular_Series.md 与 Major_Arcs.md 通过。以已核 X.64 为输入，分母自然顺序、按素数递增的乘积、坏素幂校正、实区间归一化和主弧误差均一致。附录 X.69 改变分母接近上界处的弧宽，保留原加权指数和及弧内的普通积分，给更小的误差。三个结论均未给出余弧的下界。

## 一、X.65 的自然顺序

1. 先对所有 $a\bmod q$ 求和得到 $qN(q)$。按 $a/q$ 的既约分母 $d$ 分组，剩余向量重复 $(q/d)^3$ 次，故 $\sum_{d\mid q}A_d=N(q)/q^2$。右端乘性给左侧系数乘性。X.64 给
$$
 A_p=a_p/p,\quad A_{p^r}=0\ (p>3,\ r\ge2),\qquad
 A_2=A_3=0,\quad A_4=-1/4,\quad A_9=-1/9.
$$
更高 2、3 幂均为零。因而 $g(q)=qA_q$ 的这两个局部多项式均为 $1-Z^2$，在 $s=1$ 给 $3/4,8/9$。其余局部因子有非奇异解 $(1,0,1)$，均严格正。

2. 在包含 X.64 两条有限特征的固定有限 Galois 扩张内作诱导，得到维数 2 与 4 的表示，令直和为 $\rho$。对 $p>3$，$\operatorname{tr}\rho(\operatorname{Frob}_p)=a_p$。基域正规，故 Frobenius 在相应陪集上的不动点非空当且仅当完全分裂，此时逐个给出一次素理想。两条源特征非平凡，故两诱导迹的群平均均为零。已核对 [Shute 定理 5.6，第 37 页](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/967CC74D681A1832C0AA219B4DF1A6CB/S1474748025000076a.pdf/polynomials_represented_by_norm_forms_via_the_beta_sieve.pdf#page=37) 的固定域误差，各共轭类误差可取 $O(\pi(x)/\log^2 x)$，足够得到 $\sum_{3<p\le x}a_p\ll x/\log^2 x$。部分求和给 $\sum a_p/p$ 收敛，二次以上对数余项由 $|a_p|\le6$ 控制。正因子按素数递增的乘积因此存在且非零。未在这里把乘积展开成自然级数。

3. 射线类特征在各自的基域 $J=K,L$ 上定义，使用的是源特征的阿贝尔商。[Artin 互反及射线类群表述](https://math.mit.edu/classes/18.785/2021fa/LectureNotes21.pdf#page=10) 给某固定模数。因为只在 2、3 处可能分歧，可用导子并补齐这两处的素理想。即使另取带有限多个额外素位的模数并将这些位从两条理想级数去掉，只改变有限个校正因子。Minkowski 界在两域分别至多 $2\sqrt3/\pi,\ 18/\pi^2$，均小于 2。故主理想表示足够，模数剩余单位群到射线类群满射，拉回的特征非平凡，给不可逆类权零后全剩余类权和为零。

4. $K$ 取圆盘，非零主理想重数为单位数。$L$ 的 $z,w$ 选取使 $\eta=2+\sqrt3$ 两模长互逆，比值 $|z|/|w|$ 乘 $\eta^2$。半开带 $1\le|z|/|w|<\eta^2$ 在每条 $\eta^\mathbb Z$ 轨道恰取一次。单位在该带内范数为一，落在有界格点集中，所以重数是固定有限指数，不要求 $\eta$ 生成整个自由部分。归一化至范数上界一后，带内两半径均有界。锥面由半径和两辐角参数化，乘积面远离零半径，边界覆盖数 $O(R^{d-1})$ 在膨胀 $R=X^{1/d}$ 下成立，包括半开端与原点。每个剩余类的体积项一致，权和为零，故有 (69) 的 $X^{1-1/d}$ 界。无权绝对和以理想总数控制。

5. 对 $p>3$，
$$
 \sum_{j\ge0} h(p^j) Z^j
   =(1+a_p Z)\det(1-Z\rho(\operatorname{Frob}_p)).
$$
这是主稿局部多项式，因为诱导表示在每个长度 $f$ 的循环上，行列式因子为 $1-\chi_J(\mathfrak p)Z^f$，沿循环相乘给该素理想的 Frobenius 值。一次项为零，局部次数至多七，故 $\sum|h(l)|l^{-\sigma}<\infty$ 对 $\sigma>1/2$ 成立。卷积 $g=c_K*c_L*h$ 可直接在系数环逐素验证。

6. 双曲线分段 $m\le X^{1/3}$ 或 $n\le X^{2/3}$ 覆盖 $mn\le X$。两段指数分别为 $3/4+(1/3)(1/4)$ 与 $1/2+(2/3)(1/2)$，均为 $5/6$。交叠矩形用两个有符号和，指数为 $1/6+1/2=2/3$。与 $h$ 卷积仍给 $\sum_{q\le X}g(q)=O(X^{5/6})$。部分求和得
$$
 \sum_{q>Q} g(q)/q=O(Q^{-1/6}).
$$
对实 $s\downarrow1$，自然级数的尾部同样一致受控。另一方面 $s>1$ 的绝对收敛欧拉积，对数一次项用已收敛的 $\sum a_p/p$ 乘单调权 $p^{1-s}$，尾部由分部求和一致趋零。其余项一致绝对收敛。因此两种极限相同，(68) 成立。

## 二、X.66 的归一化

权重体积尺度 $B^{4+3+6}=B^{13}$，而 $F$ 各项尺度都是 $B^{12}$。点 $(-1,1,(\sqrt5-1)/2)$ 落在 $F=0$，且 $3X^2$ 在支集上远离零。用 $F$ 替换第一坐标得到紧支光滑的一元推前密度，故 $I(t,0)$ 为 Schwartz 函数，按 $e(t)=\exp(2\pi it)$ 的约定反演无需任何 $2\pi$ 常数。其总积分为正的 $\mathfrak J(W)$。

两弧半宽之和乘 $qq'$ 至多 $2Q^2/B^{12}<1$。在环上分母 1 的过零弧只取一次。令 $t=B^{12}(\alpha-a/q)$，对每个平移格 $q\mathbb Z^3+\mathbf r$ 作 Poisson，若 Fourier 变换带负号，则平移因子为 $e(\mathbf h\cdot\mathbf r/q)$。固定右端相位分别是 $e(-2a/q)$ 与 $e(-2t/B^{12})$。对 $\mathbf h\ne0$，用最大放缩频率分部积分 $A>3$ 次，在所有弧积分后，平凡剩余和与频率绝对和给
$$
 \ll_{A,W} B^{13}(Q^2 B^{-12})(2B^{-\delta})^A.
$$
任意固定 $\delta>0$ 下可压至任意负次幂，未延用到 $\delta=0$。

零频率精确得到
$$
 B\int_{|t|\le Q}I(t,0)e(-2t/B^{12})
 \sum_{q\le Q/\max(1,|t|)} A_q\,dt .
$$
在整个积分区间内应用 (68)，误差 $O_W(B Q^{-1/6})=O_W(B^{1/2+\delta/6})$。先换成常数后才去掉固定右端的小相位，代价 $O_W(B^{-11})$。积分尾部可取任意阶衰减。正主项只涉及有符号主弧积分。余弧与主弧各自关于零对称，故两者为实数且总和为非负加权命中数。严格优于抵消主弧的下界才会产生正命中。

## 附录 X.69　光滑收窄分母上端的主弧

**独立命题。** $W,S_B,\mathfrak S,\mathfrak J(W)$ 同 X.66。固定光滑函数 $\rho_0:[0,\infty)\to[0,1]$，在 $[0,1/2]$ 恒为 1，在 $[1,\infty)$ 恒为 0。给定固定 $0<\delta<3$，取 $Q=B^{3-\delta}$，改用以下弧集
$$
 \mathfrak M_{\rho_0}
  =\bigcup_{\substack{q\le Q\\ a\bmod q,\ (a,q)=1}}
     \left\{|\alpha-a/q|
          \le\frac{Q}{qB^{12}}\rho_0(q/Q)\right\}.
$$
则
$$
 \boxed{\displaystyle
 \int_{\mathfrak M_{\rho_0}} S_B(\alpha)\,d\alpha
  =B\mathfrak S\mathfrak J(W)
    +O_{W,\rho_0,\delta}\big(B Q^{-1/2}\log^{21}(2Q)\big).}
 \tag{69b}
$$
指数 21 只为给出明确的对数损失，无最优性主张。弧内仍是普通积分，$q\le Q/2$ 的弧完全不动。对于 $0<\delta<1$，该误差为 $o(1)$。此式改变了弧集，不能将同一误差直接用于 X.66 的原弧集。没有余弧下界。

### A. 只需证明一条光滑截断公式

令 $I(t)=I(t,0)$ 并定义
$$
 \Phi(v)=\int_{|t|\le\rho_0(v)/v} I(t)\,dt\quad (v>0),\qquad
 \Phi(0)=\int_{\mathbb R} I(t)\,dt.
$$
$\Phi$ 在 $v\ge1$ 为零。原函数 $H(s)=\int_{-s}^s I(t)\,dt$ 对实 $s$ 光滑，故在 $v=1$ 与零光滑拼接。近 0 时积分端点为 $\pm1/v$，由 $I$ 及各阶导数任意幂衰减，$\Phi(v)-\Phi(0)$ 及其各阶导数在 0 无限阶消失。

弧宽不增加，X.66 的非零频率界原样适用。零频率为
$$
 B\sum_{q\le Q}A_q
  \int_{|t|\le\rho_0(q/Q)Q/q} I(t)e(-2t/B^{12})\,dt.
$$
先以绝对值去小相位，代价
$$
 \ll_W B^{-11}\sum_{q\le Q}|A_q|
 \ll_W B^{-11}(1+\log Q)^6 .
$$
确实 $|g(q)|\le \tau_6(q)$，其中 $\tau_6$ 为六重有序约数函数，逐素幂由 X.65 立即验证，对六个因子的调和和分别截断即可。此代价及非零频率误差均被 (69b) 吸收。故置
$$
             T(Q)=\sum_{q\ge1} A_q\Phi(q/Q)
$$
后只须证明其与 $\mathfrak S\Phi(0)$ 的差为 $O(Q^{-1/2}\log^{21}(2Q))$。由 (68) 和分部求和已有
$$
 T(Q)=-\int_0^1 \Phi'(v)\sum_{q\le Qv}A_q\,dv
       \longrightarrow \mathfrak S\Phi(0).
$$
这里分母自然部分和一致有界，故支配收敛成立。下面用有限截断之差加强误差。

### B. 两个主理想格上的光滑计数

沿用 X.65 的 $K,L,c_K,c_L,h$，嵌入格 $\Lambda_J=\mathcal O_J\subset\mathbb R^{[J:\mathbb Q]}$。以 $\mathfrak f_J$ 为前述射线模数，支撑恰为 2、3 上方。定义周期权 $\kappa_J(\alpha)$ 为与模数互素时的 $\chi_J((\alpha))$，否则为零，零元素权为零。其在 $\Lambda_J/\mathfrak f_J$ 上的总和为零。权仅依赖主理想，因而不随单位改变。

$K$ 上各非零整理想有 $e_K=|\mathcal O_K^\times|$ 个生成元。对 $L$，令 $\eta=2+\sqrt3$，$e_L=[\mathcal O_L^\times:\eta^\mathbb Z]$，上文已证有限。取 $\omega\in C_c^\infty(\mathbb R)$ 使
$$
      \sum_{j\in\mathbb Z}\omega(v+2j\log\eta)=1
      \quad(v\in\mathbb R).
$$
例如取在一个闭周期上严格正的非负紧支光滑函数，除以其周期化。对两个复嵌入写
$$
  \Omega(z,w)=\omega(\log(|z|/|w|)),\qquad
  \nu_K(u)=|u|^2,\qquad \nu_L(z,w)=|z|^2|w|^2 .
$$
每条 $\eta^\mathbb Z$ 生成元轨道上的 $\Omega$ 权和为一。因此对任意 $H_0\in C_c^\infty((0,\infty)^2)$，恰有
$$
 \sum_{m,n\ge1}c_K(m)c_L(n)H_0(m,n)
 =\frac1{e_K e_L}
   \sum_{\alpha\in\Lambda_K,\ \beta\in\Lambda_L}
   \kappa_K(\alpha)\kappa_L(\beta)\Omega(\beta)
   H_0(\nu_K(\alpha),\nu_L(\beta)).
 \tag{69c}
$$
乘积在各坐标零集合附近按零延拓。范数离 0 且比值限于固定紧区间时，两复模长各自离 0 且有上界，故延拓后确为紧支光滑函数。用此权替代半开带，是能在 $L$ 格上无边界作 Poisson 的关键。

### C. 六维 Poisson 的一致块界

令 $\Psi(v)=\Phi(v/2)-\Phi(v)$，其支集在 $[0,2]$，在 0 无限阶消失。对 $0\le b\le1/2$ 和任意固定 $j\ge0$，
$$
           |v^j\Psi^{(j)}(v)|\le C_{j,W,\rho_0} v^b\quad(v>0)
 \tag{69d}
$$
常数对 $b$ 一致。取 $\omega_1\in C_c^\infty((1/2,2))$ 给二进单位分割 $\sum_{M=1,2,4,\ldots}\omega_1(m/M)=1$ 对 $m\ge1$ 成立，可同 B 节以对数变量周期化构造。

对固定 $l\ge1$ 和二进 $M,N\ge1$ 写
$$
 D_{M,N}(l,Q)=
 \sum_{m,n\ge1}\frac{c_K(m)c_L(n)}{mn}
   \omega_1(m/M)\omega_1(n/N)\Psi(lmn/Q).
$$
对 (69c) 作尺度代换，设 $R=M^{1/2}, S=N^{1/4}, \lambda=lMN/Q$。格上的实变量权恰为
$$
  (MN)^{-1} P_\lambda(\alpha/R,\beta/S)
$$
其中
$$
 P_\lambda(u,z,w)=\Omega(z,w)
 \frac{\omega_1(\nu_K(u))\omega_1(\nu_L(z,w))}
      {\nu_K(u)\nu_L(z,w)}
       \Psi(\lambda\nu_K(u)\nu_L(z,w)).
$$
这族函数支集落在一个固定紧集，远离各坐标零集合。由 (69d) 及链式法则，任意固定阶导数均为 $O(\lambda^b)$，一致于所列 $b$。按两组变量分别分部积分，有
$$
 |\widehat P_\lambda(\xi,\zeta)|
   \ll_{A,W,\rho_0}\lambda^b
     (1+|\xi|)^{-A}(1+|\zeta|)^{-A}.
$$

将两个格分别按模数分余类，逐平移格作 Poisson。体积因子 $R^2S^4=MN$ 正好抵消外面的 $(MN)^{-1}$。忽略固定的余体积与单位指数，所得对偶格系数为
$$
    \left(\sum_{\alpha\bmod\mathfrak f_K}
           \kappa_K(\alpha)e(\langle\alpha,\xi\rangle)\right)
    \left(\sum_{\beta\bmod\mathfrak f_L}
           \kappa_L(\beta)e(\langle\beta,\zeta\rangle)\right).
$$
此处 $\xi,\zeta$ 分别在嵌入后的模数子格的欧氏对偶格中。两个括号一致有界，任一频率为零便有一个括号为零。于是只需对两边同时非零的频率求和。两固定对偶格最短非零长度均有正下界，取 $A=8>4$ 得
$$
 \begin{split}
 |D_{M,N}(l,Q)|
 &\ll \lambda^b
     \sum_{\xi\ne0}(1+R|\xi|)^{-8}
     \sum_{\zeta\ne0}(1+S|\zeta|)^{-8}\\
 &\ll (lMN/Q)^b M^{-4} N^{-2}.
 \end{split}
 \tag{69e}
$$
两个频率和分别按二维和四维格绝对收敛。在 $M=1$ 或 $N=1$ 时同一估计有效。

### D. 校正系数与自然常数

由卷积恒等式及二进分割，
$$
 T(2Q)-T(Q)=
  \sum_{l\le2Q}\frac{h(l)}l\sum_{M,N}D_{M,N}(l,Q).
$$
因 $\Psi$ 的支撑，此处只有有限多项。先取两个有限和之差，未对条件收敛的无穷级数重排。由 (69e)，$\sum_{M,N}M^{b-4}N^{b-2}$ 对 $0\le b\le1/2$ 一致有界，故
$$
       |T(2Q)-T(Q)|\ll Q^{-b}
                   \sum_{l\le2Q}|h(l)|l^{b-1}.
$$
取 $b=1/2$ 已经足够，只需控制截断的非负权和。

在 $p>3$ 处，行列式展开给
$$
 h(p)=0,\qquad h(p^2)
  =-\frac{a_p^2+\operatorname{tr}(\rho(\operatorname{Frob}_p)^2)}2.
$$
维数六且有限像，故 $|h(p^2)|\le(36+6)/2=21$。也可直接把局部多项式中范数次数 $f$ 的因子拆为 $f$ 个带单位模特征值的线性因子，总计六个。更高系数一致有界，次数至多七。于是由非负 Euler 积得
$$
 \sum_{l\le2Q}\frac{|h(l)|}{\sqrt l}
 \le \prod_{p\le2Q}\left(1+\frac{21}{p}+O(p^{-3/2})\right)
 \ll (\log(2Q))^{21}.
$$
这里可把 2、3 的两个有界因子单独提出，末步只需普通素数倒数和的 Mertens 上界。因而
$$
       |T(2Q)-T(Q)|\ll Q^{-1/2}\log^{21}(2Q).
$$
逐次将 $Q$ 换为 $2^jQ$ 并相加，几何系数 $2^{-j/2}$ 吸收所有 $j$ 的固定次幂。再用 A 节已证的 $T(2^jQ)\to\mathfrak S\Phi(0)$ 确定常数，得到
$$
 T(Q)=\mathfrak S\mathfrak J(W)
              +O_{W,\rho_0}(Q^{-1/2}\log^{21}(2Q)).
$$
乘回 $B$ 并加上 A 节的误差即为 (69b)。

**适用界限。** 上述光滑分母和的估计对任意实 $Q\ge2$ 成立，独立于主弧能否忽略非零频率。将它换成圆上积分时本附录只在 X.66 的 $Q=B^{3-\delta}$、固定 $0<\delta<3$ 下使用。没有引用后续更宽主弧的结果。
