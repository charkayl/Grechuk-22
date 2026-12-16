# R24｜X.35 的 Laurent 对、反向种子及常数乘积分支

**X.35 的隐式化、(39)–(40) 及范数种子恢复均成立。** 反向时给出范数等式是有理参数化的条件，尚须在范数一环面上找整坐标值。对 $a=0$，可严格降为三次根轨道，并直接排除 $C_0=0$。

## 1. 对合与正规化变元

将 X.34 的原正规形写成 $R^2-\delta Y^2=ax+b$，$K=YR+B_0 Y^2+C_0x+D_0$。由 $U=(Y+R/\sqrt\delta)/2,\ V=(Y-R/\sqrt\delta)/2$ 得
$$
 Y=U+V,\quad R=\sqrt\delta(U-V),\quad
 x=eUV+f,\quad K=A U^2+B UV+C V^2+d
$$
及文中所有常数公式。此处 $A=B_0+\sqrt\delta,\ C=B_0-\sqrt\delta$ 非有理，故不为 $0,\pm1$。有理种子将端点归一到 $t=0,\infty$，并将种子置于 $t=1$。常数域共轭交换两端，唯一可能的共轭作用是 $t\mapsto1/t$。双盖对合逐个固定两端，且非平凡，故在 $t$ 上是 $t\mapsto-t$。于是 $Y,R,U,V$ 为奇 Laurent 函数。$a\ne0$ 时两因子乘积的每端极阶为四，而一因子首项抵消、另一因子达三阶，故两因子极阶对为 $3,1$ 和 $1,3$。所以 $U=p_0t^3+q_0t+r_0/t,\ V=\bar U(1/t)$，且 $p_0r_0\ne0$。

取任何 $\kappa$ 使 $\kappa^2=e^3$，令 $S=\kappa\bar r_0t$。直接代入可见
$$
 p=\frac{p_0}{e^3\bar r_0^3},\quad Q=\frac{q_0}{\bar r_0},\quad
 M=e^3r_0\bar r_0,\qquad
 U'=pS^3+QS+M/S,\quad V'=\bar pM^3/S^3+\bar QM/S+S .
$$
即使 $e<0$，$p,Q\in L,\ M\in\mathbb Q^\times$ 仍成立，代数闭包中的 $\kappa$ 只负责中间换元。平方、立方和四次幂分别相当于乘以 $e^6$，故 (38) 的常数 $8e^6$ 和 $F=e^2 f,D=e^3d$ 正确。

## 2. 结果式与全部系数

C10 位置 $(p,w,q,v,h,r)$ 对应 $(p,\bar pM^3,Q,\bar QM,1,M)$，由两条清分母后的四次式可以直接检查。两投影的极除子总次数均为四。尤其双有理性可独立从极阶证明：参数无穷两端的 $(U',V')$ 极阶分别为 $(3,1),(1,3)$。若映到像归一化的同一点，两对极阶必为整数倍，矛盾。每个端点的纤维只能包含同一端，因为 $U',V'$ 在其余参数都正则。又各有一个极阶 1，迫使分歧指数 1，故到像的总次数为 1。这个退化检查不依赖原来的函数域生成假设。

因而不可约隐式方程双次数恰为 $(4,4)$。结果式乘 $-4/(p\bar p M^3)$ 后非零且 $R_{33}=4$。它与 (38) 减去右端所得多项式都在参数像上消失，双次数均不超过 $(4,4)$，所以都只是这一不可约方程的常数倍。相同 $U'^3V'^3$ 系数决定比例为 1。

在本地独立计算了两个一般四次式的符号结果式，正式支持只有常数、三个二次、五个四次和 $U'^3V'^3$ 项，得到 C10 的所有首层和次首层系数。乘稿中归一系数后，$R_{40}=-4/p,\ R_{04}=-4/\bar p$，从而 $p=1/i,\bar p=1/j$。$R_{31}=4iQ-12M\bar Q,\ R_{13}=4j\bar Q-12MQ$ 正好给 (39)。直接展开 (38)，其它系数依次为 $B^2+2AC+12F-6,\ 2AD,\ 2CD,\ 2BD+12F^2,\ D^2+4F^3-8e^6$，所以 (40) 既必要又足以给 Laurent 恒等式，没有漏项。

$\Delta_0\ne0$ 时 $Q,\bar Q$ 为 $B$ 的一次式。由于 $\overline{R_{ij}}=R_{ji}$（可由 $\bar S$ 对应 $M/S$ 和唯一归一化隐式方程看出），确定的 $F$ 为有理，且 $2AD=R_{20},2CD=R_{02}$ 一并成立时 $D$ 为有理。这个相容性给至多三次，下一混合式给至多四次。常数式仍必须检查。若 $\Delta_0=0$，直接保留两线性条件和 (40) 即可，不能用一般分支的除法。

## 3. 范数与种子反向

