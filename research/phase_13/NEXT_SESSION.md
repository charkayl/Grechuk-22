# 第十三阶段接续


## 事实状态

- $z^2+y^2z+x^3=2$ 的有限或无限、Zariski 稠密以及任何无界计数下界均未解决。最先读 [总览](PhaseXIII_Report.md)、[签核](Mathematical_Signoff.md) 和 [独立审查](Independent_Audit.md)。
- 按带符号闭盒有 $N(38)=249,\ N(50)=313,\ N(64)=381,\ N(80)=455,\ N(90)=529,\ N(100)=579$。大盒明确见证 $N(128)\ge657,\ N(160)\ge681$。局部密度模型 $c\simeq5.864818$，未证渐近。
- C07 恢复后的 90、100 增量已全部合并，有 1252 个块，均已核对。可先在本目录运行 python -B scripts/verify.py 和 python -B scripts/census_check.py，深度复算见 [复现说明](Reproduction.md)。

## 数学上值得接续的方向

1. 真目标解析计数仍缺 [补弧的单侧估计](Fixed_Target_Counting.md)。主项为正只控制选定的弧。特别留意 [全频插值](Full_Frequency_Test.md) 和 [删除真平方检验](agent_analytic/Triple_NoSquares.md)。任何借助平均右端、可变弧权或同余均匀性的方法都须解释为什么能排除零个真点这一反例机制。
2. 若研究独立两切线，先读 [XIII.42](Tangent_Jets.md)。固定种子同尺度上限已很强。更重要的是不同种子之间的覆盖或相互约束。不能直接把固定种子估计对任意多个起点相加。
3. 最明确的双端构造接口是 [带标记的四参数](Seeded_Contact.md)。方程 $uv=x^3-2$ 在这里用 $u=-z,v=z+y^2$。必须核实实二次端、极阶、逐支偶交和正规化上的有理整种子，尤其当 $y=0$ 或像奇异时。只有全部成立才能用 X.25 给出无穷整点。
4. 对生成函数域的双端商模型，[XIII.49](Vertex_Exclusion.md) 已保证锥顶不在三次曲面上，可以直接使用三次投影。[XIII.52](Proportional_Contact.md) 处理 $p_1,\ell$ 相关情形，有限性非有效。**[XIII.55](Proportional_Obstruction.md) 现已排除该比例分支所有正规化整种子。** 不应再为找种子而延长 XIII.53 搜索或求亏格三曲线全体有理点。新的必要条件是 $p_1,\ell$ 线性无关，对应 X.35 中 $D\ne0$。先读 [剩余模型](Remaining_Contact.md)，保留 $ij-9M^2\ne0$、$R_{00}R_{20}R_{02}\ne0$。逐模型整性已经可判定，见 [工具说明](Reproduction.md) §§5–6。**[XIII.60](Normal_Cone.md) 已排除 $s=A+C,k=AC,M,B$ 均为 3 进整数且 $(1+k)^2-s^2$ 为单位的一整族。** 先处理非单位或非整参数。中间 [XIII.57](Trace_Mod9.md) 给出必要同余，[XIII.58](Moving_Moduli_Seed.md) 解释固定精度的局限，[XIII.59](Trace_Zero.md) 只在迹零时消元。XIII.60 已覆盖这些假设下任意迹和任意 $v_3(e)$。
5. [交换方向](agent_analytic/Exchange_Pencils.md) 在 $x=-n,u=z,v=z+y^2$ 的记号下要求新的独立有理方向，任意固定有限组切线的群中组合受限。两个投影的 u 符号相反。
