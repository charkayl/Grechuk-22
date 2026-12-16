# X.125　跨所有纵因子的三倍整输出

**外部前提仅用 [X.79](Radical_Transfer.md) 的整数 $\mathrm{ABC}_{\mathbb Z}$**。在采纳其有效版本时本页给出有效有限性。未在本机重放该外部证明。此处不需 VQ，不保留未定的例外曲线。

取 $t=u=-z$ 或 $t=v=z+y^2$，故 $t y^2=x^3+t^2-2$，$t\ne0$。在任一这样的固定纤维以无穷远为原点取三倍或负三倍，从任意有理仿射点出发，要求输出为原曲面的仿射整数点。跨所有 t 的输入输出点对只有有限多个。注意输入纵坐标可以有分母。

## 从三倍分母提取完整立方

t 必整。记输入为 $(x_0,y_0)$、输出横坐标 $x_1$，$D=t^2-2\ne0$。在含 $\sqrt{-t}$ 的域使用 $X=-x,\ Y=\sqrt{-t}\,y,\ Y^2=X^3-D$。由 [X.80](Radical_Transfer.md) 的逆向整性 $x_0$ 整，也可只用下述有理商及清分母。$y_0=0$ 时输出仍然是有序二扭，$t^2+x_0^3=2$，由固定光滑三次的整点有限或 X.79 的 (1) 及其证明有界。$x_0=0$ 不会给仿射三倍。

把 $x_0^3/D=a/b$ 约分，$b>0,\ (a,b)=1$，置 $c=a+4b$。三倍式为
$$
  \frac{x_1^3}{D}=\frac{(a^3-96a^2b+48ab^2+64b^3)^3}{729b a^2 c^6}.
$$
c 不能为零。原始分母与分子的公因子只损固定常数，因在 $b=0,a=0,c=0$ 时括号分别为 $a^3,64b^3,-1728b^3$（最后一常数按直接代入），且 $a,b$ 互素。故存在绝对有效整数 M 使 $b a^2 c^6\mid M D$。取
$$
           \lambda=\frac{x_0}{ac^2}\in\mathbb Q^\times,\qquad
           D=a^2 b c^6\lambda^3,\qquad x_0=a c^2\lambda .            \tag{125a}
$$
于是 $M\lambda^3$ 整，特别 $M\lambda$ 整，分母统一有界。以下把固定坏素数或 M 的因子放入常数。

## 输入平方类给两个上界

置 $U=|t|,\ A=|a|,\ B=b,\ C=|c|,\ L=\max(1,|\lambda|),\ H=\max(A,B)$。可设 $U\ge2$，小 t 由 (125a) 各因子有正下界直接处理。则
$$
 U^2\asymp A^2 B C^6 L^3,\qquad \operatorname{rad}|D|\ll A B C L.
$$
记 $e=|\operatorname{sf}(t)|$。由
$$
       t y_0^2=D(a+b)/b
$$
得对每个 $p\mid e,\ p\ne2$，因 $D,b$ 在 p 为单位，必有 $p\mid a+b$。这里用到 $y_0\ne0$，其有理分母不影响阶的奇偶性。于是 $x_0^3\equiv2\bmod p$。同时 $3a\equiv-c\bmod(a+b)$，故对 $p\nmid 6M$ 得 $c^9\lambda^3\equiv-54\bmod p$。整数分母可统一清除，而 $(c^3\lambda)^3+54\ne0$，因为 54 不是有理立方。因此
$$
                         e\ll\min(H,C^9 L^3).                     \tag{125b}
$$

## 两个不等式没有共同的无界方向

由 $\operatorname{rad}|t|\le\sqrt{Ue}$，对 $t^2=D+2$ 用整数 abc（公共因子至多 2），任意 $\eta>0$ 得
$$
 U^{3/2-\eta}\ll_\eta \sqrt e\, A B C L .
$$
取四次方并用 (125a) 消去 $U^6$。重新选择任意小容差，得
$$
             A^2 C^{14} L^5 \ll_\eta B e^2 U^\eta.               \tag{125c}
$$
若 $C\ge H/2$，取 $e\ll H$，得 $H^{11}L^5\ll U^\eta$，而 $U^2\ll H^9 L^3$，给出绝对界。

若 $C<H/2$，则 $A\asymp B\asymp H$。用 (125b) 两个上界分别得到
$$
        C^{14}L^5\ll H U^\eta,\qquad H\ll C^4 L U^\eta.
$$
故 $C^{10}L^4\ll U^{2\eta}$，并有
$$
 U^2\ll H^3 C^6 L^3\ll C^{18}L^6 U^{3\eta}\ll U^{7\eta}.
$$
例如取 $\eta=1/10$ 即矛盾于 U 无界。由 (125a) 和有界分母，a、b、c、$\lambda$ 均有界，再由输入方程和三倍式恢复所有可能点对。这个证明没有假定输入本身是整点，也没有从每条纤维分别有限推出并集有限。

## 独立核查补记

[C54](../certificates/compute/C54/README.md) 核验了三倍式及 $27x_0^3+c^9\lambda^3=4(a+b)c^6\lambda^3(7a^2-4ab+16b^2)$。[R92](../certificates/review/R92.md) 给出的逆向整性短证如下。若某素数有 $v_p(x_0)<0$，则 $v_p(b)=v_p(D)-3v_p(x_0)>v_p(D)$，a、c 及三倍分子的括号均为单位。输出商赋值严格小于 $-v_p(D)$，与 $x_1$ 整矛盾，含 2、3 在内。

[B46 第一、二节](../certificates/recheck/B46.md) 给出可取的 $M=64^3\,1728^6$。实际只需 $(F,b)=1,\ (F,a)\mid64,\ (F,c)\mid1728$，其中 F 为三倍括号，按素数估计 $(F^3,ba^2c^6)$ 即得。$y_0=0$ 时在 X.79 (1) 取 $e=1,\ J=2t,\ X=-x_0,\ D_0=8$ 可用同一外部前提给有效界。
