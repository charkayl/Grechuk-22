# B19 独立复审 X.56、X.57

**签署通过。** 在 X.54 指定的两步路径下，Odd_Mod_Nine.md 的全表及 $x$ 的局部限制成立，Kernel_Sign.md 的素因子筛和两个计数上界成立。未发现符号、3 处约化或密度上的反例。下文以 X.54、X.55 及所用的 IX.12–14 公式为输入，重推新步骤。没有增加搜索。X.57 最高系数的证明正确，但可省略。

## 一、四阶点特化和模 9

设 $D=(n^2-1)/4,\ g(s)=G_n(1,s)$，此节 $g$ 为 IX.13 的整数多项式。$E_1$ 上 $P=(1,\sqrt2)$ 满足 $2P=T=(0,0)$，因而 $nP=\delta P,\ \delta=(-1)^{(n-1)/2}$。用两种次序展开同一除法多项式，
$$
   \delta\,2\sqrt2\,g(1)^4
   =\psi_{2n}(P)=\psi_n(T)(2\sqrt2)^{n^2}.
$$
这里 $\psi_n(T)=\pm1$，$P$ 不被奇数杀死，取绝对值得 $g(1)^4=2^{3(n^2-1)/2}$。指数被 6 整除，故模 9 为 1。不能把 $\delta$ 单独从有符号的等式中删去。

对 $R_n(X)=X([n]P_X)$，不变微分给 $R_n'(1)=nY([n]P)/Y(P)=\delta n$。以 $X=s^{-1/2}$ 放缩，求 $R_n(X)/X$ 对 $s$ 在 1 的导数得到 $(1-\delta n)/2$。IX.13 的平方比右端为 $(s^Dg(1/s)/g(s))^2$，导数为 $2D-4g'(1)/g(1)$。故
$$
       (s g(s)^4)'_{s=1}=g(1)^4\,n(n+\delta)/2 .
$$
这是特征零推导，未除以 $n$，且 $g(1)$ 为 3 进单位，故 $3\mid n$ 时也可约化所得整数等式。

若 $3\nmid m$，则 $s=b/a\in1+3\mathbb Z_3$。由 $x^3=2+a^{n^2+1}s g(s)^4$，只需保留常数项和线性项。右边模 3 为零，故 $3\mid x$，特别模 9 必须为零。逐个奇数剩余类得到

| $n\bmod12$ | 1 | 3 | 5 | 7 | 9 | 11 |
|---|---|---|---|---|---|---|
| $t_n=n(n+\delta)/2\bmod3$ | 1 | 0 | 0 | 0 | 0 | 1 |

* $e=1$ 时模 9 需 $3-t_n(m^2+2)=0$。只剩 $t_n=1\bmod3,\ m^2=1\bmod9$。
* $e=-2$ 时 $s-1=(m^2-4)/2$。若 $3\mid n$，则 $2^{n^2+1}\equiv-2\bmod9,\ t_n\equiv0\bmod3$，此检验自动通过。若 $3\nmid n$，则 $2^{n^2+1}\equiv4\bmod9$，需 $6+2t_n(m^2-4)=0\bmod9$，仍只剩表中首末列和 $m^2=1\bmod9$。

以上把 $t_n$ 只取模 3，因其乘数已被 3 整除。若 $3\mid m$，则 $s\not\equiv1\bmod3$，不能沿用一次展开。该支由 IX.14 补充给 $3\parallel m,\ 3\nmid n,\ e=1$ 和 $3\nmid x$。

对 $p>3,\ p\mid m$，从 $p\mid C_{e,n}$ 约掉 2 后，2 的阶在两种情形分别整除 $n^2-2,\ 2n^2-1$，均为奇数。于是 2 为平方，$p\equiv\pm1\bmod8$，故 $p^2\equiv1\bmod16$。$m$ 奇且 3 的指数至多一，得 $m^2$ 模 16 分别为 1、9。$J$ 奇给 $J^4\equiv1\bmod16$，代入 $x^3=2-e(m^2+e)J^4$ 分别得 $0,8\bmod16$，后一支只取 $e=1$。故首支 $12\mid x$，次支 $2\parallel x,\ 3\nmid x$。

