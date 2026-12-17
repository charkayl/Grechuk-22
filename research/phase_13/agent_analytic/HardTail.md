# 原始硬截断的有符号尾界

## 1. 结论

沿用 [公因子拆分](CommonDivisor.md) 的 $A_n,g_r(n),D,H,\sigma$。对任意 $\varepsilon>0$，一致地有
$$
 \sum_{n\le X}g_r(n)\ll_\varepsilon r^\varepsilon X^{2/3+\varepsilon},
 \qquad
 \sum_{\substack{L\le n\le U\\(n,6r)=1}}A_n
      \ll_\varepsilon r^\varepsilon L^{-1/3+\varepsilon}
       \quad(1\le L\le U).                                        \tag{H1}
$$
取不删任何素数的原 $nA_n$，也得同样的 $X^{2/3+\varepsilon}$ 界，因 2、3 处仅需乘固定的有限多项式。特别是 [X.65](../../phase_10_continuation/proofs/Singular_Series.md) 的自然顺序尾项改为 $O_\varepsilon(X^{-1/3+\varepsilon})$。这里没有得到素数顺序乘积的同精度尾界。

下面的改进利用了两个因子的次数不同。先证两条独立的均方界，再对原系数和作相对宽度 $X^{-1/3}$ 的光滑逼近。过渡带内按个别整数的除数函数界支付代价，因此结论保留硬截断。所有特征和数域固定。

## 2. 为什么可用 Hecke 函数方程

由 [局部输入](ArtinLocal.md) 与 X.65，两个原始因子分别为 $K=\mathbb Q(\zeta_3)$ 上非平凡的三次特征、$L=K(i)$ 上该特征限制后乘四次特征的 Hecke 函数。后者仍非平凡，因为二次扩张不消掉三次部分。取各自最小导子上的特征，记原始 Hecke 函数为 $L_d(s)$，$d=2,4$。它们的系数 $a_d(n)$ 及对偶系数均按 $O_\varepsilon(n^\varepsilon)$ 控制，因为每个有理素数处的倒数多项式最多有 $d$ 个模长不超过 1 的参数。记 $c=a_2*a_4$。同样有 $|c(n)|\le d_6(n)$，右边是六重除数函数。

