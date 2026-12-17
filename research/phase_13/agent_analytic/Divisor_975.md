# 截断除子和的二项渐近与 Erdős 第 975 题的一个下界

## 1. 结果

令 $f(n)=n^3+2,\ \rho(d)=\#\{r\bmod d:f(r)\equiv0\bmod d\}$，并约定 $\rho(1)=1$。沿用 [三次根主项](Cubic_Weyl.md) 式 (10) 的常数 $c_K>0$。对任意实数 $1\le T\le X^{1+2/321}$，有
$$
 D(X,T):=\sum_{1\le n\le X}\sum_{\substack{d\mid f(n)\\1\le d\le T}}1
 =X\sum_{d\le T}\frac{\rho(d)}d+O(X^{1-.00018}).
 \tag{1}
$$
特别地，若 $X\le T\le X^{1+2/321}$，置
$$
 R(t)=\sum_{d\le t}\rho(d),\qquad
 C_K=c_K+\int_1^\infty (R(t)-c_Kt)\frac{dt}{t^2},
$$
则
$$
 D(X,T)= c_K X\log T+C_K X+O(X^{1-.00018}).
 \tag{2}
$$
对正因子数 $\tau$，取 $T_*=X^{1+2/321}$ 有
$$
\begin{aligned}
 \sum_{n\le X}\tau(f(n))
   &= (2+4/321)c_K X\log X+2 C_K X\\
   &\quad +\sum_{1\le n\le X}\#\{u,v>T_*:u,v\in\mathbf N,\ uv=f(n)\}
                 +O(X^{1-.00018}).
\end{aligned}
 \tag{3}
$$
因而
$$
 \liminf_{X\to\infty}\frac{1}{X\log X}
       \sum_{1\le n\le X}\tau(n^3+2)\ \ge\ (2+4/321)c_K .
$$
这里的进展具体体现为把可计算的全部正除子区间右端从 $X$ 推至 $X^{1+2/321}$，仍保留第二项和幂节省。式 (3) 的余下计数非负，它的首项仍待求。整个除子和的渐近、较小因子在 $X^{1+2/321}$ 到约 $X^{3/2}$ 的分布、以及原题的整数平方条件均未由此解决。

## 2. 硬截断和移动端点

由 [三次根主项](Cubic_Weyl.md) 式 (10) 在二倍区间求和，
$R(t)=c_K t+O_\epsilon(t^{2/3+\epsilon})$。当 $d\le X^{.999}$ 时，逐根取整总损失 $O(X^{.999})$。其余按二倍区间 $U<d\le V\le2U$ 求和，用 $X^{.999}\le U\le X^{1+2/321}$，末段可截断。取 $J=\lceil X^{.0002}\rceil$，将每段再等分为 J 段。记其中一段为 $(a,b]$。

对模 d 的根 $r$ 用 $1\le r\le d$ 表示。正整数 $n\le X$ 处于该根类的计数等于
$$
 G_{X/d}(r/d),\qquad G_t(s)=\lfloor t\rfloor+\mathbf1_{0<s\le\{t\}}
                  \quad (0<s\le1).
$$
对每个 s，$G_t(s)$ 随 t 单调不减，故可用 $t=X/b,X/a$ 分别作下界和上界。固定此 t，常数部分精确求和，只需估计余弧 $w=\{t\}\le\min(1,X/U)$。由 [短矩形估计](Strong_Weyl.md) 式 (2) 取第二弧为全圆，得到
$$
 \sum_{a<d\le b}\sum_{r}G_t(r/d)
 =t\sum_{a<d\le b}\rho(d)
 +O_\epsilon\big(U^{1-161/24000+\epsilon}
         +U^{1-.0035}\sqrt{\min(1,X/U)}+U^{2/3+\epsilon}\big).
$$
最后一项仅用于把余弧的 $c_K(b-a)w$ 换成实际根总数乘 w，常数部分从未作此替换。取 $\epsilon=.00001$，括号内一致为 $O(X^{1-.0004})$。验证第二项只须在 $U\ge X$ 时取最大端点，
$$
 \tfrac12+(1+2/321)(\tfrac12-.0035)
                  =.99959345\ldots <.9996 .
$$
每段的上下端点与 $X/d$ 之差至多 $O(X/(UJ))$。合计整个二倍区间，端点代价至多 $O(X/J)$，余弧误差 $O(J X^{1-.0004})$。总计 $O(X^{1-.0002}\log X)$，得 (1)。对 $R(t)$ 作部分求和，余项 $O_\epsilon(X T^{-1/3+\epsilon})$，得 (2)。

每个 $\tau(f(n))$ 精确计正有序因子对 $(u,v)$。对 $u\le T_*$ 或 $v\le T_*$ 作容斥，交集要求 $f(n)\le T_*^2$，故 $n\le T_*^{2/3}$。由 $\tau(l)\ll_\epsilon l^\epsilon$，交集有 $O_\epsilon(X^{(1+2/321)2/3+\epsilon})$ 对。余下即 (3) 的中段计数，无须另行扣平方值。

## 3. 与可查文献的比较范围

* [Erdős 1952 原文第 1 页](https://www.renyi.hu/~p_erdos/1952-08.pdf#page=1) 的式 (1) 是不可约多项式的一般双边数量级界，式 (2) 讨论 $d\le X$ 截断。对本多项式，单用逐根计数和 $R(t)$ 就已能得到 $2c_K$ 这一首项下界，故比较起点应是双计后的 $2c_K$。
* [Ford–Qian 定理 1](https://arxiv.org/pdf/1910.02832#page=2) 计有至少一个因子的 n，要求因子区间左端 $y\le x^{1-\delta}$。它不提供这里全因子对在 $X<d\le X^{1+2/321}$ 的首项。
* [Irving 引理 2.3 及定义](https://arxiv.org/pdf/1412.0024#page=4) 的 $\delta=1/321$ 与本稿端点有关，得到特殊筛选理想对的 $X$ 量级下界。全体除子在 $X<d\le X^{1+2/321}$ 的主项为 $(2/321)c_K X\log X$，需要控制不同的权及整个模数族。不能把该引理单独当成这里的首项。
* [Erdős 问题页讨论](https://www.erdosproblems.com/forum/thread/975?embed=1) 问的是全渐近，另有 [2026 年 7 月的非同行审阅工作记录 §3](https://www.erdosproblemaday.com/report/975) 以 $d=X$ 为分割点，把 $X<d\le\sqrt{f(n)}$ 的有符号误差留下。该页的 R 与这里 $c_K$ 都由 $\sum_{d\le t}\rho(d)/t$ 的极限给出，本证明不依赖它的数值。

本轮按该问题编号、不可约三次多项式的除子和、$n^3+2$ 的大素因子及长模三次根分布等关键词检索，未找到可核实的更大显式首项下界或包含本区间的全模首项定理。以上逐项比较只说明所核几项结果的适用边界，不证明其他工作中没有更强结论，也不声称优先权。
