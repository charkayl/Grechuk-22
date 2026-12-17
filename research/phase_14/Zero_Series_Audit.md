# 齐次水平的有序奇异级数

令 $F(x,y,z)=x^3+z^2+y^2z$，$e_q(t)=\exp(2\pi i t/q)$，并采用

$$
B(q)=q^{-3}\sum_{a\bmod q}^{*}
          \sum_{x,y,z\bmod q} e_q(aF(x,y,z)),\qquad B(1)=1 .
$$

星号表示遍历可逆剩余类。以下推导直接从该归一化出发，所有对数均为自然对数。

**结论。** 设 $\mathcal D=\{2,5,6,8,9,12\}$。对每个素数 $p$ 都有

$$
\boxed{\displaystyle
B(p^k)=
\begin{cases}
(1-p^{-1})p^{-j-1},& k=12j+d,\quad j\ge0,\quad d\in\mathcal D,\\
0,&\text{其他 } k\ge1 .
\end{cases}}\tag{1}
$$

特别地，$p=2,3$ 不需要另乘修正因子。按整数模数从小至大截断，得到

$$
\boxed{\displaystyle
\sum_{q\le Q}B(q)=c(\log Q)^6+O((1+\log Q)^5),\quad
c=\frac1{37\,324\,800}\prod_p(1-p^{-1})^6(1+6p^{-1})>0.}\tag{2}
$$

数值界为 $1.08091\cdot10^{-10}<c<1.08094\cdot10^{-10}$。这是齐次水平 $F=0$ 的级数结论。原方程 $F=2$ 的加性扭曲、实积分与整点计数都没有并入 (2)。

## 1. 乘法性与局部密度的归一化

若 $(q_1,q_2)=1$，将 $e_{q_1q_2}(aF)$ 按 CRT 拆为两项，其频率分别乘以 $q_2^{-1}\bmod q_1$ 和 $q_1^{-1}\bmod q_2$。乘以单位置换可逆频率，三个变量也逐一分解，故 $B(q_1q_2)=B(q_1)B(q_2)$。

令 $N_p(k)$ 为 $F=0\bmod p^k$ 的三元组数，$N_p(0)=1$。将全部频率按加性特征的精确导子分组，或直接用 Ramanujan 和，得

$$
B(p^k)=p^{-2k}N_p(k)-p^{-2(k-1)}N_p(k-1),\qquad
p^{-2k}N_p(k)=1+\sum_{\ell=1}^{k} B(p^\ell).\tag{3}
$$

这也提供了与指数和推导独立的小模数验算方法。

对 $p\nmid a$ 定义

$$
S_d(k,a)=p^{-k}\sum_{t\bmod p^k} e_{p^k}(a t^d)
\quad(k\ge1),\qquad S_d(k,a)=1\quad(k\le0).
$$

下文的 $\mathbb E_a$ 是模 $p^k$ 的单位均值。若归一化三变量和为 $C_k(a)$，则 $B(p^k)=\varphi(p^k)\mathbb E_a C_k(a)$。这里的 $\varphi(p^k)$ 不能省略。

## 2. 奇素数 $p>3$

配方 $z^2+y^2z=(z+y^2/2)^2-y^4/4$ 给出

$$
C_k(a)=S_3(k,a)S_2(k,a)S_4(k,-a/4).
$$

当 $p\nmid d,\ k\ge2$，单位 $t$ 对和的贡献为零。事实上用 $t+p^{k-1}b$ 平移，模 $p^k$ 的相位只增加 $ad t^{d-1}p^{k-1}b$，平均 $b\bmod p$ 即消失。只剩 $p\mid t$ 的项，故

$$
S_d(k,a)=p^{-1}S_d(k-d,a).
$$

设 $G_d(a)=\sum_{t\bmod p} e_p(a t^d)$，则

$$
S_d(k,a)=p^{-\lceil k/d\rceil}
\begin{cases}
G_d(a),& k\equiv1\pmod d,\\
1,&\text{其他情形}.
\end{cases}\tag{4}
$$

对有限域乘性特征令 $\tau(\chi)=\sum_{u\ne0}\chi(u)e_p(u)$。按 $d$ 次幂的原像数求和，平凡特征项与 $t=0$ 抵消，故

