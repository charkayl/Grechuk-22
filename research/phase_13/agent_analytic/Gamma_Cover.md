# 用多组小乘子覆盖几乎全部三次域生成元

设 $\theta=\sqrt[3]2,\ \alpha=a+b\theta+c\theta^2$。本页不限制 $(a,b,c)$ 落在窄角区域，也不假定某个辅助模数原来已有指定素因子。主要估计是不同乘子产生的两组条件之间的中心化二阶矩。核心是三次同余根在短弧内的初等上界。

## 1. 结论

固定 $C_0\ge1$，$A$ 充分大，考虑 $|a|,|b|,|c|\le C_0 A$ 的全部整数三元组。令
$$
 R=\lfloor A^{.0001}\rfloor,\qquad
 \gamma_r=r+\theta,\qquad
 \beta_r=\gamma_r\alpha=a_r+b_r\theta+c_r\theta^2,\quad 1\le r\le R.
$$
直接相乘有
$$
 a_r=ra+2c,\quad b_r=a+rb,\quad c_r=b+rc,\qquad
 q_r=a_r^3-2b_r^3.
$$
取两个素数区间
$$
 \mathcal P_1=\{p\equiv2\bmod3:A^{.60}<p\le A^{.605}\},\qquad
 \mathcal P_2=\{p\equiv2\bmod3:A^{.63}<p\le A^{.635}\}.
$$
令 $\mathcal M=\{p_1p_2:p_i\in\mathcal P_i\}$，所有元素均在 $(A^{1.23}, A^{1.24}]$ 内。定义
$$
 Z_r(\alpha)=
 \begin{cases}
   \displaystyle\sum_{m\in\mathcal M}\mathbf1_{m\mid q_r},& q_r\ne0,\\
   0,&q_r=0,
 \end{cases}
 \qquad
 \mu=\sum_{m\in\mathcal M}m^{-1}.
$$
由模 3 素数定理和分部求和，
$$
 \mu\to \mu_0=\tfrac14\log(.605/.60)\log(.635/.63)>0.
$$
只用模 3 的素数定理，可参见 [Siegel–Walfisz 定理](https://mathworld.wolfram.com/Siegel-WalfiszTheorem.html) 的固定模数情形。所有 $Z_r$ 有一致常数上界，因为 $0<|q_r|\ll (AR)^3$ 时素因子 $>A^{.60}$ 的个数有界。主要结论为
$$
 \sum_{\alpha}
 \left|\sum_{r=1}^{R}(Z_r(\alpha)-\mu)\right|^2
 \ll_{C_0} A^3 R .
 \tag{1}
$$
特别地，除至多 $O_{C_0}(A^{3-.0001})$ 个三元组外，至少 $\gg R$ 个不同的 $r$ 有 $q_r\ne0$ 且某个 $m\in\mathcal M$ 整除 $q_r$。隐常数可依赖固定的两个素数区间。原盒内任取子集，同样的绝对例外数都适用。

这给出了两个指定大小的素因子，不保证 $q_r$ 平方自由。若另剔除方满部分较大的三元组，或剥去与 $6N\gamma_r$ 相交的素数，见 §6 的接口。证明 (1) 时无须在 $q_r$ 上加任何其他筛选。

## 2. 两组线性坐标

固定不同的 $1\le r,s\le R$。换成整线性坐标
$$
 x=a+rb,\qquad y=a+sb,\qquad
 z=(r+s)a+rsb+2c.
$$
变换的行列式为 $2(s-r)$。并且
$$
 q_r=(z-sx)^3-2x^3,\qquad
 q_s=(z-ry)^3-2y^3.
\tag{2}
$$
写 $d=2|s-r|$。变换所得子格包含 $d\mathbf Z^3$，这是伴随矩阵恒等式的直接推论。于是它是若干个模 $d$ 的三元组类的不交并。对每个 $m\in\mathcal M$，$w_m^3\equiv2\bmod m$ 恰有一根，因为两个素数都为 $2\bmod3$。定义
$$
 \kappa_m(s)=\overline{w_m+s}\bmod m .
$$
这个逆存在，因为 $\mathcal M$ 的每个素因子均大于 $s^3+2$。于是
$$
 m\mid q_r\quad\Longleftrightarrow\quad
 x\equiv \kappa_m(s) z\bmod m.
\tag{3}
$$
即使 $p\mid x$ 时，模该素数的条件也正好是 $z\equiv0\bmod p$，故 (3) 不需要另去非单位。对 $n\in\mathcal M,\ n\mid q_s$，相应的式子是 $y\equiv\kappa_n(r)z\bmod n$。

**共素因子的重叠。** 固定 $z$ 后，两个条件分别只作用于 $x$ 与 $y$。即便 $m=n$ 或 $(m,n)>1$，两条式子仍可在直积区间上独立求和。整个证明不需要将 $m,n$ 作互素 CRT。唯一需要互素的是 $d$ 与这些模数，而 $d\le2R$ 足够小。

## 3. 根的短弧集中上界

设 $A^{.9983}\le K\le A$，取 $M<m\le2M$ 的一段 $\mathcal M$，故 $M\ll A^{1.24}$ 且 $M\gg A^{1.23}$。对任意固定 $0<|h|\le2M$，任意长度 $1/K$ 的圆弧 $I$，有
$$
 \#\{m\in\mathcal M:M<m\le2M,\
       h\kappa_m(s)/m\bmod1\in I\}
 \ll_\epsilon (1+M/\sqrt K) A^\epsilon.
