# 两个紧化和真实边界

$U:z^2+y^2z+x^3=2$ 与 $w^2+4x^3=y^4+8$ 在有理数上同构。整数点方向 $w=2z+y^2$，反向模四保证 $w-y^2$ 偶。仿射偏导同时消失会要求 $x=0,\ yz=0,\ 2z=-y^2$，与方程冲突。

**无条件计算。** $V_{12}\subset\mathbb P(6,4,3,1)$ 是良构拟光滑超曲面，$H=\mathcal O(1)$ 取有理除子类，$D=(T=0)$。锥顶之外梯度不为零，坐标顶点不在面上，权有共同因子的正维层只有 WX 和 WY。由加权伴随（或在余维一光滑商上用残数形式的权）得
$$
 K_{V_{12}}\sim_{\mathbb Q}-2H,\qquad K_{V_{12}}+D\sim_{\mathbb Q}-H.
$$
WX 上一点为 $\frac12(1,1)$，WY 上两点为 $\frac13(1,1)$。$W/Y^2$ 是 D 的仿射有理坐标。解消后每点仅有一条自交 $-r$ 的例外线，D 的严格变换分别横交一次。由 $\pi^*D=\widetilde D+\sum E_r/r$、$K_{\widetilde V}=\pi^*K+\sum(2/r-1)E_r$，
$$
 K_{\widetilde V}+D_{\rm red,total}\sim_{\mathbb Q}-\widetilde D.
$$
此类与 nef 的 $\pi^*H$ 交为 $-1/6$，所以 $\bar\kappa(U)=-\infty$。这里 $\widetilde D^2=-1$。加权对的负对数典范类充足。解消后仅支持于一条自交负的边界曲线，不能在解消上直接声称仍充足。

**交叉核算。** 普通射影闭包 $X^3+Y^2Z+Z^2T=2T^3$ 光滑，尖点截面在局部为 $a^3+b^2=0$。三次吹起各步对数修正为 $0,0,-1$。第三次的例外曲线对应 $\widetilde D$。完整图计算、Picard 秩及 [Segre 定理](https://www.cambridge.org/core/books/abs/rational-and-nearly-rational-varieties/cubic-surfaces/8848ECFA4328B7AC44B006769746D649) 的使用见 [独审原文](agent_geo/review.md)，另对照 [历史 X.82](../phase_10_continuation/proofs/Diagonal_Repulsion.md)。

**覆盖。** 见独审中次数 72 的 Fermat 型覆盖，内部坐标分歧贡献 $5+3+2=10$。选取 $w^{1/6}, x^{1/4}, y^{1/3}$ 的确给次数至多 72 的提升。对非零坐标，这些根为代数整数，远离 $6wxy$ 的素数开相应根是未分歧的。好位判别式加截断的粗预算至多 $\log\operatorname{rad}|wxy|+O(1)$，因良位温分歧，每个素数归一化的不同指数和截断和至多一。分歧可能随点增长。在 $x,y,w$ 权 $4,3,6$ 的规模，源的正对数典范高度为 $9\log B+O(1)$，粗预算可到 $13\log B+O(1)$。净收益无法由这组估计保证；不把分歧集合当作固定集合。内部增添边界也要支付碰撞代价。XI.1–2 改用有理商及真实截断项，避免上述成本。
