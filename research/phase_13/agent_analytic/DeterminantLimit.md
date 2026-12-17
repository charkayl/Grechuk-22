# 附录　行列式的显式相位与按素数平均的精确常数

本附录依赖 [FourierMoments 第 1–3 节](FourierMoments.md) 中的秩、几何单值群、导子界及迹公式。它独立于该稿第 4 节的十二角插值。这里确定**按 $1/p$ 加权的局部绝对一阶矩**，不声称 $\sum_{q\le X}|G(q,h)|$ 已有渐近。

令 $dU$ 为 $\mathrm U(4)$ 的 Haar 概率测度，定义
$$
 \mu=\int_{\mathrm U(4)}|\operatorname{Tr}U|\,dU,\qquad
 \kappa_\infty=1-\frac{2\mu}{\pi}.
$$
对上一稿的 $G(p,h)$ 及 $\mathbf E_p$，有
$$
 \sum_{3<p\le X}\frac{\mathbf E_p|G(p,h)|}{p}
    =\left(\frac{2\mu}{\pi}+o(1)\right)\log\log X,\qquad
 \boxed{\,0.43619<\kappa_\infty<0.43702\,}.                           \tag{L1}
$$
因此 [FourierMoments 式 (1)–(2)](FourierMoments.md) 的全部结论，连同误差项中带任意固定 $\epsilon>0$ 的形式，均可把 $\kappa_*$ 换成 $\kappa_\infty$。例如 $Q=T^3(\log T)^{0.436}$ 时有符号主弧误差可取 $O_W(T(\log T)^{-0.00018})$。仍是固定目标 8 及每个既约分子的完整弧，余弧没有由此得到下界。

## 1. 不经局部相位猜测计算行列式

令 $p\equiv1\bmod3,\ p>3$，$h\in\mathbb F_p^\times$，$g(y)=y^4+8$，$\eta=\phi\chi$ 为六次特征，$\psi(y)=e(y/p)$。未归一化 Gauss 和记为 $\tau(\eta)=\sum\eta(x)\psi(x)$，归一化记 $\gamma(\eta)=\tau(\eta)/\sqrt p$。写 $A_h$ 为 [前稿 §2](FourierMoments.md) 中 Fourier 层在 $h$ 的几何 Frobenius。对 $n\ge1$ 有
$$
 \operatorname{Tr}(A_h^n)=
 -p^{-n/2}\sum_{x\in\mathbb F_{p^n}}
     \eta(Ng(x))\psi(\operatorname{Tr}(hx)).
