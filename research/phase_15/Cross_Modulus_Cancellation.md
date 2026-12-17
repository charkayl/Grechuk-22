# XV · 跨分母有符号抵消

沿用 [XIV 原格](../phase_14/Absolute_Arcs.md)，引入横向频率 $m$，对固定目标 $F=2$ 研究 $P\asymp T^4$ 的端点。本文的“跨分母”是指先在固定的短频率 h 上合并不同分母，再对 h 取绝对值。得到的无条件幂次节省适用于一族**正比例的平方自由合分母**，含一批 $m=0$ 理论完全看不到的分母。尚未证明所指定素分母上的足够抵消。文中不主张已获整数解下界。独立反审状态另见阶段签核。

## 1. 端点公式与真正的门槛

记 $e(t)=\exp(2\pi it)$，$e_q(t)=e(t/q)$。固定非零非负 $W\in C_c^\infty(\mathbb R^3)$，置
$$
 F=x^3+y^2z+z^2,\qquad X=T^4,\quad Y=T^3,\quad Z=T^6,
 \qquad S_T(\alpha)=\sum_{\mathbb Z^3}W(x/X,y/Y,z/Z)e(\alpha(F-2)).
$$
设 $Q=\gamma X,\ H=Q/Y=\gamma T$，$\gamma>0$ 固定，$Q<q\le 2Q$。取固定 $t_0>0$ 足够小，使 $2\pi t_0\sup_{\operatorname{supp}W}|F|\le \pi/4$。各弧为 $\alpha=a/q+t/T^{12}$，$(a,q)=1,\ |t|\le t_0$。因不同中心间距至少 $(4Q^2)^{-1}$，弧互不交。对于 [XIV 定义的主弧](../phase_14/Absolute_Arcs.md) 截断参数 $Q_0\le Q$，这些弧全部在补集内，直接比较半径之和与 $1/(q q_0)$ 即得。

定义
$$
\begin{aligned}
 K_q(m,h)&=q^{-2}\sum_{a\bmod q}^{*}\sum_{x,y,z\bmod q}
                 e_q(a(F-2)+mx+hy),\\
 \Psi_q(m,h)&=\int_{-t_0}^{t_0}\!\!\int_{\mathbb R^3}
 W(u,v,w)e\!\left(t(F(u,v,w)-2/T^{12})-(mXu+hYv)/q\right)
                         \,du\,dv\,dw\,dt,\\
 R_{q,h}&=\sum_{m\in\mathbb Z}K_q(m,h)\Psi_q(m,h).
\end{aligned}                                                     \tag{1}
$$
此处实变量 w 仅是原格第三坐标的积分哑元。对任意所取分母集 $\mathcal Q$，把相应弧并记作 $\mathcal E(\mathcal Q)$。三维 Poisson 给出
$$
 \int_{\mathcal E(\mathcal Q)} S_T(\alpha)\,d\alpha
   =T\sum_{q\in\mathcal Q}q^{-1}\sum_{h\in\mathbb Z}R_{q,h}+O_{W,A,\gamma}(T^{-A})
                                                          \tag{2}
$$
对每个固定 $A>0$ 成立。体积 $XYZ=T^{13}$ 乘弧尺度 $T^{-12}$ 及 $q^{-3}q^2$ 给出 $T/q$。z 非零对偶频 k 有 $|k|Z/q\gg |k|T^2$，权的各阶 Fourier 衰减少损失任意给定负幂，足以吸收所有有限和及其余对偶频求和。对任意固定 $B$ 有
$$
 |\Psi_q(m,h)|+H|\partial_h\Psi_q(m,h)|\ll_{B,W,\gamma}
                  (1+|m|)^{-B}(1+|h|/H)^{-B}.
$$
但 m 为非零常数时 $mX/q\asymp |m|$，不能当成随 T 的任意负幂误差。

对奇素数 p，记 $\phi$ 为二次特征，零处为零。先按 a 正交，再按 z 解二次方程，恰得
$$
 K_p(m,h)=p^{-1}\sum_{x,y\bmod p}\phi(y^4-4x^3+8)e_p(mx+hy).
                                                               \tag{3}
$$
这也等于 $\phi(-1)p^{-1}\sum_{x,y}\phi(x^3-y^4/4-2)e_p(mx+hy)$。互素 $b,c$ 满足
$$
 K_{bc}(m,h)=K_b(\bar c m,\bar c h)K_c(\bar b m,\bar b h).
                                                               \tag{4}
$$
在 (3) 上应用 XIV §5 的 Fu 界可得 $|K_p|\ll1$，对所有 $p>3$ 一致。

因此对 $Q<p\le2Q,\ p\equiv7\bmod12$，(2) 的逐项上界为 $O(TH/\log Q)$。需要该簇有符号总和为 $o(T)$ 时，等价门槛是
$$
 \sum_{\substack{Q<p\le2Q\\p\equiv7\bmod12}}
       \frac Qp\sum_h R_{p,h}=o(Q).                              \tag{5}
$$
特别地，平均每素数只要求 $o(\log Q)$，逐对 $(p,h)$ 的有效尺度约为 $o(\log Q/H)$。节省因子 $H/\log Q$ 后还须有趋零量。仅固定有界多个 h 的贡献已经是 $O(T/\log Q)$，这包括 $m=h=0$ 的 Artin 项。假设只在各 p 上有 $\ll H^{1/2}$ 的短和界，所得 $O(T H^{1/2}/\log Q)$ 仍会超过 T。只要单侧下界时，可改成要求左端实部大于 $-cQ$，并与正主项及所有其他弧的下界合计后严格为正。本文未得到这条单侧控制。

**w 格的区别。** 若独立在全格 $(x,y,w)$ 对 $w^2+4x^3-y^4-8$ 写相同归一化、独立固定光滑实权及相同半宽的弧，亦有 (2)，只需重定义实相位和权。对奇 q 且第三对偶频为零，$w=2z+y^2\bmod q$ 双射，分子换成 $4a\bmod q$ 后给出完全相同的 (1) 中 $K_q$。故下文在这套全 w 格上也成立。若限制 $w\equiv y^2\bmod2$、改变弧或比较精确实权，应另核尺度与格密度。整数零水平上自动有该奇偶关系，仅靠此关系无法把两套弧积分直接认同。


## 2. 非零 x 频的秩九几何

**局部命题。** 存在绝对常数 $p_0$，对每个 $p>p_0$ 及每个 $m\in\mathbf F_p^\times$，$h\mapsto K_p(m,h)$ 是某个权零、几何不可约、在整个 $\mathbb A^1$ 上光滑的秩九层 $\mathcal K_m$ 的迹。其几何单值群含 $\mathrm{SL}_9$。无穷处有八维斜率一部分及一维斜率四部分，前者限制到野惯性后为
$$
                  \bigoplus_{\zeta^4=-8} \mathcal L_{\psi(\zeta h)}^{\oplus 2}.
                                                               \tag{6}
$$
这适用于所有充分大素数，包括 $p\equiv2\bmod3$。