\tag{4}
$$
本估计对 $s,h,I$ 一致，并且不要求 $(h,m)=1$。

证明。以 $\xi$ 表示弧的一个实提升的中点。Dirichlet 逼近给出 $1\le b_0\le\sqrt K$ 及整数 $a_0$，使 $|b_0\xi-a_0|\ll K^{-1/2}$。若某个 $m$ 在所计集合中，取 $z_m\equiv h\kappa_m(s)\bmod m$，使 $|z_m/m-\xi|\le1/K$。于是
$$
 v=b_0 z_m-a_0 m\in\mathbf Z,\qquad |v|\ll M/\sqrt K.
$$
由 $(1-s\kappa_m(s))^3\equiv2\kappa_m(s)^3\bmod m$ 可知
$$
 m\mid (b_0h-sv)^3-2v^3 .
$$
右边的整数非零。若 $v\ne0$，否则会迫使 $\sqrt[3]2$ 为有理数。若 $v=0$，则 $b_0 h\ne0$。其大小至多 $A^{O(1)}$，故每个固定的 $v$ 只容许 $O_\epsilon(A^\epsilon)$ 个不同的 $m$。累加即得 (4)。相近的系数 $r,s$ 以及频率 $h$ 的大小不会引入任何额外的幂损失。

## 4. 对一条横向级数的中心化估计

在任一模 $d$ 类上写 $x=x_0+di,\ z=z_0+dj$。令 $i,j$ 分别跑两个长度至多 $K+2$ 的整数区间 $\mathcal I,\mathcal J$，$K$ 同 §3。暂时用不删 $q_r=0$ 的函数
$$
 Z_r^+(x,z)=\sum_{m\in\mathcal M}\mathbf1_{x\equiv\kappa_m(s)z\bmod m}.
$$
设
$$
 E_r(j)=\sum_{i\in\mathcal I}(Z_r^+(x_0+di,z_0+dj)-\mu).
$$
则平移一致地
$$
 \sum_{j\in\mathcal J}|E_r(j)|^2
     \ll_\epsilon K^{1/2} A^{2.48+\epsilon}.
\tag{5}
$$

证明。因 $d$ 是每个 $m$ 的单位，(3) 成为 $i\equiv\kappa_m(s)j+v_m\bmod m$，$v_m$ 是某个常数。对每个 $m$ 用有限 Fourier 展开，零频为 $\#\mathcal I/m$，总和正好由 $\mu$ 消去，没有取整误差。其余项为
$$
 E_r(j)=\sum_{m\in\mathcal M}\sum_{0<|h|\le m/2}
    c_{m,h}\,e(h\kappa_m(s)j/m),\qquad
 |c_{m,h}|\ll\min(K/m,1/|h|).
