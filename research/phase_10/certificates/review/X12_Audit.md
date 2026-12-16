# Phase X 独立审稿第二包 · X.1–X.2

审稿对象为 [Square_Value_Distribution.md](../../Square_Value_Distribution.md) 及所给的全体整点条件推论。

**结论。** X.1 的未归一化差异界及 X.2 的小因子整点上界通过本轮审稿。Mordell 曲线均值蕴含的全体整点上界也成立。相关点数前提所需的是对整个参数族使用一个统一常数。下面的六次幂平均验证从该前提到 $H(Y)\ll Y$ 的蕴含。

## X.1 · 加权根误差

取 $F(x)=x^3-2,\ \lambda=(3-\sqrt3)/6$。量词为每个固定 $0<\delta<\lambda$，有只依赖 $\delta$ 和 $F$ 的常数，对所有 $B\ge3$ 及所有整数 $q\ge1$ 有
$$
 \sum_{\substack{d\le B\\(d,q)=1}}D_d(q)\ll_\delta B(\log B)^{-\delta}.
$$
一次求和中 $q$ 固定，但 $D_d(q)$ 可对每个 $d$ 选不同弧。分母记号及误差均只在 $(d,q)=1$ 下使用。对模 1 取唯一类也在计数范围内。

- 根数的素幂界及乘法性成立。对 $p>3$，根处导数是单位。对 $p=2,3$，模 $p^2$ 没有根。数域 Mertens 给 $\sum_{p\le t}\rho(p)/p=\log\log t+O(1)$。可独立由 $\mathbb Q(\zeta_3)$ 的素理想 Mertens 加有理素数 Mertens 得出 $p\equiv2\bmod3$ 的倒数和 $\tfrac12\log\log t+O(1)$。这些素数恰有一根，$p\equiv1\bmod3$ 的素数则有零或三根，故三根素数的倒数和为 $\tfrac16\log\log t+O(1)$。[Garcia–Lee，Theorem 1](https://arxiv.org/pdf/2007.10313#page=2)。
- Shiu 的一致性是实质条件，已核对 Pollack Theorem A。其区间长度和上端 $V$ 需满足 $V^\beta<y\le V$，模数 $a<y^{1-\alpha}$，且剩余类既约，$\alpha,\beta\in(0,1/2)$。常数及适用起点只依赖 $\alpha,\beta$ 和控制 $f(p^j)\le A_1^j,\ f(n)\le A_2(\epsilon)n^\epsilon$ 的共同 $A_1,A_2$。对所有 $Y$，可用 $A_1=3$ 和 $\prod_{p^\epsilon<3}(3/p^\epsilon)$ 作 $A_2(\epsilon)$。因为 $f_Y(n)\le3^{\omega(n)}$，这两个界都与 $Y$ 无关。取 $V=y=B/a$, $\alpha=\beta=1/4$，$a\le B^{1/10}$ 明显满足模数条件，且 $V\ge B^{9/10}$ 均越过同一适用起点。上式保留 $\phi(a)$ 分母。用根数的素数倒数和处理 $Y<p\le V$，得每个单位类的统一界 $O(B/(a\phi(a)\log Y))$。另对 $f=\rho,\ a=1$ 直接得到 $\sum_{d\le B}\rho(d)\ll B$。[Pollack，Theorem A](https://www.pollack-math.net/brunmultiplicative4.pdf#page=1)。
- 尾项中 $a$ 含 $p\le Y$ 的完整幂，$a^\sigma B^{-\sigma/10}\ge1$ 在坏事件成立，$\sigma=1/\log Y$。用 $d\le B$ 加入 $B/d$，Euler 积较普通 $\rho(d)/d$ 多出的一次项为 $O(\sum_{p\le Y}\log p/(p\log Y))=O(1)$。高次项一致为 $O(p^{-2})$，因为 $p^\sigma\le \mathrm e$ 且 $p\ge5$ 时格比至多 $\mathrm e/5$，2、3 没有高次项。这给 $O(Be^{-L^2/10}\log B)$ 的尾权，$L=\log\log B$。
- CRT 的恒等式实际为 $S_{ab}(h\bar q)=S_a(h\overline{qb})S_b(h\overline{qa})$，两个逆各在对应模数中取。原来的 $b$ 既约类可固定后放宽 $(b,q)=1$，因为已绝对取值，且剩下的 $a$ 项只用 $(a,q)=1$。$b\mapsto(qb)^{-1}\bmod a$ 置换全部既约类，因此总和的精确权是 $J_a(h)=\phi(a)^{-1}\sum_{c\bmod a}^{*}|S_a(hc)|$。CRT 对独立单位类的均匀平均给 $J_a(h)$ 乘法性。
- 对 $p\nmid h$，全类二阶和为 $p\rho(p)$，扣掉零频 $\rho(p)^2$，再除以 $p-1$ 即为 (55) 的二阶上界。$p\mid h$ 只需 $J_p(h)\le\rho(p)$。删掉 $a\le B^{1/10}$ 后的主项非负，故可向小素数的可乘 Euler 积放宽。在三根且 $p\nmid h$ 的素数节约 $3-\sqrt3$，坏素数恢复代价最多 $3\sum_{p\mid h}1/p$。对 $h\le\log B$ 指数因子为 $O((1+L)^3)$。用 Erdős–Turán 的未归一化形式
$$
 D_d(q)\ll \frac{\rho(d)}{H+1}+\sum_{1\le h\le H}\frac{|S_d(h\bar q)|}{h},\qquad H=\lfloor\log B\rfloor ,
$$
再对 $d$ 求和，频率总成本至多 $O(B(\log B)^{-\lambda}(1+L)^{2\lambda+4})$ 加前述尾项和 $O(B/\log B)$。这支撑每个固定 $\delta<\lambda$ 和所述 $q$ 一致性。正文第 64 行的「逐模乘以 $\rho(d)$」指从归一化差异形式换算。若直接用上式则不需要再乘一次。

## X.2 · 外部平方筛与 dyadic 求和

固定 $0\le\theta<\lambda,\ \epsilon>0$，对 $N\ge2$ 按 $|x|\le N$ 数有序整数点，要求至少一个因子的绝对值 $\le N(\log N)^\theta$。结论为 $A_\theta(N)\ll_{\theta,\epsilon}N(\log N)^{-(\lambda-\theta)/3+\epsilon}$。因 $F(x)\ne0$，两因子均非零。真解可取某个合格的有符号因子 $u=\pm d$ 参加计数，其余 $v=F(x)/u$ 已决定，有序方向和 $y$ 符号只引入固定倍数。$u+v=0$ 和相消解都在范围内。

- **指定剩余类。** 对实 $N$ 把 $2N+1$ 换成 $M=2\lfloor N\rfloor+1$。将原区间写成半开区间，再置 $x=s+qt$，$t/d$ 的区间长度为 $M/(qd)$，根集为逆乘 $q$ 的根集再整体平移 $-\bar q s/d$。剥去整数周期后的圆弧有同一个 $D_d(q)$ 上界。即使弧端落在根上，也由半开约定精确处理。没有逐根取整损失。
- **一次平方检验。** 若 $\ell\nmid d$，模 $\ell$ 的候选因子和是 $w=(x^3+u^2-2)/u$。取 $I_\ell=(1+\chi_\ell(w)+1_{w=0})/2$。在 $u^2-2\not\equiv0\bmod\ell,\ \ell>3$ 时，$Y^2=w$ 经单位缩放变成光滑 Mordell 曲线，Hasse 给特征和 $O(\sqrt\ell)$。若 $u^2\equiv2\bmod\ell$，则 $\chi_\ell(w)=\chi_\ell(u^{-1})\chi_\ell(x)$，和为零。三次式至多三个零，故 $\mu_\ell\le3/4$ 对所有 $u$ 和充分大 $\ell$ 一致成立。定义中心化 $f_{\ell,d}=I_\ell-\mu_\ell$；当 $\ell\mid d$ 定为零函数。每个 $d$ 都单独中心化，且允许 $f$ 依赖 $d$ 和 $u$ 的符号。若一个 $d$ 最多被 $J/2$ 个筛素数整除，实际平方必使 $\sum_\ell f_{\ell,d}\ge J/8$。真平方为零时同样满足。[Hasse 定理](https://math.mit.edu/classes/18.783/2019/LectureNotes8.pdf)。
- **例外模数。** 对单个 $\ell$，按 $v_\ell(d)$ 求和并用 $\rho(\ell^a)\le3$、$\sum_{b\le V}\rho(b)\ll V$，得 $\sum_{d<2U,\ \ell\mid d}\rho(d)\ll U/\ell$。例外指超过 $J/2$ 个筛素数整除 $d$，其 $\sum\rho(d)\ll U/P$。在 $U\le d<2U$ 用 $d^{-1}\le U^{-1}$ 和 q=1 的计数式，得到例外中至多 $O(N/P+E(U))$ 个候选。这里 $E(U)=U(\log(2U))^{-\delta}$，允许用 (1) 在上端 $2U$ 并放宽至全部模数。
- **对角与非对角。** 展开 $\sum_{d}\sum_x(\sum_\ell f_{\ell,d})^2$，内层只数 $|x|\le N,\ d\mid F(x)$。对角项小于等于 $J$ 倍全部候选数，故为 $O(J(N+E(U)))$。对 $\ell\ne\ell'$ ，令 $q=\ell\ell'$。若 $(d,q)>1$ 一项恒零。$(d,q)=1$ 时，按 $x\bmod q$ 逐类用计数式，主项的系数 $\sum_{s\bmod q} f_{\ell,d}(s) f_{\ell',d}(s)$ 为零，因为 CRT 给两个单独的零和。每类误差以 $D_d(q)$ 控制，且 $|f_{\ell,d}f_{\ell',d}|\le1$，所以对每个固定 $q$ 在 $d$ 上的误差为 $O(qE(U))$。先求这个 $d$-和，再求不超过 $J^2$ 个固定素数对，得到 $O(J^2P^2E(U))$。最后除以 $(J/8)^2$，加上例外。由 $J\asymp P/\log P$，结论正是 $O(N\log P/P+P^2E(U))$。
- **求和。** $U<N^{1/2}$ 统一取 $P=N^{1/8}$，总上界为 $O(N^{7/8}\log^2N)$。大段 $\log(2U)\asymp\log N$。选 $P^3=N(\log N)^\delta/U$，固定 $\theta<\delta<\lambda$，确保最小 $P\to\infty$，并使 $P^2E(U)\ll N/P$。最高二进左端 $U_{\max}\asymp N(\log N)^\theta$，第 $j$ 段 $U=2^{-j}U_{\max}$ 贡献至多
$$
 O_{\theta,\delta}\!\left(N(\log N)^{-(\delta-\theta)/3}2^{-j/3}(1+\log\log N+j)\right).
$$
几何衰减使求和只留下 $O(1+\log\log N)$ 因子。选固定 $\lambda-\delta<\min(\lambda-\theta,3\epsilon/2)$，再把 $\log\log N$ 吸入剩余 $\epsilon$ 即得。无须把 $O(\log N)$ 个大段的上界取同一最大值。

## 全体整点的条件推论

令 $A(N)$ 为限制 $|x|\le N$ 的全体整数点数，$K_y=16(y^4+8)$，$H(Y)=\sum_{|y|\le Y}\#E_y(\mathbb Z)$，$E_y:W^2=T^3+K_y$。对固定 $y$，曲面点至 $(T,W)=(-4x,4(2z+y^2))$ 的映射单射。其恒等式为 $(2z+y^2)^2=y^4+8-4x^3$。若 $\min(|u|,|v|)>D=N(\log N)^\theta$，由 $|uv|=|x^3-2|\le N^3+2$，两因子各绝对值 $\le (N^3+2)/D$。于是
$$
 0\le y^2=u+v\le |u|+|v|\ll N^2(\log N)^{-\theta}.
$$
不依赖两因子的符号。若 $H(Y)\ll Y$，就有
$$
 A(N)\le A_\theta(N)+H\!\left(CN(\log N)^{-\theta/2}\right)
 \ll_{\theta,\epsilon} N(\log N)^{-(\lambda-\theta)/3+\epsilon}
       +N(\log N)^{-\theta/2}.
$$
取固定 $\theta=2\lambda/5$ 平衡两个指数，得到 $A(N)\ll_\epsilon N(\log N)^{-\lambda/5+\epsilon}$。

**六次幂展开。** 足够的假设是对所有 $y$ 有一个共同常数 $C$ 使
$$
 \#E_y(\mathbb Z)\le C\,\exp\big(\#\{p\ge5:p^6\mid K_y\}\big).
$$
若原假设写作 $6\mid v_p(K_y)$ 且 $v_p(K_y)>0$，原计数的集合更小，仍推出上面的足够形式。若对指数允许一个固定乘数 $c>0$，同一证明把 $\mathrm e-1$ 换成 $\mathrm e^c-1$。因为 $p\ge5$ 时 $p\nmid16$，有精确展开
$$
 \exp\big(\#\{p\ge5:p^6\mid K_y\}\big)
 =\sum_{\substack{d\ {\rm squarefree},\ (d,6)=1\\ d^6\mid y^4+8}}
      (\mathrm e-1)^{\omega(d)}.
$$
对 $|y|\le Y$，所有此类 $d$ 满足 $d\le(Y^4+8)^{1/6}\ll Y^{2/3}$。模 $p^6$ 的根数至多 4，由 $p\ge5$ 时模 $p$ 根皆非零、$4y^3$ 为单位。CRT 给模 $d^6$ 的根数至多 $4^{\omega(d)}$。记 $C_0=4(\mathrm e-1)$，则
$$
 H(Y)\ll Y\sum_{d\ge1}\frac{C_0^{\omega(d)}}{d^6}
   +\sum_{d\ll Y^{2/3}} C_0^{\omega(d)}\ll Y+Y^{5/6}.
$$
第一项 Euler 积收敛。第二项用固定 $C_0^{\omega(d)}\ll_{C_0}d^{1/4}$，逐个吸收有限小素数。特别地，$d^6$ 可远大于 $Y$；逐类的 $+1$ 项已在上述较小的无权和中显式控制。

本轮没有核验 Mordell 点数前提本身，也没有移用按全部第六次幂自由参数排序的 Mordell 平均结论到四次子族。X.2 的无条件范围只覆盖有一个合格小因子的点。
