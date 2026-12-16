# X.37 · 单项因子分支的二次域矛盾

[接触锥 X.34](Contact_Quadric.md) 的两端极阶、实二次共轭、函数域生成和有理种子假设下，(35) 必有 $a\ne0$。以下仅要求端点为不同的非有理二次共轭点、双覆盖有有理仿射参数，实性与整性对排除不必使用。

假设 $a=0$，则 $b\ne0$，$R^2-\delta Y^2=b$。在两端之外两因子皆正则，其积为非零常数，故在 Laurent 环中均为单项式。取 $t$ 有共轭 $1/t$，必要时交换两端，得
$$
 Y=p t^3+\bar p/t^3,\qquad R=\sqrt\delta(p t^3-\bar p/t^3),\qquad
 K=YR+B_0Y^2+c x+D_0 .
$$
这里 $p\in L^\times,\ L=\mathbb Q(\sqrt\delta)$，$c,B_0,D_0$ 有理。令
$A=B_0+\sqrt\delta,\ C=\bar A,\ n=p\bar p,\ j_0=2B_0 n+D_0$。故 $A,C$ 均非 $0,\pm1$，且 $A\ne C$。设 $s=t^2,\ Z=s^3$，则
$$
 \begin{split}
 P=Y^2&=p^2Z+2n+\bar p^2/Z,\qquad J_0=K-cx=Ap^2Z+j_0+C\bar p^2/Z,\\
 x&=\alpha s^2+\beta s+\gamma+\bar\beta/s+\bar\alpha/s^2
 \end{split}
$$
其中 $\alpha\ne0$，$\gamma$ 有理。最后一式来自双覆盖对合 $t\mapsto-t$ 与极阶四。

## 三次共轭

按 [R24](../certificates/review/Laurent_Pair_Audit.md) 的轨道计算，$x$ 不在 $L(\zeta_3)(Z)$，所以它与另外两个 $s\mapsto\zeta_3s$ 共轭恰为
$$
            4X^3+c^2 X^2+2cJ_0 X+J_0^2-P^2-8
$$
的三根。比较和、两两之积、乘积，使用
$N(\gamma+a_1 s+a_2s^2)=\gamma^3+a_1^3Z+a_2^3Z^2-3\gamma a_1a_2 Z$，其中 $a_1=\beta+\bar\alpha/Z,\ a_2=\alpha+\bar\beta/Z$，得
$$
\begin{split}
 \gamma&=-c^2/12,\qquad 6\alpha\beta=-cAp^2,\qquad
 3\gamma^2-3(N\alpha+N\beta)=c j_0/2,\\
 \alpha^3&=(1-A^2)p^4/4,\qquad
 \beta^3+3\alpha^2\bar\beta-3\gamma\alpha\beta=p^2(n-Aj_0/2).
\end{split}
$$
这里 $N\alpha,N\beta$ 为二次域范数。若 $c=0$，则 $\gamma=\beta=0$ 后 $N\alpha=0$，不可能。

## 差的平方

设
$$
 \mu=AC,\quad J=(1-A^2)(1-C^2),\quad
 r=N\alpha/c^4,\quad t_0=n/c^3,\quad h=t_0^2/(4r).
$$
$J,r,t_0,h$ 都是非零有理数。取范数依次得
$$
 16r^3=J t_0^4,\qquad r=Jh^2,\qquad
 N\beta/c^4=\mu h/9,\qquad j_0/c^3=1/24-6(r+\mu h/9).
$$
上面最后一个共轭系数式除以 $p^2 c^3$，有
$$
 \begin{split}
 t_0
 &= -\frac{A^3}{54(1-A^2)}-\frac{C(1-A^2)t_0^2}{8r}
          -\frac{A}{24}+\frac{Aj_0}{2c^3}\\
 &= -\frac A{432}-3Ar-\frac A{54(1-A^2)}
                   +\frac{(\mu A-3C)h}{6}.
 \end{split}
$$
因为 $A/(1-A^2)=(A-\mu C)/J$，减去共轭式，除以 $A-C$，得到
$$
      -1/432-3Jh^2-(1+\mu)/(54J)+(\mu+3)h/6=0 .
$$
令 $z_0=27Jh$，于是
$9J=-16z_0^2+24(\mu+3)z_0-72(\mu+1)$。这强制
$$
         (A-C)^2=(\mu-1)^2-J=(\mu+3-4z_0/3)^2 .
$$
左边 $4\delta$ 不是有理平方，右边却是有理平方。矛盾。

**进一步放宽。** 按 [R26](../certificates/review/Pure_Ends_Audit.md)，即使没有有理种子，两端全分歧仍使覆盖上有两个 $L$ 点。在 $L$ 上取零极坐标后，$\sigma(t)=\kappa/t,\ \kappa\in\mathbb Q^\times$（因为 $\sigma^2=1$）。把 $\bar p,\bar\alpha,\bar\beta$ 在负幂系数中分别换为 $\kappa^3\bar p,\kappa^4\bar\alpha,\kappa^2\bar\beta$，并把 $n,N\alpha,N\beta$ 换成正负幂系数之积。它们都仍有理，逐式计算不变。得到同一矛盾。

此结论关于的是单项因子条件 $R^2-\delta Y^2=b$。不能仅因 $Y$ 恰好只含两项就认定已满足该条件。
