# IX.2–IX.5　全体整数点与原始点的线性矩上界

**IX.5（本轮主定理）。** 对每个固定实数 $k\ge1$，存在只依赖 $k$ 与本方程的常数，使所有 $N\ge2$ 满足
$$
 \boxed{\quad\sum_{|x|\le N}R(x)^k\ll_k N.\quad} \tag{2}
$$
特别地 $\#S_N\ll N,\ \#\mathcal P_N\ll N$。对任意 $B\ge1$，有至少 $B$ 组解的底数个数为 $O_k(N/B^k)$，这些底数上整点总数为 $O_k(N/B^{k-1})$。允许 $x$ 正负，不限制另两个坐标。这里为上界，未证明任何正密度或无界下界。

下面给出自足归约。引用的素数分布估计与双线性引理见[文献](Literature.md)。矩阵、$\nu_d$ 及逐点估计 (1) 见 [IX.1](Primitive_Integral_Points.md)。符号 $\mathbb E_x$ 表示在 $[-N,N]\cap\mathbb Z$ 上的均匀平均。所有截断都可先令 $N$ 充分大，有限初段调常数。只须处理固定正整数矩。

## IX.2　两个除数矩与自适应截断

记 $A=x^3-2,\ L=\log\log N,\ W=\prod_{p^e\parallel A,\ e\ge2}p^e$，只取正整数的除数函数。对固定 $j\ge1$
$$
 \mathbb E_x\tau(|A|)^j\ll_j(\log N)^{C_j},\qquad
 \mathbb E_x\tau(W)^j\ll_j 1. \tag{3}
$$
设 $\rho(d)$ 为立方同余 $x^3=2\bmod d$ 的根数。由 CRT、Hensel 及模 4、9，$\rho(p^e)\le3$，且 $\rho(2^e)=\rho(3^e)=0$ 对 $e\ge2$。若 $d\le N$，则 $\Pr(d\mid A)\ll\rho(d)/d$。

证明第一式时把不超过 $N^{1/4}$ 的素因子计重分组，每次乘到首次越过 $N^{1/4}$ 即截组。每组至多 $N^{1/2}$，由 $|A|\le 2N^3$ 总组数至多 17，较大的素数计重至多 16 个。故 $\tau(|A|)^j$ 至多为常数乘 $\sum_{d\mid A,d\le N^{1/2}}\tau(d)^{17j}$。取平均展开 Euler 积，一次项为 $O_j(1/p)$，高次项 $O_j(1/p^2)$，得第一式。

对第二式，将 $p>N^{1/8}$ 的部分用总重数常数吸收。若某个 $p\le N^{1/8}$ 在 $A$ 中的幂超过 $N^{1/4}$，取首次超过的幂，其值在 $(N^{1/4},N^{3/8}]$。对此类 $x$ 的比例用并集界得 $O(N^{-1/8})$，用第一式及 Cauchy 即可。其余 $x$ 对每个小素数将整个 $p^e,\ e\ge2$ 视作不可拆分单位，再作同样分组。这次每一组都是所有素因子指数至少二的数。平均后 Euler 积没有一次项，故收敛。证毕。

取 $\eta=1/10,\ Z=N^{1/u}$，其中 $u_0\le u\le2L^2$，$u_0$ 是充分大的固定常数。定义
$$
 d_u=\prod_{5\le p\le Z,\ p\parallel A}p .
$$
有绝对常数 $c>0$ 使
$$
 \Pr(d_u>N^\eta)\ll\exp(-c u\log u). \tag{4}
$$
事实上，事件发生时可取 $d_u$ 的子积 $D\in(N^\eta/Z,N^\eta]$。令 $\sigma=\log u/\log Z$。非负和
$$
 \sum_{\substack{r\mid A,\ r\le N^\eta\\p\mid r\Rightarrow p\le Z}}
 \mu^2(r)\prod_{p\mid r}(p^\sigma-1)
$$
包含所有 $r\mid D$，故至少 $D^\sigma>u^{\eta u-1}$。另一方面由根数界其平均至多常数乘
$$
 \exp\left(3\sum_{p\le Z}(p^\sigma-1)/p\right)\le\exp(O(u)).
