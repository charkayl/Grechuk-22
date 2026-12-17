# 不预设辅助模数分解的平方筛

设 $n=-x,\ f=n^3+2$。以下按绝对值允许 n 两种符号。主结论是一个**上界**。

## 1. 结论及作用范围

对 $X\le|n|\le 2X$，原式整数解中满足
$$
          \min(|z|,|z+y^2|)\le X^{1+10^{-7}}                     \tag{1}
$$
的三元组数为 $O(X^{1-10^{-8}})$。不限制其它素因子、理想类代表或同余条件。因此在同一壳层，$|y|\ge X^{1-10^{-8}}$ 的三元组也有这个上界。

事实上 $z(z+y^2)=f\ne0$，取较小因子的绝对值 $u>0,\ v=f/u$，则
$$
                   y^2=\pm(v-u).                               \tag{2}
$$
每个 $n,u$ 至多恢复常数个三元组。又 $y^2\le2|f|/u$，所以第二条由第一条推出。这只削减了 y 很大的区域。自然高度的主体 $n\asymp T^4,\ |y|\asymp T^3,\ u\asymp T^6$ 远在 (1) 外。

证明的主难点是 $u$ 接近 $|n|$ 处。要点为 [多组小乘子的方差](agent_analytic/Gamma_Cover.md) 给出所需的辅助模数分解，再以正上界容许部分非整数 n 也进入平方筛。后者只是扩大的求和集。

## 2. 小因子的初等段

先计 $u<X^{1-10^{-7}}$。固定 u，合法 n 属于模 u 至多 $O_\epsilon(u^\epsilon)$ 个根类，因 $p>3$ 时皆单根，模 4 或模 9 无根。每条类上写 $n=r+ut$，则 $v-u$ 是整系数三次多项式。令 $L=X/u$，分号取定后
$$
 \#\{t: X\le|r+ut|\le2X,\ \pm(v-u)\text{ 是平方}\}
       \ll L^{2/3}(\log X)^2 .
$$
取 $P=L^{1/3}$，用 $P<p\le2P,\ p\equiv2\bmod3,\ p\nmid u$ 的素数，有 $\gg P/\log P$ 个，记为 $\mathcal P$。对平方值，Legendre 符号和至少 $\#\mathcal P-O(1)$，因为该值不为零，绝对值至多 $O(X^3)$，$P\ge X^{10^{-7}/3}$。对所有 t 展开符号和平方。对角线给 $O(L\#\mathcal P)$，异素数 p,p' 的项按模 $pp'$ 完成整周期后为零，因为 $t\mapsto(r+ut)^3$ 在每个素域为置换；不完整的两个区间余项 $O(P^2)$。除以 $(\#\mathcal P)^2$ 得证。对根类和 u 求和为 $O_\epsilon(X^{1-10^{-7}/3+\epsilon})$，足够。

## 3. 过渡区间的理想及坐标

余下 $X^{1-10^{-7}}\le u\le X^{1+10^{-7}}$。分成 $A^3\le u<2A^3$ 的倍区间，故对充分大 A 有
$$
                   A^{3-.000001}\le X\le A^{3+.000001}.