**所用标准事实。** 取 $\ell\neq p$，用 $\overline{\mathbf Q}_\ell$ 系数、固定复嵌入及半 Tate 归一化，$\psi=e_p$。下列光滑层在有限奇点处均取中间延拓。使用 [Laumon §1.3–1.4](https://www.numdam.org/item/PMIHES_1987__65__131_0.pdf#page=18) 的 Fourier–Deligne 变换、反演与纯性，[§2.3](https://www.numdam.org/item/PMIHES_1987__65__131_0.pdf#page=30) 的稳相和消失圈公式，以及 [Théorème 2.4.3 和 Proposition 2.5.3.1](https://www.numdam.org/item/PMIHES_1987__65__131_0.pdf#page=34) 的局部等价、秩及 Kummer 公式。具体使用如下。

1. 归一化 Fourier 变换对迹为 $-p^{-1/2}\sum_t f(t)e_p(rt)$，逆变换取相反号的指数。对几何不可约中间延拓，除变成点支集的线性 Artin–Schreier 例外，结果仍几何不可约，光滑开集上保归一化纯权。本文各步骤都有正泛秩。
2. 有限点的非平凡驯特征在变换后的无穷处各给一项驯特征乘相应的线性加性特征。反过来，无穷处的非平凡驯特征给变换后 0 处的非平凡驯消失圈商。光滑延拓的部分不产生额外有限点贡献。无穷处若纯斜率 $s<1$，经 $(\infty,0)$ 给出秩乘 $1-s$、斜率 $s/(1-s)$ 的商。有限 0 处无不变量的正斜率 s 经 $(0,\infty)$ 给出秩乘 $1+s$、斜率 $s/(1+s)$ 的部分。无穷处纯斜率 $s>1$ 经 $(\infty,\infty)$ 给出秩乘 $s-1$、斜率 $s/(s-1)$ 的部分，且不产生有限奇点。这些斜率公式也可先对各不可约惯性成分用局部等价及 Swan 不变性，再用正合性合并。无穷处无斜率一时，不产生其他非零有限奇点。

**构造。** 令 $\pi(x)=x^3=u$，取
$$
 \mathcal P_m=\pi_*\mathcal L_{\psi(mx)},\quad
 \mathcal A_m=\mathrm{FT}(\mathcal P_m),\quad
 \mathcal R_m=\mathrm{FT}^{-1}(\mathcal A_m\otimes\mathcal L_{\phi(r)}).
$$
最后两式的中间变量是 r。在 $\mathbb G_m$ 上，$\mathcal P_m$ 拉到三次覆盖即三条互异线 $\mathcal L_{\psi(m\omega x)},\ \omega^3=1$ 之和，覆盖群传递置换，故几何不可约。0 处是驯正则置换表示，含平凡特征与两个非平凡三次特征。其不变空间维一，符合有限推前的 0 处茎。无穷处纯斜率 $1/3$，因为驯三次拉回后斜率都是一。故 $\mathcal A_m$ 在 $\mathbb G_m$ 上光滑，秩二，0 处秩二的斜率 $1/2$，无不变量。无穷处是两个不同的非平凡三次驯特征。

乘上二次 Kummer 后，0 处仍无惯性不变量，故零茎给出正确中间延拓，无穷处成为两个不同的六次驯特征。逆 Fourier 后 $\mathcal R_m$ 的无穷处秩三、纯斜率 $1/3$。唯一有限奇点 0 的消失圈商为两个不同非平凡六次驯特征，核为一维惯性不变量。此处野惯性平凡，因为它若在两层间作非平凡幺幂作用，就会把 pro-p 群非平凡映到加性 $\ell$ 进群。驯生成元的三个特征值两两不同，故作用半单。

直接展开两个 Fourier 变换，$\mathcal R_m$ 在 u 的迹为
$$
      \frac{\tau(\phi)}p\sum_x\phi(x^3-u)e_p(mx),\qquad
      \tau(\phi)=\sum_r\phi(r)e_p(r).
$$
取 $g(y)=y^4/4+2$。层 $g^*\mathcal R_m$ 在四个根 $\zeta^4=-8$ 处保留上述驯惯性，0 处光滑，无穷处纯斜率 $4/3$。拉回仍几何不可约。理由是去掉 $u=0,2$ 后，覆盖是四次循环 étale，去掉额外光滑点不减小几何像。秩三不可约表示限制到指数四的循环商之核，若可约则由 Clifford 分解或诱导互反必与某非平凡商特征扭曲同构。具体地，限制后的自同态空间等于原表示向其各商特征扭曲的 Hom 之和。限制到正规有限指数子群时表示半单，由一个不可约子空间的全部共轭张成即可看出。取行列式则扭曲的三次幂平凡，与四次商矛盾。

对 $g^*\mathcal R_m$ 再作 y 到 h 的 Fourier。无穷处的秩三斜率 $4/3$ 给一个秩一、斜率四的部分，无有限奇点。四个根另给 (6)。所以结果在整条仿射线上光滑，几何不可约，秩九。由上面的迹公式，乘无分歧常数 $-\phi(-1)\sqrt p/\tau(\phi)$ 即为 (3)，其模长为一。取此归一化为 $\mathcal K_m$。

**几何群。** 令 G 为几何像的 Zariski 闭包，作用于 $V$ 维数九。由 (6) 及高斜率的一维部分，在斜率一以上的某个高阶惯性群中可取元素 s，作用为 $\operatorname{diag}(\lambda,1,\ldots,1)$，其中 $\lambda$ 有非平凡 p 幂阶。只用 $\lambda\ne\lambda^{-1},\ \lambda\ne1$。对于 $p>9$，几何基本群没有非平凡的九个或更少对象的置换像，因为其阶与 p 互素，则对应的仿射直线有限 étale 覆盖在无穷至多驯分歧，由 Riemann–Hurwitz 必平凡。故没有被置换的真分块。

若 $G^\circ$ 全为标量，射影像有限。取它在 $\mathrm{SL}_9$ 内的有限全原像，由 [Jordan 定理](https://arxiv.org/pdf/2603.15813#page=1) 有指数至多 $J(9)$ 的阿贝尔正规子群。该子群的同时特征空间被置换，故它只能为标量。于是射影像阶至多 $J(9)$，与 s 的射影阶至少 p 矛盾，取 $p>J(9)$ 即可。

$G^\circ$ 的幺幂根基有非零固定向量，因正规性及不可约性，根基平凡。故作用完全可约，等型空间被 G 置换，只能有一种等型。如有重数，则 $V=U\otimes M$，两因子均三维。由不可约矩阵代数定理，$G^\circ$ 的线性包络是 $\operatorname{End}(U)\otimes1$。其正规化子中每元形如 $A\otimes B$，因为矩阵代数自同构为内自同构，抵消后属于交换代数。s 不可能为此种张量。事实上两个因子的特征值两两相乘得九个特征值，若其中八个为一，先取完整的一行再取完整的一列，迫使九个全为一。

故 $G^\circ$ 不可约。写 $V=E\oplus U$ 为 s 的一维及八维特征空间。李代数 $\mathfrak g$ 在 $\operatorname{Ad}(s)$ 下分成块对角部分及 $\operatorname{Hom}(E,U),\operatorname{Hom}(U,E)$ 中的两部分，因 $1,\lambda,\lambda^{-1}$ 互异。前一非对角部分的像之和 $U_0\subset U$ 在块对角部分下不变，由交换子即知。于是 $E\oplus U_0$ 在整个李代数下不变，必为全空间。由 E 一维知第一部分给出全部 $\operatorname{Hom}(E,U)$，对偶论证给出另一部分。取交换子得 $\mathfrak{sl}_9\subset\mathfrak g$，故 $G\supseteq\mathrm{SL}_9$。证毕。


## 3. 正交性与例外关系

对 $m,m'\neq0,\ c,c'\neq0$，考虑仿射拉回
$$
      \mathcal K_m(c(h+t)),\qquad \mathcal K_{m'}(c'(h+t')).
$$
若二者在几何上相差秩一扭曲，必有
$$
       c^4=(c')^4,\qquad t=t',\qquad m^3=(m')^3.                  \tag{7}
$$
若第二者换成对偶，最后一项改为 $m^3=-(m')^3$。

**证明。** 秩一扭曲在所有有限点无分歧，因为两边均光滑。无穷处野惯性上，至少一对低斜率特征必须互相对应，因每边只有一个高斜率特征。故该扭曲在野惯性上为线性加性特征；它于是把全部低斜率部分对应到低斜率部分，系数集 $c\{\zeta:\zeta^4=-8\}$ 和 $c'\{\zeta:\zeta^4=-8\}$ 至多差同一平移，每个根出现两次。两集元素和为零且 $p>3$，平移为零。对偶只使系数变负。故首项成立，扭曲至多驯分歧，由仿射直线无非平凡驯覆盖而几何平凡。

$y\mapsto i y,\ i^4=1$ 保持输入 $g(y)$，因此其 Fourier 变换也在乘四次单位根下不变。且 $\mathcal K_{m'}^\vee$ 在几何上等于 $\mathcal K_{-m'}$。后者可由 Fourier 变换与对偶的相容性得出，也可在每个有限扩域中对迹取复共轭并换 $y\mapsto-y$，再用纯性与 Chebotarev。这里对扩域的归一化常数亦正确，因为二次 Gauss 和在次数 j 扩域上为 $(-1)^{j-1}\tau(\phi)^j$，与末次 Fourier 的负号合并恰给上述常数的 j 次幂。

因此可把问题化为 $\mathcal K_m(h+b)\cong\mathcal K_{m'}(h)$，$b=c(t-t')$。逆 Fourier 给 $g^*\mathcal R_m\otimes\mathcal L_{\psi(by)}\cong g^*\mathcal R_{m'}$。同时作 $y\mapsto-y$，比较行列式，得 $\mathcal L_{\psi(6by)}$ 几何平凡，故 $b=0$。按第 2 节的诱导互反，两个拉回同构意味着 $\mathcal R_m,\mathcal R_{m'}$ 相差四次覆盖的商特征。两者在 $u=2$ 都光滑，所有非平凡商特征均在该处有分歧，故只能是平凡特征。反演 Fourier 并消去二次 Kummer 后，$\mathcal P_m\cong\mathcal P_{m'}$。拉回到三次覆盖并比较三条线性特征得 $m^3=(m')^3$。这也证明了对偶情形。

**相关和推论。** 令 $p>p_0$，$n\neq0$，$\lambda,\lambda'\neq0$，$t_1,\dots,t_j$ 模 p 两两不同。以下任一种 $B$ 都满足
$$
 \left|\frac1p\sum_{h\bmod p}
     e_p(lh)\prod_{i=1}^j B^{[i]}(\alpha h+t_i)\right|
             \ll_j p^{-1/2}\qquad (\alpha\ne0,\ l\in\mathbf F_p), \tag{8}
$$
其中 $B^{[i]}$ 可独立取 B 或其复共轭，$j\ge1$。

* $B(u)=K_p(n,\lambda u)\overline{K_p(n',\lambda' u)}$，$n'\ne0,\ \lambda^4\ne(\lambda')^4$。
* $B(u)=K_p(n,\lambda u)\overline{K_p(n',\lambda u)}$，$n'\ne0,\ (n')^3\ne n^3$，允许 $(n')^3=-n^3$。
* $B(u)=K_p(n,\lambda u)\overline{K_p(0,\lambda' u)}$。
* $B(u)=|K_p(n,\lambda u)|^2-1$。
* $B(u)=K_p(0,\lambda u)K_p(0,\lambda' u)$，$\lambda^4\ne(\lambda')^4$。

**证明。** 对 m 零频引用 [XIII FourierMoments §1–2](../phase_13/agent_analytic/FourierMoments.md)。当 $p\equiv2\bmod3$ 时该迹恒零，当 $p\equiv1\bmod3$ 时分成一对秩四、几何群含 $\mathrm{SL}_4$ 的层与其对偶的迹乘常数，唯一有限奇点为 0，且当地惯性非标量。不同平移的秩四因子即使允许对偶、秩一扭曲也不能同构，因非标量惯性所在点不同。同一平移的两种缩放在四次幂不同时亦不能同构，由无穷处四个线性系数集的比较即得，见 [XIII Coprime §3](../phase_13/agent_analytic/Coprime.md)。

上述层的几何群连通分支为相应的特殊线性群。这里使用纯光滑层几何群的连通分支半单这一标准事实，见 [Katz 第 11 页对 Weil II 1.3.9 与 3.4.1 的引用](https://web.math.princeton.edu/~nmk/wittchar25.pdf#page=11)。删去有限额外点不减小几何像。若这些层之间无秩一扭曲意义下的几何同构或对偶同构，则直和的几何群含各自 $\mathrm{SL}$ 的直积。此即 [Fouvry–Kowalski–Michel, Lemma 2.4](https://arxiv.org/pdf/1405.2293#page=9) 的特殊情形。也可直接看连通群李代数到各 $\mathfrak{sl}$ 的满投影。根基投影全零，故为简单理想直和。若某个简单理想投影到两因子非零，则是两个同维特殊线性李代数间的同构。由 A 型自同构分类，标准表示在两处等价或互为对偶。唯一交织线由全几何群保持，给出所排除的秩一扭曲关系。

第一类由 (7) 即有上述独立性。第二类除 $(n')^3=-n^3$ 外亦然。例外时 $n'=-\omega n$ 且 $\omega^3=1$，换 $x\mapsto\omega x$ 并取共轭，B 就是 $K_p(n,\lambda u)^2$，每个平移的标准表示张量平方及其对偶在 $\mathrm{SL}_9$ 下均无不变量。第三类的两群秩数不同，彼此独立。第四类正是无迹自同态表示的迹，亦无不变量。第五类由上述秩四论证。不同平移间由 (7) 和秩四论证独立。乘 $e_p(lh)$ 的秩一层不影响连通半单群作用，故均无几何余不变量。各积的秩与奇点数只依赖 j，所有斜率至多四。紧支迹公式、Grothendieck–Ogg–Shafarevich 和 Deligne 权界给 (8)，有限删点的有界损失可吸收。特别地对第四类 $j=1$ 有
$$
          p^{-1}\sum_{h\bmod p}|K_p(n,h)|^2=1+O(p^{-1/2}) .       \tag{9}
$$


## 4. 可分解合分母的端点定理

取 $Q=\gamma T^4,\ H=Q/Y$ 及前述 $\Psi_q,R_{q,h}$。以下 $\mathcal D$ 是 $Q<q\le2Q$ 的所有平方自由整数中，满足下述条件者。

* 每个素因子均大于固定常数 $p_0$。增大此常数使 (9) 的均值至少 $1/2$。
* 存在除数 d 及素因子 p，满足
$$
 Q^{0.005}\le d\le Q^{0.010},\qquad Q^{0.065}\le p\le Q^{0.435},
 \qquad q=d\,p\,r_1\cdots r_k,\qquad
 k\le6,\quad 1<r_i\le Q^{0.21}.
$$
若有多种选择，先取最小 d，然后固定一种 p 和其余分解。特别地 p 和各 $r_i$ 可以按 $r=q/d$ 唯一选定。令 $d(r)$ 的取值集合为 $\mathcal D_r=\{d:dr\in\mathcal D,\ d\text{ 是选定的除数}\}$。

**定理。** $\#\mathcal D\asymp Q$。对任意复数 $|\beta_q|\le1$，有
$$
 \boxed{\displaystyle
 \mathcal B=T\sum_{h\in\mathbf Z}\sum_r
    \left|\sum_{d\in\mathcal D_r}
         \frac{\beta_{dr}}{dr}R_{dr,h}\right|\ll T H Q^{-1/20000}.} \tag{10}
$$
同时，每个固定 $\epsilon>0$ 有
$$
 \boxed{\displaystyle
 \mathcal A=T\sum_{h\in\mathbf Z}\sum_{q\in\mathcal D}q^{-1}|R_{q,h}|
                  \gg_\epsilon T H Q^{-\epsilon}.}                 \tag{11}
$$
(11) 的下界可以只取某个固定正比例子族，所有该子族的 q 均有一个 $2\bmod3$ 的素因子，从而 $K_q(0,h)=0$ 对每个 h 成立。这里 (11) 已经合并全部 x 频，不能用省略非零 x 频的旧结果代替。(10) 实际可把 m 求和移至绝对值外，故不利用 m 间的抵消。两式间有固定幂次的间距。推论是原始 (2) 中 $\mathcal D$ 的总贡献为 $O(T^{2-1/5000})$，离 $o(T)$ 仍远。

### 4.1. 仅用末素数的差分估计

若区间 I 中整数个数 N 满足 $N\gg Q^{0.23}$，末素数 p 如上，对 $k\le6$ 个两两互素且与 p 互素的周期 $r_i\le Q^{0.21}$，令 $|f_i|\le1$ 为任意以 $r_i$ 为周期的函数。B 如 (8)，$\alpha\ne0\bmod p$。则
$$
 \left|\mathbb E_{n\in I}\prod_i f_i(n)\, B(\alpha n+v)\right|
                            \ll Q^{-\rho},\qquad \rho=1/6400.       \tag{12}
$$
取 $D=\lfloor Q^{0.01}\rfloor$，按周期逐个作差分。对周期 r 的有界 f 和任意有界 g，
$$
 |\mathbb E_{n\in I} f(n)g(n)|^2\ll
          \frac{Dr}N+\frac1D+
       \frac1D\sum_{d=1}^D|\mathbb E_{n\in I}
                                   g(n+dr)\overline{g(n)}|.
$$
由先将 n 平移 $dr$ 并平均，再用 Cauchy 即得，去掉平移边界的损失计入 $Dr/N$。在第 k 次差分后出现 $2^k$ 个偏移，其差为 $\alpha\sum_i\epsilon_i d_i r_i$，$\epsilon_i\in\{0,1,-1\}$。每个非平凡碰撞式在其余变量固定后至多有一个 $d_i$ 解，因为 $D<p$。故坏向量比例 $O(1/D)$。无碰撞时由 (8) 及区间 Fourier 补全，均值上界
$$
             O(p^{-1/2}+p^{1/2}\log p/N).
$$
补全只需把 I 拆为整周期及一个尾段，尾段区间指示函数的归一化 Fourier 系数一范数 $O(\log p)$。上式、所有 $Dr_i/N$、坏向量比例和 $1/D$ 均为 $O(Q^{-0.01})$。逐级 Jensen 返回，最差损失六次平方根，得到 (12)。$k=0$ 时直接补全。若各 $f_i$ 的上界乘积为 $Q^{o(1)}$，则右侧乘 $Q^{o(1)}$ 即可。

### 4.2. 固定 r、变化 d

取 $d\ne d'\in\mathcal D_r$，固定 m。任意 $L\ge H$ 及长度至多 L 的区间 J 满足
$$
 \sum_{h\in J} K_{dr}(m,h)\overline{K_{d'r}(m,h)}
                        \ll L Q^{-\rho+o(1)}.                     \tag{13}
$$
先证长度在 $[L,2L]$ 的情形。按 $b=\operatorname{lcm}(d,d')\le Q^{0.02}$ 分剩余类，$h=h_0+bn$，每类长度 $\gg Q^{0.23}$。由 (4)，d 和 $d'$ 处各因子固定。其余 $r_i$ 处为任意周期函数，所有这些因子的上界乘积至多 $C^{2\omega(q q')+O(\omega(q q'))}=Q^{o(1)}$，用的是平方自由性及素数点值界。末素数 p 处出现两种缩放
$$
 \lambda=\overline{d(r/p)},\qquad
 \lambda'=\overline{d'(r/p)}\pmod p.
$$
因 $0<|d^4-(d')^4|\le Q^{0.04}<p$，四次幂不同。若 $p\nmid m$，用 (8) 第一类 $n=\lambda m,\ n'=\lambda'm$；若 $p\mid m$，则用第五类。两者均可用 (12)，因 $b\not\equiv0\bmod p$。合并所有类给 (13)。任意较短区间可作两个长度在 $[L,2L]$ 的区间之差，整数端点取整至多引入有界项。

在 $|h|\le H$ 及其外正负二进段上分别取 $L\asymp H$ 或 $L\asymp |h|,\ L\ge H$。由 (1) 的导数界及 (13) 部分求和，记 $N_r=\#\mathcal D_r$，得到
$$
 \begin{aligned}
 \sum_{h\text{ 在段内}}
 \left|\sum_{d\in\mathcal D_r}\frac{\beta_{dr}}{dr}
            K_{dr}(m,h)\Psi_{dr}(m,h)\right|^2
 \ll_B \frac{L Q^{o(1)}}{Q^2}
 (1+|m|)^{-2B}(1+L/H)^{-2B}
           (N_r+Q^{-\rho}N_r^2).
 \end{aligned}
$$
对角用点值界。由唯一选取 d，$\sum N_r\le 2Q$，且 $r\le2Q^{0.995}$，故 $\sum\sqrt{N_r}\ll Q^{1-0.005/2}$。先对 h 用 Cauchy，再合并 r，取 $B>2$ 求和 m 及所有段，得 $O(TH Q^{-\rho/2+o(1)})$，强于 (10)。此证明对不同 q 的相位确实作了比较，尽管允许逐 q 有界系数。若直接对每个 q、h 取绝对值，下一节说明同一结论无法成立。


### 4.3. 非零 x 频造成的真实绝对质量

令 $s=q/Q$。当 $h/H$ 固定时，把 $\Psi_q(1,h)$ 中的 $2/T^{12}$ 去掉得到极限函数。其在 $h=0$ 时是 $1/(\gamma s)$ 的整函数，且在这一自变量为零时实部严格为正，由 $t_0$ 的选择即知。因此有固定闭区间 $[s_1,s_2]\subset(1,2)$，$s_1<s_2$，及常数 $c_1>0$，使
$$
  |\Psi_q(1,h)|\gg_W1\qquad (s_1 Q<q\le s_2Q,\quad 1\le h\le c_1 H)
$$
对充分大 T 成立。隐常数亦允许依赖 $\gamma,t_0$。

取以下子族
$$
 q=a d p_1p_2p_3p_4p_5\in(s_1 Q,s_2Q].
$$
其中 $a\le Q^{0.002}$ 平方自由且无 $\le p_0$ 的素因子，d 为 $Q^{0.006}<d<Q^{0.009}$ 内 $2\bmod3$ 素数。前四个 $p_i$ 为素数，其 $\log p_i/\log Q$ 各在 $(0.20,0.205)$ 中预先选定的四个互不相交正长度闭区间内。末素数 $p_5$ 由 q 的范围决定，故 $Q^{0.168}<p_5<Q^{0.195}$。所有角色唯一可辨。该族属于 $\mathcal D$，例如取 p 为 $p_5$，剩余四素数及 $a>1$ 时的 a 作至多五块。这里仅需某种允许分解，无须它恰好是 (10) 中的选定分解。

固定其余因子，素数定理给 $p_5$ 至少
$\gg Q/(a d p_1p_2p_3p_4\log Q)$ 种选项。按素数倒数求和，d 及各 $p_1,\ldots,p_4$ 均贡献正的常数下界，由固定模三素数定理及部分求和即可。a 的倒数和 $\gg\log Q$，因为与固定小素数乘积互素的平方自由数有正密度。用 $\mu^2(a)=\sum_{b^2\mid a}\mu(b)$ 计数并对 $1/b^2$ 绝对求和即得该密度。故子族有 $\gg Q$ 个分母，且 $K_q(0,h)\equiv0$，因 d 处立方为置换。

对每个该族的 q，令 $J=[1,c_1H]$。有
$$
 \sum_{h\in J}|K_q(1,h)|^2\gg H Q^{-o(1)},\qquad
 \sum_{h\in J'}K_q(m,h)\overline{K_q(1,h)}
                         \ll H Q^{-\rho+o(1)}                     \tag{14}
$$
其中 $J'\subset J$ 为任意子区间，$0<|m|\le Q^{0.01},\ m\ne1$。

第二式仍把短区间写成长区间之差，按 $ad$ 分类，此时每类长度 $\gg Q^{0.239}$。以 $p_5$ 为末素数，前四个素数为周期。模 $p_5$ 有 $m^3\ne1$，由 $0<|m^3-1|<p_5$。故用 (8) 第二类和 (12)，包括 $m=-1$。第一式同样按 $ad$ 分类。在其余五个因子上把局部模平方写成 $1+(|K|^2-1)$。展开后每个非常数子积任取其中一个素数为末素数，其余至多四个为周期，用 (8) 第四类和 (12)。故每个剩余类上该五因子乘积的平均为 $1+O(Q^{-\rho})$。再并合 $ad$ 各类，各类长度均 $\asymp H/(ad)$，由 (9) 与 CRT 得第一式，下界因子至少为 $2^{-\omega(ad)}=Q^{-o(1)}$。

最后计算
$$
 \sum_{h\in J}R_{q,h}\overline{K_q(1,h)\Psi_q(1,h)}.
$$
$m=1$ 的贡献 $\gg H Q^{-o(1)}$，$m=0$ 消失。其余 $|m|\le Q^{0.01}$ 由 (14) 部分求和，利用 $\Psi_q$ 及导数关于 m 的快速衰减，总计 $O(H Q^{-\rho+o(1)})$。尾项由相同衰减和平凡点值控制到 $O(H Q^{-1})$。因测试因子绝对值至多 $Q^{o(1)}$，故 $\sum_{h\in J}|R_{q,h}|\gg H Q^{-o(1)}$，求和 q 即证 (11)。

**边界核查。** (10) 只对指定族，未选 q 包括全部素数。幂次分离比较的是 (11) 的 $(q,h)$ 绝对质量，不是每个 q 已经把 h 也合并的绝对值和。任意 $\beta_q$ 不能随 h 改变。下界在固定原格光滑权下使用 $m=1$ 投影，不能让实权依赖 T 来放大该系数。固定任意小 $\gamma>0$ 均可，常数不要求随 $\gamma\downarrow0$ 一致。应用 (4) 时 h 和 m 两者都乘逆元。遗漏 m 的逆元会改变 (7) 的使用。


### 4.4. 与直接按 h 差分的比较

仅估计指定弧的有符号积分时，对 $\mathcal D$ **逐个 q** 同样能节省幂次。固定 q、m，按 d 分类而不用 $\operatorname{lcm}(d,d')$。在末素数 p 处取单因子 $B(u)=K_p(n,\lambda u)$，其中 n 可以为零。它满足 (8)，因不同平移的单层由 (7) 或秩四的有限奇点论证彼此独立，每个单层均无不变量。故 (12) 原样适用，部分求和给
$$
 T\sum_{q\in\mathcal D}q^{-1}\left|\sum_h R_{q,h}\right|
                        \ll TH Q^{-\rho+o(1)}.
$$
对纯积分该界甚至优于 (10)。(10) 的额外内容是可以在每组 $r,h$ 上任取一个共同相位，保持这种有符号估计，而没有先用不同 h 的抵消。(11) 排除了对每个 $q,h$ 直接取绝对值也能达到此精度。不能据此声称同一积分必须跨分母才能估计。

## 5. 有大素因子的分母与有理数放大

换用不同机制，令 $\mathcal L$ 为所有 $Q<q\le2Q$ 中平方自由、素因子均大于 $p_0$、具有至少一个除数
$$
                     Q^{0.205}\le d\le Q^{0.210}
$$
的整数。不要求其余因子可继续分块。记 $G(q,h)=K_q(0,h)$。若每个 q 的 $V_q(h)$ 满足
$$
 |V_q(h)|+H|\partial_h V_q(h)|\ll_B (1+|h|/H)^{-B}
$$
对任意固定 $B>1$ 一致成立，则
$$
 \boxed{\displaystyle
 \frac{T}{Q}\sum_{q\in\mathcal L}
     \left|\sum_{h\in\mathbf Z}G(q,h)V_q(h)\right|
                       \ll TH Q^{-1/500}.}                          \tag{15}
$$
此处允许先对每个 q 取合并 h 后的绝对值，实际在证明中联合使用多种分母和多个 h。不能像 (10) 那样在任意 h 上加相位。这个结论包括全部 $q=dp$ 且 d、p 均为 $7\bmod12$ 素数、d 在上述范围并且 $q\in(Q,2Q]$ 的情形。该族有 $\gg Q/\log Q$ 个分母，p 甚至 $\ge Q^{0.790}$，远超 (12) 中的最大末素数。对 $V_q(h)=\Psi_q(0,h)$ 有
$$
 \frac{T}{Q}\sum_{\substack{q=dp\ \text{如上}}}\sum_{h\in\mathbf Z}
             |G(q,h)\Psi_q(0,h)|\gg TH/\log Q .                    \tag{16}
$$
若仍用 (1) 原格紧支权，则这里只控制 $m=0$。第 5.3 节给出一套独立的正权，使 (15) 能直接估计所取分母的弧积分。

### 5.1. 乘积模数的短移位高矩

设 r 平方自由，每个素因子均大于 $p_0$。令 $L=\lfloor Q^{0.036}\rfloor,\ r\le2Q$。则
$$
 \sum_{x\bmod r}\left|L^{-1}\sum_{t=1}^L G(r,x+t)\right|^{24}
            \ll Q^{o(1)}(rL^{-12}+\sqrt r).                       \tag{17}
$$
若 r 为 $7\bmod12$ 素数，亦可把 G 换成 $G(r,\cdot)^2-2$。

在充分大素数处，对 $G(p,\lambda u)$ 或 $G(p,\lambda u)^2-2$（后者限 $p\equiv1\bmod3$）的 24 个平移，只要其中某个平移值出现恰好一次，完整相关和就为 $O(\sqrt p)$。第一种函数若 p 惰性则恒零。分裂时两种函数按第 3 节的秩四层分解，单独那一支与其他所有不同平移独立。若 $G=\xi K+\overline{\xi K}$，则
$G^2-2=\xi^2K^2+\overline{\xi^2 K^2}+2(|K|^2-1)$，没有几何平凡部分。故其他平移可任意重复而不影响无余不变量的结论。所有缩放均允许为任意非零数。

展开左边。没有任何整数单次平移的元组数 $O(L^{12})$，平凡估计即可。其余元组标记一个单次平移 $t_i$，记 $\Delta=\prod_{j\ne i}(t_j-t_i)\ne0$。对 $p\mid r,\ p\nmid\Delta$ 使用上述完全相关，对其余素数平凡估计。CRT 除了把自变量及所有平移同时乘单位外不产生其他改变，故总界为 $Q^{o(1)}\sqrt r\,(r,\Delta)^{1/2}$。固定 $t_i$ 后，对于每个其余变量，
$$
 L^{-1}\sum_{\substack{1\le t\le L\\t\ne t_i}}
       (r,t-t_i)^{1/2}
 \le L^{-1}\sum_{a\mid r} a^{1/2}\cdot 2L/a
 \le 2\tau(r).
$$
因 $(r,\Delta)\le\prod_{j\ne i}(r,t_j-t_i)$，整体系数的均值仅损失 $Q^{o(1)}$，即得 (17)。

### 5.2. 联合分母与短频率

每个 q 任选上述一个 d，写 $q=dr$。固定 r，按 $d\asymp D$ 分二进段。先在每个 h 和中把 h 换成 $h+dt,\ 1\le t\le L$，再平均 t。d 处因子不动，r 处变为 $G(r,\bar d h+t)$，这是利用固定目标下 (4) 的精确等式。把 $V_q(h+dt)$ 换回 $V_q(h)$，每个 q 的总损失为 $O(Q^{o(1)}DL)$，因对整数位移 j 有
$\sum_h|V_q(h+j)-V_q(h)|\le |j|\int |V_q'(x)|dx$。
此处 $DL/H\ll Q^{-0.004}$。

取 $H'=H Q^{0.0001}$，截去 $|h|>H'$ 可由快速衰减吸收到任意负幂误差。记 $\nu(x)$ 为此范围内允许的 $(d,h)$ 满足 $h/d\equiv x\bmod r$ 的对数。因 $D H'=o(r)$，模 r 相等强制有理数相等。于是
$$
                  \sum_x \nu(x)\ll D H',\qquad
                  \sum_x \nu(x)^2\ll D H'\log Q.
$$
为证后式，写 $d_1=g a,\ d_2=g b,\ (a,b)=1$。相等时 $h_1=a k,\ h_2=b k$。按 $\max(a,b)=j$ 分层，每层 $O(j)$ 个选择，g 有 $O(D/j)$ 种，k 有 $O(H'/j+1)$ 种，包括 $k=0$。在 $j\ll D$ 上求和且 $H'>D$ 即得。

记 (17) 左侧内均值为 A。把所有 d 处的因子和平滑权按上界 $Q^{o(1)}$ 取走后，剩下的总成本至多
$$
 \sum_x\nu(x)|A(x)|
 \le \left(\sum\nu\right)^{11/12}
      \left(\sum\nu^2\right)^{1/24}
      \left(\sum|A|^{24}\right)^{1/24}
 \ll Q^{o(1)}D H'
             \left(\frac{rL^{-12}+\sqrt r}{D H'}\right)^{1/24}.
$$
这里 $r\ll Q^{0.795}$，分子 $\ll Q^{0.3975}$，分母 $\gg Q^{0.4551}$。故即使把 $H'$ 换回 H，仍有超过 $Q^{0.002}$ 的节省。每个 D 的 r 至多 $O(Q/D)$ 种，求和各段并合并平移误差即得 (15)。此论证不需 d 遍历完整区间，也允许取任意子集。对紧支区间指示权且区间位于 $|h|\le cH$ 时，只需有界总变差，证明完全相同。若 d 处换为任意以 d 为周期、点值 $Q^{o(1)}$ 的函数，取出上界的步骤保持有效。

证明 (16) 时，取 d、p 均为指定同余类的素数。由固定模素数定理对 p 计数，再对 d 求倒数和，有 $\gg Q/\log Q$ 个。令 $J=[1,cH]$，c 充分小，(1) 给 $|\Psi_q(0,h)|\gg1$ 于 J。按 (17) 的第二种情形，对 r=p 用 $G(p,\cdot)^2-2$，d 处用 $G(d,\bar p h)^2$，刚才的证明给
$$
 \sum_{q=dp}\sum_{h\in J}|G(q,h)|^2
       =2\sum_{q=dp}\sum_{h\in J}|G(d,\bar p h)|^2
                              +O(QH Q^{-1/500}).
$$
由秩四二矩 $d^{-1}\sum_{u\bmod d} G(d,u)^2=2+O(d^{-1/2})$ 以及 $d=o(H)$，右端主项 $\gg QH/\log Q$。该半素族上 G 一致有界，故一阶绝对值满足所需下界。


### 5.3. 一套使 (15) 覆盖全部对偶频率的正权

本节明确改变权和弧定义。取非负非零 Schwartz 权 V，其 x 方向 Fourier 支集包含于 $[-1/(4\gamma),1/(4\gamma)]$，并可要求其 y、z 支集紧含于正半轴。例如取 x 方向为带宽 $1/(8\gamma)$ 的非零 Schwartz 函数的模平方，乘以非负紧支光滑 y、z 权。取固定
$$
       W_*(u,v,w)=\pi(1+F(u,v,w)^2)V(u,v,w).
$$
以 $S_{T,*}$ 表示把 W 换成 $W_*$ 后的原格和。对每个 $q\in\mathcal L$，记
$$
 I_q=\sum_{a\bmod q}^*\int_{|t|\le(\log T)^2}
     S_{T,*}(a/q+t/T^{12})e^{-2\pi|t|}\frac{dt}{T^{12}} .
$$
这些弧仍互不交且落在第 1 节指定的补集中。则
$$
                        \sum_{q\in\mathcal L}|I_q|
                          \ll TH Q^{-1/500}.                     \tag{18}
$$
事实上可将 t 积分扩到整条实轴，指数尾部比任意负幂小，足以覆盖 $S_{T,*}\ll T^{13}$ 和所有分数。积分给出的有效实权恰是
$$
 W_*\int_{\mathbb R}e^{-2\pi|t|} e(t(F-2/T^{12}))dt
       =\frac{1+F^2}{1+(F-2/T^{12})^2}\,V
       =V+O_{\mathcal S}(T^{-12}).
$$
最后的误差在任意固定 Schwartz 半范数中成立，因对平移参数求导后至多多项式增长。三维 Poisson 后此误差及非零第三对偶频均可忽略，前者即使直接对原格和所有分数平凡求和也只为 $O(T^{-12}\cdot T Q^2)=O(T^{-3})$。对 V，非零 m 因 $|m|X/q\ge1/(2\gamma)$ **恰好消失**。故用 (15) 取 $V_q(h)=\widehat V(0,hY/q,0)$ 即证 (18)，相同的 (16) 也成立，因 $\widehat V(\mathbf0)>0$。

采用此权时，完整圆积分仍为非负整数点加权和。若 V 的 y 支集远离 0，则任何无界 T 序列上该圆积分严格为正即足以推出无界新点。这个观察只说明选权保留了原存在性目标。(18) 既未控制其他弧，也未控制权 $1-e^{-2\pi|t|}$ 部分，不能由此推出圆积分正。


## 6. 解开素分母的三次扭曲

回到第 1 节的固定素数簇。对任意 $p>3,\ p\equiv1\bmod3$，取非平凡三次特征 $\chi$，$\eta=\phi\chi$，所有乘性特征（包括平凡特征）在零处延为零。写 $\tau(\nu)=\sum_{u\ne0}\nu(u)e_p(u)$。则对 $p\nmid h$ 有精确式
$$
 \boxed{\displaystyle
 K_p(0,h)=2\Re\left\{
 \overline{\chi}(4)\frac{\tau(\chi)}{\tau(\phi)}
 \frac1p\sum_{b,c\in\mathbf F_p^\times}
      \phi(b)\bar\chi(c)
      e_p\left(b+c-\frac{h^4}{8 b^2 c}\right)\right\}.}              \tag{19}
$$
所有分数在有限域内计算，尤其系数 $-1/8$ 在分子合并以后仍然保留。换 $\chi$ 为其共轭不会改变结果。此式把秩四部分表示成指数中有 $b^2c$ 倒数、分别带二次和三次特征的双和。即使 $p\equiv7\bmod12$ 没有四阶特征也成立。

**证明。** 记 $A(h)=\sum_y\eta(y^4+8)e_p(hy)$。由 [XIII FourierMoments §1](../phase_13/agent_analytic/FourierMoments.md) 中固定 y 时的 Jacobi 公式
$$
 K_p(0,h)=2\Re\left(\bar\chi(4)J(\phi,\chi)A(h)/p\right).
$$
此处利用了 $y\mapsto-y$ 的对称。对 A 中 $y\ne0$ 部分作乘法 Fourier 反演，按 $y^4=t$ 求和，得
$$
 A(h)=\eta(8)+\frac{\eta(8)}{p-1}
        \sum_{\lambda}\tau(\lambda^4)J(\bar\lambda,\eta)
                            \bar\lambda(-8h^4).
$$
具体地，$e_p(hy)=(p-1)^{-1}\sum_\nu \tau(\nu)\bar\nu(hy)$。若 $\nu$ 在四次单位根上非平凡，其贡献为零。写 $\nu=\lambda^4$ 时每个 $\nu$ 的全部 $\lambda$ 构成同一陪集，$\sum_{\lambda^4=\nu}\bar\lambda(t)$ 恰为 $\sum_{y^4=t}\bar\nu(y)$。换 $t=-8u$ 得上式。

Jacobi 与 Gauss 恒等式给
$$
 J(\bar\lambda,\eta)=
 \frac{\tau(\bar\lambda)\tau(\eta)\tau(\lambda\bar\eta)}p\,
                          \lambda\bar\eta(-1).
$$
乘积特征非平凡时由 Gauss 乘积按两变量和分类可证。例外 $\lambda=\eta$ 也成立，因为 $\tau(1)=-1$，$J(\bar\eta,\eta)=-\eta(-1)$。再用
$$
 \tau(\lambda^4)=
 \lambda(64)\tau(\lambda)\tau(\lambda\phi)
                     \tau(\lambda^2\phi)/\tau(\phi)^2.
$$
此式两次应用 $\tau(\mu)\tau(\mu\phi)=\bar\mu(4)\tau(\mu^2)\tau(\phi)$ 即得。后者在 $\mu=1,\phi$ 时直接成立，其余由 $J(\mu,\mu)=\bar\mu(4)J(\mu,\phi)$ 得出，完成平方 $4t(1-t)=1-(2t-1)^2$ 即可。

合并时对 $\tau(\lambda)\tau(\bar\lambda)$ 用 $p\lambda(-1)$，只在 $\lambda=1$ 须加 $1-p$ 纠正。其贡献
$-\eta(-8)\tau(\eta)\tau(\bar\eta)/p=-\eta(8)$
恰好抵消前面的 $y=0$ 项。故
$$
 A(h)=\frac{\eta(-8)\tau(\eta)}{(p-1)\tau(\phi)^2}
 \sum_\lambda \lambda(-8/h^4)
       \tau(\lambda\phi)\tau(\lambda^2\phi)\tau(\lambda\bar\eta).
$$
展开三项 Gauss 和按 $\lambda$ 正交，得到变量 $a,b,c\ne0$ 且 $a b^2 c=-h^4/8$。特征积为 $\phi(ab)\bar\eta(c)=\phi(-1/8)\phi(b)\bar\chi(c)$。用 $\chi(-8)=1$ 及 $J(\phi,\chi)\tau(\eta)=\tau(\phi)\tau(\chi)$ 即得 (19)。

**与普通 Kloosterman 和的联系。** 写
$$
 \operatorname{Kl}_p(A,B)=\sum_{c\ne0}e_p(Ac+B/c).
$$
利用 $\bar\chi(4c)\tau(\chi)=\sum_t\chi(t)e_p(4ct)$，(19) 等价于
$$
 K_p(0,h)=\frac1{p\tau(\phi)}
    \sum_{b,t\ne0}\phi(b)(\chi(t)+\bar\chi(t))e_p(b)
         \operatorname{Kl}_p(1+4t,-h^4/(8 b^2)).                   \tag{20}
$$
共轭项由同时取 $b,c\mapsto-b,-c$ 与 $\overline{\tau(\phi)}=\phi(-1)\tau(\phi)$ 得出。用完整 $x,y\bmod p$ 直接计算 (3)，并用 (19) 独立浮点计算，在 $p=7,13,19,31,43,67,79$ 的所有非零 h 上最大误差小于 $3\cdot10^{-14}$。这是符号与常数的辅助检验，证明为前述恒等式。

### 6.1. 现有估计的适用边界

* [Fouvry–Kowalski–Michel–Sawin, Theorem 1.1](https://arxiv.org/pdf/2511.09459#page=3) 给固定素模、几何不可约非可解单值群的双线性估计，要求 $MN\ge p^{3/4+\delta}$ 且两边均至少 $p^\delta$。把短 h 拆成乘积只产生 $MN\asymp p^{1/4}$，直接短少半个 p 次方。第 2 节的群论可以核对几何条件，不能替代数值条件。
* [Xi 关于水平绝对矩的预印本](https://arxiv.org/abs/2610.11083) 对特殊分解模数利用垂直分布并研究全模数绝对矩。这类方法与第 4 节的选择性分解有关，绝对矩不提供 (5) 的符号。[关于经典 Kloosterman 和的谱估计综述及其应用](https://onlinelibrary.wiley.com/doi/full/10.1002/mana.202200480) 讨论沿整批模数、包括固定倍数条件的平均。在 (20) 中第二参数含随模数变化的逆元，还有两个完整变量、三次特征与素数截取，无法仅凭出现普通 Kloosterman 和就直接填入该类模数平均。
* [Patterson 型三次 Gauss 和首矩预印本](https://github.com/openai/math/tree/main/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026) 研究 Eisenstein 素数上的三次 Gauss 和及固定角模。即使有这类首矩，(19) 中的其余权也不是固定角模，且素数有 $7\bmod12$ 限制。即便形式上保存 $p^{1/6}$ 量级的平均节省，离 $p^{1/4}/\log p$ 的需求仍少一个 $p^{1/12}$ 幂次（忽略对数）。本文无条件结果不依赖这些近期预印本的正确性。
* 在 (15) 的证明中，$h\mapsto h+dt$ 使 d 处不动、另一模数上出现共同平移，这是 CRT 给出的同一函数。若 p 为素数，在 h 和里任意引入 d，只能得到 $G(p,d(x+t))$，每个 d 的函数不同。由第 3 节的斜率一系数比较，当两 d 的四次幂不同时，这种缩放几何上无法用秩一扭曲吸收。若每个 d 分开支付一次 (17)，分子与分母都多同样的 d 数量，所需条件退回 $H\gg\sqrt p$。这仅说明该放大步骤为何在此失效。


## 7. 全分母端点的径向估计

这里改从一个独立方向研究 $K_p$。第 2 节固定 m 而让 h 变化，CRT 平均真正需要的是 $(m,h)$ 同时乘一个单位。本节证明在整段 $Q<q\le2Q$ 上的无条件对数节省，不要求 q 平方自由或可作小块分解。它控制合并分子后的绝对矩，不直接证明素分母上的跨模数符号抵消。

**定理。** 对每个固定 $B>0,\epsilon>0$，所有 $1\le |m|,|h|\le Q^B$，有
$$
      \sum_{q\le Q}|K_q(m,h)|
                  \ll_{\epsilon,B} Q(\log Q)^{-1/200+\epsilon}.      \tag{21}
$$
因此对第 1 节的原格、原固定紧支权、固定半宽参数 $t_0$ 及 $Q=\gamma T^4$，所有分母均计，
$$
  T\sum_{Q<q\le2Q}\frac1q
    \sum_{m,h\in\mathbf Z}|K_q(m,h)\Psi_q(m,h)|
                  \ll_{\epsilon,W,\gamma} TH(\log Q)^{-1/200+\epsilon}.
                                                                        \tag{22}
$$
式 (21) 不含零坐标，(22) 另行处理零坐标。不能从 (22) 推得 (5)，因为仅素分母在 (22) 中就有更好的平凡对数因子。此处的作用是使固定端点全部横向 Fourier 项都有可靠的合计上界，可在后续分散估计中作为输入。

### 7.1. 九个有限奇点及例外模数

对 $a=h/m\in\mathbf Q^\times$ 考虑
$$
  f_v(y)=y^4-4(v-a y)^3+8,\qquad \mathcal E_v:\quad w^2=f_v(y).
$$
对特征零及排除下述有限个素数后的代数闭域，恰有九个不同的有限 v 给出重根，每处只有一个二重根，其他根均简单。具体地，除一个绝对常数范围外，只需排除
$$
 \begin{split}
 p\mid E(m,h)&=m h(5832m^{12}+256h^{12})\\
 &\qquad{}\cdot\left((72m^{12}-180h^{12})^2-3(104 h^{12})^2\right).
 \end{split}                                                        \tag{23}
$$
此整数对非零有理斜率对应的整数对永不为零。

**证明。** 令 $x=v-a y$。二重根要求 $y^3=-3a x^2$，此时 $xy\ne0$。写 $x/y=a s$，则
$$
 y=-3a^3 s^2,\quad x=-3a^4 s^3,\quad
 v=-3a^4s^2(s+1),\quad 27a^{12}s^8(4s+3)+8=0.                        \tag{24}
$$
最后方程的非零重根只能为 $s=-2/3$。在该点 $27s^8(4s+3)=256/729$，故坏因子为 $5832m^{12}+256h^{12}$，由 (23) 排除。$f_v''(y)=12y^2-24a^2x$ 在 (24) 中也只可能于该值消失。并且 $\partial_v f_v(y)=-12x^2\ne0$。

若另有 $s'=r s\ne s$ 给相同 v，则 $r\ne0,1$，且
$$
 s=-\frac{1+r}{1+r+r^2},\qquad
 r^{10}+r^9-3r^8+3r^2-r-1=0 .
$$
分母为零与 $s^2(s+1)=(s')^2(s'+1)$ 矛盾。$r=-1$ 也不行。除第二式以 $r^5(r-r^{-1})$，记 $w_0=r+r^{-1}$，得到
$$
 (w_0-2)(w_0+1)(w_0^2+2w_0-2)=0.
$$
前两因子已排除，故 $w_0=-1+b,\ b^2=3$。于是 $s+s'=-(1+b)/b,\ ss'=(1+b)/3$。记 $u_j=s^j+(s')^j$，以 $u_0=2,u_1=-(1+b)/b$ 及二阶递推
$u_j=u_1u_{j-1}-(1+b)u_{j-2}/3$
得 $u_8=8/81,\ u_9=-4/9-52b/243$。两点的 $s^8(4s+3)$ 相同，故其值为
$$
 (4u_9+3u_8)/2=-20/27-104b/243.
$$
代回 (24) 得 $72m^{12}-(180+104b)h^{12}=0$，与 (23) 矛盾。证毕。

### 7.2. 径向 Fourier 层的不可约性

在上述好素数 p 处，取光滑椭圆曲线族的 $R^1$ 上同调，作半 Tate 归一化，并在仿射线上作中间延拓，记为 $\mathcal H$。光滑纤维的两个无穷远点都定义在基域上，因四次式首一。所以
$$
 \operatorname{tr}\mathcal H(v)=
                -p^{-1/2}\left(1+\sum_{y\bmod p}\phi(f_v(y))\right)
$$
对光滑 v 成立。下面的局部核定均在几何惯性上进行。

* 每个坏有限 v 只有一个普通节点，惯性为秩二非平凡驯幺幂，故不变子空间维一。具体地，在完备化并取代数闭剩余域后，提升任一个简单根 d，在 $y=d+1/u$ 下把 w 乘 $u^2$ 得到三次模型，首项系数 $f'_v(d)$ 为单位。特殊纤维一单根一二重根，有分裂乘法约化。由 [Silverman 附录 C §14 的 Tate 一致化](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=456)，$\ell^n$ 阶挠点由相应单位根及正赋值 Tate 参数的 $\ell^n$ 次根表示。单位部分在严格局部域中可开 $\ell^n$ 次根，赋值项在逆极限给非零驯幺幂作用。对偶上同调同理。
* 在 $v=\tau^{-4}$ 后取 $y=\tau^{-3}u,\ w=\tau^{-6}W_0$，得到
$$
        W_0^2=u^4-4(1-a\tau u)^3+8\tau^{12}.
$$
特殊纤维光滑，$\tau\mapsto i\tau,\ i^2=-1$ 给 $(u,W_0)\mapsto(-i u,-W_0)$。平方为 $(u,W_0)\mapsto(-u,W_0)$，是有固定点的非平凡椭圆曲线对合，故在 $H^1$ 上为负恒等。由好约化的光滑真基变换和 Weil 配对，原无穷处驯生成元的两个特征值是 $i,-i$。

若 $\mathcal H$ 几何可约，一条不变线在每个有限奇点惯性下必平凡，因各处都是幺幂。该线于是给仿射直线上无穷至多驯分歧的秩一表示，必为几何平凡，与无穷处无特征值一相矛盾。

取归一化 Fourier 变换 $\mathcal J=\mathrm{FT}(\mathcal H)$。它几何不可约，在 $\mathbf G_m$ 光滑纯权零。九个有限奇点在无穷处各提供一个线性 Artin–Schreier 因子，系数为各自的 v，故秩九。这里允许某个 v 为零。为说明幺幂处贡献的秩，可先对去掉坏点后的零延拓使用第 2 节的 Laumon 公式，有限点秩二驯表示给两份相同野特征。取中间延拓时需扣掉该点一维不变量对应的点层的 Fourier 变换，即其中一份。具体地，零延拓移位一到中间延拓移位一之满射在反常层范畴中的核是对应不变量的点层，Fourier 正合性及在泛点的限制给上述扣除。原无穷处的两条四次驯特征则给 0 处两个非平凡驯商，核为七维不变量。生成元半单且特征值为 $1^7,i,-i$，由第 2 节相同的野惯性和平凡核论证即得。

对 $c\in\mathbf F_p^\times$，以 $x+a y=v$ 代换，得
$$
       K_p(c m,c h)=\operatorname{tr}\mathcal J(c m)+O(p^{-1/2}).   \tag{25}
$$
常数项一在非零频求和后消失。各坏有限 v 的四次式为一个一次式的平方乘首一、无重根二次式，二次特征和有界，因去掉一个零点后化为至多一个常数误差的完整二次和。中间延拓茎的迹也有界，由权界或乘法约化模型均可。至多九个坏值仅产生 (25) 的误差。

设 G 为 $\mathcal J$ 的几何群。任何将九维空间分成真等维块的传递置换像，块数为 3 或 9。其阶与 p 互素，故对应 $\mathbf G_m$ 的驯覆盖。由两端的 Riemann–Hurwitz，非平凡连通驯 Galois 覆盖只能两端全分歧，群由 0 惯性生成，阶整除四，无法传递作用于 3 或 9 块。故本原。由九个互异线性野特征，射影像含阶 p 的元素。取 $p>J(9)$ 后，第 2 节的 Jordan 论证排除 $G^\circ$ 标量。若 $G^\circ$ 可约，则同样的等型论证只可能有三乘三张量结构。0 处生成元有七个一和两个非一特征值，七个一在三乘三表中强制出现完整一行与完整一列，因而全表为一，矛盾。故 $G^\circ$ 的标准作用不可约。这里不需要识别其精确群型。


### 7.3. 不假设算术群连通的四矩下界

令 $V_0$ 为上述九维表示，$\mathbb E$ 指 $c\in\mathbf F_p^\times$ 平均，$J_c=\operatorname{tr}\mathcal J(cm)$。则
$$
            \mathbb E|J_c|^2=1+O(p^{-1/2}),\qquad
            \mathbb E|J_c|^4\ge 2-O(p^{-1/2}).                     \tag{26}
$$
第二式要检查算术 Frobenius 在几何不变量上的迹，不能直接代为几何维数。

确实，紧支迹公式与 Deligne 权界将两式的主项分别化为算术 Frobenius 在
$\operatorname{End}_G(V_0)$ 与 $\operatorname{End}_G(V_0\otimes V_0^\vee)$
上的迹，余项一致为 $O(p^{-1/2})$，因为 $\mathcal J$ 的奇点数、秩及斜率有绝对上界。由纯性，几何表示完全可约，故这里用不变量等价于用余不变量。第一空间仅含标量，给 1。

在连通半单群 $G^\circ$ 下，$V_0$ 不可约。令 $\lambda,\lambda^\vee$ 为 $V_0,V_0^\vee$ 的最高权。张量 $R=V_0\otimes V_0^\vee$ 中至少有两个不同的重数一分量。一个是平凡线，另一个是最高权 $\lambda+\lambda^\vee$ 的分量，后者非平凡，且最高权线为两条最高权线之积，故重数一。这里用通常的特征零半单群最高权理论。两者在 G 及算术 Frobenius 下都稳定，因为正规化 $G^\circ$ 的元素可先乘一个 $G^\circ$ 元素，使它保持所取 Borel 群和极大环面，随后必保持两个表示的最高权线。故这两者各为全 G 下的稳定重数一分量，各给 Frobenius 迹一。

其他 G 等型分量总贡献非负。被 Frobenius 置换且不固定的分量在其自同态代数直和上贡献零。对固定等型 $U\otimes M$，其中 U 为 G 不可约表示、M 为重数空间，Frobenius 作用为 $A\otimes B$，由 Schur 引理和正规化即得。可取任一有理光滑点的 Frobenius 作为代表，在 R 上全部特征值模长一，由逐点纯性得到。因此 B 的特征值等模，且其在 $\operatorname{End}M$ 上的共轭作用迹
$\operatorname{tr}(B)\operatorname{tr}(B^{-1})\ge0$。
这证明了 (26)。

利用 $|J_c|\le9$，有
$$
 \mathbb E(|J_c|-1)^2
       \ge\frac1{100}\mathbb E(|J_c|^2-1)^2
       \ge\frac1{100}-O(p^{-1/2}).
$$
展开左端并用 (25) 得到好素数上一致的
$$
       \frac1{p-1}\sum_{c\ne0}|K_p(cm,ch)|
                        \le 1-\frac1{200}+O(p^{-1/2}).              \tag{27}
$$
不对素数之间的 Frobenius 相位作分布假设。

### 7.4. 所有素幂的可求和上界

为避免忽略非平方自由部分，证明对每个素数 p、每个整数 m,h、每个 $j\ge1$，有
$$
  |K_{p^{2j}}(m,h)|\ll p^{j-1},\qquad
  |K_{p^{2j+1}}(m,h)|\ll p^{j+1/2}.                                \tag{28}
$$
写四变量相位为 $L=a(F-2)+mx+hy$，a 为单位。模 $p^j$ 的临界方程为
$$
    F=2,\qquad 3a x^2=-m,\qquad 2a y z=-h,\qquad y^2+2z=0 .
$$
其解数 $\ll p^{j-1}$。先取 $p>3$。消 z 后有
$x^3=y^4/4+2,\ a y^3=h$，故 x,y 至少一者为单位。模 p 时若二者均单位，则 $m,h\ne0$ 且由 (24) 中的九次方程界，最多九组，不要求该方程无重根。此时 (24) 所用斜率是 $h/m$，与此处的分子单位 a 无关。若只有一者为单位，则另一者在模 p 时为零，至多四组。各固定模 p 解在模 $p^j$ 提升时，若 x 为单位，先任取 y 的 $p^{j-1}$ 种提升，再由简单根确定 x，a,z 随之确定。若 y 为单位，反过来取 x 的提升即可。

对 $p=3,\ j\ge2$，若 y 非单位则 $x^3=2\bmod9$ 不可能。故 y 为单位，同样由 x 决定有界多个 y 及 a,z。对 $p=2,\ j\ge2$，临界式迫使 y,z 均偶，进而 $x^3=2\bmod4$ 不可能。两小素数的 $j=1$ 吸收到常数。

模 $p^{2j}$ 时，在各变量的高 j 位求和即强制上述临界方程，剩余因子 $p^{4j}$ 被归一化抵消。模 $p^{2j+1}$ 时先算最高 j 位，得到相同约束。对每个临界解留下四个模 p 中间位的和，前系数 $p^{-2}$。中间位相位由除以 $p^j$ 的梯度线性项与二次 Taylor 项组成，三次以上因 $3j\ge2j+1$ 而消失。对 z 中间位的二次系数为单位 a，在奇素数处有平方根界，其余三变量平凡，故每组成本 $O(p^{3/2})$。小素数 2 平凡即可。即得 (28)。

定义非负乘性控制函数 M，$M(1)=1,\ M(p)=0$，在 $\nu\ge2$ 处取 (28) 的右边乘足够大绝对常数。则
$$
                 \sum_n M(n)n^{-\sigma}<\infty\qquad(\sigma>5/6).
$$
偶数指数首项为 $O(p^{-2\sigma})$，奇数指数首项为 $O(p^{3/2-3\sigma})$，两串比率均为 $p^{1-2\sigma}$。

### 7.5. Shiu 平均与端点结论

令 $L_0=\log\log Q,\ P=Q^{1/L_0^2}$。将 $q=n b c$ 唯一分解为 n 包含全部指数至少二的完整素幂，b 是仅出现一次且 $\le P$ 的素数乘积，c 是其余素数乘积。由 (3)、(4)、(28)，统一有
$$
       |K_q(m,h)|\le M(n) C^{\omega(bc)}
$$
其中 C 为固定常数。$n>Q^{1/10}$ 的部分由上一节取 $5/6<\sigma<1$，再乘至多对数幂的 $\sum_{bc\le Q} C^{\omega(bc)}/(bc)$，节省固定幂。$b>Q^{1/10}$ 时给出 $(b/Q^{1/10})^{1/\log P}$ 的 Rankin 因子，在 Euler 展开中 $\sum_{p\le P}(p^{1/\log P}-1)/p\ll1$，故得 $e^{-L_0^2/10}$ 乘对数幂。这两部分均可忽略。

在剩余范围，固定 n,b 并对 c 按模 b 的单位类求和，保留
$$
                 |K_b(m\overline{n c},h\overline{n c})|.
$$
用 [Shiu 定理，见 Pollack, Theorem A](https://www.pollack-math.net/brunmultiplicative4.pdf#page=1)，令 $Z=Q/(nb)\ge Q^{4/5}$，对只含 $>P$ 素因子的 c 加权 $C^{\omega(c)}$，每个类的总权
$$
          \ll \frac{Z}{\varphi(b)\log Q}
                     \exp\!\left(C\sum_{P<p\le Z}1/p\right)
          \ll \frac{Z\, L_0^{O(1)}}{\varphi(b)\log Q}.
$$
适用性来自 $b<Z^{3/4}$，以及该非负乘性函数的素幂界和任意 $c^\epsilon$ 界均与截断 P 无关。合并各类，单位缩放因 (4) 在各 $p\mid b$ 独立，所得均值乘积的单因子恰为 (27) 左端。

在 $p\mid E(m,h)$ 及固定小素数上用 C。因 (23) 非零且 $|E(m,h)|\ll Q^{O_B(1)}$，有
$\sum_{p\mid E(m,h)}p^{-1}=O_B(1+\log\log\log Q)$，按 $p\le\log Q$ 与其余两段估计即可。好素数上用 (27)，误差的 $\sum_p p^{-3/2}$ 收敛。因而带 $1/b$ 的 Euler 展开上界为
$$
         \ll_B L_0^{O_B(1)}
             \exp\left((1-1/200)\sum_{p\le P}p^{-1}\right)
         \ll_B L_0^{O_B(1)}(\log Q)^{1-1/200}.
$$
再用 $\sum M(n)/n<\infty$，吸收 $L_0$ 的固定幂即得 (21)。

在 (22) 中截去 $|m|>Q^2$ 或 $|h|>Q^2$ 的项由 (1) 的快速衰减及 $|K_q|\le q^2$ 处理。非零 m,h 用 (21) 后求权，总频数成本 $O(H)$。$m=0,h\ne0$ 采用 [XIII FourierMoments (1)](../phase_13/agent_analytic/FourierMoments.md) 的更强对数节省。$h=0$ 对所有 m 用上面的 $M(n)C^{\omega(bc)}$ 粗界，贡献仅 $O(T(\log Q)^{O(1)})$，可被 H 吸收。得到 (22)。

**适用范围复查。** (23) 依赖常数 8，换为零水平后有限奇点计数会变。乘性分解所需的是同步缩放，不是平移 h 的单参族。(21) 没有要求素数分母密度为正，亦未假设几何群和算术群相等。(22) 是端点分母段上的绝对上界，与 (10) 的有符号幂次节省、(15) 的联合放大、(5) 仍缺少的水平估计是三个不同问题。


## 8. 纯素分母的另一条路线，条件性水平抵消

本节**假设 GRH**。只需下列两族椭圆曲线的 L 函数在幺正归一化下所有非平凡零点实部为 $1/2$，不假设 BSD、独立随机相位或零点对相关。参数 y 遍历整数，取
$$
             E_y^\pm:\quad B^2=A^3\pm16(y^4+8).
$$
负号族是正号族的 $-1$ 二次扭曲。两族导子均满足 $N_y^\pm\ll(1+|y|)^8$，因导子整除任一整 Weierstrass 模型的判别式，由 Ogg 导子公式即得，参见 [Silverman 附录 C §15](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=460)。

### 8.1. 条件定理及其对原弧的意义

设 $Y\to\infty,\ L=\log Y$，$V\in C_c^\infty(\mathbf R)$ 固定，可为复值。以下估计对支集和光滑半范数统一有界的族一致。记
$$
 b_p(y)=-\sum_{x\bmod p}\phi_p(y^4-4x^3+8),\qquad
 A_Y(P;V)=\frac1Y\sum_{y\in\mathbf Z}V(y/Y)
    \sum_{\substack{P<p\le2P\\p\equiv7\bmod12}}\frac{b_p(y)}p.
$$
则任意固定 $C>1$ 有
$$
 \boxed{\displaystyle
      \int_L^{CL}|A_Y(e^u;V)|^2du\ll_{V,C}1.}                     \tag{29}
$$
素数区间取硬边界，未把 p 换为合数，右端始终是原来的 2。上界对数长度为 $O(1)$，而所积区间长度为 $(C-1)L$。

应用于第 1 节，取 $Y=T^3$ 及
$$
 V_T(v)=\int_{-t_0}^{t_0}\int_{\mathbf R^2}
          W(r,v,w)e(t(F(r,v,w)-2/T^{12}))\,dr\,dw\,dt .
$$
把 (3) 代入并在 h 上反演 Poisson，恰得
$$
 \sum_{\substack{P<p\le2P\\p\equiv7\bmod12}}
       \frac1p\sum_h K_p(0,h)\Psi_p(0,h)
                   =- A_{T^3}(P;V_T).                              \tag{30}
$$
具体地，$\Psi_p(0,h)=\widehat V_T(hY/p)$，且模 p 固定剩余类 y 的权之和为
$\frac{Y}p\sum_h\widehat V_T(hY/p)e_p(h y)$。这里没有对单个 p 换权、对 h 取绝对值或把固定右端换为平均右端。

由 (29)–(30) 得三个不同层次的结论。

1. 对 $m=0$ 的**完整 h 和**，任一对数尺度区间 $I\subset[3\log T,5\log T]$ 内，存在 $\log P\in I$ 使素分母弧贡献至多 $O(T/\sqrt{|I|})$。更一般地，超过 $\delta T$ 的坏尺度对数测度最多 $O(\delta^{-2})$。故任给固定 $\delta>0$，固定任意 $c>0$，可在 $c_\delta T^4\le P\le cT^4$ 选择一个 P 达到 $\delta T$，$c_\delta>0$ 与 T 无关，允许依赖 c 和权。对于第 5.3 节正 Schwartz 权和指数弧权，取 $c\le\gamma$ 使非零 m 全部消失，上述结论即适用于整个这种加权弧簇。此处 V 换成该节有效 V 对第一、第三实变量的积分，y 支集按该节取紧。
2. 对第 1 节**原固定紧支权、原固定半宽、全部 m,h**，每个充分大 T 都存在 $P=T^{4-o(1)}$ 使
$$
 \boxed{\displaystyle
  \left|\int_{\mathcal E(\{P<p\le2P:p\equiv7\bmod12\})}
                 S_T(\alpha)\,d\alpha\right|=o(T).}               \tag{31}
$$
这里把第 1 节的分母段 Q 换为 P。证明为先固定 $0<\eta<1/3$，取
$T^{4-2\eta}\le P\le T^{4-\eta}$，(29) 给 $m=0$ 的界 $O(T/\sqrt{\eta\log T})$ 于某个 P。其余 m 和第三对偶频由 $X/P\gg T^\eta,\ Z/P\gg T^{2+\eta}$ 在整段统一节省任意固定幂。对 $\eta_j=1/(j+4)$ 逐个取增大的阈值 $T_j\to\infty$，使 $T\ge T_j$ 时总界小于 $T/j$，再在 $[T_j,T_{j+1})$ 用第 j 段，得 (31)。这不声称 $P/T^4$ 有固定正下界。
3. 还可在**固定比值** $P=\gamma T^4$ 下对一列稀疏尺度保留一个略窄的真实 y 子域。取第 5.3 节的 V，y 支集紧含于 $(0,1)$。每个充分大的 R 先固定 $Y_*=R^3$，允许 $R\le T\le R\exp(\sqrt{\log R})$，令 $\Delta=Y_*/T^3$。以
$$
       W_{*,\Delta}(r,v,w)=\pi(1+F(r,v,w)^2)V(r,v/\Delta,w)
$$
代该节的实权，第三对偶频和非零 m 的处理不变，积分后有效 y 长度为 $Y_*$。对指定素分母的 $I_p$ 有
$$
 \sum_{\substack{P<p\le2P\\p\equiv7\bmod12}} I_p
   =-\Delta T A_{Y_*}\left(P,\int_{\mathbf R^2} V(r,\cdot,w)\,dr\,dw\right)
       +O(T^{-3}).
$$
这是因为体积变为 $XYZ\Delta$，而 $F$ 仍用原尺度，$O(T^{-12})$ 的有效权误差用原格平凡求和一致控制。现在 $\log P$ 跑过长度 $4\sqrt{\log R}$ 的区间，(29) 给某个 T 上左边为 $O(\Delta T(\log R)^{-1/4})=o(\Delta T)$。该 y 子域在原 y 盒内，$\Delta T=T^{1-o(1)}$。这是带特殊弧权和变动实权的断言，不能换为第 1 节固定 W 的断言。

第 1 条允许指定任意小的固定比例，但不允许同时固定 $c_\delta$ 再令 $\delta\to0$。第 2 条达到小量，分母只有幂指数逼近端点。第 3 条达到固定端点比值的小量，改变了权。三个结论都不覆盖全部补弧。

### 8.2. 小素数给出平均零点短区间界

以下证明 (29)。先对 $V\ge0$ 进行；任意复 V 的实部和虚部均可拆成两个非负光滑权之差，例如取一个固定光滑大包络。对两符号各定义正测度
$$
 \mu^\pm=\frac1Y\sum_y V(y/Y)\sum_{\rho_y^\pm}\delta_{\gamma_y^\pm},
 \qquad \rho_y^\pm=\tfrac12+i\gamma_y^\pm.
$$
零点计重数，GRH 保证 $\gamma_y^\pm$ 在实轴。要证明一致的
$$
 \mu^\pm([v-1/L,v+1/L])\ll_V 1+\log(2+|v|)/L.                   \tag{32}
$$

使用 [Bober, Lemma 2.1](https://antsmath.org/ANTSX/bober/paper.pdf#page=3) 的椭圆曲线显式公式。取实偶测试函数 f 为 Schwartz 且 Fourier 变换光滑紧支，约定 $\widehat f(x)=\int f(t)e(-xt)\,dt$。其整延拓在每个固定水平带快速衰减，素数项有限，满足引理条件。记归一化局部根为 $\alpha_p,\beta_p$，坏素数缺项补零，模长至多一，$\alpha_p+\beta_p=a_p(E)/\sqrt p$。则
$$
\begin{aligned}
 \sum_\rho f(\gamma)
 &=\frac{\widehat f(0)}{2\pi}\log\frac{N_E}{(2\pi)^2}
 +\frac1\pi\int_{\mathbf R} f(t)\Re\frac{\Gamma'}{\Gamma}(1+it)\,dt\\
 &\quad -\frac1\pi\sum_{p,j\ge1}
       (\alpha_p^j+\beta_p^j)\frac{\log p}{p^{j/2}}\,
             \widehat f\left(\frac{j\log p}{2\pi}\right).
\end{aligned}                                                      \tag{33}
$$
这里只用椭圆曲线在有理数域上的标准解析性质和显式公式，无须把解析秩与代数秩等同。

取非负偶 Schwartz 函数 g，$\widehat g$ 光滑支于 $[-1/(4\pi),1/(4\pi)]$，且 $g\ge1$ 于 $[-1,1]$。可将支集足够小的偶非负光滑函数逆变换后平方并乘常数。令 $f(t)=g(L(t-v))+g(L(t+v))$。于是 $\|\widehat f\|_\infty\ll1/L$，只涉及 $p^j\le Y^{1/2}$。导子项均值 $O(1)$，Gamma 项由 Stirling 界为 $O((1+\log(2+|v|))/L)$。$j\ge2$ 用
$\sum_{p^2\le Y^{1/2}}\log p/p\ll L$ 及 $j\ge3$ 的绝对收敛，贡献 $O(1)$。

对 $j=1,\ 3<p\le Y^{1/2}$，有
$$
 \left|\frac1Y\sum_y V(y/Y)a_p(E_y^\pm)\right|\ll_V1 .            \tag{34}
$$
事实上 $A=-4x,\ B=4w$ 给正号模型。若 $p\nmid y^4+8$，两条曲线的迹分别为 $b_p(y)$ 和 $\phi_p(-1)b_p(y)$。坏的 y 至多占四个剩余类，Hasse 界和平凡坏约化界给替换误差 $O(\sqrt p(1/p+1/Y))$。对 $b_p$ 有 $|b_p(y)|\le2\sqrt p$，奇异三次时和为零。每个模 p 类的权和为 $(Y/p)\int V+O_V(1)$，而 $p^{-1}\sum_{y\bmod p}b_p(y)=-K_p(0,0)=O(1)$。故 (34) 的额外误差 $O(p^{3/2}/Y)=O(1)$。两个小素数平凡即可。代入 (33) 后素数一次项均值 $\ll L^{-1}\sum_{p\le Y^{1/2}}\log p/p\ll1$。由 f 在目标短区间上的正下界，即得 (32)。


### 8.3. 由短区间界恢复大素数硬窗口

取任意实光滑函数 g 支于 $[-1,2]$，满足 $\|g\|_\infty+\int|g'|\le C_0$。记
$$
           B_g(t)=\int_{\mathbf R} g(s)e^{its}ds,
 \quad f_u(t)=e^{iut}B_g(t)+e^{-iut}B_g(-t).
$$
这是实偶函数，$\widehat f_u(x)=2\pi(g(2\pi x-u)+g(-2\pi x-u))$。
当 $L\le u\le CL$ 时 $\widehat f_u(0)=0$。由 [DLMF (5.9.16)](https://dlmf.nist.gov/5.9.E16)，
$$
   \frac{\Gamma'}{\Gamma}(1+it)
        =-\gamma_{\rm E}+\int_0^\infty\frac{1-e^{-its}}{e^s-1}\,ds .
$$
将其与 $f_u$ 积分，利用零频消失，Gamma 项为 $O_{C_0}(e^{-u})$。交换积分可先固定光滑 g，用 $|1-e^{-its}|\le\min(2,|t|s)$ 和 Schwartz 衰减，所得界不需高阶导数。$j=2$ 的素数幂项只涉 $p^2\in[e^{u-1},e^{u+2}]$，故一致为 $O_{C_0}(1)$，$j\ge3$ 仍绝对收敛。因此 (33) 给
$$
 \frac1Y\sum_y V(y/Y)
   \sum_p\frac{a_p(E_y^\pm)\log p}p\,g(\log p-u)
   =-\frac12\int f_u(t)d\mu^\pm(t)+O_{C_0,V}(1).                   \tag{35}
$$

关键是对每个符号有
$$
       \int_L^{CL}\left|\int e^{iut}B_g(t)d\mu^\pm(t)\right|^2du
                               \ll_{C_0,V,C} L^2.                 \tag{36}
$$
取非负 Schwartz 大包络 $k(u/L)$ 在该区间至少一，$\widehat k$ 支于固定紧集，构造同 (32)。展开平方并对 u 作 Fourier 积分。因 $|B_g(t)|\ll_{C_0}(1+|t|)^{-1}$，所得上界为
$$
  \ll L\iint_{|t-t'|\ll 1/L}
       \frac{d\mu^\pm(t)d\mu^\pm(t')}{(1+|t|)(1+|t'|)}.
$$
此处可先用 g 光滑时的任意阶衰减保证初次交换合法，再用一阶的统一界。由 (32)，在 $j\le t<j+1,\ j\in\mathbf Z$ 上，内层质量至多 $O(1+\log(2+|j|)/L)$，外层质量至多这一量乘 $O(L)$。对 j 按 $(1+|j|)^{-2}$ 求和即得 (36)。

故 (35) 左侧的 $L^2([L,CL])$ 范数为 $O(L)$，常数只依赖 $C_0,V,C$。对每个 $0\le v\le\log2$，用非负光滑卷积逼近 $g=\mathbf1_{(0,v]}$，上确界及总变差有统一上界。对固定 Y，所涉素数有限，对几乎所有 u 左侧逐点收敛。Fatou 给相同的 $O(L)$ 范数界，且与 v 无关。记硬窗口的左侧为 $D_v^\pm(u)$。通过
$$
 \frac{D_{\log2}^\pm(u)}{u+\log2}
      +\int_0^{\log2}\frac{D_v^\pm(u)}{(u+v)^2}\,dv
$$
恰好消去每项的 $\log p$。由 Minkowski，所得函数的 $L^2([L,CL])$ 范数为 $O(1)$。

将正号与负号的上述函数相减后除以二。在 $p\nmid y^4+8$ 时，留下 $(1-\phi_p(-1))b_p(y)/2$。若 $p\equiv2\bmod3$ 则由立方置换 $b_p(y)=0$，故该函数恰好筛出 $7\bmod12$ 素数。对每个 $|y|\ll Y$，$y^4+8$ 在 $p>e^u\ge Y$ 中只有 $O(1)$ 个不同素因子。即便对这些素数全部平凡估计，替换误差也至多 $O_V(e^{-u/2})$。这就证明 (29)。

**结论边界。** (29) 利用的是同一个 Y 上许多不同素分母尺度的相消，未平均整数目标。GRH 用在把全体零点视为实轴正测度及对其作实 Fourier 估计两处。若有偏离临界线的零点，(35) 中的移位会出现实指数放大，现有论证不再有效。即使接受 GRH，平均尺度上达到 (31) 也无法保证某个预先指定的 $P=\gamma T^4$ 对原固定 W 具有同样估计。主弧外其他分数族及弧间部分仍未控制。


### 8.4. 端点固定比值、固定紧支权、短素窗口

**条件推论。** 仍假设本节两族 GRH。任给 $0<\eta<1,\ \gamma>0$ 固定，可预先选定非零非负 $W\in C_c^\infty$、$t_0>0$，使下述结论成立。W 可取支于 $x<0,y,z>0$ 且在 $F=0$ 某开片上为正。每个充分大的 R，取 $\delta=R^{-\eta}$。存在 $T\in[R,e^{1/4}R]$，令 $P=\gamma T^4$，有
$$
 \begin{gathered}
 \mathcal P=\{P<p\le P e^\delta:p\equiv7\bmod12\},\qquad
                 \#\mathcal P\gg T^{4-\eta}/\log T,\\
 \boxed{\displaystyle
      \left|\int_{\mathcal E(\mathcal P)} S_T(\alpha)d\alpha\right|
                     \ll T^{1-\eta/2}(\log T)^{3/2}.}              \tag{37}
 \end{gathered}
$$
使用第 1 节原格、全部分子和全部对偶频率、固定半宽 $t_0/T^{12}$，没有另加弧权。这里缩小的是素分母区间，相对宽度 $\asymp T^{-\eta}$。仅沿用 XIV 逐素分母上界 $O(T^{-2})$ 时，求和后的上界尺度至少为 $T^{2-\eta}/\log T$，仍超过 T。此比较只涉及上界尺度，无意声称合并 h 后的逐素绝对值有相应下界。

**短窗口的改进。** 在 (29) 中将 $e^u<p\le2e^u$ 换为 $e^u<p\le e^{u+\delta}$，$0<\delta<1/2$，记对应函数为 $A_Y^{(\delta)}(e^u;V)$。则
$$
 \int_L^{CL}|A_Y^{(\delta)}(e^u;V)|^2du
              \ll_{V,C}\delta(1+\log(1/\delta))^2+e^{-L/4}.         \tag{38}
$$
证明时对每个 $0<v\le\delta$，把 $\mathbf1_{(0,v]}$ 的光滑卷积近似支集限制在 $[-v,2v]$，仍有总变差至多二，并有 $|B_g(t)|\ll\min(v,(1+|t|)^{-1})$。于是 (36) 的右侧可换为
$$
    \ll L^2\sum_{j\in\mathbf Z}
             (1+\log(2+|j|))^2\min(v^2,(1+|j|)^{-2})
    \ll L^2 v(1+\log(1/v))^2 .
$$
注意 (35) 中原先的 $O(1)$ 也要细化。Gamma 项 $O(e^{-u})$，$j=2$ 的素数幂在长度 $O(ve^{u/2}+1)$ 的区间，平凡估计贡献 $O((1+u)(v+e^{-u/2}))$。对 $j\ge3$ 直接用整个 $[e^{u-1},e^{u+2}]$ 的素幂。$j\ll 1+u$，每个 j 有 $O(e^{u/j})$ 种底数，每项 $O((1+u)e^{-u/2})$，故总计 $O((1+u)^2e^{-u/6})$。在本应用里只在长度 $O(1)$ 的 u 区间需要上述平凡二次幂估计；若对 (38) 的整段 $[L,CL]$ 积分，可改用二次幂项在该长段上的一范数 $O(v L)$ 与上确界 $O(1)$ 的乘积界。前者因每个 $p^2$ 只出现于长度至多 $3v$ 的区间且 $\sum_{p\le e^{CL}}\log p/p\ll L$，后者由 (35) 的二次幂估计。故二次幂项的平方积分 $\ll v L$。以上估计对卷积尺度一致。施以 Fatou、再像 (35) 后那样消去 $\log p$，使用 $\sup_{0<v\le\delta}v(1+\log(1/v))^2\ll\delta(1+\log(1/\delta))^2$ 及坏素数误差，得 (38)。

**固定实权。** 取正整数 k 足够大使 $\eta(k+1)>1+\eta/2$。把一个非零非负紧支光滑函数与长度 $\gamma$ 的中心区间均匀概率密度卷积 k 次，平移至负半轴，记为 f。取非零非负紧支光滑 g、b 支于正半轴，使 $f(r)g(v)b(w)>0$ 在 $F=0$ 某点成立。取固定 $t_0$ 足够小，以
$$
      W(r,v,w)=\frac{f(r)g(v)b(w)}
                     {\int_{-t_0}^{t_0} e(tF(r,v,w))\,dt}
$$
为权，商只在支集邻域取，外部用零延拓。第 1 节的小角条件保证分母实正。积分后有效实权为 $fgb+O_{C_c^\infty}(T^{-12})$。如第 5.3 节，误差对全部弧贡献 $O(T^{-3})$。对于每个选取的 p，$m\ne0$，有
$$
 \left|\widehat f(mX/p)\right|
       \ll_B(1+|m|)^{-B}
             \left|\frac{\sin(\pi mP/p)}{\pi mP/p}\right|^k
       \ll_B(1+|m|)^{-B}\delta^k.
$$
因 $P/p=1+O(\delta)$，正弦上界为 $O(|m|\delta)$。所以 (2) 中非零 m 总成本为
$O(T^2\delta^{k+1})$，这里用了 $\#\mathcal P\ll P\delta$ 和 $|K_p|\ll1$。该成本由 k 的选择满足 (37)。

**选取同一 T。** 固定 $Y_0=R^3$，令 $u=\log P$ 跑过 $[\log(\gamma R^4),\log(\gamma R^4)+1]$，$s=T/R\in[1,e^{1/4}]$。由 (30)，有效乘积权下的 $m=0$ 贡献除以 T 等于
$$
       -\left(\int f\right)\left(\int b\right)
                   A_{Y_0}^{(\delta)}(e^u;V_s),
       \qquad V_s(y)=s^{-3}g(y/s^3).
$$
虽然 s 随 u 变化，(38) 仍给相同平方积分界。事实上 $V_s=V_1+\int_1^s\partial_t V_t\,dt$，对上确界用三角不等式后再用 Minkowski，因全体导数权光滑且支集一致有界。此处 $\eta<1$，$e^{-L/4}=R^{-3/4}$ 对部分 $\eta$ 尚不足够。回到 (38) 的 $j\ge3$ 估计，此处整段只涉 $u=4\log R+O_\gamma(1)$，平方积分中的该误差可直接用 $O_\gamma((1+\log R)^4 R^{-4/3})$，其余指数误差更小。因此本段上总平方积分 $\ll\delta(\log R)^2$。

最后，固定模 12 的素数定理用于中间的固定对数长度子段，每个这样的素数在 u 积分中被计长度 $\delta$，故 $\int \#\mathcal P\,du\gg R^4\delta/\log R$。又 $\#\mathcal P\ll R^4\delta$，故至少有 $\gg1/\log R$ 测度的 u 使 $\#\mathcal P\gg R^4\delta/\log R$。在此集合上由刚得出的平方积分界选一个 u，使零频贡献除以 T 为 $O(\delta^{1/2}(\log R)^{3/2})$，即得 (37)。这一步没有假定任意短素数区间上的素数定理。


## 9. 无条件替代及其边界，两种半宽的实际弧并

本节回到原 z 格和原相位 $F-2$。以下方法**改变半宽规则和实权的选取条件**，利用实积分在两个固定半宽下取相反值，把独立符号编码进所选弧并。它给出一批真正的无权弧积分的上界。符号来自这种选弧设计，不能用于断言固定半宽下已获同量级的算术抵消。

### 9.1. 陈述

存在固定非负非零 $W\in C_c^\infty$，支于 $x<0,\ y,z>0$，在实曲面 $F=0$ 的某开片上为正。存在 $0<r_+<r_-<1$ 两个固定数。对每个整数分母 q 和每个既约对 $(q,a)$ 分别一次性抽取独立等概率号 $\epsilon_q,\epsilon_{q,a}\in\{+,-\}$，全部相互独立。这可由 $[0,1]$ 上一个均匀数的二进制位按固定枚举实现。对每个 T，给分数 $a/q$ 指派半宽
$$
        T^{-12}
       \begin{cases}
           r_{\epsilon_q},&q\le T^{13/3},\\
           r_{\epsilon_{q,a}},&q>T^{13/3}.
       \end{cases}                                                 \tag{39}
$$
固定一次符号数组，不因 T 重新抽样，不观察素数完整和或真点数。设 $\mathfrak E_T(\mathcal Q)$ 是所有 $q\in\mathcal Q$ 和全部既约分子的这些中心弧之并。

对固定 $\gamma>0,\ 0<\eta<1,\ \epsilon>0$，几乎每个数组同时对所有充分大实数 T 满足
$$
\begin{aligned}
 \left|\int_{\mathfrak E_T(\{p\equiv7\bmod12:\ \gamma T^4<p\le2\gamma T^4\})}
           S_T(\alpha)d\alpha\right|
       &\ll (\log T)^{-1/2+\epsilon},                              \tag{40}\\
 \left|\int_{\mathfrak E_T(\{q:\ T^\eta<q\le T^{6-\eta}\})}
           S_T(\alpha)d\alpha\right|
       &\ll T^{1-\min(\eta/2,1/12)+\epsilon}.                      \tag{41}
\end{aligned}
$$
式 (40) 的 p 仅取素数，(41) 的 q 取所有整数。常数允许依赖固定参数及数组。各弧互不重合，因为两个中心相距至少 $T^{-12+2\eta}$ 于 (41)，(40) 同理。取固定且充分小的 $\gamma$，(40) 的弧并包含 [XIV Absolute_Arcs](../phase_14/Absolute_Arcs.md) 在该素数段的全部某个固定小半宽弧，故它的逐点绝对积分至少 $\gg T^{7/2}/\log T$。此处用的是 $r_+$ 的小角条件，$r_-$ 无此条件。

### 9.2. 实权和符号的精确产生

取非零非负紧支光滑 f,g 分别支于 $(-1.1,-0.9)$ 和 $(0.9,1.1)$，分别在 $-1,1$ 为正。取 $w_1,w_0$ 为积分一的非负光滑紧支函数，分别支于 $(0.99,1.01),(-0.01,0.01)$，且 $w_0(0)>0$。记 $w=w_1+w_0/100$，定义
$$
 W(u,v,s)=\mathbf1_{s>0} (2s+v^2)f(u)g(v)w(F(u,v,s)).
$$
因 $F-u^3=s^2+v^2s$ 在所取支集上有正下界，正根唯一且离零，W 光滑紧支。在实零水平附近的正性来自 $w_0(0)>0$。

令
$$
 J(r)=\int_{-r}^r\int_{\mathbb R} w(b)e(tb)\,db\,dt
     =\int_{\mathbb R} w(b)\frac{\sin(2\pi rb)}{\pi b}\,db.
$$
取 $r_+=1/32$，则 $0<J(r_+)\le 2r_+\cdot1.01$，且满足第 1 节小角条件。在 $r=3/4$ 时，$w_1$ 支集上 $\sin(2\pi rb)<-0.98$，$w_0/100$ 的贡献至多 $0.015$。故 $J(3/4)<-J(r_+)$。取固定 $r_-\in(r_+,3/4)$ 使 $J(r_-)=-J(r_+)$，记 $J(r_+)=c_*>0$。

在各弧的 t 积分中去掉 $e(-2t/T^{12})$ 会略改 J 并影响误差。为精确控制，保留
$J_T(r)=\int_{-r}^r\int w(b)e(t(b-2/T^{12}))db\,dt$，实数且 $J_T(r)=J(r)+O(T^{-12})$。沿 z 作 Poisson，第三非零对偶频因 $Z/q\gg T^\eta$ 在 (41) 中总计比任意负幂小，(40) 亦然。第三零对偶频经 $s\mapsto F$ 的换元，正好留下 $J_T(r)$ 乘
$$
 C_{q,a}(T)=\frac{Z}{qT^{12}} e_q(-2a)\, U_{q,a}
       \sum_y g(y/Y)\sum_{z\bmod q}e_q(a(z^2+y^2z)),
 \qquad U_{q,a}=\sum_x f(x/X)e_q(a x^3).                          \tag{42}
$$
此式在 y 上的指数是按原格求和，没有改成全 w 格。同 q 共用半宽时，进一步作 x,y 两次 Poisson，
$$
 B_q(T)=\sum_a^* C_{q,a}(T)
        =\frac{T}{q}\sum_{m,h}K_q(m,h)\widehat f(mX/q)\widehat g(hY/q).
                                                                     \tag{43}
$$
以下同时估计系数及其对 $\log T$ 的导数，记此导数为 D。导数只使实权换成固定光滑权的有限线性组合，所有支集和阶数控制不变。

### 9.3. 小分母段的方差

先加强 (28) 的奇次幂界为
$$
                    |K_{p^{2j+1}}(m,h)|\ll p^{j-1/2}
                    \qquad(j\ge1).                                \tag{44}
$$
沿用第 7.4 节，在 $p>3$ 的临界解处，x 或 y 为单位。如果 x 为单位，四变量相位 Hessian 限制在 $(a,x,z)$ 的行列式为 $-2a(3x^2)^2$，因 $F_z=0\bmod p$。若 y 为单位，取 $(a,y,z)$，行列式为 $-2a(2yz)^2$，而 $2yz=-y^3$ 是单位。故中间位二次型秩至少三，四变量完整和的模至多 $p^{4-3/2}$，由对角化和一维 Gauss 和即得。乘 $p^{-2}$ 并计 $O(p^{j-1})$ 个临界解给 (44)。2,3 两个固定小素数用 (28) 并入绝对常数。

取乘性函数 $M_*(q)$ 在素数处为足够大固定常数，在素幂处取 (28) 的偶数界与 (44) 的奇数界乘固定常数，使 $\sup_{m,h}|K_q(m,h)|\le M_*(q)$。有
$\sum_{q\le R}M_*(q)^2\ll_\epsilon R^{1+\epsilon}$。
事实上其平方在素幂 $\nu\ge2$ 处至多 $O(p^{\nu-2})$，故平方的 Dirichlet 级数在实部大于一时绝对收敛。由 (43) 得
$$
 \sum_{R<q\le2R}(|B_q|^2+|D B_q|^2)
   \ll_\epsilon T^2 R^{-1+\epsilon}
                (1+R/X)^2(1+R/Y)^2 .                             \tag{45}
$$
对 $T^\eta\ll R\ll T^{13/3}$，按 $R\le Y,\ Y<R\le X,\ R>X$ 三段，此界分别至多
$T^{2-\eta+o(1)},\ T^{o(1)},\ T^{1+o(1)}$。
在 (40) 的素数段 $R\asymp T^4$，每个 $|B_p|+|D B_p|\ll T^{-2}$，平方和由素数定理至多 $O(1/\log T)$。

### 9.4. 大分母段的方差

当 $T^{13/3}\ll R\ll T^{6-\eta}$，证明
$$
  \sum_{R<q\le2R}\sum_a^*
      (|C_{q,a}|^2+|D C_{q,a}|^2)
                      \ll_\epsilon T^{4+\epsilon}R^{-1/2}.         \tag{46}
$$
由 (42)，配方后 z 完整和的常数因子模至多 $\sqrt{2q}$。余下 y 和记为 $V_{q,a}$。奇 q 时指数为 $e_q(-a\bar4 y^4)$。$4\mid q$ 时仅 y 偶保留，指数为 $e_q(-a(y/2)^4\cdot4)$，来自把 z 平移 $y^2/2$；y 奇时以 $q/2$ 平移 z 消去。$q=2b,\ b$ 奇时模二要求 y 奇，模 b 给 $e_b(-a\bar8 y^4)$。此时 a 从模 q 单位到模 b 单位一一对应。

有
$$
 \sum_{q,a}^* |U_{q,a}|^4\ll_\epsilon T^{20+\epsilon},\qquad
 \sum_{q,a}^* |V_{q,a}|^4\ll_\epsilon R T^{12+\epsilon}.
$$
第一式对立方和的平方用 [加性大筛](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf#page=1)。频率 $x_1^3+x_2^3$ 落在长度 $O(T^{12})$ 的区间，单个非零整数的表示数 $O_\epsilon(T^\epsilon)$，因 $x_1+x_2$ 为其非零除数并确定至多两组解，且两 x 均负。系数平方和 $O_\epsilon(X^2 T^\epsilon)$，采样点间距至少 $(4R^2)^{-1}$。故总界为 $O_\epsilon((T^{12}+R^2)X^2 T^\epsilon)$。也可在各采样点取互不交的长度 $(4R^2)^{-1}$ 邻域，用平方模的局部平均加绝对导数积分作上界，按 Parseval 和 Cauchy 得同一估计。

第二式将 a 补全后正交。在三种情形中，给定四元组必须有 q 或 $b=q/2$ 整除某个四次幂和之差，允许乘固定常数，偶 y 情形用 $y/2$。差非零时按除数计数，总代价 $O_\epsilon(R Y^4 T^\epsilon)$。差为零时有 $O_\epsilon(Y^2 T^\epsilon)$ 组。固定两个不等正整数的四次幂差，另两数的差必须是其非零除数，给定差后至多有固定多个解。相等时分别计对角。故零差的总代价 $O_\epsilon(R^2Y^2 T^\epsilon)$，因 $R\ll T^6$ 而满足所需界。

应用 Cauchy 并乘 $Z^2/(R T^{24})$ 得 $O_\epsilon(T^4 R^{-1/2}T^\epsilon)$。导数只引入同型实权，故 (46) 成立。最大成本为 $T^{11/6+o(1)}$。

### 9.5. 固定数组对连续 T 同时成立

把 $J_T(r_\pm)$ 写为 $\pm c_*+O(T^{-12})$。由 (45)–(46)，所有误差用 Cauchy 求和足够。事实上项数至多 $O(T^{12})$，系数平方和至多 $O(T^{2+o(1)})$，故误差至多 $T^{-5+o(1)}$。剩下的是 (43) 或 (42) 乘相应独立号与固定 $c_*$。

对任意有限复数列 $b_i$、独立等概率号 $\epsilon_i$，每个固定整数 $k\ge1$ 有
$$
 \left\|\max_{I\text{ 为指标区间}}
       \left|\sum_{i\in I}\epsilon_i b_i\right|\right\|_{2k}
                    \ll_k\left(\sum_i |b_i|^2\right)^{1/2}.         \tag{47}
$$
对末端和直接展开偶矩，只有每个指标均出现偶数次才有贡献，以所有配对求和即得所需上界。对前缀和最大值 M，按首次超过 $\lambda$ 的时刻分类，由余下和的条件均值为零及绝对值凸性得
$\lambda\Pr(M>\lambda)\le\mathbb E[|S_{\rm end}|\mathbf1_{M>\lambda}]$。
乘 $2k\lambda^{2k-2}$ 并积分，再用 Hölder 给 $\|M\|_{2k}\le(2k)/(2k-1)\|S_{\rm end}\|_{2k}$。区间和至多两个前缀之差，即得 (47)。

令 $2^j\le T\le2^{j+1}$。对 (40)，把该块可能出现的全部所取素数按大小列出。对 (41)，分别按 q 排列两张表，第二张表同 q 时再按 a 排列。两张表只需列入在本 T 块上可能属于相应范围的指标。每个时刻所需和都是表中的区间和。每个固定指标区间的系数和可用 T 块左端的值加沿 $\log T$ 的绝对导数积分控制。先取所有区间的最大值，再用 Minkowski 和 (47)。因块内各尺度只改变固定倍数，(45)–(46) 对这些表和其导数均成立，合并至多 $O(j)$ 个二进段的损失可吸收于任意小幂。于是整个块上两式左端的上确界之 $L^{2k}$ 范数分别
$$
       \ll_k j^{-1/2},\qquad
       \ll_{k,\epsilon} 2^{j(1-\min(\eta/2,1/12)+\epsilon/2)}.
$$
取 $2k\epsilon>1$，Markov 不等式及 Borel–Cantelli 即给 (40)–(41)。此处不要求不同 T 块独立，也没有在每个 T 上另选符号。

**确定性存在版本。** 若允许使用已知有限完全和来选半宽，可在每个 $2^j<p\le2^{j+1}$ 的指定素数组内按 p 递增贪心决定 (40) 的符号。把 $B_p(e^u)$ 限制到使 $\gamma e^{4u}<p\le2\gamma e^{4u}$ 对块中某 p 可能成立的公共闭区间，长度为固定正数。用函数及一阶导数的平方积分之和作 Hilbert 范数平方。逐项选择使与此前前缀的内积实部非正的符号。任意前缀范数平方于是至多 $\sum_p\|B_p\|^2\ll1/j$。一维基本微积分和 Cauchy 给函数上确界受此范数控制，故任意区间的点值和 $O(j^{-1/2})$。原窗口至多涉及两个这样的块，得 (40) 的 $O((\log T)^{-1/2})$ 版本。这个规则依赖局部完全和，随机版无需观察它们。

### 9.6. 为什么这没有解决固定半宽问题

写每个分母的两种积分为 $I_+, I_-$。在 (40) 的范围内有 $I_-=-I_++O(T^{-12}|B_q|)+O_A(T^{-A})$，因而从外半宽切回共同小半宽时，必须把原来选到负号的那部分重新加上约 $2I_+$。这部分并没有被 (40) 估计。实权 $w_1$ 的支集远离 $F=0$，它不贡献大 T 的真点，却专门改变了弧的实变换。故 (40) 证明的是一种选弧规则下的真实有符号小量，不提供固定半宽或一般权的相位独立性。(41) 的弧并总测度也仅 $O(T^{-2\eta})$。即使控制了其中全部分母，也留下大量未控制的补集。此方向到此停止。
