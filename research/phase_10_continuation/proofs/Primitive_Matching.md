# X.135　四纤维原始点与全部整数点的等价

**已在所列前提下完成两轮复审。** 以前述整数 abc、四项 $\mathrm{HA}_4$、Siegel 及 [X.134](Vertical_Double.md) 的推导为前提。严格采用 [IX.1](../../phase_09/Primitive_Integral_Points.md) 的生成点 $\mathcal G$、原始点 $\mathcal P$。定义允许四纤维任意有理输入、$|n|\ge2$、固定 x 时加 T 及基本对称，扭点重复仍算生成点。此处不把任意同源像定义为生成点。

除有限多个例外，每个生成点 $Q$ 都是某个**唯一**的原始普通整点 $P$ 在同一 y 纤维上的正二倍。并有
$$
            x(P)>0,\qquad x(Q)<0,\qquad y(P)=y(Q)\text{ 为奇数},
            \qquad x(P)\ll_\epsilon |x(Q)|^{2/5+\epsilon}.
$$
不同的 Q 所给的 P 不同。于是全部正 x 的整点除有限例外均为原始点。记 $\mathcal P_+$ 只取正 x 的原始点，用下标 N 表示 $|x|\le N$，则
$$
     \#\mathcal G_N\le
       \#(\mathcal P_+)_{C_\epsilon N^{2/5+\epsilon}}+O_\epsilon(1),
     \qquad \# S_N\le 2\#\mathcal P_N+O(1).
$$
特别地
$$
              S(\mathbb Z)\text{ 无限}\quad\Longleftrightarrow\quad
              \mathcal P\text{ 无限}.
$$

**证明。** 由 [X.81](Radical_Transfer.md)、[X.126](All_Higher_Multiples.md)、X.134，只余固定 y 的二倍。将符号吸收到输入即可取正二倍。交换 $z,z'$ 在此纤维是群取负，y 换号对应模型间同构，故任意允许的输出对称也可吸收到输入。输入已整，见 [X.127](Double_Window.md)。若其本身是生成点，则 Q 已是两步整终点，由 [X.129](Last_Two_Steps.md) 只贡献有限例外。

写 $X=-x(P),\ J=2z(P)+y^2$。若 y 偶则 J 偶，$J\mid3X^2$ 强迫 X 偶，故 $J^2=4X^3+8+y^4\equiv8\bmod16$，不可能。于是 $y^4+8$ 奇，$V^2=U^3+(y^4+8)/4$ 无非零有理二扭，因为右端常数的 2 进赋值为 −2，不能是有理立方的负数。两个有理正二倍原像之差为二扭，故规范输入唯一。反过来给定 P，其同 y 正二倍由群律唯一决定，所以对应为单射。

由 X.127，对 $|y|$ 充分大，
$$
        X^3= -y^4/4+O_\delta(|y|^{2+\delta}),\quad
        -x(Q)=9 X^4/J^2-2X\gg_\delta |y|^{10/3-\delta}.
$$
给出符号与 $2/5+\epsilon$ 次幂。固定小 y 只贡献有限例外。取 $0<\epsilon<3/5$，对充分大的 N 有 $C_\epsilon N^{2/5+\epsilon}\le N$，故得第二个计数界和等价。

这里没有证明 $\mathcal P$ 有限或无限。若正 x 原始点只有有限多个，则所有生成点合计有限，剩余无限性问题完全落到负 x 的原始点。

另一条论证见 [B51](../certificates/recheck/B51.md) 末节。先不要求 P 原始，符号结论已经说明生成的正 x 整点只有有限多个。如果 P 属于它们，则相应的同 y 正二倍也只有有限种。因此去掉有限例外后 P 原始。此短证可以省去对 X.129 的引用。另见 [R101](../certificates/review/R101.md)。