$$
G_d(a)=\sum_{\substack{\chi^d=1\\\chi\ne1}}
\overline{\chi}(a)\tau(\chi).
$$

对 $a$ 平均只保留总乘积为平凡特征的项。具体有以下三种情形。

1. $k\equiv1\bmod3$ 时必须选一个非平凡三次特征，或该和为空。其他因子的特征阶整除 4，不能抵消它，因此总平均为零。
2. $k\not\equiv1\bmod3$ 且 $k$ 偶时没有任何 $G_d$ 因子，特征部分均值为 1。
3. $k\not\equiv1\bmod3$ 且 $k$ 奇时，$G_2$ 贡献二次特征 $\chi$。若 $k\equiv3\bmod4$，无 $G_4$ 抵消它，均值为零。若 $k\equiv1\bmod4$，$G_4(-a/4)$ 中恰有一个二次特征项可抵消。保留值为

$$
\chi(-1/4)\tau(\chi)^2=\chi(-1)\chi(-1)p=p.
$$

最后一步也可直接令第二个求和变量为第一个的 $t$ 倍，得到 $\tau(\chi)^2=\sum_{t\ne0}\chi(t)\sum_{u\ne0} e_p((1+t)u)=p\chi(-1)$。

因此只有 $k\bmod12$ 落在 $\mathcal D$ 中才有贡献，其中 12 代表 0 类。对这些 $k$，

$$
B(p^k)=(1-p^{-1})p^{E(k)},\qquad
E(k)=k-\lceil k/3\rceil-\lceil k/2\rceil-\lceil k/4\rceil
+\mathbf1_{k\equiv1\bmod4}.
$$

| $k$ | $\lceil k/3\rceil$ | $\lceil k/2\rceil$ | $\lceil k/4\rceil$ | 特征贡献的 $p$ 指数 | $E(k)$ |
|---:|---:|---:|---:|---:|---:|
| 2 | 1 | 1 | 1 | 0 | −1 |
| 5 | 2 | 3 | 2 | 1 | −1 |
| 6 | 2 | 3 | 2 | 0 | −1 |
| 8 | 3 | 4 | 2 | 0 | −1 |
| 9 | 3 | 5 | 3 | 1 | −1 |
| 12 | 4 | 6 | 3 | 0 | −1 |

每加 12，指数增加 $12-4-6-3=-1$，这证明了 (1) 的好素数部分。

## 3. 素数 3

配方和 $d=2,4$ 的 (4) 仍成立。对三次项，当 $k\ge3$ 时以 $t+3^{k-2}b$ 平移单位 $t$。线性项为 $3^{k-1}t^2b$，高次项含有 $3^{2k-3}$ 和 $3^{3k-6}$，均被 $3^k$ 整除。平均 $b\bmod3$ 消去单位项，故 $S_3(k,a)=3^{-1}S_3(k-3,a)$。起始值为

$$
S_3(1,a)=0,\qquad
S_3(2,a)=\frac13(1+e_9(a)+e_9(-a)).
$$

后者由立方模 9 的三种值 $0,1,-1$ 各出现三次得到。因此 $k\equiv1\bmod3$ 仍无贡献，$k\equiv0\bmod3$ 的三次项是 $3^{-k/3}$。若 $k\equiv2\bmod3$，三次项为

$$
3^{-\lceil k/3\rceil}(1+e_9(a)+e_9(-a)).
$$

两个剩余因子在抽出 3 幂后至多依赖 $a\bmod3$。固定一个单位类模 3，对其三个模 9 提升平均，括号内的两个非平凡项都为零。故在乘积平均中括号精确替换为 1。第 2 节的二次、四次项计算原样成立。

## 4. 素数 2

此处不能直接在全部 $y$ 上配方。三次项按 (4) 给出 $S_3(k,a)=0$ 若 $k\equiv1\bmod3$，其余为 $2^{-\lceil k/3\rceil}$，因为奇数 $a$ 时 $G_3(a)=0$。特别地 $k=1$ 已解决。

对 $k\ge2$ 记

$$
V_k(a)=2^{-2k}\sum_{y,z\bmod 2^k} e_{2^k}\big(a(z^2+y^2z)\big).
$$