$$
置 $\theta=\sqrt[3]2,\ \mathcal O=\mathbf Z[\theta]$。这是整数环，类数 1，参见 [该数域记录](https://www.lmfdb.org/NumberField/3.1.108.1)。亦可由判别式 $-108$，2 处用 $\theta$、3 处用 $\theta+1$ 的 Eisenstein 性得局部整基，Minkowski 界 $<3$，范数 2 的唯一素理想由 $\theta$ 生成。每个 $u\mid f$ 给出循环商
$$
                  J=(u,n+\theta),\quad
                  \mathcal O/J\simeq\mathbf Z/u\mathbf Z.
$$
取生成元 $\alpha$ 使 $N\alpha=u$ 且实嵌入在 $[u^{1/3},(1+\theta+\theta^2)u^{1/3})$，因为括号中的乘数是正单位。复嵌入的绝对值也为 $O(A)$，故三系数均为 $O(A)$。同一 $\alpha$ 确定 $u$ 和 $n\bmod u$，至多来自 $O(A^{.000001})$ 个 n。

用 [覆盖引理 (1)](agent_analytic/Gamma_Cover.md)。除 $O(A^{3-.0001})$ 个 $\alpha$ 外，能选 $1\le r\le A^{.0001}$，令
$$
 \gamma=r+\theta,\quad g=N\gamma=r^3+2,\quad
 \beta=\gamma\alpha=a+b\theta+c\theta^2,\quad q=a^3-2b^3 ,
$$
使 $q\ne0$ 且有素数因子
$$
 A^{.60}<q_1\le A^{.605},\qquad A^{.63}<q_2\le A^{.635}.
$$
r 与本节之前的根类符号无关。写 $B_0=A^{1.0001}$，则 $a,b,c=O(B_0)$。下节以后，生成元计数可对 r 求和取上界。固定 r 时 $\alpha\mapsto\beta$ 单射。

## 4. 去掉过小 q 及大平方因子

可再删去 $O(A^{3-.00015})$ 个成功的 $(\alpha,r)$，使
$$
 Q=\prod_{p\parallel q,\ p\nmid6g}p,\qquad
 b_0=|q|/Q,\qquad |q|\ge A^{2.8},\quad b_0\le A^{.005}.         \tag{3}
$$
用 p 严格一次整除的约定。证明时统一在 $|a|,|b|,|c|\ll B_0$ 扩大计数，并对所有 r 求和。

- 若 $|q|<A^{2.8}$，由 $|s^3-t^3|\ge|s-t|^3/4$ 得 $|a-\theta b|\ll A^{2.8/3}$，损失 $\ll A^{.0001}B_0^2(1+A^{2.8/3})$。
- 若 $t=(a,b)>A^{.0006}$，按公共因子求和损失 $\ll A^{.0001}B_0^3 A^{-.0006}$。此处 $q\ne0$。
- 余下置 $a=t a', b=t b'$，$q'=a'^3-2b'^3$。因 $t\le A^{.0006}$，仍有 $q_1q_2\mid q'$。若 $p^2\mid q'$，则 $p\nmid b'$，且 $p\ll A^{.886}$。确实，p 不等于两指定素数时 $p^2\ll B_0^3/A^{1.23}$，否则 p 更小。若 $d^2\mid q'$，固定 $b'$ 后 $a'\bmod d^2$ 至多 $O_\epsilon(d^\epsilon)$ 类，2 和 3 的平方无根（对单位 b'）。因此对 $A^{.00066}<d\ll A^{.886}$ 的整数 d，异常数至多
$$
 \ll_\epsilon A^{.0001+\epsilon} B_0
 \sum_{t\le A^{.0006}}\sum_d
       \frac{B_0}{t}\left(1+\frac{B_0}{td^2}\right)
 \ll_\epsilon A^{.0001+\epsilon}
 (B_0^2 A^{.886}+B_0^3 A^{-.00066}).
$$
- 若 $q'$ 的方满部分 $\prod_{p^e\parallel q',\,e\ge2}p^e>A^{.002}$，则 $\prod p^{\lfloor e/2\rfloor}>A^{.002/3}$。其中若有单个 $p>A^{.00066}$，取 $d=p$。否则逐个累乘至初次超过 $A^{.00066}$，得到 $d\le A^{.00132}$，已在上项删除。故剩余 $b_0\le6g\,t^4 A^{.002}\le A^{.005}$。这里 $t^4$ 还覆盖了 $p\mid t,\ p\parallel q'$ 多带的一次因子。

这些损失给出 (3)，因此 $q_1q_2\mid Q,\ (Q,abg)=1$。若设 $q_0=Q/(q_1q_2)$，则
$$
             A^{1.555}\le q_0\ll A^{1.7703}.                  \tag{4}