给定这些恒等式，取 $e\in\mathbb Q^\times$ 及 $r_0\in L^\times$ 满足 $N(r_0)=M/e^3$，反换元得
$$
 U=p e^3\bar r_0^3t^3+Q\bar r_0t+r_0/t,\qquad V=\bar U(1/t).
$$
这正是所需逆向公式，且 $(x,Y,K)$ 在 $t\mapsto1/t$ 的半线性共轭下固定。若 $t=\tau\in L^\times,\ N(\tau)=1$，坐标均为有理。只需实际核 $x,Y$ 为整数即可：恒等式从这两者给 $K^2=Y^4+8-4x^3\in\mathbb Z$，而 $K\in\mathbb Q$ 故 $K\in\mathbb Z$；模 4 又给 $K\equiv Y^2\bmod2$，所以 $z=(K-Y^2)/2$ 整。若已有整种子 $\tau$，重参数 $t=\tau t'$ 等价于用 $r'_0=r_0/\tau$，其范数相同并让种子成为 $t'=1$。范数方程本身不会给出一个整坐标值。

几何上，$x,Y,K$ 可恢复 $U,V$，因为 $Y$ 非零函数且 $RY=K-B_0Y^2-C_0x-D_0$。预期覆盖是 Laurent 参数的双有理像，而取 $Y\mapsto-Y$ 的商由 $t\mapsto-t$ 给出。$x$ 在覆盖两端恰极阶四；$Y$ 各三，$K$ 与 $Y^2$ 各六。$K/Y^2$ 在两端值 $A,C\ne\pm1$，所以因子都达六阶。商上的极阶为 $(2,3,3)$，且有限处 $Y^2$ 的下降零阶为偶数，因为对合仅在两端分歧。因而在有整种子时，所恢复的是原来要求的几何形状，而不仅是一个形式等式。

## 4. $a=0$ 的三次根轨道

这一分支从 X.34 重新起步，不能沿用含 $1/a$ 的 $e,f$。仍令 $Y=y,\ R=ry$，于是 $R^2-\delta Y^2=b\ne0$。以上 $U,V$ 定义给 $UV=-b/(4\delta)\in\mathbb Q^\times$，两者在有限处正则，是 Laurent 环中互为常数倍倒数的单位。因 $Y$ 在两端极阶三，可定向写 $U=p t^3,\ V=\bar p/t^3$，$p\ne0$。

$x$ 在对合 $t\mapsto-t$ 下固定且两端极阶四，故令 $s=t^2,\ z=s^3$，有
$$
 x=\alpha s^2+\beta s+\gamma+\bar\beta/s+\bar\alpha/s^2,
 \quad \gamma\in\mathbb Q,\quad \alpha\ne0.
$$
记 $n=N(p),\ c=C_0,\ j_0=2B_0 n+D_0$，并设
$$
 P(z)=p^2z+2n+\bar p^2/z,\qquad
 J_0(z)=Ap^2z+j_0+C\bar p^2/z.
$$
则 $P=Y^2,\ K=J_0+c x$。在 $L(\zeta_3)(z)$ 上，$s$ 的三次扩张由单零处的阶保证确为三次，并有自同构 $s\mapsto\zeta_3s$。且
$$
 x=\gamma+(\beta+\bar\alpha/z)s+(\alpha+\bar\beta/z)s^2
$$
不在底域。于是 $x(s),x(\zeta_3s),x(\zeta_3^2s)$ 正是
$$
 4X^3+c^2X^2+2cJ_0(z)X+J_0(z)^2-P(z)^2-8
$$
的三根。比较前两个对称和给
$$
 \gamma=-c^2/12,\qquad 6\alpha\beta=-cAp^2,\qquad
 3\gamma^2-3\bigl(N(\alpha)+N(\beta)\bigr)=c j_0/2.
$$
若 $c=0$，这些依次给 $\gamma=0,\ \beta=0,\ N(\alpha)=0$，矛盾。进一步第三对称和可用三次扩张范数的标准式
$$
 N(\gamma+B s+C_1s^2)=\gamma^3+ B^3 z+C_1^3 z^2-3\gamma B C_1 z
$$
直接展开，其中 $B=\beta+\bar\alpha/z,\ C_1=\alpha+\bar\beta/z$。其 $z^2,z,1$ 系数分别满足
$$
 \begin{aligned}
 \alpha^3 &=(1-A^2)p^4/4,\\
 \beta^3+3\alpha^2\bar\beta-3\gamma\alpha\beta
   &=p^2(n-Aj_0/2),\\
 \gamma^3+3\beta^2\bar\alpha+3\alpha\bar\beta^2
       -3\gamma(N(\alpha)+N(\beta))
   &=\bigl(8+(6-2AC)n^2-j_0^2\bigr)/4.
 \end{aligned}
$$
负幂条件是相应共轭。轨道和范数系数也用三维乘法矩阵独立核验。这给出不依赖四次隐式化的有限方程，未据此断言满足全部条件或排除本分支。
