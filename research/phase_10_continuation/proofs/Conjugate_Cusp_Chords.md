# X.118　两条二次共轭接触曲线的有理弦

**目标与范围。** [X.117](Contact_Secant_13.md) 要求两个端点在同一条有理抛物线上。现在令 $\theta=\sqrt2,\ K_0=\mathbb Q(\theta)$，取两个不同的抛物线 $z=\pm\theta-y^2/2$，其接触中心为 $y=0,z=\pm\theta$。给任意 $\alpha\in K_0$，置
$$
 P=(\alpha^4,\theta\alpha^3,\theta-\alpha^6),\qquad
 P'= \overline P .
$$
二者在 S 上，直接由 $x^3=\alpha^{12},\ z^2+y^2z=2-\alpha^{12}$ 得证。取 $\alpha=1$，两点的弦为 $x=1,\ z=y-1$，在 S 上满足 $y(y^2-2)=0$，故确有普通整点 $(1,0,-1)$。对全部 $\alpha$，下列第一部分给无条件的分母压缩；第二部分在 [X.79 的整数 ABC_Z 输入](Radical_Transfer.md) 下证明这种弦的仿射整交点总共只有有限多个。第二部分不依赖一般 Vojta 或高维 abc。若不接受该外部输入，只保留条件性有限结论。本地没有对外部证明或本推导作 Lean 内核重放。

## 一　精确的分母与方向

写
$$
 \alpha=(r+s\theta)/d,\qquad r,s,d\in\mathbb Z,\quad d>0,\quad (r,s,d)=1,
 \quad P=P_0+\theta U,\quad Q=P_0+\lambda U\in S(\mathbb Z).
$$
P 和共轭不同，因为 $2z+y^2=2\theta$，故 $\lambda\in\mathbb Q$。若 $r=0$，两端 x、y 相同，固定它们后 z 仅有这两个非有理根，故无解。

**局部排极。** 以 $T_1=\alpha/\theta,\ T_2=\overline\alpha/(-\theta)$ 记两端参数，互异，且 $x_i=4T_i^4,y_i=4T_i^3$。把 $(X,Y,Z)=Q$ 的 x、y 共线条件除去 $4(T_1-T_2)$，得
$$
       4T_1^3T_2^3-Y(T_1^3+T_1^2T_2+T_1T_2^2+T_2^3)
               +X(T_1^2+T_1T_2+T_2^2)=0.                 \tag{118a}
$$
在奇素数处若两共轭 $\alpha,\overline\alpha$ 的赋值都负，首项唯一最低。在 2 处若 α 有极点，则两者赋值相同且至多 $-1/2$，于是 T 的两个赋值至多 $-1$，$2+6v_2(T_1)<3v_2(T_1)$，仍然不可能。故 α 在 2 处整。由于 $\mathcal O_{K_0}=\mathbb Z[\theta]$，分母 d 为奇数。奇素数 $p\mid d$ 必分裂，否则两共轭同有极点。分裂时恰一共轭的赋值为 $-v_p(d)$，另一共轭整。确实 $r+s\theta,r-s\theta$ 不可能同时被 p 整除，且不能有两个极点。这特别给出 $d\mid r^2-2s^2$。

在 $p\mid d$ 将极点端记作 $P_1$，整端记作 $P_2$，写 $Q=P_2+\eta(P_1-P_2)$。由 Z 整，$v_p(\eta)\ge6v_p(d)$。所以 $\lambda$ 在该处整，且 $\lambda\equiv\pm\theta\bmod p^{6v_p(d)}$。在 $p\nmid d$，$P_0,U$ 都 p 整，且 $U_z=1-P_{0,y}U_y$，故 $U_y,U_z$ 至少一个为单位，$\lambda$ 仍整。综上
$$
                     \lambda\in\mathbb Z,\qquad d^6\mid\lambda^2-2.          \tag{118b}
$$

令
$$
 A=U_x^3+U_y^2U_z,\qquad
 B=3P_{0,x}U_x^2+P_{0,z}U_y^2+2P_{0,y}U_y U_z+U_z^2 .
$$
在直线上原方程左边减 2 等于 $(t^2-2)(At+B)$，由首两系数和两个端点得到。因此 $A\lambda+B=0$。若 $p\mid r$，则 $p\nmid d$，由展开 $U_x=4rs(r^2+2s^2)/d^4,\ U_y=r(r^2+6s^2)/d^3$ 得 $A\equiv0,\ B\equiv1\bmod p$，矛盾。故 $|r|=1$。以 $\alpha\mapsto-\alpha$ 同时给 y 变号，可固定 $r=1$。从此
$$
               d\mid 2s^2-1,\qquad (s,d)=1 .