$$

## 5. 互反及放宽后的等差数列

令
$$
 B=2c^2-ab,\quad C=b^2-ac,\quad E=2a^2c+4bc^2-4ab^2.
$$
恒等式
$$
 q\theta+E=\beta(-2b^2+(a^2+2bc)\theta-ab\theta^2),\qquad
 CE=-ab\,N\beta-Bq
$$
直接相乘即得。因 $J\mid(n+\theta)$，首式给 $j=(qn-E)/u\in\mathbf Z$。又 $(n+\theta)\beta^\#/u$ 在整数环，因 $(n+\theta)/\alpha$ 在整数环且 $\beta^\#=\gamma^\#\alpha^\#,\ \alpha^\#=N\alpha/\alpha$。读 $\theta^2$ 系数得 $u\mid nC+B$。故
$$
 j C=q(nC+B)/u+abg,\qquad (C,Q)=1,\qquad j\equiv abg\bar C\bmod Q.
 \tag{5}
$$
这是对所有真实候选的必要条件。用不到 $(u,q)=1$。

固定 r,a,b。令 $c$ 取 $|c|\ll B_0$，要求
$$
 u=N\beta/g=(a^3+2b^3+4c^3-6abc)/g\in[A^3,2A^3),\quad (C,Q)=1.
$$
允许 u 非整数。令 $\sigma=\operatorname{sgn}(q)$，$j'=\sigma j$。仅要求
$$
 j'\equiv \sigma abg\bar C\bmod Q,\quad j'\in\mathbf Z,\qquad
 n=E/q+u j'/|q|.
 \tag{6}
$$
允许 n 非整数。取固定非负光滑权 $\psi(n/X)$，在 $1\le |n|/X\le2$ 至少为 1，支于 $1/2<|n|/X<3$。此处 $\psi(n/X)$ 表示函数支撑在两段实区间上。

记 $F=(E^3+2q^3)/N\beta$，它是整系数多项式，见 [两层筛式 (2)](Coupled_Sieve.md)。对 $p\nmid6gq$ 用下式定义有限域值
$$
 m(c,j')=\frac{gF+3E^2j+3Euj^2+u^2j^3}{q^3}-u,\qquad j=\sigma j'.     \tag{7}
$$
该式不需要除以 u。真点时等于 $v-u$。对每个 c、$p\equiv2\bmod3$，有
$$
                \sum_{j'\bmod p}\chi_p(\pm m(c,j'))=0.          \tag{8}
$$
若 $u\ne0\bmod p$，则 $j'\mapsto n$ 是双射，$m=(n^3+2)/u-u$，用立方置换即可。若 $u=0\bmod p$，则 $E^3=-2q^3\bmod p$，(7) 是斜率非零的一次式。

## 6. 平方筛异素数项

