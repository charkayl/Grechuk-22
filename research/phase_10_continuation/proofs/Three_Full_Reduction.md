# X.132　3 进满极阶模型的排除

**已完成项目内两轮复核。** 记 $K/\mathbb Q_3$ 为任意有限扩张，$\mathcal O$ 为其整数环，$p_0=|3|<1$。本页不限制绝对分歧指数。可以在有限扩张后作缩放，剩余域也可以扩至代数闭包。范数为系数 Gauss 范数。取 $e,c\in\mathcal O^\times$。

设 $L,X,J$ 是 $\mathcal O[t]$ 中的多项式，或 $\mathcal O[t,t^{-1}]$ 中的 Laurent 多项式。称阶为 h 的满阶式，是指单端次数 h 且首项为单位，或双端支撑在 $[-h,h]$ 且两端系数均为单位。设三式分别满阶 $n,4n/3,w$，其中 $n>0,\ 5n/6\le w\le n$，在单端另有 $w<n$。则不可能同时有
$$
 eJ^2=4X^3+D,\qquad D=8+c L^4,\qquad J\mid X^2                 \tag{132a}
$$
（整除只需先在 K 上成立）。这是对 [X.130](Double_Curves.md) 的局部必要条件，不声称每条候选曲线都有这样的坐标。整除的商在 $\mathcal O$ 上，因 Gauss 范数可乘且 J 满阶。另外
$$
                          J^3\mid D^2                             \tag{132b}
$$
也在整数环中成立。展开 $D^2=(eJ^2-4X^3)^2$，用 $J\mid X^2$ 即可。

## 1　剩余域上的线性计算

设变量为 s，用 $\partial=s\,d/ds$。在特征 3 考虑满阶 $\ell,x,j$ 满足 (132a) 的约化，阶分别为 $3m,4m,3r$，$5m/6\le r\le m$。以下小写 e、c 同时表示其剩余。因 $j\mid x^2$，有 $(\ell,j)=1$。从
$2e j\partial j=c\ell^3\partial\ell$ 立得 $\partial\ell=\partial j=0$。理由是若非零，$\ell^3\mid\partial j$ 与次数或 Laurent 支撑宽度冲突。因此
$$
 \ell=P^3,\quad j=T^3,\quad x=aP^4+bT^2+\gamma ,
 \qquad a^3=-c,\quad b^3=e,\quad\gamma^3=-8 .
$$
P、T 满阶 m、r，互素。此推导在起初不知道各阶除性的情况下同样适用，并给 $3\mid\deg j$。有 $T^3\mid x^2$，故 $T\mid x$ 且 $T\mid\partial P$。确实 T 的一个 k 重根处，$aP^4+\gamma=x-bT^2$ 至少有 $\lceil3k/2\rceil$ 阶零点，P 非零，故 $\partial P$ 至少有 k 阶零点。双端只计非零根。

考虑同阶上界内的 A、B、C，分别对应 x、$\ell$、j，满足
$$
      e j C=2x^2 A+2c\ell^3 B.                                 \tag{132c}
$$
有 $j\mid B$。令 $H=\ell A-xB$，则
$$
 e\ell j C=2x^2H+2(e j^2-8)B.
$$
所以 H 的阶至多 $h=6r-5m\le r$。若 A、B、C 在正端的次数都比各自上界至少小一，则 H 的正端上界为 $h-1$，负端仍为 h。尤其在 $T\mid A$ 时 $T\mid H$，若 $r<m$ 或有上述严格的正端界，则 $H=0$。这时 $B=0$，因为 $\ell\mid xB$，$\gcd(x,\ell)$ 整除 $bT^2+\gamma$，而 $T^3\mid B$ 与 $\ell$ 互素。单端要求 B 次数至少 $3m-2r+3r>3m$，双端比较两倍宽度同样矛盾。随即 A、C 也为零。

## 2　用 3 的幂定位第一次需要处理的系数

对原式取约化，令 $3^a$ 为三个约化多项式共同可抽出的最大参数幂，即所有非零系数的指数均被它整除。抽出后仍满阶，且 $j\mid x^2$ 保持（可按同余类分解商，或用纯不可分扩张中的零点阶）。应用第一节可知在最简变量上 $\partial x\ne0$，否则还可同时降阶。

