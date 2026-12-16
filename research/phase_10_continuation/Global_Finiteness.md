# 哪些结论覆盖全曲面

本轮尚无绝对高度上界，亦未证明 $M(N)=o(N)$。任意固定阶矩的线性上界见 [IX.5 复核](Higher_Moment_Audit.md)。以下三个层次分别说明变量的自由度。

## 不改变曲面，只按算术信息计数

[X.20–21](proofs/Class_Weighted_Count.md) 以 $h_3(y)=\#{\rm Cl}(\mathbb Q(\sqrt{y^4+8}))[3]$ 作权，平方判别式的例外取权 1。对任意 $\epsilon>0$ 和 $\lambda=(3-\sqrt3)/6$，
$$
                  \sum_{|x|\le N,\ (x,y,z)\in S(\mathbb Z)}h_3(y)^{-1}
                  \ll_\epsilon N(\log N)^{-\lambda/5+\epsilon}.
$$
去掉权而只要求 $h_3(y)\le(\log N)^\gamma,\ 0\le\gamma<\lambda/2$，节省的对数指数改为 $(\lambda-2\gamma)/5-\epsilon$。将权完全去掉的一项充分条件是 $\sum_{|y|\le H}h_3(y)^{1+\delta}\ll H$ 对某个固定正 $\delta$ 成立。现有全体判别式平均不能限制到这条稀疏四次值序列。

[X.52](proofs/Small_Square_Classes.md) 另给出全体点中至少一种平方自由核小的上界。这里 $x^3-2,y^4+8,(2z+y^2)^2-8$ 任一项的核绝对值不超过 $B$，则在 $|x|\le N$ 总计 $\ll_\epsilon B N^\epsilon$。证明中可用全判别式平均，因为求和上界本身就是 $O(B)$，三个核分别只涉及 $O(B)$ 的判别式。这不等于证明稀疏子族的平均有界。

## 固定平方类与可变平方类

[X.51](proofs/Pell_Trace.md) 的无条件结论对每个固定真闭子集及平方类成立。[X.53](proofs/Pell_Product_Height.md) 将固定的高亏格曲线乘积和这一结论合用，得到**假设 V12 下**的全曲面高度控制。代价是平方自由部分 $|\mathrm{sf}(k^2-8)|$ 的正幂，不能据此判定原问题。单个平方类的全局有限性也没有被无条件证明。

[X.58](proofs/Polar_Differential.md) 控制任意次数的一端和二端模型的极阶，[X.59](proofs/U_Cubic_13.md) 专用于函数次数三的因子。[X.60](proofs/Unramified_Four.md) 是二进好模型上的模四下降。若一批点 Zariski 稠密，即使全部曲线的有限性成立，仍需直接处理该批点。

## 一个覆盖全部点的幂次上界

[X.82](proofs/Diagonal_Repulsion.md)–[X.86](proofs/Rational_Count.md) 完成了一个覆盖全体整点的定量推导。令 $A(N)$ 为 $|x|\le N$ 的有序整数三元组数，$M(N)$ 为有解的底数个数。**采用 [X.87 指定的外部 TV](proofs/Rational_Vojta_Input.md) 或直接假设其有理点特例 VQ，并继承 VI.7 后**，对于每个固定 $k\ge1,\epsilon>0$，
$$
             M(N)\le A(N)\le\sum_{|x|\le N}R(x)^k
                         \ll_{k,\epsilon}N^{1/4+\epsilon}.
$$
特别地，在该前提下有 $M(N)=o(N)$。这条证明独立于 IX.5、14X 的筛估计、X.13 的大乘积假设、X.79–81 的整数 abc。全体整数点有限仍未推出。

1. 交换因子后，三次曲面无穷尖点的第三次吹起给对数典范代价至多 $\tfrac14\log N+O(1)$。一个同余类里任意 $m$ 个不同或重复的点组成的元组在小对角上有共同的模接触，系数 $2m-3$。VQ 迫使超过 $N^{1/8+\delta}$ 的好模数的每个点类都在有界次数曲线上。
2. [X.83](proofs/Multiple_Moduli.md) 逐级改变各个素数。Bézout 控制不重合的曲线，坐标差的素因子数限制同一曲线能挤到多少小类中。约 $Q^2$ 个小类的曲线，最终可合并成 $Q^{1+o(1)}$ 条，外加 $Q^{2+o(1)}$ 量级的误差（精确量词见该文）。单这一步和初等曲线界已在 VQ 下给 $5/8+\epsilon$，不需历史计算辅助排除。
3. [X.84](proofs/Uniform_Genus.md) 用同一条正亏格曲线的重纤维积，把底典范类的高度代价只计一次，给出任意系数统一的 $N^\epsilon$。[X.85](proofs/Rational_Count.md) 用数域中的单位与理想除数处理多端有理曲线，单端改用插值和模素数幂计数。历史 VI.7 只用于带有理整种子的单端 $x$ 极阶下界。
4. L26〔原档〕 已对照公开的 SHA-256 清单与固定提交。外部 TV 的两个导出声明比较及多项内核重放通过，lake comparator 因辅助证明项不同失败。X.87 给出人工语义桥，两名独立审稿人均复核。此处保留精确外部依赖，不把验证记录或本推论称作本地形式化。