$$
最后用 $p^\sigma-1\le (u-1)\log p/\log Z$ 的凸性割线以及 $\sum_{p\le Z}\log p/p\ll\log Z$。这就给出 (4)。

## IX.3　固定短乘积的均匀对角与上界筛

令 $p\ge5$ 时
$$
 g(p)=\rho(p)(p-1)/p^2,\qquad w(p)=g(p)/(1-g(p)).
$$
对平方自由数作乘法延拓。根数为零的素数可删去。数域 $\mathbb Q(\sqrt[3]2)$ 的 Mertens 定理给
$$
 \sum_{5\le p\le t}w(p)=\log\log t+O(1),\qquad
 \prod_{5\le p\le t}(1+w(p))\asymp\log t. \tag{5}
$$
因为非分歧一次素理想数为 $\rho(p)$，高剩余次数理想倒范数之和有界，且 $w(p)=\rho(p)/p+O(p^{-2})$。

固定平方自由的 $d\le N^\eta$，其质因子均在 $[5,Z]$。在每个 $p\mid d$ 处，固定一个模 $p$ 根后，模 $p^2$ 的 $p$ 个提升使 $A/p\bmod p$ 遍历全部剩余类，因导数 $3x^2$ 为单位。删去零后两种 Legendre 符号各半。故模 $d^2$ 满足 $p\parallel A$ 且符合指定对角向量的类有
$d^2g(d)2^{-\omega(d)}$ 个。以下用独立均匀对角 $\mathbf e$ 表示这一**计数权重**，并非断言对真实整数作条件化后独立。

为使 $d_u=d$，还要排除每个 $p\le Z,\ p\nmid 6d$ 恰一次整除的事件，模 $p^2$ 密度 $g(p)$。在模 $d^2$ 的任一指定类中，其计数上界为
$$
 \ll \frac N{d^2\log Z}\prod_{p\mid d}(1-g(p))^{-1}+O(D_0^6),\quad D_0=N^{1/40}. \tag{6}
$$
这里给出筛权证明。下列平方自由指标只取可筛的素数。令 $H=\sum_{r\le D_0}w(r)$，定义 $\lambda_\ell$ 使
$$
 y_r=\sum_{\ell\le D_0,\ r\mid\ell}g(\ell)\lambda_\ell
 =\mu(r)w(r)/H .
$$
由倍数上的 Möbius 反演，
$$
 g(\ell)\lambda_\ell=\frac{\mu(\ell)w(\ell)}H
 \sum_{\substack{b\le D_0/\ell\\ \gcd(b,\ell)=1}}w(b).
$$
故 $\lambda_1=1,\ |\lambda_\ell|\le1$。后者因为 $H$ 至少包含所有 $a b$，其中 $a\mid\ell,\ (b,\ell)=1,\ b\le D_0/\ell$，而 $\sum_{a\mid\ell}w(a)=w(\ell)/g(\ell)$。对一整数取其触发的可筛事件集合，将相应子积的权重和平方。未触发任何事件时值为 1，故为上界。展开并用 CRT，主项二次型为
$$
 \sum_{\ell,m}\lambda_\ell\lambda_m g([\ell,m])
 =\sum_r y_r^2/w(r)=1/H.
$$
等式来自 $1/g((\ell,m))=\sum_{r\mid(\ell,m)}1/w(r)$。每对的计数误差至多 $[\ell,m]^2\le D_0^4$，合计至多 $D_0^6$。在完整 Euler 积归一成的概率下，子积的对数期望为 $\sum g(p)\log p\ll\log Z$。取 $u_0$ 足够大，Markov 给至少一半权重留在 $r\le D_0$。由 (5) 得 (6)。

