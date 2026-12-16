# X.35 · 双端两条 Laurent 式的消元和反向检验

只取 [X.34](Contact_Quadric.md) 的 (35) 中 $a\ne0$ 分支，具有双覆盖归一化有理种子，且满足球面两端极阶和函数域生成假设。为避免符号混淆，这里将 (35) 中的 $B,C,D_0$ 临时记作 $B_0,C_0,D_0$。

令 $U=(Y+R/\sqrt\delta)/2,\ V=(Y-R/\sqrt\delta)/2$（与 X.34 射影坐标不同）。则
$$
 y=U+V,\quad x=eUV+f,\quad K=A U^2+B UV+C V^2+d,\qquad
 e=-4\delta/a,\ f=-b/a,\quad
 A=B_0+\sqrt\delta,\ C=\bar A,\ B=2B_0+C_0 e,\ d=C_0f+D_0.
$$
这里 $L=\mathbb Q(\sqrt\delta)$ 为实二次域，$A\ne C,\ A,C\notin\{0,\pm1\}$。$e,f,d,B$ 有理，$e\ne0$。若 $U=p_0t^3+q_0t+r_0/t,\ V=\bar U(1/t)$（共轭仅作用于系数），令
$$
 S=e^{3/2}\bar r_0 t,\quad M=e^3r_0\bar r_0,\quad
 U'=e^{3/2}U,\quad V'=e^{3/2}V,\quad F=e^2 f,\quad D=e^3d .
$$
可在代数闭包任取一个平方根，最终式只用有理和二次域元素。则 $M\in\mathbb Q^\times$，有
$$
 U'=p S^3+Q S+M/S,\qquad V'=\bar p M^3/S^3+\bar Q M/S+S.
$$
所求恒等式为
$$
 (A U'^2+B U'V'+C V'^2+D)^2+4(U'V'+F)^3-(U'+V')^4=8e^6 .       \tag{38}
$$

**隐式化。** 用 C10 的二元结果式〔原档〕，其中六位置 $(p,w,q,v,h,r)$ 分别填入
$(p,\bar p M^3,Q,\bar Q M,1,M)$，并整体乘以 $-4/(p\bar p M^3)$，记所得系数为 $R_{ij}$，第一个指标对应 $U'$。该多项式就是 (38) 左边减右边。事实上它在参数像上为零，$R_{33}=4$。两投影次数均为四，而 $U,V$ 由公式恢复 $x,K,y$，故到像双有理。其不可约隐式方程双次数为 $(4,4)$，两个多项式的双次数皆不超过此值，最高项又相同，所以恒等。即使不预设双有理，从 $U'$ 在一个端点的极阶为 1、另一端 $V'$ 极阶为 1、两者极阶比不同，也可得每个端点在像的正规化上只有一个原像且无分歧，故映射次数为 1。

**全部系数。** 令 $i=(1-A^2)/4,\ j=(1-C^2)/4,\ \Delta_0=ij-9M^2$。用首两对等式求出
$$
 p=1/i,\quad \bar p=1/j,\qquad
 iQ-3M\bar Q=(AB-2)/2,\qquad j\bar Q-3M Q=(CB-2)/2.              \tag{39}
$$
其余严格等价于
$$
 \begin{split}
 12F&=R_{22}+6-B^2-2AC,\qquad 2AD=R_{20},\\
 2CD&=R_{02},\qquad 2BD+12F^2=R_{11},\\
 8e^6&=D^2+4F^3-R_{00}.                                         \tag{40}
 \end{split}
$$
反向只须将 (38) 代入，即为代数恒等式。算术反向要先有 $e\in\mathbb Q^\times$ 和 $r_0\in L^\times$ 使 $N_{L/\mathbb Q}(r_0)=M/e^3$。令 $t$ 的共轭为 $1/t$，则
$$
 U=p e^3\bar r_0^3 t^3+Q\bar r_0 t+r_0/t,\qquad V=\bar U(1/t).
$$
从 $f=F/e^2,\ d=D/e^3$ 按首式恢复 $x,y,K$，取 $z=(K-y^2)/2$。只有当某个范数一的有理参数给出整点，才能按 X.25 得到无限轨道。反过来任一有理整种子可以更换 $r_0$ 使种子成为 $t=1$。

**一般分支。** $\Delta_0\ne0$ 时按 (39) 解两个线性未知量，(40) 第一行定 $F,D$，第二行成为两个关于 $B$ 的次数至多三、四的方程。精确系数见 lead/quartic_reduce.py、quartic_P.txt、quartic_L.txt；第三行仍须检验。消去 $B$ 的结果式仅为必要条件，见 quartic_elim.py、quartic_res.txt，不需要假定其最大因子不可约。因剩余项大，暂不进一步扩大。另一个分支不除以 $\Delta_0$。