取 $P=A^{.0065}$，素数区间同 §2，但删掉 $p\mid6gq$，每对 a,b 所删至多常数个，剩下仍有 $\gg P/\log A$ 个。先固定 (2) 的正负号。按每个 r,a,b，在 (6) 的**整个扩展集合**上加总
$$
 \psi(n/X)\left|\sum_p\chi_p(\pm m(c,j'))\right|^2 .
$$
每个真点对总和有至少 $\gg(P/\log A)^2$ 的贡献，因为 $|v-u|\asymp X^3/u$ 为非零整数，至多被区间内常数个 p 整除。扩展集合中允许的伪点不会减少这个正下界。

对不同素数 $p,p'$，记 $W=pp'$，则 $(W,Q)=1$。固定 $c\bmod W$ 及 $j'\equiv j_0\bmod W$，(7) 的字符乘积为常数。按 (6) 的模 $WQ$ 级数对 $j'$ 做 Poisson 变换得
$$
 \sum_{h\in\mathbf Z}\frac1H\widehat\psi(h/H)
 e_W(hj_0\overline Q)
 e_Q(h\overline W\sigma abg\overline C)
 e\left(\frac{hE b_0}{qWu}\right),\qquad H=\frac{Wu}{b_0 X}.          \tag{9}
$$
零频在每个固定 c 对 $j_0$ 加总时由 (8) 消去。以下估计非零频。

令 $H_*=WA^3/(b_0 X)\gg A^{.0079}$。则 $H\asymp H_*$。取 $|h|\le H_* A^\eta$，$\eta>0$ 任意小，截尾由光滑性任意幂小。去掉两项模相位后，(9) 的权对 c 的上确界加总变差为 $O_\psi(1/H_*)$。实际积分范围是常数条区间，由三次式 u 的单调段分开。在每段中 $H^{-1}\widehat\psi(h/H)$ 由快速衰减及其导数有上述界。末实相位指数的总变差由
$$
 \ll H_* A^\eta\frac{B_0^3 b_0}{|q| W A^3}
 \ll \frac{A^\eta B_0^3}{|q|X}=o(1)
$$
控制。这里二次式 E 在盒上的上确界与变差均 $O(B_0^3)$。

在 $c=c_*+W i$ 上，$C=b^2-a c_*-aW i$ 在每个 $p\mid Q$ 上都是非常数一次式。用 [Heath-Brown 定理 2](https://ora.ox.ac.uk/objects/uuid%3A141ff1ff-9698-4f09-a74c-8cdeb78df8ce/files/mc4c1fec12cd34ddb7ec70272d6cc0fed#page=3) 的 $k=2,D=1$，分子取 1，分母 C，模相位中 $\sigma abg\overline W$ 是单位，所有素因子大于 4。对任意子段的倒数和，长度至多 $L_0\ll B_0/W+1\ll A^{.9871}$，有界
$$
 \ll_\epsilon A^\epsilon (Q,h)
 \left(L_0 q_0^{-1/8}
      + L_0^{3/4}q_0^{1/8}
      + L_0^{3/4}q_1^{1/4}
      + L_0^{1/2}q_2^{1/2}\right)
 \ll_\epsilon (Q,h) A^{.962+\epsilon}.                         \tag{10}
$$
四项指数依次至多 $.792725,.9616125,.891575,.81105$，这里用 (4) 及 §3 的区间。经部分求和，利用
$\sum_{0<|h|\le H_* A^\eta}(Q,h)\ll H_* A^\eta\tau(Q)$
抵消 $1/H_*$。每个模 W 类对的误差至多 $O_\epsilon(A^{.962+\epsilon})$，其中可先令 $\eta$ 充分小。合并所有 $W^2\ll A^{.026}$ 个类对得每对不同素数 $O_\epsilon(A^{.988+\epsilon})$。这个估计在固定 r,a,b 下成立，未使用素数对的平均抵消。

## 7. 合并

对角只需用 (6) 中每个 c 所对应的 $O(1+b_0 X/A^3)\ll A^{.005001}$ 个 $j'$。除以 $(P/\log A)^2$ 后对所有 r,a,b 汇总，对角与非对角分别至多
$$
 \ll_\epsilon A^{.0001} B_0^3 A^{.005001-.0065+\epsilon}
       \ll_\epsilon A^{2.998901+\epsilon},\qquad
 \ll_\epsilon A^{.0001} B_0^2 A^{.988+\epsilon}
       \ll_\epsilon A^{2.9883+\epsilon}.
$$
覆盖及剥离的异常按每生成元 $O(A^{.000001})$ 计，至多 $O(A^{3-.000099})$。于是整段倍区间内计数 $O(A^{3-.00009})$。对倍区间求和并用 §2，即得 (1)。这里固定的微小幂只用于分隔主项与误差，不把数值指数本身当作突破。

这个证明没有控制 $u>X^{1+10^{-7}}$ 的全部剩余区间。特别是 (9) 的系数求和只抵消 H 而没有额外省下 $u/X$。将 (10) 原样放到 $u$ 约 $X^{3/2}$ 会留下过大的上界，不能外推。