$$
这一步是本构造限制最强的地方。参数原可在整个二次数域变化。

## 二　两个用到整数 abc 的位置

置
$$
\begin{aligned}
 q&=6s^2+1,\quad C=4s^3+6s,\quad p_0=8s^3+4s,\\
 R&=Cq^3-p_0^3=2s(176s^8+480s^6+168s^4+24s^2+3),\\
 V&=96s^{10}+1104s^8+1008s^6+168s^4+30s^2+1.
\end{aligned}
$$
以 $P_{0,x}=(4s^4+12s^2+1)/d^4,\ P_{0,y}=C/d^3,\ P_{0,z}=-(8s^6+60s^4+30s^2+1)/d^6$，$U_x=p_0/d^4,\ U_y=q/d^3$ 代入即得
$$
              d^{12}A=q^2d^6-R,\qquad d^{12}B=d^{12}-V .
$$
d 和 q 都奇、R 偶，故 A 不为零。无须假定弦不整条落在 S 上。于是
$$
                 \lambda=\frac{V-d^{12}}{q^2d^6-R}.                    \tag{118c}
$$

若 $s=0$，则 $d=1$，回到开头的例子。记 $H=|s|\ge1$。设有 H 无界的解列。若 $\lambda=0$，有 $d=1,\ V=1$，不可能。由 (118b)，写 $\lambda^2-2=h d^6$，共同因子至多 2，取 [ABC_Z](Radical_Transfer.md) 的 $\delta=1/100$，得到
$$
 |\lambda|^{2/(1+\delta)}
   \ll \operatorname{rad}(|2\lambda h d|)\ll |\lambda|^3/d^5 ,
          \qquad d^{4.9}\ll|\lambda| .                            \tag{118d}
$$
最后一步因 $5/(3-2/(1+\delta))=505/103>4.9$。选择常数 $0<c_0<C_0$ 足够小、大，分别用 $q^2\asymp H^4,\ |R|\asymp H^9,\ V\asymp H^{10}$ 得以下三种情形。

1. $d^6\le c_0 H^5$。分母绝对值 $\gg H^9$，故 $|\lambda|\ll H$，由 (118d) 得 $d\ll H^{1/4.9}$。但
$$
 \lambda+3s/11=
 \frac{V-(3s/11)R-d^{12}+(3s/11)q^2d^6}{q^2d^6-R}.
$$
分子首个差为 $(9264s^8+10080s^6+1704s^4+312s^2+11)/11$，后两项分别为 $O(H^{12/4.9}),O(H^{5+6/4.9})$，均为 $o(H^8)$。故左侧非零又趋于零，与它属于 $\frac1{11}\mathbb Z$ 矛盾。

2. $d^6\ge C_0H^5$。分母绝对值 $\gg H^4d^6$，故 $|\lambda|\ll d^6/H^4$。因 $d\le 2H^2$，这至多为 $O(d^4)$，与 (118d) 矛盾。

3. 余下情形 $d\asymp H^{5/6}$。由 (118c)、(118d) 有
$$
 |q^2d^6-R|\ll H^{10-(5/6)4.9}.
$$
展开 $q^2=36s^4+O(H^2),\ R=352s^9+O(H^7)$，除以 $s^4$ 即得
$$
                         |36d^6-352s^5|\ll H^3.
$$
两项公因子有界，因为 $(s,d)=1$。差非零，因为 $v_2(36d^6)=2$，而 $v_2(352s^5)\ge5$。再次应用 ABC_Z，同一 $\delta=1/100$ 给
$$
         H^{5/(1+\delta)}
                  \ll dH\,|36d^6-352s^5|\ll H^{5/6+1+3}.
$$
左侧指数 $500/101>29/6$，矛盾。

三段合起来排除 H 无界，证得该类的有限性。所用的是外部整数 abc 输入的精确三项式，两个应用都只对非零整数，先除共同公因子再移项。没有据此求出完整解表。

**复算与边界。** [C47](../certificates/compute/C47/README.md) 从 $T=a+b\theta$ 发现方向分母，[C48](../certificates/compute/C48/README.md) 以当前变量展开系数，并且用两份程序对 $|s|\le10000,\ d>0,\ d\mid 2s^2-1$ 核对 112545 对。范围内通过 $\lambda$ 整性检验的只有 $(s,d,\lambda)=(0,1,0)$。这个有限试验既未证明例子唯一，也未覆盖其它二次共轭中心。
