# 全体点与两坐标的互补上界

记 $\lambda=(3-\sqrt3)/6$，$A_\theta(N)$ 如 X.2。X.1–3、以下的无条件推论和条件推论分别使用不同输入。

## X.4 局部纤维及矩（无条件）

固定整数 $x$。允许不同素数选择不同局部点，则在每个 $\mathbb Z_p$ 上有解当且仅当 $x\not\equiv3\bmod4,\ x\not\equiv4\bmod5$。证明见 [Sol 逐素数论证](certificates/review/IX5_Audit.md) 末段。复核如下。写 $A=x^3-2$。奇素数 $p\mid A$ 可用 $u=1,\ y^2=1+A$。若 $p\ge7,\ p\nmid A$，椭圆曲线 $w^2=u^3+Au$ 光滑，Hasse 下界大于二，可避开原点和 $(0,0)$，提升后 $y=w/u,z=-u$。模 3 时 $A=0,1,2$ 依次取 $(u,y)=(1,1),(2,1),(1,0)$。模 5 时 $A=0,1,3,4$ 取 $(1,1),(2,0),(1,2),(1,0)$，代入 $u^2-y^2u+A$ 都有单位偏导；$A=2\bmod5$ 时 $u+2/u$ 只取 2 或 3，不是平方。偶 $x$ 用 $u=-1,\ y^2=1-x^3$ 处理 2。奇 $x$ 时 $u,v$ 为单位，和为偶平方必有 $A=3\bmod4$。若 $A=7\bmod8$，用 $u=-v=\sqrt{-A}$。若 $A=3\bmod8$，用 $u=2+\sqrt{4-A},v=4-u,y=2$。由 CRT 得密度 $3/5$。例如 $x=5$ 通过全体检验，但 $123=3\cdot41$，正因子和只可能为 124、44。

令 $R_\theta(x;N)$ 为 X.2 所计纤维数。对任意**固定**实数 $k\ge1$，以 IX.5 为前提有
$$
 \sum_{|x|\le N}R_\theta(x;N)^k
 \ll_{k,\theta,\epsilon}N(\log N)^{-(\lambda-\theta)/3+\epsilon}.
$$
事实上支撑大小至多 $A_\theta(N)$，在该支撑用 Hölder 指数 $q,q/(q-1)$ 及 IX.5 的 $kq$ 阶矩，取充分大的固定 $q$，并把 X.2 内的误差指数取小。原始点子集同界。IX.5 的 $K(k)$、截断阈值和档位求和常数均依赖矩阶，见 [IX.5 审查](certificates/review/IX5_Audit.md)。此处不取 $q=q(N)$。

## X.5 全局稀疏性的一个充分条件

对所有整数 $y$，写 $K_y=16(y^4+8)$，$E_y:W^2=T^3+K_y$。假设
$$
 \text{(H)}\qquad H(B)=\sum_{|y|\le B}\# E_y(\mathbb Z)\ll B,\quad B\ge1.
$$
这里整点为仿射点。由此**有条件地**得到
$$
 M(N)\le A(N)\ll_\epsilon N(\log N)^{-\lambda/5+\epsilon}.
$$
同一界亦适用于 $R$ 的任意固定阶 $k\ge1$ 矩和（常数还依赖 $k$）。

证明。固定 $y$ 时原图有单射 $T=-4x,\ W=4(2z+y^2)$，直接代入即得。令 $\theta=2\lambda/5$。若两个因子的绝对值均超过 $N(\log N)^\theta$，则由积的上界 $N^3+2$ 得
$$
 y^2=u+v\le |u|+|v|\le 2(N^3+2)/(N(\log N)^\theta).
$$
这部分用 (H)；另一部分用 X.2。平衡 $\theta/2=(\lambda-\theta)/3$ 得结论。矩和再用 X.4 的固定阶 Hölder 论证。即使只知 $H(B)\ll B(\log(2B))^\gamma,\ 0\le\gamma<\lambda/2$，选 $\theta=2(\lambda+3\gamma)/5$，仍省去任意小于 $(\lambda-2\gamma)/5$ 的对数幂。无条件地，若 $A(N)\gg N$ 沿一无界子列，则对每个固定 $\theta<\lambda,\theta>0$，相应 $B\asymp N/(\log N)^{\theta/2}$ 上 $H(B)\gg B(\log B)^{\theta/2}$。此为反向必要代价。

### 哪个统一估计足够

若只对上述 $K_y$ 已有一致估计
$$
 \#E_y(\mathbb Z)\le C\exp\!\left(c\,\#\{p\ge5:p^6\mid K_y\}\right)
 \quad(C,c>0\ \text{固定}),
 \tag{H6}
$$
则 (H) 成立。将指数展开为平方自由 $d$、$(d,6)=1,\ d^6\mid y^4+8$ 的权 $(e^c-1)^{\omega(d)}$ 之和。$d\ll B^{2/3}$，Hensel 与 CRT 给至多 $4^{\omega(d)}$ 个根类。令 $D=4(e^c-1)$，则
$$
 H(B)\ll B\sum_{d\ge1}D^{\omega(d)}/d^6+\sum_{d\ll B^{2/3}}D^{\omega(d)}\ll B+B^{5/6}.
$$
用 $D^{\omega(d)}\ll_D d^{1/4}$ 即可。对 $6\mid v_p(K_y)>0$ 的更小集合若有同型界，同样足够。[Goel 条件预印本推论 5.5](https://hexagonmath.org/pdf/2612.01636v1#page=20) 形式上给这种输入，依赖其前提 VA。本文没有独立验证 VA 或其推论，**不用它作无条件证明**。H、H6、正密度或无界下界均未由此建立。
