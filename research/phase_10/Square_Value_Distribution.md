# 三次根的加权分布与实际分配上的平方筛

固定 $F(X)=X^3-2,\ e(t)=\exp(2\pi i t)$。以下书面证明不依赖 IX.5。令
$$
 {\cal R}_d=\{r\bmod d:F(r)\equiv0\bmod d\},\quad \rho(d)=|{\cal R}_d|,
 \quad \lambda=(3-\sqrt3)/6.
$$
取模 1 的唯一类。对每个与 $d$ 互素的整数 $q\ge1$，定义**未归一化**误差
$$
 D_d(q)=\sup_I\left|\#\{r\in{\cal R}_d:\{\bar q r/d\}\in I\}-|I|\rho(d)\right|,
$$
其中 $\bar q=q^{-1}\bmod d$，$I$ 为圆上半开区间，空根集误差为零。估计的是各误差绝对值之和，允许逐个模数移动区间。

## X.1 加权根误差

任意固定 $0<\delta<\lambda$，一致于全部整数 $q\ge1$，有
$$
 \sum_{d\le B,\ (d,q)=1} D_d(q) \ll_\delta B(\log B)^{-\delta}\quad(B\ge3).
 \tag{1}
$$
这里的 $q$ 在整次求和中固定。证明采用 Hooley、Kowalski–Soundararajan 的 CRT 思路，给出需要的权重和扭转版本。

**根数。** $\rho$ 乘法，素数幂处不超过 3。对 $p>3$ 由 Hensel，$\rho(p^j)=\rho(p)$，对 2、3 在二次幂处已无根。由 $\mathbb Q(\sqrt[3]2)$ 的素理想 Mertens 定理（高剩余次数贡献有界，见 IX.3），及模 3 等差数列的 Mertens 定理，
$$
 \sum_{p\le t}\rho(p)/p=\log\log t+O(1),\qquad
 \sum_{p\le t,\rho(p)=3}1/p=\tfrac16\log\log t+O(1).
$$
因为 $p>3$ 在 $2\bmod3$ 恰有一根，在 $1\bmod3$ 只会有零或三根。Shiu 定理以模 1 给 $\sum_{d\le B}\rho(d)\ll B$。

**截断。** 设 $L=\log\log B,\ Y=B^{1/L^2}$，只需 $B$ 充分大。写 $d=ab$，其中 $a$ 包含所有 $p\le Y$ 的完整幂，其余归 $b$。若 $a>B^{1/10}$，取 $\sigma=1/\log Y$，则
$$
 \sum_{\rm tail}\rho(d)
 \le B e^{-L^2/10}\sum_{d\le B}\rho(d)a^\sigma/d
 \ll B e^{-L^2/10}\log B .
$$
Euler 积中一次项的额外代价由
$\sum_{p\le Y}(p^\sigma-1)/p\ll\sum_{p\le Y}\log p/(p\log Y)\ll1$
给出，二次及以上项一致可和。此界也适用于尾部的绝对指数和。

**频率。** 令 $S_d(h)=\sum_{r\in{\cal R}_d}e(hr/d)$。CRT 给
$$
 |S_{ab}(h\bar q)|\le |S_a(h\overline{qb})|\rho(b).