对固定 $j,K>0$，取 $\omega(d_u)\le KL$ 且 $d_u\le N^\eta$。将 (6) 按对角类求和，乘 $2^{j\nu_{d_u}}$ 再取平均，得
$$
 \mathbb E_x[2^{j\nu_{d_u}}\mathbf1_{d_u\le N^\eta,\ \omega(d_u)\le KL}]
 \ll\frac1{\log Z}\sum_{\substack{d\mid\prod_{5\le p\le Z}p\\\omega(d)\le KL}}
 w(d)\mathbb E_{\mathbf e} 2^{j\nu(M(d,\mathbf e))}+o(1). \tag{7}
$$
总误差至多 $O(N^{-1+3\eta+6/40}2^{j KL})=o(1)$。已在非负主项上放宽 $d$ 乘积大小限制，后面的双线性和因此不带双变量截断。

## IX.4　Legendre 矩阵的核矩

证明 (7) 右端一致有界。以下先固定整数 $j\ge1,K$。记 $Y=\exp(L^4)$，分出 $s$ 个 $p\le Y$ 的小素数和 $m$ 个 $Y<p\le Z$ 的中素数，$s+m\le KL$。写
$$
 M=\begin{pmatrix}A_0&B\\ C&D\end{pmatrix},\qquad
 B\in\mathbb F_2^{s\times m}.
$$
由二次互反律 $C=B^{\mathsf t}+\text{秩至多一的矩阵}$。固定小素数、中素数各自的模 4 类和它们对小素数的符号列。以下先把 $D$ 的严格上三角替换为独立均匀位，下三角由互反律决定，对角仍均匀独立。说明此替换在**总加权和**中只产生 $o(1)$ 的绝对误差。