\tag{6}
$$
模数均为奇数，频率取对称代表。系数界由区间的几何级数求和直接得出。

把 $m$ 分为 $M<m\le2M$ 的倍区间。固定这一段和非零 $h$，把 $|h|>m/2$ 的系数置零。令 $\tau_m=h\kappa_m(s)/m\bmod1$。由 (4)，每条长 $1/K$ 的弧内至多有 $O_\epsilon((M/\sqrt K)A^\epsilon)$ 个 $\tau_m$，计重数。由几何级数、$2|uv|\le|u|^2+|v|^2$，再按这些弧分段，有
$$
 \begin{aligned}
 \sum_{j\in\mathcal J}\left|\sum_m c_{m,h}e(\tau_m j)\right|^2
 &\ll\sum_m |c_{m,h}|^2
   \max_{m'}\sum_{n}\min(K,\|\tau_{m'}-\tau_n\|^{-1})\\
 &\ll_\epsilon K \frac{M}{\sqrt K} A^\epsilon
      \sum_m |c_{m,h}|^2\\
 &\ll_\epsilon K^{1/2} M^2 A^\epsilon
                \min(K/M,1/|h|)^2 .
 \end{aligned}
$$
弧上调和求和的对数因子已吸收进任意小幂，遇到相同频率时按 $K$ 计。对 $h$ 用 $\ell^2(\mathcal J)$ 的三角不等式，利用
$\sum_{1\le h\le2M}\min(K/M,h^{-1})\ll\log A$，得到该段的范数上界 $\ll_\epsilon K^{1/4}M A^\epsilon$。再对 $M$ 的所有倍区间求和，因 $M\le A^{1.24}$，得 (5)。

## 5. 从矩形到原盒

固定 $r\ne s$，令 $\mathcal R$ 为原立方盒在 (2) 的变换下的像。它包含在
$$
 |x|,|y|\ll A R,\qquad |z|\ll A R^2
$$
之内。用边长 $L=A^{.9985}$ 的半开立方格切分，所有完全包含于 $\mathcal R$ 的格总共不超过 $O(A^3R^4/L^3)$ 个。其余与 $\mathcal R$ 相交的格中的原三元组，必有某个原坐标距原盒边界 $\ll R^2L$。这是因为
$$
 b=(y-x)/(s-r),\quad a=(sx-ry)/(s-r),\quad
 c=(z-(r+s)a-rsb)/2
$$
的系数均为 $O(R^2)$。故边界部分至多有 $O(A^2 R^2 L)=O(A^{3-.0013})$ 个原三元组。在此部分始终用已经删去零值的 $Z_r,Z_s$，被积函数一致有界。

对每个内部小格，按模 $d$ 三元组类分解所得子格，最多 $d^3$ 类。各类中
$x=x_0+di,\ y=y_0+di',\ z=z_0+dj$，指标跑直积区间，长度为 $K+O(1)$，其中 $K=L/d\gg A^{.9984}$，故充分大时 §3、§4 适用。先用 $Z_r^+,Z_s^+$，对固定 $j$ 分别求 $i,i'$ 和，乘积是 $E_r(j)E_s(j)$。由 Cauchy–Schwarz 和 (5)，该类的中心化乘积总和绝对值
$$
 \ll_\epsilon K^{1/2} A^{2.48+\epsilon}
 =K^3 O_\epsilon(A^{2.48+\epsilon}K^{-5/2})
 \ll K^3 A^{-.015}.
$$
最后一步可用 $K\ge A^{.9983}$ 和足够小的 $\epsilon$。对内部格及类累加，所得绝对上界为
$$
 \ll (A^3 R^4/L^3)d^3K^3 A^{-.015}
 \ll A^{3-.0146}.
$$

转回 $Z_r,Z_s$ 时，仅需处理 $q_r=0$ 或 $q_s=0$。若 $q_r=0$，则 $a_r=b_r=0$，亦即 $x=z=0$。这在原盒中至多给 $O(A)$ 个点（固定 $b$ 后 $a,c$ 均确定）。$q_s=0$ 同理。两者同时为零仅在原点。由于 $Z_r^+\le A^{1.24}$，且在 $q_r\ne0$ 时有常数界，两个异常直线的合计损失
$$
 \ll A\cdot A^{1.24}+ A^{2.48}\ll A^{2.48}.
