# 新构造与外部研究核查

## 可核查的公开状态

截至本次 2026-12-16 的公开检索，[Grechuk 综述 v12，第 3 页](https://arxiv.org/pdf/2404.08518v12#page=3) 仍把该式整数解的有限性列为未决。[Agbanwa 开放题跟踪器](https://jagbanwa.github.io/OpenDiophantineTracker/) 的静态页和 [固定提交的数据](https://github.com/JAgbanwa/OpenDiophantineTracker/blob/f158861ccfec2c21e1107e5d908b3b76aebf71cd/data/paper-sync.js) 版本有差异，后者标 v11，论文 v12 更新更晚。不能用网页端初始显示的零条目判定问题已解决。

[Agbanwa 公开研究目录](https://github.com/JAgbanwa/PolynomialDiophantineEquations/tree/80d623d5a1ea1f41b66474e9aed54585d8cc09fa/diophantine_z2_y2z_x3_minus2_solution/integer_solutions_z2_y2z_x3_minus2) 的文件夹名称含 solution，但正文将本题标为开放，含关于特定对称构造的阻碍。其数据已 [逐行对照](Numerical_Experiments.md)。其中 PARI 脚本的全称结论未作为本期定理输入。公开检索未发现解决本方程的可核证明，不足以断言世界上没有新证明。

## 表示法与投影的限制

[Grechuk–Agbanwa 的二次型论文 v2](https://arxiv.org/pdf/2607.06627v2#page=9) 发展了多项式值由二次型表示的方法，成功处理了 $x^6-4$ 的两平方和表示。对本式可把 $z(z+Y)=2-x^3$ 看作分裂二次型，变量独立时每个右端都能表示（例如 $z=1$）。额外条件 $Y=y^2$ 在变换后依旧存在。二元分裂型的整数线性自同构也不能提供无限轨道，因其在两条坐标轴上置换，保持整格迫轴缩放为单位。该判断只排除省略平方检验的用法，不排除进一步耦合其他约束。

新一轮把投影切线的两组斜率完全独立。见 [六次映射、局部消去与路径](Independent_Tangent_Parameters.md)。从所有 $80$ 盒轨道反向搜索，确有通过负和中间态返回真解的例子，放宽种子也有三个经过带分母中间态的例子。这里的回整不保证可反复迭代。

## 可检验的新参数

给定整数种子与目标，先用首一化六次式判定能否两次切到。若改为直接指定三个横坐标 $a,b,B$，前后两步存在有理斜率的必要条件为
$$
 a^4+16a-4b(a^3-2)=q_1^2,\qquad
 b^4+16b-4B(b^3-2)=q_2^2.
$$
它们来自 $vR+uS=3b^2, RS=B+2b$ 等二次式判别，分别对第一步和第二步成立。因子分配控制终点的和。解除两项判别后仍需终态两因子整、有非负平方和，并证明不同像无限。中间态保持正和或互素均不是强制条件。

## 变动的 Mordell 纤维

[Amoyal 定理 B、推论 2–3](https://arxiv.org/pdf/2612.06352#page=3) 中，无秩因子的推论 3 要求曲线有非零有理扭点。固定 $y=s$ 的曲线
$$
       B^2=A^3+16(s^4+8),\qquad (A,B)=(-4x,4w)
$$
不能直接使用这一条。[X.41](../phase_10_continuation/proofs/Rational_Involutions.md) 的有理扭点分类给 $A=0$，故需 $s^4+8$ 为平方。整数 s 时由 $(k-s^2)(k+s^2)=8,\ k\ge0$，只余 $s=\pm1$。有理 3 同源不足以给有理 3 扭点。改到随 s 变化的二次域会引入随域变化的常数。另一推论仍有秩因子，定理 B 是二择一。故尚未解除 [X.13](../phase_10_continuation/proofs/Product_Height.md) 的条件。

[Chan–Koymans 论文引言](https://arxiv.org/pdf/2611.31390#page=1) 的计数允许椭圆曲线判别式在整个区间变化，单独选取与 $s^4+8$ 成固定比例的值是稀疏限制。总量渐近不能单独推出这个子族的下界。

## 本轮完成的两组正向测试

[交换对应](agent_analytic/Matrix_Exchange.md) 有确切的无限有理轨道，连越来越多地方的整性都能满足。转到 [变化 y 的切线族](agent_analytic/Exchange_Variable.md) 虽能让 y 为无穷多个整数，其他坐标仍有分母。有限组切线族的群运算受 [XIII.51](agent_analytic/Exchange_Pencils.md) 限制。

双端单位构造一旦找到合格整种子就会直接解决无限性。其 [满秩范数正规形](Full_Rank_Norm.md) 以及 [四次范数的接触约束](agent_geo/Quartic_Contact_Review.md) 是两个不同表示。前者的整种子位置一般不能归一成 $q=1$。后者的锥顶已由 [XIII.49](Vertex_Exclusion.md) 排除，两个一次式成比例时又有 [XIII.52](Proportional_Contact.md) 的有限性定理。

## 封存前的文献复查

2026-12-17 只读核对了 [Grechuk v12 的版本日期](https://arxiv.org/abs/2404.08518) 和 [第 3 页式 (5)](https://arxiv.org/pdf/2404.08518v12#page=3)，该版仍将有限或无限列为开放。[Shoal](https://shoal.club/shoal/small-cubic-diophantine-equations) 讨论同形方程，不把相邻常数的构造计入本题。另有 [Hexagon 的 49 题汇编](https://hexagonmath.org/2610.00531v2)，其编号属于该站，不能按同号 arXiv 论文引用。没有把汇编摘要当作本题已解决的证据。

GitHub 的公开主分支复查仍指向 80d623d5a1ea1f41b66474e9aed54585d8cc09fa。直接核过同仓库两份文稿的定理范围。[五页的除子参数化](https://github.com/JAgbanwa/PolynomialDiophantineEquations/blob/80d623d5a1ea1f41b66474e9aed54585d8cc09fa/diophantine_z2_y2z_x3_minus2_solution/diophantine_z2_y2z_x3_minus2_solution%20%281%29.pdf) 对给定 x 保留平方检验。[六页的分类](https://github.com/JAgbanwa/PolynomialDiophantineEquations/blob/80d623d5a1ea1f41b66474e9aed54585d8cc09fa/integer_solutions_z2_y2z_x3_eq_2/integer_solutions_z2_y2z_x3_eq_2.pdf) 按 x 分区，并给定 x 后计数。两份文稿都没有证明命中平方的 x 无界或有界。公开文件只在内存读取，未把 PDF 放入本地档案。
