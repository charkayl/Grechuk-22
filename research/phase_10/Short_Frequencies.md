# X.17–18　用平方根相位检测整数等式

## X.17 随被测数变化的三角权

对整数 $w\ge1$ 写 $s=\sqrt w,\ R=2s,\ e(t)=\exp(2\pi i t)$。置
$$
 K(w)=\frac1R\sum_{h\in\mathbb Z,\ |h|<R}
            \left(1-\frac{|h|}{R}\right)e(hs).
$$
则逐项有
$$
 0\le K(w)-{\bf1}_{w=\square}\le\frac{4}{w}.
 \tag{11}
$$
这是利用被测量为整数的确定性界。若 $s$ 整，三角和的总权为 $R$。否则令 $j=\lfloor R\rfloor,\ t=R-j$，将三角形的未缩放系数 $(R-|h|)_+$ 在整数 $j,j+1$ 间线性插值。展开几何级数的绝对值平方，得到
$$
 R^2 K(w)=
 \frac{(1-t)\sin^2(\pi j s)+t\sin^2(\pi(j+1)s)}
      {\sin^2(\pi s)} .
$$
取离 $s$ 最近的整数 $m$，令 $b=s-m\ne0$。对 $l=j,j+1$，有
$ls=lm+(w-m^2)+(l-s-m)b$，前两项是整数，$|l-s-m|\le3/2$。故分子至多 $(3\pi|b|/2)^2$，分母至少 $4b^2$。除以 $4w$ 得 (11)，甚至可取 $9\pi^2/64$ 代替 4。没有使用独立性或随机舍入。

## X.18 负底数上有幂级增长的常数项

取 $\delta=1/321$，定义完整的整数对集
$$
 {\cal D}_N=\{(n,d):N<n\le2N,\quad N^{1+\delta}<d\le N^{1+2\delta},
                  \quad d\mid n^3+2\}.
$$
这里 $N$ 是充分大的正整数，$d>0$。写
$$
 x=-n,\qquad u=-d,\qquad v=(n^3+2)/d,\qquad w=v-d.
$$
则有 $\gg N$ 个不同的 $n$ 出现在此集内，且
$$
 \tfrac12N^{2-2\delta}\le w\le 9N^{2-\delta}.
$$
在这个范围，$w>0,\ v>d>2n$。每一对都给 X.6 的不同分量的互近边，不预设该边有整数提升。

**因子下界的文献输入。** 用 [Irving，Acta Arith. 171 (2015)，§2，式 (2)–(3) 和引理 2.3](https://www.impan.pl/shop/en/publication/transaction/download/product/91014#page=4) 对 Heath-Brown 筛和的结论。取 $\alpha=n+\sqrt[3]2,\ N<n\le2N$。该文非负权 $W(\alpha)$ 计 $KL\mid(\alpha)$，其中 $K$ 是范数介于 $N^{3\delta},N^{4\delta}$ 的一次素理想，$KL$ 的范数落在本节的 $d$ 区间，$N(L)$ 通过论文规定的粗糙度筛。该文 $S\le\sum W$，且 $S\ge(9.2\cdot10^{-8}+o(1))N$。直接用该文第 71 页引理后的上界 $W(\alpha)\le\min(\Omega_\delta,\lfloor1/\delta\rfloor)2^{\Omega_\delta}$。其中 $\Omega_\delta$ 是 $(\alpha)$ 中范数至少 $N^\delta$ 的素理想的总重数，至多 $\log(8N^3+2)/(\delta\log N)=O_\delta(1)$。因此至少常数乘 $N$ 个不同的 $n$ 有所需的理想因子。范数乘法即给 $d\mid n^3+2$。只引用最大素因子结论不足以完成这一步。两边因子大小界由定义直接得到。

**频率恒等式和误差。** 记 $C_N^-=\sum_{{\cal D}_N}{\bf1}_{w=\square}$，按各自 $w$ 取 $s,R$ 如 X.17。写
$$
 P_N=\sum_{{\cal D}_N}\frac1R,\qquad
 V_N=2\Re\sum_{1\le h\le 6N^{1-\delta/2}}
            \ \sum_{{\cal D}_N}\frac{(R-h)_+}{R^2}e(hs).
$$
对任何固定 $\epsilon>0$，
$$
 P_N\gg N^{1/642},\qquad
 0\le P_N+V_N-C_N^-\ll_\epsilon N^{-1+2/321+\epsilon}.
 \tag{12}
$$
前式用不同 $n$ 的下界。后式由 (11) 求和，因 $|{\cal D}_N|\ll_\epsilon N^{1+\epsilon}$ 来自普通除数界。取小的固定 $\epsilon$，右端趋零。因 $w$ 为整数，整平方时必有 $z=d$ 或 $-v$ 及 $y=\pm\sqrt w$。反向由 $x=-n$ 和唯一负因子恢复 $d$，故无序因子中负成员为 $-d$ 且 $(n,d)\in{\cal D}_N$ 的整点数恰为 $4C_N^-$。

**所需的单边估计。** 若有无界的 $N$ 满足 $V_N\ge -P_N+1/2$，就有无穷多整点。若无界的 $N$ 满足 $V_N\ge-(1-c)P_N$，某个固定 $c>0$，则沿它们已有 $C_N^-\gg_c N^{1/642}$。若原方程整点有限，则反而必须对每个足够大的 $N$ 都有
$$
 -P_N\le V_N\le -P_N+O_\epsilon(N^{-1+2/321+\epsilon}).
$$
上面的 $1/2$ 判据对充分大 $N$ 与这一盒有解等价。到此未得该单边估计。特别地，核的非负性仅给 $V_N\ge-P_N$，与无解精确相容。与 X.3 的区别在于换了底数符号、使用超出一次尺度的因子区间，最高频率小于 $N$，而且全体非平方的核泄漏总量趋零。未知项是同一批真实因子上的振荡和。不能将常数项的正下界登记为整点下界。
