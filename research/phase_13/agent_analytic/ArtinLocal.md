# Artin 表示的导子及特征多项式独立复核

记 $\theta^3=2,\ K=\mathbb Q(\zeta_3),\ C=\mathbb Q(i),\ L=K(i)$，$E:Y^2=X^3-2X$。设 $\chi_0(g)=g(\theta)/\theta$ 为 $G_K$ 上的特征。$E[3]$ 借 $[i]:(X,Y)\mapsto(-X,iY)$ 成为一维 $\mathbb F_9$ 空间，因 $i^2=-1$ 在 $\mathbb F_3$ 上不可开方。$G_C$ 的作用值在 $\mathbb F_9^\times$，选取到复八次单位根的一个同构得 $\gamma_8$。设
$$
 \rho_2=\operatorname{Ind}_{G_K}^{G_{\mathbb Q}}\chi_0,\qquad
 \tau=\operatorname{Ind}_{G_C}^{G_{\mathbb Q}}\gamma_8,\qquad
 \rho_4=\rho_2\otimes\tau .
$$
以下取算术 Frobenius，计算 $P_p(V,Z)=\det(1-Z\operatorname{Frob}_p\mid V^{I_p})$。$\rho_2,\rho_4$ 的局部多项式与改用几何 Frobenius 的结果相同。

## 1. 表示和好素数

