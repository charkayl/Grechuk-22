# 双频分子 Gram 的一致局部界

## 1. 可直接引用的结论

取 $p>7$，任意 $(j,h),(k,l)\in\mathbb F_p^2$。设
$$
 \begin{aligned}
 C_j(u)&=\sum_x e_p(4ux^3+jx),& S_h(u)&=\sum_y e_p(-uy^4+hy),\\
 D_2(u)&=\sum_z e_p(uz^2),&
 A_{j,h}(u)&=p^{-2}D_2(u) C_j(u) S_h(u)e_p(-8u)\qquad(u\ne0).
 \end{aligned}                                                    \tag{D1}
$$
这里 $4u$ 是 $F=2$ 的原分子。$j,h$ 是 $x,y$ 的对偶频率，$z$ 的频率取零。令
$$
 d_m(v)=
 \begin{cases}
 1,&v\ne0,\\
 \gcd(m,p-1)-1,&v=0 .
 \end{cases}
$$
有如下四条绝对界
$$
 \begin{aligned}
 |A_{j,h}(u)|&\le 6p^{-1/2},\qquad
 \left|\sum_{u\ne0}A_{j,h}(u)\right|\le108,\\
 \left|\sum_{u\ne0} A_{j,h}(u)\overline{A_{k,l}(u)}
 -(1-1/p)d_3(j)d_4(h)\mathbf1_{j^3=k^3,\ h^4=l^4}\right|
 &\le216p^{-1/2},\\
 \left|\sum_{u\ne0} A_{j,h}(u) A_{k,l}(u)\right|
 &\le648p^{-1/2}.
 \end{aligned}                                                    \tag{D2}
$$
若 $j=0,\ p\equiv2\bmod3$，则整行恰为零，应先删去。其余对角主项至少 $1-1/p$。条件 $j^3=k^3,h^4=l^4$ 充分时两行逐分子相同，可直接分别在 x、y 上作单位根代换。以上条件与界在两个变量各自对全部行作固定单位倍乘时不变。

**实权需要的对称性。** $A_{j,-h}=A_{j,h}$，但一般 $A_{-j,h}\ne A_{j,h}$。准确地说，
$$
                   A_{j,h}(-u)=\overline{A_{-j,h}(u)}.             \tag{D3}
$$
所以 Hermitian 与非共轭内积均为实数时的单频捷径不能直接照搬。可同时保留全部正负 j，h 只取非负。第 5 节给出实偶权的构造和张量规则。

## 2. 两类 Airy 层的几何输入

记 $g_{12}=\gcd(12,p-1)$。分 $\mathbb F_p^\times$ 为十二次幂陪集，每个取代表元 d，写 $u=dt^{12}$。t 遍历单位时每个 u 计 $g_{12}$ 次。令 $r=t^{-1}$，变量缩放给
$$
 C_j(dt^{12})=\sum_x e_p(4dx^3+jr^4x),\qquad
 S_h(dt^{12})=\sum_y e_p(-dy^4+hr^3y).
$$
$D_2(dt^{12})/\sqrt p$ 在每个陪集为模长 1 的常数。