若 $y$ 奇，平移 $z\mapsto z+2^{k-1}$ 使相位变号，故和为零。若 $y=2t$，则 $z^2+y^2z=(z+2t^2)^2-4t^4$。$t$ 遍历模 $2^{k-1}$，足以平均模 $2^{k-2}$ 的四次项，故有精确分解

$$
V_k(a)=\tfrac12 S_2(k,a)S_4(k-2,-a).\tag{5}
$$

二次项在 $k\ge4$ 时用 $2^{k-2}$ 平移消掉奇数项，四次项在 $l\ge5$ 时用 $2^{l-3}$ 平移消掉奇数项。后一公式中高次项的 2 进赋值至少分别为 $2l-5,\ 3l-7,\ 4l-12$，均不小于 $l$。因而递推分别为

$$
S_2(k,a)=\tfrac12 S_2(k-2,a),\qquad
S_4(l,a)=\tfrac12 S_4(l-4,a).
$$

由模 4、8 的二次和及奇数四次幂模 16 为 1，得

$$
\begin{aligned}
S_2(2,a)&=(1+i^a)/2,\qquad S_2(3,a)=e_8(a)/2,\\
S_4(0,a)&=1,\qquad S_4(1,a)=0,\\
S_4(l,a)&=(1+e_{2^l}(a))/2\quad(2\le l\le4).
\end{aligned}
$$

代回 (5) 并对奇数 $a$ 平均如下。

| $k$ | $S_2(k,a)$ | $S_4(k-2,-a)$ | $\mathbb E_a V_k(a)$ |
|---|---|---|---|
| $2$ | $(1+i^a)/2$ | $1$ | $1/4$ |
| $4m,\ m\ge1$ | $2^{-2m}(1+i^a)$ | $2^{-m}(1+i^{-a})$ | $2^{-3m}$ |
| $4m+1,\ m\ge1$ | $2^{-2m}e_8(a)$ | $2^{-m}(1+e_8(-a))$ | $2^{-3m-1}$ |
| $4m+2,\ m\ge1$ | $2^{-2m-1}(1+i^a)$ | $2^{-m}(1+e_{16}(-a))$ | $2^{-3m-2}$ |
| $4m+3,\ m\ge0$ | 任意 | $0$ | $0$ |

其中 $4m$ 行用 $(1+i^a)(1+i^{-a})=2$。$4m+2$ 行的交叉项为 $e_{16}(3a)$，均值为零。故非零时 $\mathbb E_a V_k(a)=2^{-\lceil k/2\rceil-\lceil k/4\rceil+\mathbf1_{k\equiv1\bmod4}}$。再乘三次项和 $\varphi(2^k)$，正好是 (1)。

## 5. Euler 因子与按模数大小求和

从 (1)、(3) 直接得到

$$
\lim_{k\to\infty}p^{-2k}N_p(k)=1+\frac6p .
$$

这只确定每个素数的局部因子。为了处理 $q\le Q$，必须保留六个首阶项各自的模数成本。置 $r=p^{-1}, t=p^{-s}$。局部 Dirichlet 级数为

$$
\mathcal B_p(t)=1+\frac{(1-r)r\sum_{d\in\mathcal D}t^d}{1-rt^{12}}.
$$

对 $\Re s>0$ 绝对收敛，乘法性给

$$
\sum_{q\ge1}\frac{B(q)}{q^s}
=H(s)\prod_{d\in\mathcal D}\zeta(1+ds),\qquad
H(s)=\prod_p H_p(p^{-s}),
$$

$$
H_p(t)=
\left[1-rt^{12}+(1-r)r\sum_{d\in\mathcal D}t^d\right]
\prod_{d\in\mathcal D\setminus\{12\}}(1-rt^d).
$$

每个 $H_p(t)$ 的常数项为 1，关于 $r$ 的一次项完全抵消，次数至多 $\sum d=42$。其余各系数一致为 $O(p^{-2})$。令 $h(n)$ 为对应的乘性系数，任取 $0<\theta<1/42$，有

$$
\sum_n |h(n)|n^\theta
\le\prod_p(1+O(p^{-2+42\theta}))<\infty .
$$

