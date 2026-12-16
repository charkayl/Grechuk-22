# 下一次研究入口

**原式未解决。** 先读 [签核](Mathematical_Signoff.md)、[审查](Independent_Audit.md)、[依赖](Theorem_Dependency_Graph.md)、[失效路线](Failed_Approaches.md)。旧档只读，新增研究另建目录或保留当前校验快照后再写。前十一阶段按 [XI 的恢复索引](../phase_11/Historical_Results.md) 和各编号证明定位。

1. **优先回到真下界。** 固定右端 $F=2$ 的 [X.68](../phase_10_continuation/proofs/Extended_Arcs.md) 仍缺实部余弧控制。先按分母 q、y 对偶频率 h 分块，检查对 $G(q,h)$ 的带符号双和是否可利用 CRT 逆元扭转。避免仅对绝对值式 (73) 调参。XII.1 的 M 与缩窗只排除了某种推论，不是平方命中。另一可取方向是构造保留下一步可行性的变化参数整轨道。不要把 T=38 的拟合斜率当作下界。
2. **两步切线。** [统一上界](proofs/Two_Tangents.md) 和 [局部筛](Infinite_Constructions.md) 已把固定有理规则限至 $6\le d\le91$ 或特殊上界 88，$A=uvP$ 有四类 CRT。先检验 2、3 进退化时可否同时限制最高系数和低次结式。例如在 3 进 $v_3(P)\ge1$ 时分析外盘，不能只取模 3 丢掉次数。若尝试代数斜率，应按 [覆盖版](proofs/Algebraic_Slope.md) 记录加入 y 后的次数 m。找出一个 $W(P)=KQ^2$ 还要核 $\deg K\le2$、实符号、分母及一枚可重复整种子。
3. **移动中心。** [XII.3](proofs/Moving_Budget.md) 的有效差除子不能改成严格变换。下一步调查可否在跨坐标相切除子上量化修正，或在小高度参数曲线的计数里降低单端 $T^{1/2}$ 障碍。条件性成果均保留 VQ 标记。
4. **倍点。** 先用 [XII.6](Division_Extensions.md) 的类内缺陷与饱和类二分。$n=30,w=28$ 仍未排除。$C=0$ 时注意盘外仍有四个简单 J 根的可能，不能复制 n=27 的结尾。优先统一约束。
5. **数据。** [实验记录](Numerical_Experiments.md) 给脚本、精确轨道和模型。若扩大盒需换整数宽度，禁止直接去掉 T=38 的检查。已含 x 范围外沿但 y 超窗的轨道，故 $N(160)\ge313$ 而 $N(160)$ 未知。重放请使用副本，校验可在原目录只读运行 python scripts/verify.py。