用 [Hecke 函数方程 (2.1)–(2.3) 及引理 2.1](https://arxiv.org/pdf/1502.05679#page=6)。两特征都是原始、有限阶、非主射线类特征，故 $L_d$ 整，固定竖带内仅多项式增长。无穷因子是 $d/2$ 个复位的乘积。写
$$
 L_d(s)=\mathcal X_d(s)L_d^*(1-s),
$$
其中星号表示对偶。由 Stirling 公式，对 $0\le u\le 3/4$，
$$
 |\mathcal X_d(1/2-u+it)|\ll (1+|t|)^{du}.
$$
此系数在上述竖带内全纯，因为分子 Gamma 因子的实部为正。这里对一般 Artin 表示的整性没有附加假设，两个特征各自是一维数域特征。

## 3. 一条足够的均方界

证明
$$
   \int_{U}^{2U}|L_d(1/2+it)|^2dt\ll_\varepsilon U^{d/2+\varepsilon},
   \quad d=2,4,\quad U\ge2.                                         \tag{H2}
$$
负区间也成立。对支于 $N\le n<2N$ 的系数，任何长度为 $U$ 的实区间 $I$ 上
$$
 \left\|\sum b_n n^{it}\right\|_{L^2(I)}
 \ll (U+N\log(2N))^{1/2}\left(\sum |b_n|^2\right)^{1/2}.
$$
展开平方，非对角积分用 $O(N/|m-n|)$ 与 $2|b_m b_n|\le |b_m|^2+|b_n|^2$ 即得。

令 $M=U^{d/2}\ge U,\ s=1/2+it$，以及 $P_M(s)=\sum a_d(n)n^{-s}e^{-n/M}$。按二进区间应用上式得 $\|P_M\|_2\ll_\varepsilon M^{1/2+\varepsilon}$。Mellin 反演将
$$
 P_M(s)=\frac1{2\pi i}\int_{(1)}\Gamma(w)M^w L_d(s+w)\,dw
$$
移至 $\Re w=-3/4$，仅遇 $w=0$ 的留数 $L_d(s)$。余项代入函数方程，对偶级数绝对收敛。按 $n\le M$ 与 $n>M$ 拆开，对前一段将积分线移回 $\Re w=-\eta$，其中 $0<\eta<1/4$，没有穿过极点。

写 $w=-u+iv$。固定 $v$ 后，
$$
 |\Gamma(w)M^w\mathcal X_d(s+w)|
 \ll_A (1+|v|)^{-A}M^u,\qquad u\in\{\eta,3/4\},
$$
因 $U^d=M^2$。余下的对偶多项式在 $N\le n<2N$ 上系数为 $\bar a_d(n)n^{-1/2-u+iv}$，故乘上述因子后，$L^2$ 范数至多
$$
 C_{\varepsilon,A}(1+|v|)^{-A}
      (U+N\log(2N))^{1/2} (M/N)^u N^\varepsilon .
$$
以上常数可依赖 $\eta$。在 $N\le M$ 部分取 $u=\eta$，用 $U\le M$ 即得小段求和界
$$
 O_{\eta,\varepsilon}(M^{1/2+\eta+2\varepsilon}).
$$
对于 $N\ge M,\ u=3/4$ 有几何衰减。跨越 $M$ 的分块在 $M$ 处截断即可。先对 $v$ 积分，再令 $\eta,\varepsilon$ 充分小即得 (H2)。这一证明只用了函数方程和初等多项式均方，不要求短区间的更强均值定理。

## 4. 从临界线到硬截断

在 $X<n\le2X$ 上，用光滑函数 $B(n/X)$ 逼近区间示性函数。$B$ 支于 $[1/2,3]$，只在端点相对距离 $O(V^{-1})$ 内有变化，第 $j$ 阶导数 $O_j(V^j)$。取 $V=X^{1/3}$。按除数函数界，误差
$$
 O_\varepsilon((1+X/V)X^\varepsilon).
$$
Mellin 变换在 $1/2\le\Re s\le2$ 上由分部积分给
$$
 |\widehat B(s)|\ll_A (1+|s|)^{-1}(1+|s|/V)^{-A}.
$$
第一个导数的 $L^1$ 范数一致有界，第 $j\ge1$ 个导数的 $L^1$ 范数为 $O_j(V^{j-1})$。反演后移线至 $1/2$，无留数。按 (H2) 和 Cauchy 不等式，
$$
  \int_{U\le |t|\le2U}|L_2(1/2+it)L_4(1/2+it)|\,dt
           \ll_\varepsilon U^{3/2+\varepsilon}.
$$
故光滑和满足
$$
 \sum_n c(n) B(n/X)
  \ll_\varepsilon X^{1/2}
       \left(1+\sum_{U\text{ 二进},\ U\ge2}
             U^{1/2+\varepsilon}(1+U/V)^{-3}\right)
  \ll_\varepsilon X^{2/3+\varepsilon}.
$$
补回过渡带并求和各二进块得 $\sum_{n\le X}c(n)\ll_\varepsilon X^{2/3+\varepsilon}$。[公因子拆分 §2](CommonDivisor.md) 的 $g_r=c*h_r$ 只需 $\sum_m |h_r(m)|m^{-2/3}\ll_\varepsilon r^\varepsilon$，从而得到 (H1)。若某个表示采用非最小射线模数，有限个欧拉因子的校正也可收入 $h_r$。

于是 [公因子拆分 (C1)](CommonDivisor.md) 的原始弧直接给出
$$
 \boxed{\ |\mathcal E_D|\ll_\varepsilon T Q^\varepsilon H^\sigma D^{-1/3}
      =T Q^\varepsilon H^{(4\sigma-1)/3}.\ }
$$
这对任何额外的分母区间硬截断仍成立。$0<\sigma<1/4$ 时右边为 $O(T^{1-c})$，某 $c>0$。当公因子趋近 1，右边失去节省。

## 5. 与经典 Landau 方法的核对

也可直接对乘积 $L_2 L_4$ 用 [Lowry-Duda、Taniguchi、Thorne 定理 4 式 (10)](https://arxiv.org/pdf/1710.02190#page=6)。按其记号，固定导子及 $2\pi$ 幂可吸入 $\lambda_n,\mu_n$ 的常数缩放。取 $\delta=1,A=3,\eta=5/42$，则 $y=z=X^{5/7}$。两侧的系数均满足除数函数界，故可用 $B_\psi(z)\ll_\varepsilon z^{1+\varepsilon}$。完备函数由 Stirling 和竖带多项式增长给所需衰减，商 $L_2(s)L_4(s)/s$ 在 0 也无极点，因为 Gamma 因子在此有极点而完备函数整。因此极点项消失，短区间绝对和 $O_\varepsilon(X^{5/7+\varepsilon})$，最后一项为 $X^{5/12}z^{5/12+\varepsilon}$，同阶。此处不能直接删去其式 (10) 中的短区间绝对和，因为系数有符号。该路线给尾界 $X^{-2/7+\varepsilon}$。上文的 $X^{-1/3+\varepsilon}$ 利用了乘积的分解，省去了几何驻相论证。