取 $s=0$ 即得

$$
H(0)=\sum_n h(n)=\prod_p (1-p^{-1})^6(1+6/p)>0.
$$

为避免依赖 Tauber 定理，直接做卷积。对固定正整数 $d_1,\ldots,d_j$，令

$$
A_j(X)=\sum_{m_1^{d_1}\cdots m_j^{d_j}\le X}(m_1\cdots m_j)^{-1}.
$$

对 $X\ge1$ 归纳得

$$
A_j(X)=\frac{(\log X)^j}{j!\prod_{i\le j}d_i}
+O\big((1+\log X)^{j-1}\big).
$$

当 $j=1$ 为调和和估计。归纳步先固定 $m_j$，使用 $A_{j-1}(X/m_j^{d_j})$。对非负递减的主项被加函数作积分比较，

$$
\sum_{m\le X^{1/d_j}}\frac{(\log X-d_j\log m)^{j-1}}m
=\frac{(\log X)^j}{j d_j}+O((1+\log X)^{j-1}).
$$

上一层的误差乘 $1/m$ 求和后也为 $O((1+\log X)^{j-1})$。以六个 $d\in\mathcal D$ 应用此式，按系数卷积有

$$
\sum_{q\le Q}B(q)=\sum_{n\le Q}h(n)A_6(Q/n)
=\frac{\sum_{n\le Q}h(n)(\log(Q/n))^6}{6!\prod_{d\in\mathcal D} d}
+O((1+\log Q)^5).
$$

因为 $\sum|h(n)|\log n<\infty$，把分子中的六次幂替换为 $(\log Q)^6$ 至多损失 $O((1+\log Q)^5)$。再把 $h$ 的和延伸到无穷，损失 $O(Q^{-\theta}(\log Q)^6)$。由

$$
6!\prod_{d\in\mathcal D}d
=720\cdot(2\cdot5\cdot6\cdot8\cdot9\cdot12)
=37\,324\,800
$$

得到 (2)。例如把素数直接截断至 $p\le Q$ 后乘局部密度会允许总模数远超 $Q$，不能用它代替上述卷积。

## 6. 独立整数复核与数值区间

令 $f(t)=\log(1+6t)+6\log(1-t)$，则

$$
f'(t)=-\frac{42t}{(1+6t)(1-t)},\qquad
-21t^2\le f(t)\le0\quad(0\le t\le1/2).
$$

所以素数 $p>B$ 的乘积尾在 $[1-21/B,1]$ 内。以下 Python 标准库片段以整数向下和向上取整包住前 $B=10^6$ 的乘积。另按 (3) 用立方剩余类的原像数直接计算小模数的 $N_p(k)$，不经过指数和递推。

~~~python
from math import prod

ds = (2, 5, 6, 8, 9, 12)
B = 10**6
flags = bytearray([1]) * (B+1)
scale = 10**25
lo = hi = scale
for p in range(2, B+1):
    if not flags[p]:
        continue
    if p*p <= B:
        flags[p*p::p] = bytes(1 + (B-p*p)//p)
    a, b = (p+6)*(p-1)**6, p**7
    lo = lo*a//b
    hi = (hi*a+b-1)//b
den = 720 * prod(ds)
assert lo*(B-21)*10**15 > 108091*B*scale*den
assert hi*10**15 < 108094*scale*den
print(lo, hi, den)

for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
    m = prev = 1
    k = 0
    while m*p <= 2048:
        k += 1
        m *= p
        cnt = [0]*m
        for x in range(m):
            cnt[(-x**3) % m] += 1
        nz = sum(cnt[z*(z+y*y) % m] for y in range(m) for z in range(m))
        j, d0 = divmod(k-1, 12)
        target = (p-1)*p**(2*k-2-j) if d0+1 in ds else 0
        assert nz-p*p*prev == target, (p, k)
        prev = nz
~~~

得到的两个整数端点为 $40345833000115845189185$ 和 $40345833000115845267674$，分母缩放为 $10^{25}$。小模数计数包括 $N_2(11)=9\,437\,184,\ N_3(6)=885\,735$。有限计算用于检查归一化和常数，所有素数幂的结论由前四节证明。
