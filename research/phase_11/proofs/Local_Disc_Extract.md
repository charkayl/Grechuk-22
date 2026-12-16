# X.139 续稿选段 · XI.4 与 XI.6 的局部输入

> 摘自第十阶段续稿。保留 §1、§2 和 §9 的上下文及原有编号。仅按 [XI.4](Double_96.md) 和 [XI.6](Double_104.md) 明确采用的步骤使用。§3–8 未通过整体验收，本版省略。下文的待审标记反映原稿状态。参阅 [X.139](../../phase_10_continuation/proofs/Local_Disc_Budget.md)。

使用剩余代数闭域，特征三。记 $p=|3|=1/3$，对一个 $W>3f+5b$ 的盘，已知 $R\le\sqrt p<1,\ \tau\ge\mu,\ \nu\le p\mu,\ H\ne0$。单端另有 $R>p^{3/4}$。

## 1　同一归一化下的三个式子

取 $|\eta|=R,\ |\lambda|=\mu$，写
$$
 x=\bar X,\qquad j=\overline{J/\eta},\quad
 A=\overline{X'/\lambda},\quad B=\overline{L'/(3\lambda)},\quad
 C=\overline{e\eta J'/(6\lambda)}.
$$
导数对盘内归一化参数取。X.138 给 $R^2\tau\le p\mu$，末项有定义。此处 C 允许为零。由方程及求导，有
$$
 \ell=P^3,\quad x=aP^4+\gamma,\quad a^3=-c,\quad\gamma^3=-8,
 \qquad H=\ell A-x B,\qquad \ell j C=x^2 H-8B.                \tag{a}
$$
确实 $4\equiv1$，对 $4x^3+8+c\ell^4=0$ 求导先得 $\ell'=0$。特征零等式的导数除以 $12\lambda$ 约化得到 $jC=x^2A+c\ell^3 B$，乘 $\ell$ 即得末式。$H$ 非零次数 f，$f<W/3\le8N/9<N$。

从 $H+\gamma B=\ell(A-aP B)$ 可知 $B\ne0$，并且
$$
             \nu=p\mu,\quad B=jG_0,\quad\deg G_0=b,\quad W+b\ge N .
$$
若 B 为零则 H 被 $\ell$ 整除，不可能。若其次数 $W+b<N$，则 $H=-\gamma B$，次数至少 W，也不可能。还有 $\mu<1$。否则在 $\mu=1$ 时可取 $\lambda=1$，此时 $A=x'=aP^3P'$ 的次数小于 $4N/3$，使 $x B$ 在 H 中严格占优，因 $\deg B\ge N$ 而矛盾。故 $P'=0$，$N$ 是 9 的倍数。写
$$
 \ell=P_0^{3q},\qquad x=(a_0P_0^4+\gamma_0)^q,\qquad
 q=3^u\ge3,\qquad P_0'\ne0 .
$$
此处取可抽出的最大三次幂 q。每次重选同范数的 $\lambda$ 只会把 A、B、C、H 与后面的 $G_0$ 乘上相同的非零常数。

令 $U=x^2/j$，是多项式。式 (a) 化为
$$
             U H=8G_0+\ell C,\qquad \Psi=UH/G_0=8+\ell C/G_0.       \tag{b}
$$
若 C 非零，由 $b<W/5<N$ 得 $c_*=\deg C=5N/3-W+f$，且 $\Psi$ 非常数。若 C 为零则 $b=8N/3-W+f,\ \Psi=8$。

## 2　交换两个对数导数的大小

以下设 $\tau>\mu,\ C\ne0$。固定剩余点，记
$$
 i=\operatorname{ord}x,\quad k=\operatorname{ord}j,\quad
 h=\operatorname{ord}H,\quad g=\operatorname{ord}G_0,\quad
 d=\operatorname{ord}C .
$$
在 X.138 的证明中把 $J'/J$ 取为严格主项，则 $J'/J,\ J'/J-X'/X,\ J'/J-2X'/X$ 除同一范数为 $\tau$ 的常数后均约为 $C/j$ 的同一个非零常数倍。前提 C 非零在这里用来识别真正的首项。由后两个的加权平均，最后一个单独使用，以及三个的等权平均，依次得
$$
       d\ge4k/3-i,\qquad d\ge2k-2i,\qquad d\ge k-2i/3.          \tag{c}
$$
第二个用 $X^2/J$ 的特征零根数至多 $2i-k$。第三个逐点核算，$r=1$ 时 $s=0,1,2$ 中恰有一个使对应的 $s,s-r,s-2r$ 为零，贡献 $2/3$；$r\ge2$ 时贡献至多 $1\le2r/3$。X 与 J 都没有根时贡献零。第一式在 x 的所有根求和，得
$$
    4W/3-4N/3\le c_*,\qquad 7W/3\le3N+f,\qquad W<3N/2 .       \tag{d}
$$

取 $M=\sum_{x=0}\min(i+h,k+g)$。若 $jG_0=-xH/\gamma^2$，在 x 的根处由 (b) 得 $d=g$，由 $k+g=i+h$ 及 (c) 末式得 $2g\ge i/3+h$，故 $k\le5g$。相加矛盾。若不恒等，由 $\ell\mid H+\gamma jG_0$ 及 $x\equiv\gamma\bmod\ell$，非零式 $jG_0+xH/\gamma^2$ 既被 $\ell$ 整除又在 x 根处至少有 M 个零点，故
$$
  W/2\le M\le\max(W+b,4N/3+f)-N .
$$
下界用 $k\le2i$。若最大项为 $W+b$，则 $W/2+b\ge N$；但 $b<(W-3f)/5$ 及 (d) 给
$W/2+b<7W/10-3f/5\le9N/10-3f/10$，不可能。因此
$$
                M\le N/3+f,\qquad
   \sum_{x=0}d\ge2(W-M),\qquad W\le7N/9+f.                   \tag{e}
$$
中间的不等式因 $k-\min(i+h,k+g)\le\max(k-i,0)$，末式用 $c_*\ge2(W-M)$。


---

## 9　用既有计数核对首个允许次数 n=21

**独立可读的待审推论。** 此处只核对 [X.131](../../phase_10_continuation/proofs/Double_Expansion.md) 的首个未排除次数。若下列推导通过，单端有理多项式的 $n=21$ 不可能。只用 X.130、X.138–139 及本稿 §1 的基本约化。不需要本稿 §3–8 的一般论证。取 $L,X,J\in\mathbb Q[t]$，特别要求多项式在 $\mathbb Q_3$ 上定义。X.130 的单端有理参数可以如此选取。具体地，归一化的完备曲线是有理数域上的直线，有理唯一端点可移到无穷远，L、X、J 是图中有理定义的正则坐标，因而原参数中的系数在有理数域。盘内做仿射换元时允许扩域；§9.2 分解线性因子和讨论伽罗瓦作用时始终在原有理参数上做。

若 $n=21$，则 $w=20,\ \deg F=4,\ \deg (L'/J)=0$。选 X.139 保证存在的一个亏缺盘。于是 $b=0,\ f\le4,\ 3f<W$。§1 给
$$
   N\in\{9,18\},\qquad N\le W\le20,\qquad B=jG_0,\quad G_0\ne0
     \ \text{为常数}.
$$
此处 $9\mid N$ 来自 $\mu<1$ 及 $P'=0$。若 C 为零，则 $W=8N/3+f\ge24$，不可能。因此 $C\ne0,\ c_*=\deg C=5N/3-W+f$。

### 9.1　严格比较不可能

先设 $\tau>\mu$。对 x 的每个根使用 §2 的记号。只需 (c) 的后两个界，即 $d\ge2k-2i$ 和 $d\ge k-2i/3$。这两条分别来自 $X^2/J$ 的对数导数，以及 $J,\ J/X,\ J/X^2$ 的对数导数极点数取等权平均。严格主项假设使三个归一化约化相同。

若 $k<2i$，(b) 中 $U=x^2/j$ 在该点为零，$\ell$ 是单位而 $G_0$ 非零常数，所以 $d=0,\ k\le2i/3$。若 $k=2i$，则 $d\ge2i$，(b) 给 $h=0$。设 $s=\sum_{k=2i,\ x=0} i$。因为 x 是立方，$3\mid s$。于是
$$
    M=\sum_{x=0}\min(i+h,k)=W-s,\qquad
    2s\le c_*,\qquad M\ge W/2 .
$$
考察 $T_*=jG_0+xH/\gamma^2$。若它恒零，x 的根处有 $k=i+h$。这既不容 $k<2i$ 时的 $k\le2i/3$，也不容 $k=2i$ 时的 $h=0$。故 $T_*\ne0$。由 §1，$H\equiv-\gamma jG_0,\ x\equiv\gamma\pmod\ell$，故 $\ell\mid T_*$。又 $(\ell,x)=1$，而 x 的根处至少共消失 M 阶。因此
$$
             M\le\max(W,4N/3+f)-N .
$$
若最大项为 W，则 $W\ge2N$，且 $s\ge N$。这与 $2s\le5N/3-W+f,\ f<W/3$ 矛盾。因此
$$
        W-f-N/3\le s\le(5N/3-W+f)/2 .                          \tag{j}
$$
这给 $W-f\le7N/9$。当 $N=9$，$W-f>2W/3\ge6$，故 $W-f=7$，(j) 强制 $s=4$。当 $N=18$，$W-f\ge18-4=14$，故 $W-f=14$，(j) 强制 $s=8$。均与 $3\mid s$ 冲突。

### 9.2　等范数和盘的共轭

只余 $\tau=\mu<1$。由 $C\ne0$ 知 $R=3^{-1/2}$。因 $\|(J/\eta)'\|<1$，j 是立方，故每盘的 W 以及 k 都被 3 整除。这里的“每盘”只指选定盘及其伽罗瓦共轭，所有这些盘的 N、W、f 相同。共轭盘相同或不交。

先说明若 $W=N$，该盘不可能在 $\mathbb Q_3$ 的绝对伽罗瓦群下稳定。否则把 L、J 分成首系数、盘内根的首一积、盘外根的首一积。两份盘外积 $L_o,J_o$ 均在 $\mathbb Q_3[t]$。取盘内一个代数点 $\alpha$，设
$$
       u=\frac{J_w J_o(\alpha)}{L_n L_o(\alpha)} .
$$
由 $W=N$，盘内半径的幂约去，故 $v_3(u)=1/2$。任一共轭 $\alpha'$ 仍在该盘，逐个盘外线性因子的值之比都与 1 同余，故所有共轭 $u'$ 均满足 $|u'/u-1|<1$。设 $D=[\mathbb Q_3(u):\mathbb Q_3]$，取 $r=3^{v_3(D)}$。在 $\mathbb F_3[T]$ 中比较 $(1+T)^D=(1+T^r)^{D/r}$ 的 r 次项，知 $\binom Dr$ 为单位。因此所有 D 个共轭值的第 r 个初等对称函数除以 $u^r$ 后约为该非零数，本身的赋值为 $r/2$。它在 $\mathbb Q_3$ 内，r 为奇数，矛盾。

若 $N=18$，由 $18\le W\le20,\ 3\mid W$ 得 $W=18$。盘必稳定，因为两盘的 L 根总重数已超过 21。矛盾。

若 $N=9$，盘也不能稳定。理由是即使 $W\ne N$，把上面的 u 改为
$$
       u=\frac{(J_w J_o(\alpha))^N}{(L_n L_o(\alpha))^W},
$$
则 $v_3(u)=N/2$，仍为奇整数的一半，同一证明适用。因此至少有两个共轭盘，$2W\le20,\ W\ge9,\ 3\mid W$，只得 $W=9$。此时 $f\le2$。$T_*$ 不可能恒零，因为 $4N/3+f>W$。如上有 $M\le N/3+f\le5$。另一方面
$$
        M\ge\sum_{x=0}\min(i,k)\ge W/2 .
$$
中间的和是 3 的倍数（x、j 都是立方），故至少为 6。矛盾。

### 9.3　对既有上界的影响，待复审

若上述短证成立，X.131 之后 $n=24$ 无合格 w（$20.5\le w\le23,\ 4\mid w$），$n=27$ 只可能 $w=24$，输出阶 $16n/3-2w=96$。$n\ge30$ 有输出阶至少 102。故在 X.130 的整数 abc、四项 HA 与 Siegel 等前提下，候选改进为 $\#\mathcal E_2(B)\ll B^{1/96}$。这只计算相应的倍点回整点对。本稿未通过独立复审，已签署的计数仍以 X.131 的 $1/72$ 为准。
