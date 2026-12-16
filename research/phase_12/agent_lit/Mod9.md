# 任意次数两步切线的模 9 限制

采用 [两步投影](DoubleTangent.md) 的记号，尤其 $P=A/(uv)$，$A\in\mathbb Q[t]$。假定固定规则能给无穷整点，故 $W(P)$ 是非零多项式且 $s(W(P))\le2$。无需假定 $P$ 次数有界。记 $v_3$ 为系数最小 3 进赋值及其在 $\mathbb Q(t)$ 的 Gauss 延拓。

**结论。** 设 $a\not\equiv-1\bmod3$。

- 若 $v_3(P)\ge0$，则 $v_3(P)\ge1$。若还有 $a\equiv1\bmod3$，必有 $U\equiv\pm1\bmod9$。
- 若 $v_3(P)=-k<0$，则 $3^kP$ 的约化是非零多项式，被 $t^2-1$ 整除。若 $a\equiv0\bmod3$ 且 $U\not\equiv\pm4\bmod9$，还被 $t$ 整除。

这说明非零偏移必须在 3 处发生系数退化，不能据此推出高次项恒为零。$a\equiv-1\bmod3$ 的坏约化未处理。

## 1. 三次幂的一级提升

若 $B(t)\in\mathbb Z_{(3)}[t]$ 的约化为 $K^3\ne0$，且 $s(B)\le2$，则
$$
 s(K)\le2,\qquad K\mid \Delta_B=(B-\widetilde K^3)/3\bmod3 .
$$
更精确地，若 $\pi^e\parallel K$，则 $\pi^{\lceil3e/2\rceil}\mid\Delta_B$。这里 $\widetilde K$ 任取整提升。确实，由 Gauss 引理 $B=Y^2Q$ 可取系数 3 整，$\deg Q\le2$，且二者本原。给定 $\pi$ 及其任一整提升 $\tilde\pi$，写 $r=\operatorname{ord}_\pi\bar Y,\ s=\operatorname{ord}_\pi\bar Q$，则 $2r+s=3e$。用 $\tilde\pi^r Y_0,\tilde\pi^s Q_0$ 提升两个约化式。原 $B$ 与这两个提升之平方乘积之差除以 3 后被 $\pi^{\min(r+s,2r)}$ 整除。对 $e\ge2$，$s\le2$ 给出所需下界。对 $e=1$，由奇偶必有 $s=1,r=1$，亦成立。该提升乘积与 $\widetilde K^3$ 可取有公共因子 $\tilde\pi^{3e}$，且换 $\widetilde K$ 不改模 9 的立方。因此结论成立。

## 2. 约化的形状

同时改变 $U,V$ 的符号仅改变 $W$ 符号，保留 $s(W)$。故可设 $U\equiv1\bmod3$。此时 $f,U,V,G_0$ 为 3 进单位，$h,D_0,R_0,S_0$ 都约化为零。由 $u=U(1+(h+t)D/2)$、$v=V(1+(h-t)D/2)$ 可知模 3 时 $u,v$ 各为一次式之立方，两个根分别为 $1,-1$，不重合，故首项为单位且两式互素。设 $c^3=\overline{uv},\ \ell^3=\overline{u+v},\ d^3=\overline{u-v}$，得

| $a\bmod3$ | $c$ | $\ell$ | $m=dc$ |
|---|---|---|---|
|0|$1-t^2$|$-1$|$t^3-t$|
|1|$t^2-1$|$t$|$1-t^2$|

令 $k=\max(0,-v_3(P))$，$H=\overline{3^k P}$。它实际为多项式。由两步投影中 $A$ 的同余表，在 $u$ 处无极时 $A\equiv0\bmod u$，有极时 $A\equiv -vR_0\bmod u$，后者在模 3 也为零。乘 $3^k$ 后约化仍成立，因为 $u$ 首项为单位。$v$ 处同理，故 $\overline{3^k A}$ 被 $\overline{uv}$ 整除。

## 3. 非负赋值