$G_C$ 的另一个共轭特征是 $\gamma_8^3$，因为复共轭翻转 $i$，因而在 $\mathbb F_9$ 上半线性。对 $g\in G_C$，$\det\tau(g)=\gamma_8(g)^4$，即 $\mathbb F_9/\mathbb F_3$ 范数的复提升。对复共轭 $\det\tau=-1$，所以在全群上都是模 3 分圆特征的符号提升，这里用 [Weil 配对的非退化和 Galois 等变性](https://math.mit.edu/classes/18.783/2023/LectureNotes23.pdf#page=13)。整个 $E[3]$ 的 Galois 像包含在 $\mathbb F_9^\times\rtimes\operatorname{Gal}(\mathbb F_9/\mathbb F_3)$，故其阶整除 16。该半线性群的复二维实现可取乘法元 $a\mapsto\operatorname{diag}(\tilde a,\tilde a^3)$，三次幂自同构交换两个坐标。限制到 Galois 群正是 $\tau$，尤其在特征 3 约化后与 $E[3]$ 扩标量到 $\mathbb F_9$ 同构。

两二次域互异，两个陪集作用的直积在四个点上传递，稳定子 $G_L$，故 $\rho_4=\operatorname{Ind}_{G_L}^{G_\mathbb Q}((\chi_0|_{G_L})(\gamma_8|_{G_L}))$。在 $G_L$ 上第二特征值落于 $\mu_4$，与 [X.64 式 (67)](../../phase_10_continuation/proofs/Local_Trace.md) 一致。

三次域的判别式为 $-108$，$E$ 的整模型判别式为 $512$，所以在 $p>3$ 两表示都无分歧。原三次域在 [LMFDB 3.1.108.1](https://www.lmfdb.org/NumberField/3.1.108.1)，亦可由 2 处的 $x^3-2$ 和 3 处的 $(x-1)^3-2$ 各自 Eisenstein 直接验证整基。椭圆曲线良约化时 3 挠无分歧来自良约化模型上乘 3 的核为有限 étale 群概形。

写 $d=\#\{x\bmod p:x^3=2\}-1$，当 $p\equiv1\bmod3$ 时 $b$ 取 $-2,0,2$ 中唯一与 $E$ 的迹模 3 同余者。好素数上
$$
 P_p(\rho_2,Z)=1-dZ+\left(\frac{-3}{p}\right) Z^2 .
$$
若 $p\equiv1\bmod3$，$\rho_2$ 的特征值为 $\alpha,\alpha^{-1}\in\mu_3$，和为 $d$。其余情形为 $1,-1$。若 $p\equiv1\bmod4$，$\tau$ 的特征值为 $c,c^3$，其中 $c^4=\left(\frac{-3}{p}\right)$。否则 $\tau$ 的迹为零，由行列式决定特征值。逐项张量得到

| $p\bmod12$ | $\tau$ 特征值 | $P_p(\rho_4,Z)$ |
|---|---|---|
|1|$c,c^{-1}\in\mu_4,\ c+c^{-1}=b$|$1-dbZ+(d+b^2)Z^2-dbZ^3+Z^4$|
|5|$c,c^3,\ c$ 为本原八次根|$1+Z^4$|
|7|$i,-i$|$1+dZ^2+Z^4$|
|11|$1,-1$|$(1-Z^2)^2$|

首行的二次系数也等于 $((db)^2-d(b^2-2))/2$，因 $d^2=d+2$。例如在 $p\equiv7\bmod12$ 时，$\det\tau=+1$，若误取 $\left(\frac{-1}{p}\right)=-1$，二次项会反号。此表给出 $\operatorname{tr}(\rho_2\oplus\rho_4)=d(1+b)$ 的局部输入，包括 $p\equiv2\bmod3$ 时迹为零。

## 2. 导子约定与三次域的两处坏约化

用有限像复表示的 [下标分歧群定义及 Artin 公式 (76)](https://arxiv.org/pdf/2001.05428#page=35)
$$
 a_p(V)=\sum_{j\ge0}\frac{|G_j|}{|G_0|}\operatorname{codim} V^{G_j}
        =\operatorname{codim} V^{I_p}+\mathrm{Sw}_p(V).
$$
在全分歧有限 Galois 扩张 $M/B$ 上，取 $M$ 的一致化元 $\pi$ 并使 $v_M(\pi)=1$。整环由该元生成，故 $G_j$ 的条件是 $v_M(g\pi-\pi)\ge j+1$。由单生成整环的不同理想导数公式，
$$
 v_M(\mathfrak D_{M/B})
    =\sum_{g\ne1}v_M(g\pi-\pi)=\sum_{j\ge0}(|G_j|-1).
$$
可核对 [Sutherland，定理 11.5](https://math.mit.edu/classes/18.785/2021fa/LectureNotes11.pdf#page=2) 及 [命题 12.23、12.27](https://math.mit.edu/classes/18.785/2019fa/LectureNotes12.pdf#page=9) 的单生成不同理想及塔公式。这里每个局部基域是特征零的完备离散赋值域。

在 2 处，$K$ 未分歧，添 $\theta$ 为三次驯分歧，惯性在 $\rho_2$ 上无不变量，故 $a_2(\rho_2)=2$。在 3 处，$\lambda=\theta+1$ 满足 Eisenstein 多项式 $x^3-3x^2+3x-3$，再添 $\zeta_3$ 得全分歧六次扩张。$v(\lambda)=2,\ v(\zeta_3-1)=3$，故 $\pi=(\zeta_3-1)/\lambda$ 是一致化元。对非平凡三次自同构 $\theta\mapsto\zeta_3^{\pm1}\theta$，有 $v(g\pi-\pi)=3+3-2-2=2$。二次反演 $\zeta_3\mapsto\zeta_3^{-1}$ 固定 $\theta$，其差的阶为 1。因此 $G_0=S_3,G_1=C_3,G_2=1$。$\rho_2$ 在 $C_3$ 上没有不变量，故 $a_3(\rho_2)=2+2\cdot3/6=3$。得到 $N(\rho_2)=108$。

## 3. 直接计算 $\tau$ 在 2 处的下分歧群

这一节不用把 Tate 模的导子直接搬到有限像特征，也不用预设 Kodaira 型。

在局部域内记 $B=\mathbb Q_2(\zeta_3)$，是未分歧二次扩张，令 $L_2=B(i)$，$\eta=1+i$。它满足 $x^2-2x+2=0$，为第一层二次全分歧的一致化元。取 $s=\sqrt3\in L_2$，可由 $\sqrt{-3}=1+2\zeta_3$ 除以 $i$ 得到。由倍点公式，非零三挠点的横坐标满足 $3X^4-12X^2-4=0$。取
$$
 X^2=2+4/s,\qquad Y^2=X(X^2-2)=4X/s,\quad
 \beta=Y/2,\quad X=s\beta^2,\quad\beta^4=(2+4/s)/3 .
$$
令 $D=\beta^2/\eta$，则
$$
 D^2=\frac{1+2/s}{3i},\qquad D^2-1\equiv-\eta\bmod\eta^2.
$$
事实上右边首式与 $-i$ 相差 2 的整倍。于是 $\lambda=D-1$ 给 $L_2$ 上第二层二次 Eisenstein 扩张 $M_1$，$\lambda$ 为一致化元。按 $v_{M_1}(2)=4,\ v_{M_1}(\eta)=2$，有
$$
 \lambda^2=D^2-1-2\lambda\equiv-\eta\bmod\lambda^4 .
$$
取 $v=\beta/\lambda$，则
$$
 v^2=\eta D/\lambda^2\equiv1+\lambda\bmod\lambda^2.
$$
故 $v-1$ 是第三层二次 Eisenstein 扩张的一致化元，所得 $M=L_2(\beta)$ 在 $B$ 上全分歧八次。

$M$ 含 $i$ 和上述非零三挠点，该点与其 $[i]$ 像生成全部三挠。反过来由 3 挠全坐标可取 $i$（比较该点与 $[i]$ 像的非零纵坐标），亦可取 $\beta=Y/2$。所以 $M=B(E[3])$ 为 Galois 扩张，$G=\operatorname{Gal}(M/B)$ 是 2 处惯性像。因 $\zeta_3\in B$，Weil 配对给 $G\subset\mathrm{SL}_2(\mathbb F_3)$。该群唯一二阶元是 $-I$，因为二阶矩阵可对角化且行列式为 1。故每个非平凡子群均含 $-I$，它在 $\tau$ 上按标量 $-1$ 作用。

三层单生成二次扩张分别用 $\eta,\lambda,v-1$ 的导数。导数为 $2i,2D,2v$，在各自上层的赋值依次为 $2,4,8$。故
$$
 v_M(\mathfrak D_{M/B})=8+2\cdot4+4\cdot2=24.
$$
$-I$ 固定 $L_2$，因为它与 $[i]$ 交换，且固定 $\beta^2,\lambda$。在 $v$ 上作用为 $-v$。因此其对 $v-1$ 的差之阶恰为 8，最后非平凡下分歧组为 $G_7$。由不同理想公式
$$
 \sum_{j=0}^7 |G_j|=24+8=32,\qquad
 a_2(\tau)=\frac28\,32=8,\qquad \mathrm{Sw}_2(\tau)=6.
$$
这与 [LMFDB 256.b1 的 2 处数据](https://www.lmfdb.org/EllipticCurve/Q/256/b/1) 相符，其中曲线是 $Y^2=X^3-2X$，Kodaira 型 III，最小判别式指数 9，导子指数 8。作为额外交叉核验，[Cremona 的曲线数据第 1003 行](https://github.com/JohnCremona/ecdata/blob/master/allcurves/allcurves.00000-09999#L1003) 为同一模型。上述局部证明使有限像提升的导子计算不依赖数据库标签。

## 4. 张量导子及坏素数局部因子

在 2 处 $\rho_2$ 驯，$\tau$ 的野惯性已无不变量，故 $\rho_4$ 的惯性不变量为零，Swan 导子为 $2\cdot6$。在 3 处 $\tau$ 的有限像阶整除 16，必驯。$\rho_2$ 的野惯性无不变量，故 $\rho_4$ 的惯性不变量仍为零，Swan 导子为 $2\cdot1$。Swan 倍乘在共同分裂域上逐个高阶群看即可，驯因子在上面恒等，另一因子的限制是两份直和。因此
$$
 a_2(\rho_4)=4+12=16,\qquad a_3(\rho_4)=4+2=6,\qquad
 \boxed{N(\rho_4)=2^{16}3^6.}
$$
两处均有 $P_p(\rho_2,Z)=P_p(\rho_4,Z)=1$。在无穷处复共轭对 $\rho_2$ 的特征值为 $1,-1$，对 $\rho_4$ 则各有两份。若将原有序奇异乘积除以 $L(1,\rho_2)L(1,\rho_4)$，坏素数因子应保留 $3/4$ 和 $8/9$。本稿只验证局部输入，未计算这些 L 值。
