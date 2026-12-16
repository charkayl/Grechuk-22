# 大小 22 的丢番图方程：第一阶段研究报告

**截至 2026 年 12 月 1 日的研究结论。** 记
$$S(\mathbb Z)=\{(x,y,z)\in\mathbb Z^3:z^2+y^2z+x^3-2=0\}.$$
项目没有判定这个集合的基数。已经得到一条含无穷多个有理点的显式曲线、若干类曲线上整点的逐曲线有限性，以及一类六次像曲线本身的有限性。最后一项经独立计算辅助审计确认。下文用 $S$ 表示仿射曲面，$\overline S$ 表示射影闭包，$X,Y$ 专指最后出现的两条参数曲线。

## 1. 原题、文献与证据边界

Bogdan Grechuk 在小型丢番图方程研究中按 $H(f)=\sum |a_\nu|2^{|\nu|}$ 排列方程。本题大小为 $4+8+8+2=22$，列在其开放问题清单第 5 节 Problem 4、表 6。可将“提出者”落实到这一公开列题记录，档案没有更早的首创权证据。Epoch 的相关挑战同时提出数学上的无穷性问题与可自动检验的提交任务，后者要求给出三组不同 $x$ 且 $|x|>10^{50}$ 的整解。即使完成这种提交，仍需要额外论证才能判定无穷性。第一阶段记录的若干邻近方程的解决不包含本题。这里报告阶段截止时已知的材料，不作全面文献优先权声明。[Research.md，第 13–28 行](Research.md#L13) · [Grechuk v11](https://arxiv.org/html/2404.08518v11#S5) · [Epoch 原题说明](https://epoch.ai/files/open-problems/small-diophantine.pdf) · [挑战页](https://epoch.ai/frontiermath/open-problems/small-diophantine)

相近方程中，二次代换可把剩余条件降为有整数种子的 Pell 方程；合适的四次代换也可给出两个六次因子。本题的 $x^3-2$ 在 $\mathbb Q$ 上不可约，因子差还必须是平方，邻题的系数和正负号都会改变局部可解性。阶段文献同时记录了二次扩域分裂条件、两平方和恒等式及其在本题的限制，原有链接均随文件保留。[Research.md，第 19–38 行](Research.md#L19)

## 2. 有限纤维与有理点的整性障碍

置 $d=z,\ e=z+y^2$。则 $de=2-x^3,\ e-d=y^2$；反向取 $z=d$ 即恢复解。给定整数 $x$，积总非零，只有有限个带符号因子对，且每对至多给两个 $y$。因此无穷性等价于具备这一因子条件的整数 $x$ 有无穷多个。另置 $w=2z+y^2$ 得 $w^2=y^4-4x^3+8$，其整数解自动满足回代所需的奇偶性。改变 $y$ 的符号和交换 $z,-y^2-z$ 都只产生有限轨道。历史盒搜索在 $|x|\le5000, |y|\le1000$、$z$ 无界时记录 130 个有序解，其中 $(-2212,301,68169),(4557,890,-146603)$ 已单独在 Lean 中验证。[MathematicalProof.md，第 13–23 行](MathematicalProof.md#L13) · [Research.md，第 40–48 行](Research.md#L40) · [Proof.lean，第 144–147 行](Proof.lean#L144)

在 $x=0$ 的截面上，从 $(0,1,1)$ 的二阶相切式 $g=(-y^2-16y+44)/27$ 出发，有
$$2-g(g+y^2)=(y-1)^3(26y+478)/729.$$
令 $u^3=26y+478,\ x=(y-1)u/9,\ z=g(y)$，取 $u=6n$，得到
$$ (x,y,z)=\left(\frac{72n^4-168n}{13},\ \frac{108n^3-239}{13},\
\frac{676-27(4n^3-5)^2}{169}\right),\qquad n\in\mathbb Z.$$
$y$ 随 $n$ 单射。若 $y$ 为整数则 $n^3\equiv11\bmod13$，而模 13 的立方集合是 $\{0,1,5,8,12\}$。这些点属于 $\mathbb Z[1/13]^3$，每个 $y$ 的既约分母恰为 13。原相切曲线虽经过整数奇点，但在 $y\ne1$ 的整数点，$u=9x/(y-1)$ 必为整数且 $u^3\equiv10\bmod13$，亦矛盾。固定非零有理比例重新分配两个因子时，一般得到亏格 2 的六次式，不能由此修复无限整性。[RoundTwo.md，第 15–30 行](RoundTwo.md#L15) · [RoundTwo.lean，第 40–51 行](RoundTwo.lean#L40)

## 3. 固定曲线上的有限性

固定 $x=ay^2+b$，$a,b\in\mathbb Q$。$a\ne0$ 时考察 $D(s)=s^2+8-4(as+b)^3$。若无重根，$D(0)\ne0$ 保证 $D(y^2)$ 也是平方自由的，得到亏格 2 曲线，适用 Faltings。若有重根，由三次次数限制，该根有理，对应 $v^2=u^3-2$ 上的一条有理切线。写 $u=U/W^2,v=V/W^3$ 为既约形式，整性迫使 $W\mid U^3$，故 $W=1$。该 Mordell 方程的整点为 $(3,\pm5)$，两条切线分别由模 3 或 $25w^2=(x-3)^2(129-100x)$ 排除，后者还须单列 $x=3$。上述细节在第二轮曾逐项复查。[MathematicalProof.md，第 25–55 行](MathematicalProof.md#L25) · [RoundTwo.md，第 5–13 行](RoundTwo.md#L5) · [Mordell 整点分类](https://kconrad.math.uconn.edu/blurbs/gradnumthy/mordelleqn1.pdf)

将图像扩展为 $x=ay^2+by+c$。对 $F=y^4+8-4x(y)^3=G^2J$ 提取平方部分。当 $\deg J=4,6$，在归一化上清去固定分母后用 Siegel；常数平方情形将给出已排除的 $y$ 投影截面。剩下二次平方因子时，比较模 $G^2$ 的四个余项，将系数映到 $V^2=U^3+1$。该曲线的有理仿射点分类及三个例外情形迫使 $b=0$，回到偶二次结论。另一结论是对任意固定 $\deg g\le2$ 的 $z=g(y)$，一般分支用三次覆盖及 Siegel，三重根时用覆盖全部既约相切中心的模 13 障碍。这里系数可有任意分母，有限性分别作用于每条固定图像。[QuadraticGraph.md，第 7–73 行](QuadraticGraph.md#L7) · [RoundTwo.md，第 32–61 行](RoundTwo.md#L32)

射影模型 $\overline S:X_0^3=2W_0^3-Z_0^2W_0-Y_0^2Z_0$ 上，三循环排列 27 条直线，每个轨道的类之和是超平面类。几何 Picard 群的 Galois 不变部分由超平面类生成，有理定义的曲线次数是 3 的倍数。对固定有理平面，边界交点由 $as^2t+bs^3-ct^3$ 给出。三个不同的无穷远点可用 Siegel；两个有理无穷远点的亏格零情形可用一对互逆函数及其固定分母；唯一三重根归入固定 $y$ 或 $z$ 的椭圆型截面。几何可约时单列共轭分量交点。于是每个固定有理平面的整点有限。比较一般椭圆纤维上的除子类，又排除三个坐标投影的仿射有理截面。二次投影、固定二次 $x(t)$ 与固定有理因子，以及固定 $z$ 倍点的精确结论见定理清单。[RoundTwoGeometry.md，第 5–51 行](RoundTwoGeometry.md#L5) · [RoundTwo.md，第 63–105 行](RoundTwo.md#L63)

## 4. 从 Pell 曲线到待判别的六次式

设 $u^2-Dv^2=N$，$D$ 为正非平方整数，$N\in\mathbb Z\setminus\{0\}$，源上有有理种子。分裂域中以种子归一化后取 $s$，次数至多三的有理多项式坐标为 $\sum_{i=-3}^3a_i s^i$，其中 $a_{-i}=\bar a_i$。清去两端极点，映射次数乘以像的射影次数等于 $2m$，$m$ 是三坐标的最大极点阶。与 Picard 群的次数约束合用，非恒定像需要 $m=3$。三次像是平面截线；非平面六次像由源双有理参数化。对于三个非常数坐标，比较 $3a,2b+c,2c$ 的最大值，只有 $(a,b,c)=(2,1,3),(3,3,3)$。前者通过 $y$ 的二次投影归入固定二次图像。[PellRound3.md，第 7–32 行](PellRound3.md#L7) · [QuadraticGraph.md，第 69–73 行](QuadraticGraph.md#L69)

在 $(3,3,3)$ 的非平面分支中，再假设像在 $y\mapsto-y$ 下不变。对合互换无穷远两点，边界 $x/y$ 取 $r,-r$，$k=r^2>0$ 且 $k/D$ 是有理平方。商为有理曲线，$x,z$ 是商坐标的三次式，$T=x+z/k$ 次数至多二，且 $z\mid T^3-2$。常数 $T$ 导致平面像；一次 $T$ 被结果式排除。二次 $T$ 的三次因子由 $\theta^3=2$ 的范数分类。设 $A=h^4+16h,\ B=4(2-h^3)$，可取
$$T=(U^2-A)/B,\quad z=c\,[U^3+3h^2U^2+(3h^4-24h)U+h^6-40h^3-32].$$
此处 $h,c\in\mathbb Q$。固定目标种子后可先消去 $c,k$，进而无高度界排除十个指定整数种子。另有满秩的 13 进局部提升，包括以 $(1,0,-1)$ 为种子的例子，局部系数尚不能下降为有理系数。[PellRound3.md，第 54–100 行](PellRound3.md#L54) · [PellAnchors.md，第 5–53 行](PellAnchors.md#L5) · [Algebra.md，第 5–35 行](../pell_audit/Algebra.md#L5)

## 5. 临界值碰撞与参数曲线

排除 $h=0$ 后，置 $H=h^3,\ K=hk,\ W=K^2,\ C=c(H-2)/K,\ U=h^2v$。其中 $v$ 是规范化商坐标，与原 Pell 坐标区别使用。令
$$F=H^2(v+1)^3-24Hv-40H-32,\quad G=-F(-v),\quad V=Hv^2-H-16.$$
有 $FG=HV^3+128(H-2)^3$。令
$$p=G+12HCV^2+48HC^2VF+64HC^3F^2,\quad q=64C^2(H-2)F,\quad\Phi=p-Wq.$$
原方程化为 $64KC(H-2)^2 y^2=\Phi$。源为亏格零，故六次式至多有两个奇重根，因而必须有两个不同重根或一个至少四重根。对 $R=p/q$ 的八个有限临界点，用 $J=p'F-pF'$ 及可沿对角线延拓的成对乘积 $P$ 区分临界值碰撞和单个三重根。得到
$$P^2=\frac{H^{148}M(C,H)^2}{2^{158} C^6(H-2)^{84}P_0^2}.$$
在允许的有理参数处，$F$ 不可约、$\gcd(F,p)=1$，故 $P_0\ne0$。各首项非零，右边可在 $T_0=0$ 处特化；这正是从两次判别式中约去 $T_0^3$ 时需要补出的步骤。$M=0$ 给出存在某个代数临界值的必要条件，仍须另检验指定的平方 $W$。[PellCritical.md，第 11–65 行](PellCritical.md#L11) · [Algebra.md，第 37–106 行](../pell_audit/Algebra.md#L37)

## 6. 2026 年 12 月 1 日独立审计

审计从六次式重新提取 $M$，确认 385 个非零项、双次数 $(28,25)$。在 $H=13$ 后模 17 保持 $C$ 次数 28。设一元特化为 $f$，验证 $X^{17^{28}}\equiv X\bmod f$，且 $f$ 与 $X^{17^4}-X,\ X^{17^{14}}-X$ 分别互素。由 $28=4\cdot7$ 的真因子结构得到有限域不可约性。首项正比于 $H^9(H-2)^{16}$，而 $M(C,0)=262144C,\ M(0,2)=-69984$，故不存在纯 $H$ 因子；由高斯引理得二元不可约。有理光滑点 $(0,0)$ 进一步保证几何不可约。三个判别式的独立恒等式核查分别用 169、209、1351 个节点，超过各自次数界 168、208、1350。[AuditReport.md，第 24–46 行](../pell_audit/AuditReport.md#L24) · [Algebra.md，第 108–118 行](../pell_audit/Algebra.md#L108)

令 $X$ 为 $M=0$ 的光滑射影模型。在 $H=\infty$ 取 $t=1/H,\ L=HC$。$t^5M(tL,1/t)$ 的有限边界部分为
$$(32L-3)(8L+1)^4(24L+1)^4(32L+1)^5.$$
在 $L=\infty$ 补入 $28-14=14$，得五个交数 $1,4,4,5,14$。局部环与其整闭包之商有限长，乘 $t$ 的核与余核等长，因而交数等于该点上方各归一化分支的极点阶之和。按上述四个有限 $L$ 及无穷远的顺序，各处分拆为 $(1),(2,2),(2,2),(5),(5,3,3,3)$。在 $H=0$ 有一个一阶零点、九个三阶零点。一阶零点说明 $H$ 在 $\overline{\mathbb Q}(X)$ 中非立方，故 $h^3=H$ 定义几何连通的三次覆盖 $Y\to X$。局部指数为 $3/\gcd(3,\operatorname{ord}_P H)$，于是七个极点和一个零点给出**恰好八个**全分歧点。[Geometry.md，第 5–58 行](../pell_audit/Geometry.md#L5)

对 $X\to\mathbb P^1_H$，全部坏纤维（包括 $H=2$、偶重判别式根及重切线）的分歧贡献合为 84。度数 126 的判别式因子所给相交分支各无分歧，故不可直接按判别式的次数代入亏格公式。两次 Riemann–Hurwitz 为
$$2g(X)-2=28(-2)+84=28,\qquad 2g(Y)-2=3(2\cdot15-2)+8(3-1)=100.$$
所以 $g(X)=15,\ g(Y)=51$。两条曲线定义在数域 $\mathbb Q$ 上、光滑、射影、几何整且亏格大于 1，由 Faltings 定理，有理点均有限。把仿射模型的有限个奇点另列，得到有限多个允许的 $(h,C)$。各自仅有有限个临界值 $W$，每个 $W$ 至多给两个 $K$，从而 $k,c$ 及像曲线的可能性均有限。审计未发现致命错误；不可约证书、分支分开及允许域上的约分给出了原证明所需的细节。[Geometry.md，第 60–109 行](../pell_audit/Geometry.md#L60) · [AuditReport.md，第 45–65 行](../pell_audit/AuditReport.md#L45) · [Faltings 原文](https://doi.org/10.1007/BF01388432)

### 审计中的例外与分歧账目

| 位置或因子 | 审计处理 |
|---|---|
| $k,c,K,C,W$ 为零与 $H=2$ | 允许的非平面分支要求非零斜率及三次 $z$；在 $h\ne0$ 后 $K=hk$ 也非零。$H=2$ 没有有理立方根，但仍是度 28 投影的坏几何纤维，其贡献为 7。 |
| 一次 $T$、二次 $T$ 的 $h=0$ | 分别回到清分母前的模型，复算两层判别式。仅有的一次因子为 $k$，这两个切片均不存在允许的非零有理参数。 |
| $F=0$、$P_0=0$、$T_0=0$ | 在有理允许域上由范数、余式与首项排除公共极点。临界点重合时用正则成对乘积的约分恒等式，不能直接以未约分的判别式之比代值。 |
| $H=-1,C=-1/8$ | 专门检查全部有理临界值及奇重部分，详见下一节。 |
| 边界点和仿射奇点 | 局部交数是分支阶数之和。可能没有有理归一化分支的有理奇点另列为有限例外。 |

度 28 映射在 $H=0,2,\infty$ 的贡献依次为 $18,7,18$。对审计记号中的 $A_{12},\,H^2-40H-32,\,A_{19},\,A_{126},\,1024H^2-61696H-205379,\,H+1,\,H^3-5H^2+6H-4$，按全部共轭基点合计分别为 $12,2,19,0,0,2,6$。八个三次全分歧点的位置是原点，以及 $L=3/32,-1/8,-1/24,-1/32,\infty$ 上方分别 $1,2,2,1,1$ 个分支；两对点由边多项式非零根的正负号区分。原文“临界值”一词在消元处指有限临界值，且原文的亏格下界不能读成精确值。这两项是独审列出的表达问题。[全部八个点的剩余坐标](../pell_audit/Geometry.md#L47) · [完整坏纤维表及分支计算](../pell_audit/Geometry.md#L60) · [Faltings 与奇点的处理](../pell_audit/Geometry.md#L113) · [审计分级](../pell_audit/AuditReport.md#L58)

## 7. 结论的量词与剩余问题

历史记录另筛查了全部 $h=a/b$ 既约、$0<|a|\le10000,\ 1\le b\le10000$ 的 121,589,942 个值，对 $C$ 不设高度界。唯一候选 $(h,C)=(-1,-1/8)$ 的可行奇重部分只在 $W=-2/3$ 出现，无法为有理平方。这是界内排除。无高度界有限性来自上一节的曲线定理，未给出全部有理点清单。即便将每一条候选像列全，单条 Pell 像仍可能含无穷整点；证明全曲面有限还缺少控制其余整点的全局论证。[PellCritical.md，第 83–95 行](PellCritical.md#L83) · PellModuliResults.txt，第 4–9 行〔原档〕 · [未解问题](Open_Problems.md)

## 8. 文献与证明依赖

下列链接按它们在原研究中的用途列示。11 月预印本的适用性判断沿用当轮文献记录，本次封存没有另行审阅其全部证明。

| 文献 | 本项目使用的内容 |
|---|---|
| [Grechuk，开放问题清单 v11](https://arxiv.org/abs/2404.08518v11)；[2024 年专著](https://doi.org/10.1007/978-3-031-62949-5) | 问题来源、大小量度和有限性问题的背景。 |
| [Epoch 原始材料](https://epoch.ai/files/open-problems/small-diophantine.pdf)；[邻题解族](https://epoch.ai/files/open-problems/small-diophantine-two-families.pdf)；[MathOverflow 早期讨论](https://mathoverflow.net/questions/411958/on-the-smallest-open-diophantine-equations-beyond-hilberts-10-problem) | 已解邻式的代换及本题为何需要重新检查常数与整性。 |
| [Grechuk 与 Agbanwa](https://arxiv.org/abs/2607.06627)；[11 月 23 日预印本](https://hexagonmath.org/2610.00531v2)；[11 月 27 日预印本](https://hexagonmath.org/pdf/2610.00569v2) | 原研究记录的外部进展；后者的分裂条件未在本题满足。 |
| [Conrad，Mordell 方程例题](https://kconrad.math.uconn.edu/blurbs/gradnumthy/mordelleqn1.pdf)；[Lozano-Robledo，例 1.4.4](https://alozano.clas.uconn.edu/wp-content/uploads/sites/490/2022/12/amstext35.pdf#page=26) | 分别使用 $v^2=u^3-2$ 的整点和 $V^2=U^3+1$ 的有理点分类。 |
| [整点定理的曲线形式](https://arxiv.org/abs/0907.2097)；[Poonen，曲线讲义](https://math.mit.edu/~poonen/papers/curves.pdf) | 固定正亏格或多无穷远点曲线上的整点有限性、超椭圆亏格。 |
| [三次曲面的 Galois 轨道](https://sites.lsa.umich.edu/kesmith/wp-content/uploads/sites/1309/2024/07/janosoctober97.pdf)；[Beauville，三次曲面](https://math.univ-cotedazur.fr/u/beauvill/conf/Shanghai.pdf) | 27 条直线、几何 Picard 群和除子类。 |
| [Newton 多边形](https://www-users.cse.umn.edu/~garrett/m/number_theory/newton_polygon.pdf)；[Stacks Project，Riemann–Hurwitz](https://stacks.math.columbia.edu/tag/0C1B)；[Faltings，Inventiones 73 (1983), 349–366](https://doi.org/10.1007/BF01388432) | 局部分支、两次亏格计算与数域上有理点有限性。 |