令 $k=0$。第二步独立参数记作 $Z$，则
$$
 W(Z)=u+v+(R_0+S_0+(u-v)Z)((R_0+uZ)(S_0-vZ)-3b)
 \equiv(\ell-mZ)^3\bmod3.
$$
定义
$$
 \Phi(Z)=\big(W(Z)-(\tilde\ell-\tilde m Z)^3\big)/3\bmod3.
$$
此式为多项式。代入 $P$ 后 $K=\ell-mH\ne0$，且 $\Delta_{W(P)}=\Phi(H)$，因为不同提升的立方模 9 相同。这一步可在 Gauss 赋值环中完成，最后两边都落回 $\mathbb F_3[t]$。由 $K\mid\Phi(H)$，且 $m$ 与 $K$ 互素，得
$$
 K\mid J(t)=m^3\Phi(\ell/m).
$$
以 $L=1+t^6+t^{12}=(t^2-1)^6$ 记，直接按 $a^3\bmod9$、$U\bmod9$ 展开得

| $a\bmod3$ | $J$ | $U\equiv1,4,7\bmod9$ 依次对应的 $\kappa$ |
|---|---|---|
|0|$\kappa L-t^3+t^7+t^{11}$|$1,0,-1$|
|1|$\kappa L-t^3(1+t^2+t^4+t^6)$|$0,-1,1$|

第一行 $J'=t^6(1-t^4)$。在 $t^2=-1$ 处 $J=\kappa-t\ne0$，在 $t=\pm1$ 处也非零。因 $K(0)=-1$，故 $K$ 无重根，进而 $\deg K\le2$。而 $m$ 为三次，迫使 $H=0$。

第二行 $J'=t^4(1-t^2)$，且 $K(\pm1)=\pm1$。若 $\kappa\ne0$，则 $K$ 无重根，故 $H$ 是常数。$H=0$ 时 $K=t\nmid J$，$H=\pm1$ 时 $K=t\pm(t^2-1)$ 整除 $t^4+1$，与 $\kappa L$ 互素，仍不能整除 $J$。故 $\kappa=0$，即 $U\equiv1\bmod9$。

此时
$$
 J=-t^3(t^2+1)(t^2+t-1)(t^2-t-1).
$$
由 $s(K)\le2$、$K(\pm1)=\pm1$ 知，除 $K=t$ 外仅剩下表。表中最后一栏由 $\Phi(H)$ 直接取低次项或展开得到。

| $K$ | $H$ | $\Phi(H)$ |
|---|---|---|
|$t^3$|$t$|在零点的阶为 3|
|$t\pm(t^2-1)$|$\pm1$|$K(t\mp1)^6$|
|$t^2(t\pm(t^2-1))$|$t\pm t^2$|在零点的阶为 2|

第一行需要阶至少 5，第二行需要 $K^2$ 整除，第三行需要阶至少 3，均与表矛盾。于是 $K=t$，仍有 $H=0$。

## 4. 负赋值

令 $k>0$。归一化取 $B=3^{3k}W(P)$，则 $K=-mH$。因 $W(Z)$ 的一次、二次系数模 3 都为零，
$$
 \Delta_B=\frac{-(u-v)uv+\tilde m^3}{3}\,H^3\bmod3 .
$$
在 $t=\pm1$ 处，$uv=b^3-2$ 被 3 整除，但模 9 不可能为零，$u-v$ 是单位，$\tilde m^3$ 被 27 整除。因此 $K\mid\Delta_B$ 强制 $H(\pm1)=0$。若 $a\equiv0\bmod3$，则还可在 $t=0$ 处检验，此时 $uv$ 为单位、$u-v=(U-V)G_0$。除 $U^2\equiv f\equiv7\bmod9$ 即 $U\equiv\pm4\bmod9$ 外，$U-V$ 的 3 进赋值等于 1。由此得 $H(0)=0$。

[整数系数复核程序](CheckMod9.py) 逐项在 $(\mathbb Z/9\mathbb Z)[t]$ 中核验两个表。运行 `python -B CheckMod9.py`，应输出 `18 cases verified over Z/9Z`。
