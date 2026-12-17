# 原判别式盒中逐行、逐列同时删除和补权

## 1. 适用对象

这是原问题的每一个 $(x,y)$ 的候选盒。保留 $D=y^4-4x^3+8$ 的实际整数值；没有预先解出 $uv=n^3+2$。因此这里与 [真实因子对](Deletion_Resistance.md) 的结论适用对象不同。

令 $I=[-T^4,-T^4/2]\cap\mathbb Z,\ J=[T^3/2,T^3]\cap\mathbb Z$。令 $0<\beta_x<2,\ 0<\beta_y<3/2,\ \beta_x+\beta_y<3$，并取
$$
         0\le\delta<\min(2-\beta_x,\ 3-\beta_x-\beta_y),\qquad
         Q_x=T^{\beta_x},\quad Q_y=T^{\beta_y}.
$$
设 $d\ge0$ 为任意固定整数。删除集合
$$
   B=\{(x,y)\in I\times J:\ \min_{w\in\mathbb Z}|D(x,y)-w^2|\le T^\delta\}.
$$
**无条件定理。** 有 $\eta>0$，使每个充分大的 T 都能在剩余点上赋权 $1+O(T^{-\eta})>0$，B 上赋权零，**同一组**权同时精确保持原盒的以下全部统计量。

- 对每一个固定 x、每个 $q\le Q_y$、每个剩余类 $b\bmod q$ 及 $0\le j\le d$，保持该行 $y\equiv b\bmod q$ 上 $y^j$ 的总和。
- 对每一个固定 y、每个 $q\le Q_x$、每个剩余类 $a\bmod q$ 及 $0\le i\le d$，保持该列 $x\equiv a\bmod q$ 上 $x^i$ 的总和。

模数均取正整数。任意更小删除集同样成立。例如可取 $\beta_x=\beta_y=3/2-\epsilon,\ \delta=\epsilon,\ 0<\epsilon<1/2$。这保留所有这些模数下的原方程模根数及相应 [Zagier 系数](Analytic_Review.md) 总和，且允许对 x 或 y 之一作任意筛选。两变量同时取不同大模数时须检查是否仍在上述测量的线性张成内。结论允许实权，不能用来否定利用整数权的新证法。

## 2. 一维精确校正算子

设一段连续整数长 $N\asymp T^\gamma$，用 u 表示平移到从零开始后的坐标除以 N。令 $Q=T^\beta,\ 0<2\beta<\gamma$。把分母 $\le Q$ 的所有既约频率 $\xi\bmod1$ 各取一次。取固定非负光滑函数 $\omega$ 紧支于 $(0,1)$，某开区间上正。以 $\omega(u)du$ 正交归一化次数 $\le d$ 的实多项式，得 $P_j$。令矩阵 A 的列为 $P_j(u)e(\xi n)$，行索引 n 为原整数。置
$$
         W=\operatorname{diag}(\omega(u)),\qquad
         P=WA(A^*WA)^{-1}A^* .
$$
则 $A^*P=A^*$，即 P 精确恢复每个指定矩。矩阵实值，因为频率集对取负封闭。

具体地，$N^{-1}A^*WA=\mathbf1+O_M(T^{-M})$ 在算子范数下对每个固定 M 成立。对角频率用 Poisson 与连续正交，异频距离 $\ge Q^{-2}$，Poisson 后每项由任意次光滑衰减压到 $(N/Q^2)^{-L}$ 量级，列数 $O_d(Q^2)$ 可吸收。故逆阵展开给
$$
 P(n,n')=\frac{\omega(u)}N\sum_{j\le d}P_j(u)P_j(u')
                            \sum_{q\le Q} c_q(n-n')+O_M(T^{-M}), \tag{1}
$$
其中 $c_q$ 为 Ramanujan 和。特别地
$$
       |P(n,n')|\ll
           \begin{cases}
                Q^2/N,&n=n',\\
                Q T^{o(1)}/N,& n\ne n'.
           \end{cases}                                            \tag{2}
$$
非对角界由 $\sum_{q\le Q}|c_q(h)|\le\sum_{l\mid h,l\le Q}l\lfloor Q/l\rfloor\le Q\tau(|h|)$ 得出。这里要求 h 非零且大小至多 T 的固定幂。模类矩与 Fourier 列的等价由有限 Fourier 反演和多项式张成性给出。

## 3. 被删点逐行列的上界

每个固定 x 有 $O(T^{\delta+o(1)})$ 个被删 y。对每个 $|j|\le T^\delta$，
$$
          (w-y^2)(w+y^2)=8-j-4x^3
$$
是非零整数分解。用除子界即可。因此 $\# B\ll T^{4+\delta+o(1)}$。

每个固定 y 有 $O(T^{2+\delta+o(1)})$ 个被删 x。逐个 j 用平方筛，取 $T^2<p\le2T^2$ 的素数，不取整除 $y^4+8-j$ 的素数。这里常数项非零，只剔除有界个素数。若 $f(x)=y^4+8-j-4x^3$ 为平方，$\sum_p(\frac{f(x)}p)$ 等于素数个数减 $O(1)$，因为 $0<f(x)\ll T^{12}$。平方展开，对角给 $O(T^4)$ 乘素数个数。不同 p,l 的乘积模数 $\asymp T^4$，其完整混合和
$$
          \sum_{x\bmod pl}\left(\frac{f(x)}{pl}\right)e_{pl}(kx)
                        \ll\sqrt{pl}
$$
对每个 k 一致成立。由 CRT 分解后每处是可分三次的二次特征乘线性加性特征，用标准 Weil 界（零频也成立）。区间补全损失 $O(\log T)$，再除素数个数的平方即给所需结果。也可用独立的平面曲线整点界，但不需要。

## 4. 两种轴向约束的同时恢复

用第二节的 $P_x,P_y$ 分别作用于两坐标，定义
$$
             P=P_x\otimes I_J+I_I\otimes P_y-P_x\otimes P_y .
$$
其中 $I_I,I_J$ 表单位矩阵。$1-P=(1-P_x)\otimes(1-P_y)$，故用 P 代替任意向量同时恢复所有行、列的矩。

令 $L$ 将 B 上的向量补零延拓至全盒。对任意固定行索引 $(x,y)$（可属于 B），(2) 与第三节给
$$
 \begin{aligned}
 \sum_{(x',y')\in B}|P((x,y),(x',y'))|
 \ll T^{o(1)}\big(&Q_x^2/T^4+Q_y^2/T^3
       +Q_x T^{2+\delta}/T^4 + Q_y T^\delta/T^3\\
       &+ Q_x Q_y T^{4+\delta}/T^7\big)\ll T^{-\eta}.
 \end{aligned}
$$
两坐标都不相同才需要末项。同一坐标的混合项可由相应单项吸收，因两个对角因子有界。所有指数均由假设严格为负。于是 $L^*PL$ 在最大范数上的算子范数小于一半。取
$$
      v=(1-L^*PL)^{-1}\mathbf1_B,\qquad
      w=\mathbf1_{I\times J}-(1-P)Lv .
$$
则 $\|v\|_\infty\le2,\ L^*w=0$，且在其余点 $w=1+O(T^{-\eta})$。所有矩精确保持。证毕。

这也给出严格的线性分离障碍。对候选盒上由允许测试线性组合产生的任意实函数，若在剩余点全非正，则其原盒总和非正，系数可以依赖全部数据。若有能从这组测量推出严格正下界的论证，它必须用到等权原子的额外结构，或其他未保持的观测。