对 $i=0,\ldots,a$，令 $u_i$ 为 X 在非零指数的 3 进赋值恰 i 的系数最大范数，空集为零。于是 $u_a=1,\ u_i<1\ (i<a)$。若存在 $k<a$ 满足
$$
         u_k>\sqrt{p_0},\qquad u_k^3\ge p_0 u_{k+1},
$$
取最小的这样的 k。若不存在，取 $k=a$。写 $u=u_k$，则
$$
                    \max_{i<k}u_i^3<p_0 u .                     \tag{132d}
$$
因为在 k 之前一旦 $u_i>\sqrt{p_0}$，就有 $u_{i+1}>u_i^3/p_0>u_i$。其余项自动满足严格不等式。以下 $o(\lambda)$ 指范数严格小于 $|\lambda|$，所有投影均按参数指数的整除性进行，不用含分母的平均。

## 3　若 k 小于 a，第一层线性方程

置 $q=3^{k+1},\ s=t^q$。将每个式子写为 F 的 q 倍指数部分 $F_0(s)$ 与余部 $F_*$ 的和。约化的 $L_0,X_0,J_0$ 即第一节的 $\ell,x,j$，此处用降阶后的 m、r。取 $|\lambda|=u$。$X_*$ 主部为
$$
       \overline{X_*/\lambda}
          =t^{q/3}A_1(s)+t^{2q/3}A_2(s),
$$
两项不全零。则
$$
           \max(\|L_*\|,\|J_*\|)\le p_0 u .                      \tag{132e}
$$
证明：$X^3$ 余部除 $3X_0^2 X_*$ 外皆为 $o(3\lambda)$。交叉项带 3，纯立方若来自第 k 层则落回 q 倍指数，若来自更早层则用 (132d)。若 (132e) 不成立，用两个余部的最大范数作归一化，取 (132a) 的余部并约化。L、J 的二次及以上误差均消失，每个非零模 q 类各得 $2e j C=4c\ell^3 B$。互素、宽度如首节迫使两余部主项全零，矛盾。

现在取 (132a) 的余部，除以 $3\lambda$ 并约化。每个 $i=1,2$ 对应 (132c)，A 为 $A_i$，B、C 是相应的 $L_*,J_*$ 除以 $3\lambda$ 后的分块。各块正端上界都严格少一，负端不增。另有
$$
                         j\mid x A_i .                          \tag{132f}
$$
确实，写 $X^2=JU$。$U$ 整且范数至多一，余部由 $J_0 U_*=(X^2)_*-(J_*U)_*$ 得范数至多 u。除以 $\lambda$ 后在相应余类取约化，J 的余部消失，得 $j\mid 2x A_i$。下节证明 $T\mid A_i$，首节即迫使两块均为零。

## 4　立方回到主块时的误差

记 $\mu=\lambda^3$，$\|\mu\|=u^3$。投影到 q 倍指数可得
$$
 eJ_0^2-4X_0^3-8-cL_0^4
       =4\mu\,(s\widetilde A_1^3+s^2\widetilde A_2^3)+o(\mu),    \tag{132g}
$$
其中波浪号为任意整提升。L、J 的线性余项不入主块，二次误差至多 $(p_0u)^2<u^3$。X 的混合误差至多 $p_0u^2<u^3$，只有两类纯立方留下。对 s 取对数导子 $\partial$，它不放大范数。因 $\|\partial X_0\|\le\max(u_{k+1},p_0)$，有 $p_0\|\partial X_0\|\le u^3$。由与 (132e) 相同的互素论证，
$$
             \max(\|\partial J_0\|,\|\partial L_0\|)\le u^3.
$$
除以 $\mu$ 并约化，记 $B_*=\overline{\partial L_0/\mu},\ C_*=\overline{\partial J_0/\mu}$，则
$$
       2e j C_*-4c\ell^3 B_* = x^2 R+
                4G,\qquad G=s A_1^3+2s^2 A_2^3                \tag{132h}
$$
其中 R 是某个多项式或 Laurent 多项式。无须 R 为零。

另把 (132b) 写成 $D^2=J^3 U'$，这里 $U'$ 表示商而非导数。该商整，其余部范数至多 $p_0u$，证明同 (132f)。故
$$
          (8+cL_0^4)^2=J_0^3 U'_0+o(\mu)