## 二、高斯核相位

本节 $g$ 改指 $E_0:y^2=x^3-x$ 的核多项式，$h=(\ell-1)/4$。非零核点在四次单位群下作用自由，因任何非平凡单位减 1 的范数仅含素数 2。取核的生成元 $P_0$，写代表为 $[u_j]P_0$，$u_j\in(\mathbb Z[i]/(\pi))^\times$。若 $\alpha\not\equiv0\bmod\pi$，有 $\alpha u_j=\zeta_j u_{\sigma(j)}\bmod\pi$。相乘并消去代表得 $\alpha^h=\prod_j\zeta_j\bmod\pi$。因 $x([\zeta_j]P)=\zeta_j^2x(P)$，故 $c(\alpha)=\prod_j\zeta_j^2\in\{\pm1\}$，其符号由 $\alpha^{2h}\bmod\pi$ 唯一确定。

加法斜率是 $(1-i)y/(2x)$，平方给 $x([1+i]P)=(x^2-1)/(2ix)$。二倍横坐标给 $x(2P)/x(P)=(1+1/x^2)^2/(4(1-1/x^2))$。非零奇核点不在二扭上，分母非零。取遍代表得
$$
    g(1)=(2i)^h c(1+i),\qquad
    g(-1)^2=4^h c(2)g(1),\qquad c(2)=(2/\ell)=(-1)^h.
$$
当 $h$ 偶，$2^h=\epsilon_\ell\bmod\ell$ 取值 $\pm1$，而 $(1+i)^{2h}=(2i)^h$。所以 $c(1+i)=(-1)^{h/2}\epsilon_\ell$，消去两个相位得 $g(1)=2^h\epsilon_\ell,\ g(-1)^2=2^{3h}\epsilon_\ell$。若 $\epsilon_\ell=-1$，则 $g(-1)=\pm 2^{3h/2}i$，模 3 一定为 $\pm i$。这个结论不受选择 $\pi$ 或 $\bar\pi$ 的影响。

## 三、模 3 取值、素因子支撑和四次互反

现在限 $3\nmid m$，X.54 已排除奇 $h$。若 $\epsilon_\ell=-1$，则 $\gamma=a^hg(-b/a)\equiv\pm i\bmod3$，因为 $a\equiv b\equiv-1\bmod3$。若 $3\mid m$，则 $-b/a=1\bmod3$，取到的反而是实数 $g(1)\bmod3$，互反矛盾消失。3 在高斯域惰性，符号的剩余域为九元域。

X.55 的模 2 证明只用 $\ell$ 奇。非零核点及其二倍点的横坐标均为 2 进单位。由二倍公式得 $v_2(x^2-1)=1$，所以 $g(T)\equiv(1-T)^h\bmod2$ 对偶 $h$ 同样成立。直接齐次化给出
$$
                \gamma\equiv(a+b)^h=m^{2h}\equiv1\bmod2.
$$
这里是先在多项式环齐次化再约化，$a=2$ 时没有在模 2 下除以 $a$。因此实部奇、虚部偶，选 $\pm1$ 使两部之和为 $1\bmod4$ 即为 primary。若 $e=1$，则 $b$ 偶且 $g$ 的每个系数虚部均偶，常数项 1，得 $\Im\gamma\equiv0\bmod4,\ N\gamma\equiv1\bmod8$。正文的最高系数也可核实，$\iota$ 在 $-x/y$ 上作用为乘 $i$，所以 $[\pi]$ 的线性项为 $\pi$，比较 $R(X)$ 在无穷处两种首项就有 $c_h^2=\pi^2$。