$$
固定 $a\le B^{1/10}$ 与单位类 $b\bmod a$。放宽 $b$ 与 $q$ 的互素性后，对
$f_Y(b)=\rho(b){\bf1}_{p\mid b\Rightarrow p>Y}$
应用 [Shiu 定理，Pollack 的 Theorem A](https://www.pollack-math.net/brunmultiplicative4.pdf#page=1)。取其区间长度和上端同为 $B/a$，两参数均取 $1/4$，模 $a<(B/a)^{3/4}$。$f_Y(p^j)\le3^j,\ f_Y(n)\le3^{\omega(n)}\ll_\epsilon n^\epsilon$，常数与 $Y$ 无关。因此该类的权重和
$$
 \ll \frac{B}{a\varphi(a)\log(B/a)}
 \exp\!\left(\sum_{Y<p\le B/a}\rho(p)/p\right)
 \ll \frac{B}{a\varphi(a)\log Y}.
$$
模 1 亦适用。因 $(a,q)=1$，逆乘 $q$ 只置换单位类。定义
$J_a(h)=\varphi(a)^{-1}\sum_{c\bmod a}^* |S_a(hc)|$，约定 $J_1=1$。再次由 CRT，$J_a$ 对 $a$ 乘法且不超过 $\rho(a)$。若 $p\nmid h$，正交性和 Cauchy 给
$$
 J_p(h)^2\le\frac{p\rho(p)-\rho(p)^2}{p-1}\le\rho(p).
$$
因而对 $1\le h\le\log B$，全部主段绝对值之和至多
$$
 \ll\frac B{\log Y}\prod_{p\le Y}
 \left(1+\frac{J_p(h)}p+O(p^{-2})\right)
 \ll B(\log Y)^{-\lambda}
 \exp\left(3\sum_{p\mid h}1/p\right).
$$
这里省下的是每个三根素数的 $3-\sqrt3$。最后指数因子至多 $O((1+\log\log B)^3)$，由 $p\le h\le\log B$ 及普通 Mertens 界。取 Erdős–Turán 不等式的截断 $\lfloor\log B\rfloor$，逐模乘以 $\rho(d)$ 后求和。常数频率成本 $O(B/\log B)$，其余成本为上述界乘 $O(1+L)$ 并加可忽略尾项。因 $\log Y=\log B/L^2$，即得 (1)。

## X.2 不平衡及临界因子区间的整点稀疏性

对整数 $N\ge3$，令 $A_\theta(N)$ 计所有 $|x|\le N$ 且
$$
 \min(|z|,|z+y^2|)\le N(\log N)^\theta
$$
的整数点，固定 $0\le\theta<\lambda$。对任意 $\epsilon>0$，有
$$
 \boxed{ A_\theta(N)\ll_{\theta,\epsilon}
 N(\log N)^{-(\lambda-\theta)/3+\epsilon}. }\tag{2}
$$
两个符号、相等因子、公因子、零平方和相消均包括。这里没有对另一因子附加上界。

**一次计数规则。** 取 $u=\pm d,\ U\le d<2U,\ d>0$。令 $x$ 走 $[-N,N+1)$ 内 $2N+1$ 个连续整数，要求 $d\mid F(x)$。对任意 $(q,d)=1$，指定 $x=s\bmod q$ 时计数为
$$
 \frac{(2N+1)\rho(d)}{qd}+O(D_d(q)).
 \tag{3}
$$
把原区间写成半开实区间，代入 $x=s+qt$，$t$ 模 $d$ 的根为逆乘 $q$ 后整体平移。剥去整周期恰得 (3)，没有额外的逐根取整损失。

**外部平方检验。** 对 $\ell$ 为 $[P,2P]$ 中素数且 $\ell\nmid d$，令 $I_\ell(x)$ 指示
$u+(x^3-2)/u$ 是模 $\ell$ 平方，含零。记全模平均为 $\mu_\ell$，$f_\ell=I_\ell-\mu_\ell$。对 $\ell\mid d$ 置 $f_\ell=0$。由 Hasse 界，$\mu_\ell=1/2+O(\ell^{-1/2})$ 一致于 $u$；若 $u^2\equiv2$ 则直接用三次单项式的二次特征和为零。精确地，指示函数是 $(1+\chi(w)+{\bf1}_{w=0})/2$，零点至多三。取 $P$ 充分大使 $\mu_\ell\le3/4$。此检验在 $\ell\mid F(x)$ 但 $\ell\nmid d$ 时同样正确。

设素数数目为 $J\asymp P/\log P$。若超过 $J/2$ 个素数整除 $d$，称为例外。由乘法性、$\rho(p^a)\le3$ 和根数均值，
$$
 \sum_{d<2U,\ \ell\mid d}\rho(d)\ll U/\ell,\qquad
 \sum_{\rm exc}\rho(d)\ll U/P.
$$
按 (3) 取 $q=1$，例外上的总候选数
$\ll N/P+E(U)$，其中 $E(U)=U(\log(2U))^{-\delta}$，由 (1) 给出，$U$ 小时调常数。非例外上的真实平方必使 $\sum f_\ell\ge J/8$。
对所有 $d,x$ 展开这一和的平方。对角线用 $|f_\ell|\le1$ 及 (3) 的 $q=1$，总计 $O(J(N+E(U)))$。不同素数的乘积在 $q=\ell\ell'$ 上平均恰为零。任一素数整除 $d$ 时乘积恒零，其余由 (3) 逐类求和，误差至多 $qD_d(q)$。先对固定素数对求和于 $d$，再求和于素数对，故非对角总成本 $O(J^2P^2 E(U))$。除以 $J^2$ 后每个符号的真实平方对数
$$
 \ll N\log P/P+P^2 E(U). \tag{4}
$$
这一步使用了同一整数因子在各模数下的残数，并未假设相互独立。每对还原至多两种 $y$，因子交换至多再乘二。

**求和。** 取 $\theta<\delta<\lambda$。对 $U<N^{1/2}$ 统一取 $P=N^{1/8}$，这些二进段合计 $O(N^{7/8}\log^2 N)$。其余取 $P=(N(\log N)^\delta/U)^{1/3}$。最小 $P$ 仍趋无穷。由最高段向下编号 $j$，(4) 除以 $N$ 至多常数乘
$$
 (\log N)^{-(\delta-\theta)/3}2^{-j/3}(1+\log\log N+j).
$$
求和后让固定的 $\delta$ 足够接近 $\lambda$ 得 (2)。若两个因子都超过阈值，(2) 未计入这些点。

**统一版本（盲复审补强）。** 在结论 (2) 中还允许 $0\le\theta=\theta(N)\le\lambda$，常数只依赖 $\epsilon$。取 $0<\lambda-\delta<\min(\lambda,\epsilon/2)$，大段改用 $P=P_0(N(\log N)^\lambda/U)^{1/3}$，固定 $P_0$ 足够大。于是 (4) 除以 $N$ 后每段至多常数乘
$$
 2^{-j/3}(\log N)^{-(\lambda-\theta)/3}
 (1+\log\log N+j+(\log N)^{\lambda-\delta}).
$$
求和即得。当 $\theta$ 逼近 $\lambda$ 时带固定 $\epsilon$ 的结论本身未必节省。没有改变 IX.5 对矩阶固定的要求。