$$
综上得到所需的协方差界
$$
 \left|\sum_\alpha (Z_r(\alpha)-\mu)(Z_s(\alpha)-\mu)\right|
   \ll A^{3-.0013}\qquad(r\ne s).
\tag{7}
$$
这已经扣除了主项，且包括所有 $m,n$ 的素因子重叠。对角线 $r=s$ 直接用 $Z_r=O(1)$，只有 $O(A^3)$ 贡献。故
$$
 \sum_\alpha \left|\sum_r(Z_r-\mu)\right|^2
 \ll A^3 R + A^{3-.0013} R^2\ll A^3R .
$$
这证明了 (1)。若 $\sum_r Z_r<\mu R/2$，则中心化和绝对值至少 $\mu R/2$，由二阶矩知例外数至多 $O(A^3/R)$。其余每个 $\alpha$ 至少有常数乘 $R$ 个成功的 $r$。

## 6. 与平方筛的接口

以下记 $g=N\gamma_r=r^3+2,\ u=N\alpha$，以及 $(a',b',c')=(a_r,b_r,c_r)$，$q=q_r$。若 $J=(\alpha)\mid(n+\theta)$，且 $\mathcal O/J\simeq\mathbf Z/u\mathbf Z$（当 $J\mid(n+\theta)$ 时由代入 $\theta=-n$ 即得），定义
$$
 B'=2(c')^2-a'b',\quad C'=(b')^2-a'c',\quad
 E'=2(a')^2c'+4b'(c')^2-4a'(b')^2 .
$$
因为 $\beta_r\in J$，有
$$
 (b'-c'\theta)\beta_r=(a'b'-2(c')^2)+((b')^2-a'c')\theta=C'\theta-B'\in J.
$$
又 $C'(n+\theta)\in J$，两式相减得 $C'n+B'\in J\cap\mathbf Z=u\mathbf Z$。还需 $u\mid qn-E'$，此处不要求 $C'$ 可逆。事实上对 $\theta^3=2$ 有恒等式
$$
 q\theta+E'=(a'+b'\theta+c'\theta^2)
       \big( -2(b')^2+((a')^2+2b'c')\theta-a'b'\theta^2\big).
$$
直接相乘即可核对。因此 $j=(qn-E')/u$ 为整数。由 $C'E'=-a'b'gu-B'q$，得
$$
 j C'=q\,\frac{C'n+B'}{u}+a'b'g.
\tag{8}
$$
对任何正的 $q_*\mid q,\ (q_*,a'b'g)=1$，从 (8) 直接得到 $(C',q_*)=1$，且 $j\equiv a'b'g/C'\bmod q_*$。此处不需增加 $D'$ 互素条件，也不用假定 $u$ 与 $g$ 互素。

若某个成功的 $r$ 对应的 $q$ 的方满部分 $q_{\mathrm{full}}=\prod_{p^e\parallel q,\ e\ge2}p^e$ 小于 $A^\eta$，其中 $\eta<.60$，则可取
$$
 q_*=\prod_{\substack{p\parallel q\\p\nmid 6g}}p,\qquad
 \frac{|q|}{q_*}\le 6g\,q_{\mathrm{full}}.
$$
任一 $p\mid q_*$ 不可能整除 $a'b'$，因为若 $p\mid a'b'$ 则 $p\mid a',b'$，与 $p\parallel q$ 矛盾。同时 $m=p_1p_2$ 仍整除 $q_*$，因为 $p_i>A^{.60}$ 且 $g\ll R^3$。于是剩余模数
$$
 q_0=\frac{q_*}{p_1p_2}
 \ll A^{3-1.23}R^3\le A^{1.7703},
$$
而 $p_1\le A^{.605},\ p_2\le A^{.635}$。下界须在另剔除过小 $|q|$ 后按 $|q|/(6g A^\eta A^{1.24})$ 计。此时可用短倒数和的两层差分。这里的举例只说明覆盖与模数剥离的相容性，方满异常和平方筛估计另计。