若 $p\mid N\gamma$，则 $p\ge5,\ p\nmid ab$，后者因 $a$ 仅有可能的素因子 2，且 $p\mid b$ 将给 $\gamma\equiv a^h$。由 X.55 两个共轭核各自整除 $G_\ell(T,-1)$，且在特征零上无共同根，故 $g\bar g\mid G_\ell(T,-1)$ 于 $\mathbb Z[T]$。齐次取值即有 $p\mid G_\ell(b,a)$。由 IX.13 的互素分母得 $[\ell]Q=O\bmod p$，进而 $p\mid L$，包含 $p=\ell$。惰性时 $p\ne\ell$，两共轭核将模 $p$ 有公共根，违背良约化下 $\ell$ 扭的单射。故 $p\equiv1\bmod4$，由 X.54 得 $p\equiv1\bmod12$。

代入四阶点给
$$
 V^2=-2e^3((1+w)^3-1)=-3e^3 w(1+w)^2,\qquad w^2=3.
$$
$w\ne0,-1$，$(-3/p)=1$，故 $(w/p)=(e/p)$。在每个范数为 $p$ 的高斯素理想上，
$$
 [-3/\mathfrak p]_4=(-1)^{(p-1)/4} w^{(p-1)/2}
                    =(-1)^{(p-1)/4}(e/p).
$$
若 $e=-2$，则 $(-2/p)=(-1)^{(p-1)/4}$，逐素抵消。若 $e=1$，计重相乘为 $(-1)^{(N\gamma-1)/4}=1$。按 [高斯四次互反律](https://www.brics.dk/RS/03/8/BRICS-RS-03-8.pdf#page=12)，$-3$ 是 primary 且 $(9-1)/4$ 偶，与 primary 化的 $\gamma$ 互换不改变符号。可是在 $\mathbb F_9$ 中，$(\pm\gamma)^2\equiv-1\bmod3$。故所设负号不成立。

## 四、密度和计数的量词

对奇素数，第一组禁用条件是完全分裂于 $\mathbb Q(i)$ 却不完全分裂于 $\mathbb Q(\zeta_8)$。第二组禁用条件是完全分裂于 $\mathbb Q(i)$ 却不完全分裂于 $K=\mathbb Q(i,\sqrt[4]2)$，仅用于 $3\nmid m$。在含 $i$ 的剩余域中，四次式有一个根即全分裂，且四次幂条件自动蕴含 $(2/\ell)=1$。$K$ 是分裂域，实根域用 Eisenstein 得四次，添加 $i$ 得八次。三域只有 2 可能分歧，3 在本计数中不需作分歧素数处理。

核对 [Arango-Piñeros、Keliher、Keyes 的定理 A，第 3 页](https://arxiv.org/pdf/2103.14747#page=3)，在各固定 Galois 扩张取基域 $\mathbb Q$ 和恒等共轭类，对乘积取对数，因素数平方倒数和收敛，完全分裂素数的倒数和为 $[K:\mathbb Q]^{-1}\log\log Z+O(1)$，其中 $K$ 表示相应扩张。差集系数为 $1/2-1/4=1/4$ 和 $1/2-1/8=3/8$，没有把两个相互包含的禁用集合按独立事件相乘。

若 $f(n)$ 标记没有禁用素因子的整数，则 $f(dj)\le f(d)$，从 $\log n=\sum_{j\mid n}\Lambda(j)$ 和 Chebyshev 界得
$$
 \sum_{n\le Z}f(n)\log n
 \ll Z\sum_{d\le Z}f(d)/d
 \le O(Z)\prod_{\substack{p\le Z\\f(p)=1}}(1-p^{-1})^{-1}
 \ll Z(\log Z)^{1-\delta}.
$$
对 $n>\sqrt Z$ 除以半个对数，较小者至多 $\sqrt Z$，即得两界。未额外排除全部偶数也只放宽上界。所得结论按有至少一次符合条件的实现的不同 $n$ 计数。它不控制每个 $n$ 的实现数，也不说明通过筛的 $n$ 能实现。