$$
这里 $N,\operatorname{Tr}$ 是到 $\mathbb F_p$ 的范数和迹。变换移位只给一个负号，半 Tate 扭转给 $p^{-n/2}$。这由 Fourier–Deligne 变换定义、迹公式及 Kummer 和 Artin–Schreier 层在扩域上的迹函数给出，可对照 [Laumon §1.1–1.4](https://www.numdam.org/item/PMIHES_1987__65__131_0.pdf#page=7)、[Fouvry–Kowalski–Michel §3.5](https://arxiv.org/pdf/1405.2293#page=24)。本处只对 $h\ne0$ 使用秩 4 的光滑茎。

令 $B(y)$ 走遍首一多项式，$s(B)$ 是含重数的根之和，即次高系数的相反数。形式级数恒等式为
$$
 \det(1-u A_h)
 =\exp\left(-\sum_{n\ge1}\frac{\operatorname{Tr}(A_h^n)u^n}{n}\right)
 =\sum_{B\ \text{首一}} \eta(\operatorname{Res}(B,g))\psi(hs(B))
        (u/\sqrt p)^{\deg B}.                                       \tag{L2}
$$
常数项按 1 计。右端系数权对乘法完全乘性，按首一不可约多项式作 Euler 展开并取对数。一颗次数 $d\mid n$ 的不可约多项式提供 $d$ 个扩域根，每个根在 $n$ 次扩域上的权是其 $d$ 次扩域权的 $n/d$ 次幂。这正给 (L2)。

同样的形式恒等式以 $g(y)=y,h=1$ 作未归一化的首一多项式权时，二次及以上系数全零，因为常数项与次高系数可独立求和，右端仅为 $1+\tau(\eta)u$。比较对数系数给出提升公式
$$
 \tau_{\mathbb F_{p^d}}(\eta\circ N,\psi\circ\operatorname{Tr})
       =(-1)^{d-1}\tau(\eta)^d .
$$
这也直接证明了本计算中所需的 Hasse–Davenport 关系，适用条件是两种基域特征都非平凡，延拓分别取范数与迹。

取 (L2) 的四次系数。写 $B=g+H,\ \deg H<4$，设 $E=\mathbb F_p[y]/(g)$ 是次数 4 的有限 étale 代数，$r$ 为 $y$ 的像。因四根互异，Lagrange 插值给出 $H$ 的三次系数为 $\operatorname{Tr}_{E/\mathbb F_p}(H(r)/g'(r))$。又四次交换结式无符号，$\operatorname{Res}(B,g)=N_{E/\mathbb F_p}H(r)$。故
$$
 \begin{split}
 \det A_h
 &=p^{-2}\sum_{v\in E}\eta(Nv)\psi\big(\operatorname{Tr}(-hv/g'(r))\big)\\
 &=(-1)^{4-s}\eta(\operatorname{disc}g)\eta(h)^{-4}\gamma(\eta)^4 ,
 \end{split}
$$
其中 $s$ 为 $g$ 的不可约因子个数。第二行用 $v\mapsto -g'(r)v/h$ 换元，并对各分量用上述提升公式。这里 $N(g'(r))=\operatorname{disc}g$，因为 $4\cdot3/2$ 偶。Frobenius 置换符号 $(-1)^{4-s}=\phi(\operatorname{disc}g)$，可由根的 Vandermonde 乘积取 $p$ 次幂立即得到。因此
$$
 (\det A_h)^3=\gamma(\eta)^{12}.                                    \tag{L3}
$$
若 $Z_p(h)=\xi_p K_p(h)$，其中 $\xi_p=-\bar\chi(4)J(\phi,\chi)/\sqrt p$，用 $\tau(\phi)\tau(\chi)=J(\phi,\chi)\tau(\eta)$、$\gamma(\phi)^4=1$、$\gamma(\chi)^3=J(\chi,\chi)/\sqrt p$，得
$$
 \boxed{\ \xi_p^{12}(\det A_h)^3=\left(J(\chi,\chi)/\sqrt p\right)^4=:\Theta_p .\ } \tag{L4}
$$
最后一个 Gauss 恒等式用 $\chi(-1)=1$ 及 $\bar\chi=\chi^2$。上述 Gauss–Jacobi 乘法恒等式都在两特征与乘积非平凡时使用，按加法变量和分组即证。

## 2. 不平衡混合矩

几何群包含 $\mathrm{SL}_4$，且 $\det^3$ 在几何群上平凡。这一额外断言有两种核法。由 0 处三阶伪反射及无穷处四个局部线性相位之和为零、四个驯 Kummer 特征乘积阶至多 3，可知 $\det^3$ 在两端无分歧，故在几何射影直线上平凡。也可直接用 (L3)，其右侧模长为 1 且不依赖 $h$。若该秩一层几何非平凡，统一导子界和迹公式会使这 $p-1$ 项的和为 $O(\sqrt p)$，矛盾。后一证法对充分大 $p$ 已够用。

固定非负整数 $a,b$。当 $12\nmid a-b$ 时，$\mathbf E_p Z_p^a\bar Z_p^{\,b}=O_{a,b}(p^{-1/2})$。若 $a-b=12m\ge0$，则
$$
 \mathbf E_p Z_p^a\bar Z_p^{\,b}=
 \Theta_p^m \sum_{\substack{\lambda\vdash b\\\ell(\lambda)\le4}}
       f^\lambda f^{\lambda+(3m,3m,3m,3m)}
 +O_{a,b}(p^{-1/2}).                                                 \tag{L5}
$$
负差取共轭。这里 $f^\lambda$ 为标准杨表数。由 [Schur–Weyl 对偶与最高权](https://math.mit.edu/~etingof/representationtheorybook.pdf#page=130)，相差 $12m$ 的两表示在 $\mathrm{SL}_4$ 上相同恰当四行同时差 $3m$。整个不变量空间上算术矩阵按 $\det^{3m}$ 作用；可用任一个 $A_h$ 代表算术 Frobenius 陪集。配合 (L4) 及 [前稿式 (4)](FourierMoments.md) 得 (L5)。

## 3. Jacobi 和角度在倒数权下的消失

对于任一固定正整数 $m$，有
$$
 \sum_{\substack{p\le X\\ p\equiv1\bmod3}}
   \frac{\Re(\Theta_p^m)}p=O_m(1).                                  \tag{L6}
$$
以下给出通过平面格点和 Euler 乘积的证明，无须假设素数角度独立。

写 $\zeta=\zeta_3,\ \mathcal O=\mathbb Z[\zeta]$。此环对范数 Euclid，因为在基 $1,\zeta$ 中把两实系数各舍入到最近整数，余项范数不超过 $3/4$。六个单位在 $(\mathcal O/(3))^\times$ 中取遍六个剩余类。因此每个与 3 互素的整理想有唯一的生成元 $\alpha\equiv1\bmod3$。这些生成元按理想乘法相乘。

$J=J(\chi,\chi)$ 满足 $J\bar J=p$ 且 $J\equiv-1\bmod3$。后一式在模 $(1-\zeta)^2$ 展开 $\zeta^e=1+e(\zeta-1)$，常数项为 $p-2$，一次系数对 $x\ne0,1$ 是 $\chi(x),\chi(1-x)$ 的指数之和，各自模 3 的指数和为 0。故 $-J$ 与 $-\bar J$ 正是两个 $p$ 上方素理想的上述生成元。选择另一个三次特征只会复共轭。

令 $\chi_m(\mathfrak a)=(\alpha/|\alpha|)^{4m}$，在与 3 互素的理想上定义，其他理想处取零。则
$$
 \sum_{N\mathfrak a\le X}\chi_m(\mathfrak a)=O_m(\sqrt X),\qquad
 \sum_{\substack{N\mathfrak a\le X\\(\mathfrak a,3)=1}}1=c_0 X+O(\sqrt X)
$$
其中 $c_0>0$。这是平面中陪集 $1+3\mathcal O$ 截到半径 $\sqrt X$ 圆盘的格点估计。角函数的圆盘积分为零，边界基本胞有 $O(\sqrt X)$ 个，内部远离原点的胞上误差为 $O_m(1/|z|)$，按单位宽环带求和仍为 $O_m(\sqrt X)$。

因此 $L_m(s)=\sum \chi_m(\mathfrak a)N\mathfrak a^{-s}$ 在 $\Re s>1/2$ 全纯，$L_0(s)$ 在 1 有简单极点。实数 $s>1$ 上，按 Euler 乘积对数使用 $3+4\cos t+\cos(2t)=2(1+\cos t)^2\ge0$，得
$$
 L_0(s)^3 |L_m(s)|^4 |L_{2m}(s)|\ge1.
$$
故 $L_m(1)\ne0$，否则左边趋零。取对数并去掉绝对可和的高次项，得到 $\sum_{\mathfrak p}\Re\chi_m(\mathfrak p)(N\mathfrak p)^{-s}=O_m(1)$。惰性素理想的范数是 $p^2$，分裂素理想成共轭对给 $2\Re\Theta_p^m$。

取 $s=1+1/\log X$。用 Chebyshev 上界 $\pi(t)\ll t/\log t$ 部分求和得 $\sum_{p>X}p^{-s}=O(1)$、$\sum_{p\le X}(1-p^{1-s})/p=O(1)$，证明 (L6)。同理对 $\log L_0$ 用简单极点可得
$\sum_{p\le X,\ p\equiv1(3)}1/p=\tfrac12\log\log X+O(1)$。

## 4. 取绝对值的一阶矩及实际整弧范围

对 $[-8,8]$ 上的实多项式 $P$，在 $P(Z_p+\bar Z_p)$ 中同指数差的非平衡项和共轭项配对。由 (L5)–(L6)，除平衡项以外，按 $1/p$ 累加只贡献 $O_P(1)$。平衡项 $M_j=\sum_{\ell(\lambda)\le4,\ \lambda\vdash j}(f^\lambda)^2$ 恰为 $\mathrm U(4)$ 上 $|\operatorname{Tr}U|^{2j}$ 的积分。因 Haar 积分在张量表示上投影到不变量，且 $\mathrm U(4)$ 在 $\mathrm{GL}_4(\mathbb C)$ 中 Zariski 稠密，计算与 [前稿 §3](FourierMoments.md) 相同。非平衡 Haar 矩由中心圆周旋转消失。故
$$
 \sum_{\substack{p\le X\\ p\equiv1(3)}}\frac{\mathbf E_p P(G(p,h))}{p}
  =\frac{\log\log X}{2}\int_{\mathrm U(4)}P(2\Re\operatorname{Tr}U)\,dU+O_P(1).
$$
用多项式一致逼近 $|x|$，先固定精度再取极限，并用 $\mathrm U(4)$ 中心圆周的角度平均 $\mathbf E|\cos t|=2/\pi$，即得 (L1) 第一式。此处不需要对非平衡矩的虚部另作任何素数平均。

在 [前稿 §5](FourierMoments.md) 中，光滑小素因子分母 $a$ 的 Euler 上界指数可直接用 (L1) 第一式，付出的 $p\mid h$ 例外仍为 $O(\log\log\log(3X))$（固定 $C_0$）。因此 $\kappa_\infty$ 代替 $\kappa_*$ 后其余 X.67 和 X.68 条件与求和不变。这个常数控制逐素数绝对值平均，未证明它是有符号主弧的最优常数。

## 5. 可复算区间

[verify_limit.py](verify_limit.py) 复用 [verify_moments.py](verify_moments.py) 的分数消元。令 $x=|\operatorname{Tr}U|^2$。在 24 个不同正有理平方节点上，对 $x^{1/2}$ 同时插值函数与导数得 47 次上界 $P_+(x)$。对 $x^{-1/2}$ 另用 24 个节点得 47 次下界 $P_-(x)$。因为二者的 48 阶导数依次为负、正，Hermite 余项给出 $xP_-(x)\le\sqrt x\le P_+(x)$，在 $x=0$ 连续延拓。逐项取 $M_j$，再用 Machin 公式的交错级数有理夹逼 $\pi$，所得严格界为
$$
 0.88433<\mu<0.88563,\qquad
 0.43619<\kappa_\infty<0.43702.
$$
运行 `python -B verify_limit.py` 即可。后半段另以 $p=7,13,19,31$ 直接枚举四次首一多项式检查行列式公式，使用浮点数只为发现相位或符号错误。指数区间完全由前半段分数证书给出。
