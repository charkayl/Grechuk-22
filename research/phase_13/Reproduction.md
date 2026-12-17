# 第十三阶段复核与复现

从本阶段目录运行，Python 3.12 需开启断言。前两组不需要网络。全库清单从仓库根目录用 `python -B verification/verify.py hashes` 核验。历史文档及第十二阶段的表格保留在同级目录。下列说明区分原档的研究检查与[公开版重放](../../verification/README.md#phase-xiii)。

## 1. 基础核验

~~~powershell
python -B scripts/verify.py
python -B scripts/census_check.py
~~~

[分块核验](scripts/verify.py)检查源码摘要、区间覆盖、粗筛数及计数表。[见证核验](scripts/census_check.py)从判别式独立恢复两根。这两项均不重新搜索未列出的横坐标。

## 2. 关键计算证书

在已安装 python-flint 0.9.0 的环境中执行以下命令。

~~~powershell
python -B scripts/replay_selected.py
~~~

[统一入口](scripts/replay_selected.py)将选定计算与预期输出或指定值比较。若仅检查退出状态，需另行人工审阅数学结论。

1. 不经过原模筛，对 7859 个 x 用 FLINT 分解、逐因子验素和乘回，直接枚举正负 z 并检查 $y^2=(2-x^3)/z-z$。用每个块的端点与哈希确定抽样位置，加入全部曾命中横坐标。输出应与 [抽查结果](checks/census_check.expected.txt) 一致。
2. [两图消元](scripts/vertex_general.py)、[二进界](scripts/vertex_two.py) 的输出逐行对比存档的数学输出。随后复算分歧点及 [梯度法](agent_analytic/ramified_verify.py)。后一个程序的末行只说该脚本自身尚余 T2，T2 已由主稿二进界和 [几何重算](agent_geo/vertex_t2_audit.py) 处理。
3. 分别检查 $T_0$ 的退化配方、$T_3$ 的极端项、比例接触的两个临界值及亏格三多项式。核对 [交换递推](agent_analytic/verify_exchange.py) 与 [变化纤维](agent_analytic/verify_variable.py)。有些程序输出因式分解供人工阅读，成功执行只说明运行没有错误，详见 [审查范围](Independent_Audit.md)。这组检查不代表全部历史论证已经形式化。

## 3. 从头重做分块

通常不必重扫。需要重做时，使用另一份有独立空 blocks 目录和空工作缓存的副本，保留原数据。按 [数值实验](Numerical_Experiments.md) 安装编译环境及生成至 80 盒。count.py 要求父目录中有 phase_12/checks/T38/orbits.csv，以对照历史表。Windows 的增量命令如下。

~~~powershell
python -B scripts/extend_box.py 90
python -B scripts/extend_box.py 90 --merge
python -B scripts/count.py 90
python -B scripts/extend_box.py 100
python -B scripts/extend_box.py 100 --merge
python -B scripts/count.py 100
python -B scripts/verify.py
~~~

增量计算以 6 个 Idle 工作线程运行。设置 .build/pause_scan 标记会在当前分块后停止新分派。继续前撤销自行设置的标记。只有全部完成后再合并。时间戳、单块耗时和压缩包摘要随重算变化，应比对数学结果。内核的确定性范围限定为 $|x|\le10^8$，不能直接把目标改成 160。

## 4. 比例情形的参数枚举

在本目录分别运行以下命令，无第三方依赖。两套实现共享 [证明中的必要条件](Residual_Parameter_Check.md)，预期各给四个模筛幸存者，精确回代只余无效的 (1,1)。

~~~powershell
python -I -B scripts/residual_check.py 500000
python -I -B scripts/residual_buckets.py 500000
~~~

## 5. 一条给定 Laurent 公式的正向证书

[程序](scripts/verify_laurent_seed.py) 只需 Python 标准库。

~~~powershell
python -I -B scripts/verify_laurent_seed.py --selftest
python -I -B scripts/verify_laurent_seed.py INPUT.json
python -I -B scripts/verify_laurent_seed.py --solve INPUT.json
~~~

第一行可直接运行。第二行用于未来带种子的候选，第三行用于没有给 r 的系数组。输入是一个 JSON 对象，键为 m、A、p、Q、r、B、D、F、M、e。m 是大于 1 的非平方整数。A、p、Q、r 都写作两个有理数的数组，依次为常数项和根号 m 的系数。其余量是有理数，采用 JSON 整数或精确有理数字符串如 "3/7"，拒绝浮点数。变量含义见 [XIII.56 §2](Remaining_Contact.md)。m 不要求无平方因子，因为正向检验只需整数系数 Pell 单位。

先用 $r\bar r=M/e^3=n$ 和原方程核实给定种子。再用形式变量 $a$ 与 $n/a$ 代入 r、共轭 r 的位置。此时两者作为形式参数，不将后者当作前者在特殊数值下的域共轭。代入原式的剩余项是偶 Laurent 式，幂次在 −12 到 12 之间，乘 $a^{12}$ 后为关于 $a^2$ 的至多十二次多项式。因此 $a=1,\dots,13$ 的精确检验等价于全部系数为零。x 的四次首项非零，沿实二次单位轨道得到不同整数 x 无穷多，证明见 XIII.56。正向判定不要求这些输入来自历史模型的必要条件消元。

前六个自测均是故意的错误输入。尤其第一例在 $r=1$ 时得到 $(x,y,z)=(1,0,1)$，在 $a=2$ 就不再恒等。没有已知的正证书，故未测试真实成功案例。另有 Pell 子程序测试。整性子程序使用故意不满足恒等式的样例分别测试有、无整种子，普通模式和 --solve 均不会跳过恒等式检验。

## 6. 固定输入的 --solve 模式

先做同一个 13 点恒等式检验。未通过时报告错误并终止，不能从此认定原方程无解。若通过，程序才按 XIII.56 §2 求该输入的一个整种子或判定该输入无整种子。计算量可能很大，过长的十进制输出也可能触发 Python 的数字转换限制。异常、超时与人为中断都不能当作无解。

程序取 $H=2m|N(b_*)|$，允许 m 含平方因子。因为代数整数 $\alpha=a+b\sqrt m$ 的 $\operatorname{Tr}(\alpha)=2a,\operatorname{Tr}(\sqrt m\alpha)=2mb$ 均为整数。代回坐标时用 duv 同时清除 U 和 V 的分母，E 还含平方及 z 的因子二。用 $\epsilon=a_0+b_0\sqrt m>1$ 本身约化，设目标范数为 N。代表满足
$$
       2|J|\sqrt m\le\epsilon+|N|<a_0+(\lfloor\sqrt m\rfloor+1)b_0+|N|.
$$
同时反号 r 只改变 y 的符号，所以取非负 J 足够。每个代表的剩余类按单位乘法模 E 迭代，行列式为一，有限周期同时覆盖正负幂。命中时再恢复实际参数，重新检验范数、原方程和整性。这里没有对未知的全部系数组进行搜索。

[小范围交叉检查](scripts/verify_small_orbits.py) 可执行 python -I -B scripts/verify_small_orbits.py。预期 648 组、3192 次直接比较。程序对每个小范数先收集模周期中包含的类及其同时反号，再检查有限盒中每个实际点是否被覆盖，并在存在剩余类时选一对互为相反数的类测试代表恢复。

## 7. 迹与范数的模 9 证书

在本目录执行 python -I -B scripts/trace_mod9.py。预期模 3 两组，模 9 仅 e 非单位时剩下 243 组。只需标准库，保持断言开启。[数学范围与系数定义](Trace_Mod9.md) 说明哪些输入不在证书覆盖范围内。

## 8. 任意精度的反例测试

执行 python -I -B scripts/check_moving_moduli.py。[程序](scripts/check_moving_moduli.py) 重建 [XIII.58](Moving_Moduli_Seed.md) 在 h 为 1、5、25 时的有理参数，每组必须先通过范数及原整数点检验，再因恒等式失败而被拒绝。对任意 h 的同余证明见正文。

## 9. 迹零消元

[程序](scripts/trace_zero.py) 从第十阶段的 quartic_reduce.py 改写，读取本地 [C10 输入副本](checks/trace_c10.json)，断言其 SHA256，使用 python-flint 0.9.0。安装 §2 的依赖后，执行 python -B scripts/trace_zero.py。结果应有两行次数 (16,0,2,8)、(25,0,4,12)，以及射影值 [2,2,2,2]。

## 10. 统一排除

用与 §9 相同的环境执行 python -B scripts/normal_cone.py。[程序](scripts/normal_cone.py) 用三元指数元组和模 3 系数输出 [正文](Normal_Cone.md) 两个最低齐次式，再核查 26 个非零向量。系数输入与 §9 相同，只引用本阶段副本。
