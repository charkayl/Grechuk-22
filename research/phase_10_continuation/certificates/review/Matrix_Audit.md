# R46 对 X.62 的独立审查

X.62 的整数分解、六项 Fourier 选择、双向构造和原剪切的最高系数均成立。一般 $SL_2(\mathbb Z)$ 可保持行列式，但对任意 $D$ 还需保留整除条件。下文给出精确反例和能保证整性的作用。

## 理想分解和六项选择

由 $\mathcal O_K=\mathbb Z[\theta]$，对于 $p\mid x^3-2$ 有
$$
\mathcal O_K/(p,x-\theta)\simeq\mathbb F_p.
$$
故在 $x-\theta$ 的理想分解中，$p$ 上方恰有一个出现的素理想，它的剩余次数为一。此处包括 2、3；其指数恰等于 $v_p(x^3-2)$。由 $uv=x^3-2$，可在该素理想上逐项取指数 $v_p(|u|)$。用 IX.8 的类数一取得生成元，乘 $-1$ 可翻转其三次范数的符号，故可使 $N\alpha=u$。商 $(x-\theta)/\alpha$ 的理想整，所以 $\beta$ 整且 $N\beta=v$。

$(\theta-1)(1+\theta+\theta^2)=1$ 且 $N(\theta-1)=1$，故此 $\epsilon$ 是范数一单位。三个嵌入令 $\theta_i=\zeta_3^i\theta$。Fourier 反演给 $b=(3\theta)^{-1}\sum_i\zeta_3^{-i}\alpha_i$、$c=(3\theta^2)^{-1}\sum_i\zeta_3^{-2i}\alpha_i$，对 $\beta$ 同理。乘开 $bf-ce$ 并引入 $(\epsilon^j\alpha,\epsilon^{-j}\beta)$，得到稿中分母 $9\theta^3$ 与字符差 $\zeta_3^{-i-2h}-\zeta_3^{-2i-h}$。对角项抵消，六个非对角字符差均非零，且 $\alpha,\beta$ 的每个嵌入都非零。

$\epsilon_0=1+\theta+\theta^2>3$，两非实嵌入 $\epsilon_1,\epsilon_2$ 共轭，模长 $\epsilon_0^{-1/2}$。四个涉及实嵌入的比值分别成模长 $\epsilon_0^{3/2},\epsilon_0^{-3/2}$ 的两对，每对内两值不同。余下是 $\epsilon_1/\epsilon_2$ 及其倒数。若相同则该比为 $\pm1$；$\epsilon_1$ 的虚部非零，且 $\epsilon_1+\epsilon_2=3-\epsilon_0\ne0$，故两种均不可能。六底数始终不同且非零，任意六个连续整数 $j$ 的 Vandermonde 可逆。特别 $j=0,\ldots,5$ 已足够。

## 双向构造与原剪切

$\alpha\beta$ 的三个系数分别是 $ad+2(bf+ce)$、$ae+bd+2cf$、$af+be+cd$。令后两个为 $-1,0$，按 $\begin{pmatrix}f&c\\e&b\end{pmatrix}$ 解 $a,d$，行列式恰为 $D$，遂得 (63)。范数可由乘法矩阵直接读出为 $a^3+2b^3+4c^3-6abc$。正向已给每个整点的参数；反向由 $\alpha\beta=x-\theta$ 得 $uv=x^3-2$，再用 $u+v=y^2$ 和 $z=-u$ 即得原式。平方条件允许零，且乘积不为零已由整数 $x$ 保证。稿中 $(b,c,e,f)=(1,0,0,1)$ 的范数和确为 5。

原剪切取 $r=b-e,s=c-f$。$BF-CE=Cr-Bs=D$，故分母固定。两个分子是整系数多项式，取 $t\in D\mathbb Z$ 后与初值模 $D$ 相同。$r,s$ 不同时为零，所以 $L=r^3-2s^3\ne0$。重算 $a,d$ 三次首项为 $-L/D,L/D$，$a+d=(s-rBE+2sCF)/D$ 的二次首项为 $-L/D$。因此 $x$ 六次首项为 $-L^2/D^2$。$a^3+d^3=(a+d)(a^2-ad+d^2)$ 的八次首项为 $-3L^3/D^3$，范数和的其余项度至多五，故稿中 $w$ 的次数及首项均正确。

## $SL_2$ 的范围和其它直线

令 $M=\begin{pmatrix}b&e\\c&f\end{pmatrix}$。原剪切是
$$
M\longmapsto M\left(I+t\begin{pmatrix}1&1\\-1&-1\end{pmatrix}\right).
$$
任意左右 $SL_2(\mathbb Z)$ 乘法都保持 $D$。若 $|D|=1$，(63) 对任何此类变换仍给整数 $a,d$；一般 $D$ 可用模 $|D|$ 的主同余子群，或逐个重新检查两分子的模 $D$ 条件。任意作用不一定保持整性：实际点 $(x,y,z)=(0,1,1)$ 可取 $\alpha=-(1+\theta+\theta^2),\ \beta=\theta^2-\theta$，故 $(b,c,e,f)=(-1,-1,-1,1)$，$D=-2$。将 $M$ 右乘 $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ 后变成 $(-1,-1,-2,0)$，(63) 给 $a=-1/2$。即使保整，平方条件仍须逐点检验。

对任意非恒、恒行列式的有理直线矩阵，斜率矩阵秩一，两列斜率可写 $\lambda(r,s)$、$\mu(r,s)$，此处 $L=r^3-2s^3\ne0$。若 $\lambda\mu\ne0$，则 $a,d$ 的三次首项分别为 $-\lambda^2\mu L/D$、$\lambda\mu^2L/D$，所以 $x$ 的六次首项为 $-\lambda^3\mu^3L^2/D^2$。若 $\lambda\ne\mu$，范数和为九次，首项为 $\lambda^3\mu^3(\mu^3-\lambda^3)L^3/D^3$。若 $\lambda=\mu$，恒行列式迫使斜率方向平行于两初始列之差，故换参数后回到稿中剪切。若仅第二列移动，换参数可写 $E=e+bt,F=f+ct$。取 $L_1=b^3-2c^3$，此时 $a,d$ 分别是一、二次，$x$ 三次首项为 $-L_1^2/D^2$，$w$ 六次首项为 $L_1^3/D^3$。仅第一列移动的情形由交换两列得对应结论。这些是因子曲面的构造与次数计算。