**替换的证明。** 给中素数编号并除以 $m!$。固定每个中素数的模 4 类及它对应的 $B$ 列，一共至多 $2^{m(s+1)}$ 个模式。这些限制逐素数可分。将函数 $\mathbb E_{\mathbf e}2^{j\nu}$ 在上三角的 $\binom m2$ 个位上作有限 Fourier 展开，每个系数绝对值至多 $2^{j(s+m)}$。常数项就是上述随机块平均。非空项是若干 Jacobi 符号的积。选其中一条边，固定其余所有中素数。余下两个素数不许等于已固定素数，这仍是可分权重，彼此相等时该边符号为零。按二进区间 $P<p\le2P,\ Q<q\le2Q$ 切分，取模 4 类后两种边方向仅差常数符号。两个权重分别为 $O(1/P),O(1/Q)$。由 [Fouvry–Klüners，On the negative Pell equation，引理 33](https://www.imo.universite-paris-saclay.fr/~etienne.fouvry/prepublications/OnthenegativePellequationpdf.pdf#page=35) 的奇平方自由支撑双线性界，固定其 $\varepsilon=1/4$，每盒绝对值
$$
 \ll P^{-1/4}+Q^{-1/4}\ll\exp(-L^4/4).
$$
该引理用两个分别衰减的项，不将 $(PQ)^\varepsilon$ 误用于极不平衡盒。其余中素数权重和至多 $(O(1+L))^m$。小素数求和至多 $O(\log Y)$，盒数 $O((\log N)^2)$，模式、Fourier 项和系数合计至多 $\exp(O_{j,K}(L^2))$。故所有误差为 $o(1)$。不要求逐个 $d$ 的符号独立。

**随机块计算。** 设 $l=s-\operatorname{rank}B$。则 $\dim\ker C\le l+1$。随机 $D$ 是固定矩阵加均匀随机对称矩阵。给定线性独立的 $r$ 个中块向量，指定其在 $D$ 下的像，概率至多 $2^{-mr+r(r-1)/2}$。可扩充为一组基，对对称矩阵做合同变换，前 $r$ 列有这么多独立位。

$2^{j\nu}$ 数有序 $j$ 个核向量。设其中块坐标张成 $r$ 维，选出对应的 $r$ 个基向量。上半方程的系数矩阵 $(A_0\ B)$ 的秩至少 $s-l$，故每个基向量通过上半方程的候选至多 $2^{m+l}$ 个。其余向量是至多 $2^r$ 种线性组合再加中块为零的核向量，后者至多 $2^{l+1}$ 个。应用刚才的概率，固定基的位置后，每个秩的贡献至多
$$
 2^{r(m+l)} 2^{-mr+r(r-1)/2} 2^{(r+l+1)(j-r)}
 = 2^{jl+O(j^2)}.
$$
因此总和
$$
 \mathbb E_D 2^{j\nu}\le C_j\, 2^{jl}.
$$
这一估计也包括 $r=0$ 及 $s,m=0$。

**控制交叉块。** 若 $l<5$，直接由 (5) 吸收。否则存在五个独立小素数向量同时消去 $B$ 的全部列。固定小素数及五个向量，令 $R$ 为小素数之积，$\log R\le K L^5$。每个中素数 $q$ 都须使五个独立二次特征取值 1。由 CRT，所占既约剩余类恰为 $1/32$，因为这些特征是互相独立的小素数 Legendre 特征的五个线性独立乘积。

置 $Y_1=\exp(L^6)$。对 $t\ge Y_1$，$\log R/\log t\le K/L=o(1)$。将 Brun–Titchmarsh 对上述类求和，允许素数的计数至多 $2t/(32\log(t/R))$。由 $w(q)\le(3+o(1))/q$ 和部分求和，加上 $Y<q\le Y_1$ 的总权重 $O(\log L)$，得允许中素数权重和
$$
 \sum_{\rm allowed} w(q)\le(7/32)\log\log Z+O_K(\log L).
$$
因此所有允许中素数子集的权重和至多 $(\log Z)^{7/32}L^{O_K(1)}$。五个向量有至多 $2^{5s}$ 种，再乘 $2^{js}$ 并对小素数求和，增加至多 $\prod_{p\le Y}(1+2^{5+j}w(p))\ll_j L^{O_j(1)}$。因 $\log Z\ge\log N/(2L^2)$，坏项除以 $\log Z$ 后趋零。故 (7) 给出一致有界的核矩。

## IX.5　得出全矩结论

由 (3)，可取固定 $K=K(k)$ 充分大，使 $\omega(|A|)>KL$ 的贡献为 $o(1)$。例如用 $R(x)\le4\tau(|A|)$，并乘上在该事件至少为一的 $\tau(|A|)2^{-KL}$。在剩余部分，依次取 $u=u_0,2u_0,4u_0,\ldots$，至第一项 $u\ge L^2$ 为止。每个 $x$ 取首次 $d_u\le N^\eta$ 的一档。最终仍无可用档的概率由 (4) 与 Cauchy、(3) 给可忽略的矩贡献。

在选中档，未选的恰一次大素数不超过 $4u$ 个，另有 2、3 及高次部分。由 (1)
$$
 R(x)^k\ll_k 2^{4ku}\tau(W)^k\,2^{k\nu_{d_u}}.
$$
第一档 $u_0$ 固定，(3)、(7) 给有界平均。在其余档用 Hölder 指数 $4,4,2$，三因子分别为 $\tau(W)^k$、截断核因子、前一档 $d_{u/2}>N^\eta$ 的示性函数。故每档贡献至多
$$
 C_k 2^{4ku}\exp(-c' u\log u).
$$
级数绝对收敛，得到 (2)。这一步无需把各档视作独立。

## 对原始整点的含义

令 $R_{\mathcal P}(x)$ 仅数原始点。每个固定 $k\ge1$，VIII.12 与逐点的 $\tau(|A|)\ll_\epsilon N^\epsilon$ 给
$$
 0\le\sum_{|x|\le N}\left(R(x)^k-R_{\mathcal P}(x)^k\right)
 \ll_{k,\epsilon}N^{3/4+\epsilon}.
$$
这里使用 $a^k-b^k\le k a^{k-1}(a-b)$ 并缩小内部的 $\epsilon$。因而在 $N$ 尺度上，两个序列每个固定矩的极限点相同。若任一固定正整数矩沿某个无界序列为 $\gg N$，由二倍矩有界及 Cauchy 可知同序列上有正比例的底数承载原始点。这仍缺少矩下界。即使总数线性有界，也允许整点稀少、有限或在稀疏子列上无限增长。