$$
（所有投回主块的非恒定误差至少含两个余项）。对 s 取 $\partial$，由上面的导数界和 $J_0$ 范数一得 $\|\partial U'_0\|\le u^3$。除以 $\mu$ 再约化，导数打到 $J_0^3$ 的部分因系数 3 消失，利用 $(\ell,j)=1$ 得
$$
                         j^3\mid(8+c\ell^4)B_* .                \tag{132i}
$$

在 T 的一个 b₀ 重根处，设 $l=\operatorname{ord}(aP^4+\gamma)$，则 $\operatorname{ord}(8+c\ell^4)=3l$。分两种情形。

* 若 $l\le2b_0$，(132i) 给 $\operatorname{ord} B_*\ge3b_0$。由于 $j\mid x^2$，(132h) 给 $\operatorname{ord}G\ge3b_0$。
* 若 $l>2b_0$，则 $\operatorname{ord}x=2b_0$，由 (132f) 得 $A_1,A_2$ 在该处阶均至少 $b_0$，仍给 $\operatorname{ord}G\ge3b_0$。

故 $T^3\mid G$。按 s 指数模 3 分拆，因为 $T^3$ 只含三倍指数，分别得 $T^3\mid A_i^3$（在各分块先去掉 $s^i$），即 $T\mid A_i$。这是第三节所需的矛盾，排除 $k<a$。

## 5　最简变量上的导数

若 $k=a$，这次置 $q=3^a,\ s=t^q$，仍用下标 0、余部的约定。$q=1$ 时余部皆零。由 (132d) 及 $u=1$，$X_*$ 的范数严格小于 $p_0^{1/3}$。因此 $X^3-X_0^3=o(3)$，用 (132e) 的互素论证得 $L_*,J_*=o(3)$。故主块满足 (132a) 模 $o(3)$。对 s 求 $\partial$，仍由互素与宽度得 $\|\partial L_0\|,\|\partial J_0\|\le p_0$。于是
$$
 A=\partial x,\quad B=\overline{\partial L_0/3},
 \qquad C=\overline{\partial J_0/3}
$$
满足 (132c)，且 $A\ne0$。因 $A=aP^3\partial P+2bT\partial T$，有 $T\mid A$。第一节排除 $r<m$ 的一切情形。

只剩双端 $r=m$。此时 $B=\nu T^3,\ \partial P=vT,\ H=\kappa T$，三个比例常数在剩余域，因为均有两端的宽度限制，且分别被 $T^3,T,T$ 整除。由
$$
 H=aP^4(P^2\partial P-B)+2bP^3T\partial T-(bT^2+\gamma)B
$$
得 $P^2\partial P-B$ 的两端阶均至多 m，且可被 T 整除，故
$$
                       vP^2-\nu T^2=\text{常数}.
$$
若 v 或 $\nu$ 为零，则二者都零。此时 $H=\ell A$ 的宽度至少 $6m$，与 $H=\kappa T$ 矛盾。故可置 $Z=(\nu/v)T^2=P^2-\delta$，其中 $\delta\ne0$ 因 P 与 T 互素。由 $T\mid x$ 有 $a\delta^2+\gamma=0$，所以 $x=aZ^2+\sigma Z$ 对某常数 $\sigma$ 成立。又 $B=vTZ,\ \partial Z=2vPT$，从而
$$
 \frac H{vT}=2(Z+\delta)^2(2aZ+\sigma)-(aZ^2+\sigma Z)Z .
$$
左边为常数。右边的二次项和一次项分别是 $\sigma-a\delta,\ a\delta^2+\sigma\delta$。两者不能同时为零。这排除了最后一种情况。

**结论边界。** 这里的反证只覆盖存在上述满阶整模型的候选。即使有一个有理整种子，也未必可以在该参数中心同时保持三个极阶。下一步应检查临界盘上极阶丢失时，能否在某个非恒定分量上恢复所需的次数不等式。

**分块说明。** 设 $G=T^3 V$，将商写成 $V=V_0(s^3)+sV_1(s^3)+s^2V_2(s^3)$。比较模 3 的指数类，在两个等式的两边同时取消 $s^i$。因此即使单端有 $T(0)=0$，(132h) 后的分块证明仍然适用，不需假设 $(s,T)=1$。

审计记录见 [R98](../certificates/review/R98.md) 与 [B49](../certificates/recheck/B49.md)。此为手证，未进行 Lean 形式化。
