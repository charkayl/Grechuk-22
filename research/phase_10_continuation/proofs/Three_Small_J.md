# X.133　只要求 L、X 两个坐标满阶

**已通过项目内两轮复审。** 采用 [X.132](Three_Full_Reduction.md) 的特征零条件、极阶和单位 $e,c$，但删去 J 的整性与单位端项要求，只要求 L 与 X 是满阶整式。仍不存在满足 (132a) 的单端或双端参数化。

由方程 $\|J\|\le1$。每个有限仿射 J 根处，X 为零而 $L^4=-8/c$，L 为单位。故这些根单端时全在单位闭盘，双端时绝对值都为一。取 $\|\zeta\|=\|J\|$ 为非零常数，则 $Y=J/\zeta$ 满阶。单端由因子分解及所有根整可知，双端先乘单项式，另用根全为单位。若 $|\zeta|=1$，归于 X.132。以下令
$$
        \Delta=eJ^2,\qquad \theta=\|\Delta\|=|\zeta|^2<1,
        \qquad \Delta=4X^3+8+cL^4.
$$
特别地 $Y\mid X^2$ 且其商整。

## 约化与低次误差

取 $3^a$ 为 $\bar X,\bar L$ 可同时抽出的最大参数幂。以 $q=3^i,\ i\le a$ 降阶后的变量 s 记约化为 $x,\ell$。由 $4x^3+8+c\ell^4=0$ 得
$$
         \ell=P^3,\qquad x=A_0 P^4+\gamma,\qquad
         A_0^3=-c,\quad \gamma^3=-8 .
$$
其中 P 满阶 $m=n/(3q)$。这是特征 3 求导的直接结论。最大降阶后 $\partial x\ne0$，其中 $\partial=s\,d/ds$。

取 X.132 第二节的 $u_i,k,u$，这次只用 X 选择层次，最简层仍有 $u_a=1$，(132d) 不变。按指数模 q 分块。以下反复用一条观察。若在余部或求导式中，$\Delta$ 项与 $L^4$ 的线性变动项同时可能出现，却严格支配其余项，则按最大范数约化会得到
$$
                            C=4cP^9 B.
$$
但 C 在原参数中支撑于 $0,\ldots,2w$ 或 $[-2w,2w]$，而 $P(s)^9$ 的次数或宽度已是 $3n$ 或 $6n$，所以 B、C 均零。这也适用于 q 主块相应的缩小支撑。若取 L 的余部，展开中的高次余项因余部范数小于一而严格更小。

## 若 $k=a$

置 $q=3^a$，按 X.132 记 $X_0,L_0,\Delta_0$ 为主块，其余用下标星号。由 (132d) 有 $X^3-X_0^3=o(3)$，由上述观察得 $L_*,\Delta_*=o(3)$。在主块对 s 求 $\partial$，同理 $\|\partial L_0\|,\|\partial\Delta_0\|\le p_0$。除以 3 再约化，将常数 4 并入 C，得
$$
      C=x^2 A+c\ell^3 B,\quad A=\partial x,\quad
      B=\overline{\partial L_0/3}.
$$
A、B、C 的端阶上界分别 $4m,3m,6m$。设 $H=\ell A-xB$，则 $x^2 H=\ell C+8 B$，故 H 的端阶至多 m。但
$$
          H=A_0P^4(P^2\partial P-B)-\gamma B .
$$
单端比较次数，双端比较宽度，可知括号为零。于是 $H=-\gamma P^2\partial P$，不可能满足上界，因为 $\partial P\ne0$。

## 若 $k<a$

置 $q=3^{k+1}$，取 $|\lambda|=u$。仍有
$$
 \overline{X_*/\lambda}=t^{q/3}A_1(s)+t^{2q/3}A_2(s),\qquad s=t^q .
$$
由 X.132 第三节的立方余项估计和本页支撑观察，$\|L_*\|,\|\Delta_*\|\le p_0u$。除以 $3\lambda$ 后取两个非零指数类的约化。对每一类
$$
 C_i=x^2 A_i+c\ell^3 B_i,\qquad B_i=(\overline{L_*/(3\lambda)})_i,\quad
 C_i=(\overline{\Delta_*/(12\lambda)})_i .
$$
A、B、C 的正端上界比上节各少一，负端上界不变。因此 $H_i=\ell A_i-xB_i$ 的支撑至多 $[0,m-1]$ 或 $[-m,m-1]$。写 $H_i=P^3(A_i-A_0 P B_i)-\gamma B_i$，宽度迫使括号为零。故 $H_i=-\gamma B_i,\ A_i=A_0 P B_i$，而
$$
              C_i= A_0\gamma P(\gamma-A_0P^4)B_i.                \tag{133}
$$
令 $Z=\bar Y$（在原 t 坐标中），满阶 w 且 $Z\mid x(t^q)^2$，故 Z 与 (133) 中 B 之外的乘因子互素。

补查全部余类。对 $1\le h<q,\ h\notin\{q/3,2q/3\}$，同样按 $t^h F_h(t^q)$ 分块，$A_h=0$，故 $C_h=c\ell^3B_h$。因 $P^9=\ell^3$ 的次数或宽度为 $9m,18m$，超过 $C_h$ 的 $6m-1,12m-1$ 上界，得到 $B_h=C_h=0$。所以 $\Delta_*/(12\lambda)$ 的约化确实只可能在所列两类上非零。

若 $\theta<p_0u$，两项 $C_i$ 都零，不可能。若 $\theta=p_0u$，$\overline{\Delta/(12\lambda)}$ 是 $Z^2$ 的非零常数倍，其指数只在 $q/3$ 的倍数上。故 Z 本身也只含这些指数（在特征 3 中，若平方是 $3^k$ 次幂，则本身是 $3^k$ 次幂，常数可扩域）。写 $v=t^{q/3}$，对 v 取对数导子，主块不贡献。于是
$$
      Z\mid v C_1(v^3)+2v^2 C_2(v^3).
$$
由互素消去共同乘因子，Z 必整除 $v B_1(v^3)+2v^2 B_2(v^3)$。回到 t，该式支撑在 $[0,mq-1]$ 或 $[-mq,mq-1]$，而 $w\ge5n/6>mq$。故 $B_i=0$。

若 $\theta>p_0u$，则 $Z^2$ 只含 q 倍指数，故 Z 也如此。记 $Y=Y_0+Y_*$。在 $(Y^2)_*=2Y_0Y_*+(Y_*^2)_*$ 中第一项若非零严格占优，故 $\|Y_*\|\le p_0u/\theta$。由 $\Delta=e\zeta^2Y^2$，除以 $12\lambda$ 并取余部约化后，剩下的式子都含因子 Z。因 Z 只有 q 倍指数，(133) 及互素性同样推出 Z 整除 $v B_1(v^3)+v^2 B_2(v^3)$，又不可能。

以上每种情况都将使 $A_1,A_2$ 全零，矛盾。这个改进允许 J 整体缩小任意程度。若 L 与 X 无法同时满阶，证明仍不适用。

审查见 [R99](../certificates/review/R99.md) 与 [B50](../certificates/recheck/B50.md)。