对 $f(x)=cx^m,\ m=3,4,\ c\ne0$，记 $\mathcal A_{m,c}$ 为 Airy 层，其在 v 的迹为
$-\sum_xe_p(cx^m+vx)$。[Haessig–Rojas-León 第 3 页 §2](https://arxiv.org/pdf/1008.0408#page=3) 引用 Katz 定理 17 与 19，给出以下事实。该层在整个仿射 v 直线上 lisse、秩 $m-1$、点态纯权 1，在无穷处单斜率 $m/(m-1)$。当 $p>2m-1$ 且次高次项为零时，本页的三次单项式给几何单值群 $\mathrm{Sp}_2=\mathrm{SL}_2$，四次单项式给 $\mathrm{SL}_3$。这里 $p>7$，没有使用小特征下的有限单值群断言。对应原文是 N. Katz, *On the monodromy groups attached to certain families of exponential sums*, Duke Math. J. 54 (1987), 41–56，见上述论文 [文献 16](https://arxiv.org/pdf/1008.0408#page=12)。

对秩 $m-1$ 的一族，设 $a=12/m$，考虑 $v=b r^a$ 的拉回。若 $b=0$ 则为几何常值层。若 $b\ne0$，该层仍在仿射 r 直线上 lisse。去掉零点后此拉回是次数 a 的有限 étale 覆盖。缩小开集不减几何群，而对基本群取有限指数子群不改其 Zariski 闭包的单位连通分支。因此拉回的几何群仍为原连通群。无穷处斜率为 $a m/(m-1)$，分别为 6 和 4。

## 3. 等价条件与两个秩的分离

首先固定 $m,c$，比较两个非零参数 $b,b'$。若两拉回在同一个联合几何单值群的单位连通分支上等价，则它们在整个几何群上也等价。证明如下。两者对连通分支仍不可约，因为投影到各自因子满。连通分支下的交织空间若非零即为一维。其正规性使这一维空间在整个群下稳定，故两层相差一个一维特征。由两个行列式均为 1，特征的阶整除 $m-1$。它在仿射 r 直线上处处无分歧，阶与 p 互素，所以在无穷处至多驯分歧。仿射直线没有非平凡的此类几何覆盖，由射影直线上只在无穷处驯分歧的 Riemann–Hurwitz 公式可见。故该特征平凡。

现在已知两层沿 $r\mapsto r^a$ 拉回后几何等价。限制到 $\mathbb G_m$，由循环覆盖的投影公式可知，拉回前的两层最多相差一个阶整除 a 的 Kummer 扭曲。具体地，对两层的 Hom 取拉回再取不变量，等于原 Hom 张量该覆盖的正则表示取不变量，而这个正则表示分解为全部 a 次 Kummer 特征。两层均在零点 lisse，非平凡 Kummer 特征在零点分歧，故扭曲必平凡。

所以 $v\mapsto b v,\ b' v$ 两拉回已几何等价，且绝对不可约。其算术迹至多相差一个与 v 无关的常数倍，因为几何交织空间是一维且受算术 Frobenius 作用。对所有 $v\in\mathbb F_p$ 的迹应用普通有限 Fourier 逆变换，得到
$$
 e_p(c x^m/b^m)=\lambda e_p(c x^m/(b')^m).
$$
取 $x=0,1$ 即得 $\lambda=1$ 和 $b^m=(b')^m$。反向由变量替换直接成立。若参数之一为零，另一非零，几何常值层与标准不可约层之间没有连通分支不变的交织。

其次考虑不同秩之间的关系。去掉所有常值因子，令 G 为所涉各个拉回的联合几何群。其连通分支的李代数是 $\mathfrak{sl}_2$ 和 $\mathfrak{sl}_3$ 若干副本的直和中的子代数，逐因子投影满。可解根基投影到每个简单因子都是零，故该李代数半单。每个简单理想投影到一个因子时，非零则同构，因其像是理想。两种简单李代数非同构，所以没有简单理想能同时作用于两个秩。因而连通分支的不变量必须分别在三次部分和四次部分都不变。对 (D2) 的共轭乘积，前者是两条三次层之间的交织，后者是两条四次层之间的交织。按照上段，若 $j^3\ne k^3$ 或 $h^4\ne l^4$，则无几何不变量，也无几何余不变量。若均相等，非零参数对应的两层逐迹相同，相应 End 的标量线给出恰一个平凡因子。零参数的两个常值层则保留完整的常值张量。

## 4. 主项、迹公式和显式误差

将 Airy 层都除以权 1 的常数 $\sqrt p$ 作权零归一化。共轭迹对应对偶层，因归一化后点态纯权 0。对固定 d 的 Hermitian 内积，在 r 上得到至多秩 36 的权零层，整体还有因子 $p^{-1}$。若有标量线，按 End 的迹将它拆出。对余下的层，在 0 处无分歧，无穷处斜率至多 6，故总 Swan 至多 216。由上一节余下部分无几何余不变量。紧支迹公式、Grothendieck–Ogg–Shafarevich 公式及 Deligne 权界给出合计误差至多 $216\sqrt p$，再乘 $p^{-1}$ 为 $216/\sqrt p$。这里使用 $\chi_c(\mathbb G_m)=0$，$H_c^0=H_c^2=0$。各陪集求和除以 $g_{12}$ 就是取平均，常数不变。

若参数均非零且等价，每个 d 的标量主项为 $(p-1)/p$。若 $j=k=0$，多出 $|C_0(d)|^2/p$，若 $h=l=0$，多出 $|S_0(d)|^2/p$。这两因子分别仅依赖 d 的三次与四次幂陪集，故在十二次幂陪集均匀平均时相互独立，因为 $\gcd(3,4)=1$。对 $m=3,4$ 以及固定非零 c，
$$
  \frac1{p(p-1)}\sum_{d\ne0}\left|\sum_x e_p(cd x^m)\right|^2
       =\gcd(m,p-1)-1 .
$$
补入 $d=0$ 后按 $x^m=y^m$ 的解数计数即得。因此所有零参数情形也给出 (D2) 所列主项。

对于非共轭内积，$D_2(u)^2=\phi(-1)p$。用 t 坐标时四个 Airy 因子在无穷处无分歧，在 0 处斜率不超过 6。额外加性因子 $e_p(-16dt^{12})$ 在无穷处斜率 12，故无几何余不变量。总 Swan 至多 $36(6+12)=648$。同一迹估计给 $648/\sqrt p$。单行和有秩 6、归一化因子 $p^{-1/2}$ 及 $e_p(-8dt^{12})$，同理得 $6(6+12)=108$。点值界直接由两 Airy 层的秩与纯性得到。若某一参数为零，常值拉回的秩仍按原秩计，上述各常数无需改变。

## 5. 张量与实偶权

设 $b>1$ 无平方因子，所有 $p\mid b$ 均 $p>10^8$。取 $|j|\le J,\ 0\le h\le H$ 的整数行，删去某个 $p\mid b,\ p\equiv2\bmod3$ 处 $j\equiv0\bmod p$ 的整零行。记初始行数 $M=(2J+1)(H+1)$。中国剩余定理的分子坐标为 $\mathbf u$，整行 $A_\alpha(\mathbf u)$ 为各地 (D1) 的乘积，其中 $\alpha=(j,h)$，局部频率允许两种固定单位倍数。记
$$
 \mathcal H_{\alpha\beta}=\sum_{\mathbf u} A_\alpha\bar A_\beta,
 \qquad
 \mathcal B_{\alpha\beta}=\sum_{\mathbf u} A_\alpha A_\beta .
$$
两矩阵均按条目作局部张量。由 (D2) 得
$$
 \mathcal H_{\alpha\alpha}\ge0.97^{\omega(b)},\qquad
 |\mathcal B_{\alpha\beta}|\le648^{\omega(b)}b^{-1/2}.
$$
特别注意双频时对角主项可以等于 $1-1/p$，不能将 $0.97^{\omega(b)}$ 直接换成绝对正下界。对于任意两条不同的整数行 $\alpha=(j,h),\beta=(k,l)$，在 $j^3-k^3,\ h^4-l^4$ 中任选一个非零整数 $\Delta$。这总是可行，因为只取 $h,l\ge0$。因此
$$
 |\mathcal H_{\alpha\beta}|
 \le216^{\omega(b)}\left(\frac{(b,\Delta)}b\right)^{1/2}.
$$
若 $J,H\le Q^C$，如 [单频证明 §4](Gram.md) 按 b 平均得到
$$
 \sum_{1<b\le Q}\left(
   \|\mathcal H-\operatorname{diag}\mathcal H\|_{\rm Frob}^2+
   \|\mathcal B\|_{\rm Frob}^2\right)
       \ll_{\varepsilon,C}Q^\varepsilon M^2.
$$
上式也可逐个 b 先对局部单位倍数取上确界。删行规则随 b 变化不妨碍此式，因为绝对上界可以对完整原始行集合求和。

令 $d_b=0.97^{\omega(b)}$。舍去非对角 Hermitian 或非共轭矩阵的算子范数大于 $d_b/4$ 的 b，总计 $O_{\varepsilon,C}(Q^\varepsilon M^2)$ 个，因 $d_b^{-1}\ll_\varepsilon Q^\varepsilon$。在好 b 上，将全部 $\Re A_\alpha,\Im A_\alpha$ 看作两组实行。其实 Gram 为
$$
 \mathcal R=\frac12
 \begin{pmatrix}
 \Re(\mathcal H+\mathcal B)&\Im(\mathcal B-\mathcal H)\\
 \Im(\mathcal B+\mathcal H)&\Re(\mathcal H-\mathcal B)
 \end{pmatrix}.
$$
首个 Hermitian 部分对应复 Hermitian 算子的实化，第二部分对应复对称矩阵与共轭运算的复合。因此
$\lambda_{\min}(\mathcal R)\ge(\lambda_{\min}(\mathcal H)-\|\mathcal B\|)/2\ge d_b/4$。
若无剩余行，直接取权 1。

令目标增量在 $(0,0)$ 行为 0，其余行等于 $-\sum_{\mathbf u} A_\alpha(\mathbf u)$。对其实部与虚部同时解 Gram 方程，再以所得系数对实行作线性组合，加入常数 1，得到实权 $w$。由 (D2)、上述逆算子范数及 Cauchy 不等式，
$$
 \|w-1\|_\infty\le4d_b^{-1}648^{\omega(b)} M b^{-1/2}.
$$
此权保留 $(0,0)$ 行和并令框中其余行和为零。由 (D3) 和同时选取正负 j，权 $w(-\mathbf u)$ 也满足完全相同的要求，故可取二者均值变为实偶权且不增大偏差。最后通过 $h\mapsto-h$ 自动覆盖负 h。若 $b>M^2Q^\eta$，偏差为 $O_\eta(Q^{-\eta/3})$。此估计与前述坏模数计数只处理无平方因子部分，高次幂与弧积分误差须另行控制。
