# 三次数域与全部整数点

取 $\theta^3=2,\ K=\mathbb Q(\theta),\ \mathcal O=\mathbb Z[\theta]$。下述论证允许负数、非互素因子和 2、3 处的分歧。记 $u=-z,\ v=z+y^2$，则 $uv=x^3-2,\ u+v=y^2$。$u,v$ 均非零。

## V.1　带符号的精确下降

所有解对应于
$$
 \alpha=a+b\theta+c\theta^2,\quad\beta=d+e\theta+f\theta^2,\qquad
 ae+bd+2cf=-1,\quad af+be+cd=0,\quad N\alpha+N\beta=y^2
$$
的整数解，按 $(\alpha,\beta)\mapsto(\epsilon\alpha,\epsilon^{-1}\beta)$ 取商，其中 $\epsilon$ 遍历范数一单位。恢复 $x=ad+2bf+2ce,\ z=-N\alpha$，保留有符号的 $y$。这里
$N\alpha=a^3+2b^3+4c^3-6abc$。

证明。幂基判别式为 $-108$。只有 2、3 可能整除指数。2 处 $T^3-2$ 为 Eisenstein，3 处用 $\theta+1$ 的多项式 $T^3-3T^2+3T-3$ 同样成立，完全分歧局部扩张由均匀化元生成整数环。因此幂基给整个整数环。Minkowski 界 $(4/\pi)(6/27)\sqrt{108}<3$，范数 2 的理想只有主理想 $(\theta)$。故类数一。

令 $I=(u,x-\theta), J=(v,x-\theta)$。代 $\theta\mapsto x$ 得商环分别为 $\mathbb Z/u,\mathbb Z/v$。两理想的积包含于 $(x-\theta)$，因为 $uv=N(x-\theta)$ 是其倍数。比较绝对范数得相等。取 $I=(\alpha)$，调整正负使 $N\alpha=u$，令 $\beta=(x-\theta)/\alpha$，则 $(\beta)=J,N\beta=v$。反向展开即可，且任何反向构造均有 $u,x-\theta\in(\alpha)$，由范数强制 $I=(\alpha)$。这也证明唯一性。

## V.2　固定第一因子的无遗漏参数

对任意非零 $\alpha$ 记
$$
 \alpha^\#=(a^2-2bc)+(2c^2-ab)\theta+(b^2-ac)\theta^2,\qquad
 \alpha\alpha^\#=u=N\alpha .
$$
两条线性约束对 $(d,e,f)$ 的行向量为 $(b,a,2c),(c,b,a)$，叉积即 $\alpha^\#$ 的系数。存在整数解当且仅当这三个系数互素。充分性由二阶子式 gcd 为 1 即矩阵满射。必要性若有解，先知 $\gcd(a,b,c)=1$。任一素数下第二行非零，若两行相关，第一行是第二行倍数，与目标 $(-1,0)$ 矛盾。故无素数可除全部子式。这个条件强于只要求 $\gcd(a,b,c)=1$，例如 $\alpha=\theta^2$。

由原始叉积，全部解为 $\beta_0+t\alpha^\#$，$t\in\mathbb Z$。于是
$$
 x=x_0+ut,\qquad y^2=u+\frac{(x_0+ut)^3-2}{u}.
$$
右端三次式无重根，因 $2-u^2\ne0$。每一条固定的切片由 Siegel 定理只有有限整点。这使跨 $x$ 的增量显式化，也说明沿一条这样的格线不能给无穷整轨道。固定 $\alpha$ 与固定 $u$ 和模 $|u|$ 的指定立方根等价到单位作用。尚无随 $u$ 一致的高度界。单位反向作用保持原来的全部坐标，交换因子给出 Vieta 对合。

[数域背景与独立来源](https://kconrad.math.uconn.edu/blurbs/gradnumthy/Qw2.pdf)
