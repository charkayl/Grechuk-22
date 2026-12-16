# 从二元二次型表示到有平方约束的因子对

联网核对日期为 2026 年 12 月 16 日。以下区分外部文献的结论、历史档案已处理的情形和本次的新推导。

## 公开问题状态

Grechuk 的 [开放问题清单 v12](https://arxiv.org/abs/2404.08518v12) 修订于 2026 年 12 月 7 日。[第 3 页式 (5)](https://arxiv.org/pdf/2404.08518v12#page=3) 明确列出 $z^2+y^2z+x^3-2=0$ 的整数解集有限或无限仍未知。22 是方程大小 $H$，同一版式 (22) 指另一条方程。[第 4 页表 2](https://arxiv.org/pdf/2404.08518v12#page=4) 也把它列在各坐标绝对值同时任意大的问题中。本题对每个固定 $x$ 只有有限因子对。固定 $y$ 或 $z$ 时则分别落在非奇异三次椭圆曲线上，由 Siegel 得有限性。因此这道方程的无穷性等价于三个绝对值可以同时任意大。

还核查了 [Shoal 的六条小三次方程专题](https://shoal.club/shoal/small-cubic-diophantine-equations)、[Epoch 记录](https://epoch.ai/files/open-problems/small-diophantine.pdf) 和 [Agbanwa 跟踪页](https://jagbanwa.github.io/OpenDiophantineTracker/)。截至核查所见，未找到这条方程已经解决的公开证明。跟踪页和讨论串不作为证明依据。以下判断以可核的论文版本为准。

## Grechuk–Agbanwa 的直接适用范围

[On the polynomial values represented by binary quadratic forms](https://arxiv.org/abs/2607.06627) 的 arXiv 记录显示 2026 年 7 月 7 日提交 v1，9 月 15 日更新 v2。核对的是 [v2 第 9–11 页 §4](https://arxiv.org/pdf/2607.06627v2#page=9)。

对非退化整二次型 $G(Y,Z)=A Y^2+B YZ+C Z^2$，判别式 $\Delta=B^2-4AC$，取 $m=R(a)=G(p,q)\ne0$，$r=R'(a)$ 与
$$
 D_a(T)=\frac{R(T)-m-r(T-a)}{(T-a)^2}.
$$
命题 4.1 的充分条件是辅助方程
$$
 4mD_a(Q(n))-r^2=-\Delta v^2
$$
连同两个分子 $rp+v(Bp+2Cq)$、$rq-v(2Ap+Bq)$ 被 $2|m|$ 整除有无限整数解。将两个分子分别除以 $2m$ 得 $\lambda,\mu$，则
$$
 Y=p+(Q(n)-a)\lambda,\quad Z=q+(Q(n)-a)\mu,\quad G(Y,Z)=R(Q(n)).
$$
[命题 4.2 与算法 4.3](https://arxiv.org/pdf/2607.06627v2#page=11) 处理次数对 $(3,1),(4,1),(3,2)$ 所得二次以下辅助式。若左边为 $An^2+Bn+C$（本行 $A,B,C$ 改作辅助式系数），要求 $A=0$ 或 $-A\Delta$ 为正非平方数，$B^2-4AC\ne0$，并有一组满足同余的整解。算法给出适用时的充分构造，不能从未搜到种子推出有限性。

本题设 $a_1=z,\ b_1=z+y^2$，于是 $a_1b_1=2-x^3,\ b_1-a_1=y^2$。改记 $u=-a_1,\ v=b_1$，得到
$$
 uv=x^3-2,\qquad u+v=y^2.
$$
取 $G(Y,Z)=YZ,\ R(T)=T^3-2$。令 $p=U,q=V$，得 $\lambda V+\mu U=3a^2$，$\lambda\mu=Q(n)+2a$。因此
$$
 Q(n)=\lambda\mu-2a,\qquad
 (u,v)=(U,V)+(Q(n)-a)(\lambda,\mu).
$$
这正是历史 [X.6–7](../../phase_10_continuation/proofs/Projection_Tangents.md) 的单层投影操作。固定整种子并保留命题 4.1 的同余，整数斜率形成一条等差参数线，或者没有整数斜率。前一种情形中 $u+v$ 是可分三次式，故整数平方命中有限。任选 $Q$ 的再参数化仍在同一批候选中。可逆有理线性变换把 $YZ$ 写成另一分裂型，同样保留切向关系。涉及有理斜率时，投影切平面恒等式 $Vu+Uv=3a^2x-a^3-4$ 仍成立。故固定种子加平方条件已把原方程限制到一条固定曲线。

[同文第 3 节](https://arxiv.org/pdf/2607.06627v2#page=7) 中 $x^6-4$ 被表示为两平方和，对应的是 $Y^2+x^3Y+Z^2+1=0$ 的配方。这里配方后为 $(2z+y^2)^2=y^4-4x^3+8$。把 $y^2$ 当成独立第二坐标恰好丢掉了待证的平方条件。

## 另外两条近期路线

1. Grechuk 的 [Cubic Diophantine equations: integer solutions beyond direct search](https://arxiv.org/abs/2612.06358) 于 2026 年 11 月 30 日提交。[例 5.4](https://arxiv.org/pdf/2612.06358#page=10) 在 $x^3+y^2+xyz-2=0$ 中代 $x=6u^2+1,\ z=6u$，判别式出现一个平方因子乘 $3u^2+1$，可用 Pell 方程。本题缺少这一交叉项。若用同型思想使 $y^4-4x^3+8$ 等于平方乘二次余因子，仍需同时满足代回整性。下面的两步筛专门保留了全部这类二次余因子。该文 [第 7 节](https://arxiv.org/pdf/2612.06358#page=16) 关于 $xyz=P(x)+Q(y)$ 型的递推，也没有直接给 $uv=x^3-2$ 中 $u+v$ 的平方保持律。
2. Grechuk 的 [Polynomial parametrizations for two classes of Diophantine equations，Hexagon v3](https://hexagonmath.org/2610.00569v3) 是独立于同号 arXiv 编号的预印本。[定理 B 和紧接的推论](https://hexagonmath.org/pdf/2610.00569v3#page=3) 覆盖 $\kappa z\prod x_i^{e_i}=F(t)$ 的相应情形。取 $\kappa=e_1=1$，$F(t)=t^3-2$，确实可把全部整数投影态写成有限个整系数多项式族的并。定理中的独立变量条件不允许直接令 $v=y^2-u$ 后仍把两因子视作自由变量。该预印本的结论仅用来辨别适用范围，后面的本地证明不依赖它。

## 本次推广

[两步投影与有理斜率](DoubleTangent.md) 让第一步输出成为第二步移动种子，第一步可不整，因子和也可非平方。第二步允许固定有理函数选斜率。通过消去可消极点与模 13 有限域核验，证明斜率在参数无穷处极阶至多 8 时，这种构造给出的原整点有限，连 Pell 型二次余因子和固定规则后的再覆盖也包括在内。无法从中推得全曲面有限，更不能推出无穷。可变初态、独立选取的第二参数和非有理下降的对应仍需研究。
