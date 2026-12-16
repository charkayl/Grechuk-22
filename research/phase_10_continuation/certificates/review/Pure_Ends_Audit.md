# R26｜$a=0$ 双端分支的排除

**X.34 的非分裂二次双端 $(2,3,3)$ 情形下，$a=0$ 不可能。** 三次根轨道的迹、第二对称和及范数最高两层足以给出矛盾。证明可以保留端点参数共轭时的一般常数，因此无需整种子或有理种子。虚二次共轭端同样适用，只须 $\delta\in\mathbb Q^\times$ 为非平方。

## 1. 与种子无关的 Laurent 设定

沿 X.34 设 $Y^2=P=u+v,\ R=rY$，并写 $K=YR+B_0Y^2+cx+D_0$，$c=C_0$。在 $a=0$ 时有 $R^2-\delta Y^2=b$。在 $L=\mathbb Q(\sqrt\delta)$ 取
$$
 U=\frac{Y+R/\sqrt\delta}{2},\qquad
 V=\frac{Y-R/\sqrt\delta}{2},\qquad A=B_0+\sqrt\delta,\quad C=\bar A .
$$
$U,V$ 被共轭交换，$UV=-b/(4\delta)$。若 $b=0$，在几何整覆盖的函数域中有一个因子恒零，共轭随即迫使另一个也恒零，与 $Y$ 非零矛盾。故 $UV$ 为非零常数。特别 $A,C$ 非有理且不同，$A,C\notin\{0,1,-1\}$。

有限零阶全偶与两个三阶极点使平方根覆盖只在两端全分歧，几何亏格零。基变到 $L$ 后，两端提升各为 $L$-点，因此可选此覆盖上的参数 $T$，令这两点为 $0,\infty$。常数共轭交换两端，所以对参数的半线性作用是 $\sigma(T)=\kappa/T$，由 $\sigma^2=1$ 知 $\kappa\in\mathbb Q^\times$。有理种子若存在，可取 $\kappa=1$，下文不作此选择。几何双盖对合固定两端各自，因此作用为 $T\mapsto-T$。

$Y,R$ 在有限处正则，因其平方皆正则。所以 $U,V$ 是 $L[T,T^{-1}]$ 中的单位。其沿端点的指数由 $Y$ 恰三阶极决定。选定方向后写 $U=pT^3,\ V=q/T^3$，其中 $p\in L^\times,\ q=\kappa^3\bar p$ 且 $n=pq\in\mathbb Q^\times$。令 $S=T^2,\ Z=S^3$。由 $x$ 对合不变且两端各极阶四，有
$$
 x=\alpha S^2+\beta S+\gamma+\widetilde\beta/S+\widetilde\alpha/S^2,
 \quad
 \widetilde\alpha=\kappa^4\bar\alpha,\quad
 \widetilde\beta=\kappa^2\bar\beta,\quad
 \gamma\in\mathbb Q,\ \alpha\ne0.
$$
记 $R_\alpha=\alpha\widetilde\alpha$ 和 $R_\beta=\beta\widetilde\beta$，两者皆有理，前者非零。当 $\kappa=1$ 时正好是原稿中的二次范数。

## 2. 独立恢复三次轨道的必要式

定义 $j_0=2B_0n+D_0$。则
$$
 P=p^2 Z+2n+q^2/Z,\qquad J_0=Ap^2 Z+j_0+Cq^2/Z,\qquad K=J_0+cx.
$$
所以 $x$ 满足
$$
 4X^3+c^2X^2+2cJ_0X+J_0^2-P^2-8=0 .
$$
在 $L(\zeta_3)(Z)$ 上，$S$ 由 $S^3=Z$ 生成三次扩张（$Z=0$ 的阶为 1），其循环自同构以 $\zeta_3$ 乘 $S$。在基 $1,S,S^2$ 中，
$$
 x=\gamma+(\beta+\widetilde\alpha/Z)S+(\alpha+\widetilde\beta/Z)S^2 .
$$
由于 $\alpha\ne0$，后一系数不恒零，故 $x$ 不在底域，三个轨道元素恰为三次式的三根。

比较根的和与第二对称和，得
$$
 \gamma=-c^2/12,\qquad 6\alpha\beta=-cAp^2,\qquad
 3\gamma^2-3(R_\alpha+R_\beta)=cj_0/2.
$$
同理有 $6\widetilde\alpha\widetilde\beta=-c C q^2$。若 $c=0$，前两式迫使 $\gamma=\beta=0$，第三式随即迫使 $R_\alpha=0$，矛盾。故 $c\ne0$。

三次轨道的范数式给与 $Z^2,Z$ 对应的系数
$$
 \alpha^3=(1-A^2)p^4/4,\qquad
 \beta^3+3\alpha^2\widetilde\beta-3\gamma\alpha\beta
   =p^2(n-Aj_0/2).
$$
负二次系数同理给 $\widetilde\alpha^3=(1-C^2)q^4/4$。这些可直接用 $\operatorname{Nm}(\gamma+BS+C_1S^2)=\gamma^3+B^3Z+C_1^3Z^2-3\gamma BC_1Z$ 展开。到此不必使用常数系数等式。

## 3. 消去至完全平方

记 $\mu=AC,\ J=(1-A^2)(1-C^2)$，两者有理且 $J\ne0$。令
$$
 r=R_\alpha/c^4,\qquad t=n/c^3,\qquad h=t^2/(4r).
$$
均为有理数，分母和 $r,t$ 均非零。两端的最高范数系数相乘给 $R_\alpha^3=J n^4/16$，而两端 $\alpha\beta$ 关系相乘给 $R_\alpha R_\beta=c^2\mu n^2/36$。所以
$$
 r=Jh^2,\qquad R_\beta/c^4=\mu h/9,\qquad
 j_0/c^3=1/24-6(r+\mu h/9).
$$

将 $Z^1$ 等式除以 $p^2c^3$。左侧三项分别是
$$
 -\frac{A^3}{54(1-A^2)},\qquad
 -\frac{C(1-A^2)h}{2},\qquad
 -\frac{A}{24}.
$$
第二项用 $\widetilde\beta=-c C q^2/(6\widetilde\alpha)$ 与 $q^2/p^2=n^2/p^4$。右侧为 $t-A j_0/(2c^3)$。代入 $j_0/c^3$ 后整理确得
$$
 t=-A/432-3Ar-\frac{A}{54(1-A^2)}
           +\frac{(\mu A-3C)h}{6}.
$$

$t,r,h,\mu,J$ 有理，故取共轭并相减。因为
$$
 \frac{A}{1-A^2}-\frac{C}{1-C^2}
   = (A-C)\frac{1+\mu}{J},
$$
除以 $A-C\ne0$ 后得到
$$
 0=-1/432-3Jh^2+\frac{(\mu+3)h}{6}-\frac{\mu+1}{54J}.
$$
记 $z_0=27Jh$，乘 $3888J$ 得
$$
 9J=-16z_0^2+24(\mu+3)z_0-72(\mu+1).
$$
最后由 $J=(\mu-1)^2-(A-C)^2$，
$$
 (A-C)^2=(\mu-1)^2-J
          =\left(\mu+3-\frac{4z_0}{3}\right)^2 .
$$
右边是有理平方，左边为 $4\delta$，违背 $\delta$ 有理非平方。整个排除只依赖 X.34 的双端截面形状、有限处全偶和二次共轭端；没有调用 X.35 的 $a\ne0$ 缩放、最后的范数算术检验或任何大消元。
