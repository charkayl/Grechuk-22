> **Historical record · 历史档案**  
> See the [release guide](../../verification/README.md) for supported commands. 旧编号、阶段状态和命令按成文时点理解。〔原档〕表示未随本版分发。

# 复现入口与证据等级

所有命令在本阶段目录运行，使用普通 Python 模式，勿加优化参数。脚本在临时目录生成新输出。历史文件只读。无须运行整个消元过程即可验证九次主证明。

## 一　九次有限性

~~~powershell
python -B replay.py --history --csharp
~~~

已通过，终端记录〔原档〕。去掉 --csharp 时只需要 Python 标准库。去掉 --history 可在没有历史目录时检查本轮自带的剩余表和新穷举。--history 检查第五阶段 67 项、第四阶段 97 项和 29 项原输入的 SHA-256，并验证 24 行表来自第五阶段。哈希检查仅验证档案未变更。旧表的穷尽性使用 V 阶段的完整复跑记录〔原档〕、[证书入口](../phase_05/Computational_Certificates.md) 和 [J1](../cross_stage/verify_degree_five.py)。本轮没有重跑旧大型搜索。

| 输入与代码 | 原始结果 | 验收条件 |
|---|---|---|
| [seven.py](certificates/lead/seven.py) | [seven.log](certificates/lead/seven.expected.txt) | 六行规范的组数、筛后数、精确命中数与主证明一致 |
| [seven_independent.py](certificates/review/seven_independent.py) | [独立输出](certificates/review/seven_independent.expected.txt) | 位集交及整数打包乘法，六组计数和两条满次逐项一致 |
| [ScanF7.cs](certificates/compute/F7/ScanF7.cs) | [输出](certificates/compute/F7/F7_results.txt) | 独立遍历 $7^8$，两条首一根，截面余式均为零 |
| [tangent7.py](certificates/lead/tangent7.py) | [余式](certificates/lead/tangent7.expected.txt) | 两行回代，两个三阶子式等于 6 |
| [verify7.py](certificates/assist/verify7/verify7.py) | [输出](certificates/assist/verify7/verify7.expected.txt) | 直接平方检验，两个 8×7 矩阵均秩 7。对 $(6,2)$ 多允许 $y_1$ 自由，故为原集合的 7 倍，仍零命中 |
| [symmetric13.py](certificates/lead/symmetric13.py) | [模 13 短复核](certificates/lead/symmetric13.expected.txt) | 直接判定 371,293 组对称满次系数，常数项通过 52,728 组，无多项式平方命中 |
| [finite.py](certificates/compute/finite/finite.py) | [模 13 逐行表](certificates/compute/finite/finite_results.txt) | 雅可比、回乘、截面余式和 $k$ 单位。以第五阶段的 [24 行输入](certificates/compute/finite/disc_proof.expected.txt) 为前提 |

主程序先排除点值非平方，再按系数开方并回乘。有限域函数相等与多项式相等分开。第一版 C# 有循环变量和常数项错误，未用于结果。归档的是独立复查后实际编译通过的修正版。--csharp 默认使用 Windows .NET Framework64 v4.0.30319 的 csc.exe，可以用 --csc 指定编译器。

## 二　几何商与覆盖

要求 Python 可用 python-flint 0.9.0（本机 FLINT 3.6.0），另一个或同一个 Python 可用 SymPy 1.13.3。标准同环境命令如下。

~~~powershell
python -B replay_chart.py
~~~

本机主 Python 3.12.10，SymPy 使用 Anaconda Python 3.13.5。python-flint 仅安装到本任务主代理独立目录的 mathlibs，归档不含二进制依赖。实际运行采用以下命令。

~~~powershell
~~~

空目录复算通过〔原档〕。依次在 exploration/lead〔原档〕 下选用下列文件。复跑器仅复制源码，两个 Python 中间对象由本次 SymPy 在全新目录产生和读取，不加载归档外部的序列化对象。

1. sections.py、reduce1.py、linear.py 从原式生成 compact.json〔原档〕，与归档的有理式逐项比较。代理的另一份中心化表达式〔原档〕作为旁证。
2. flreduce.py、flcut.py、flproj.py 产生四份投影 JSON，回查与归档一致。chart_verify.py 验证必要消去的每一处单位和梯度，见原始输出〔原档〕。
3. projection.py、kummer.py 计算整数切片、模 13 二元结果式、幂特征。比较输出〔原档〕和65 次多项式低次至高次系数〔原档〕。不可约性使用 FLINT 精确因式分解。这里不是独立证明检查器。
4. series.py 2048 从原代表重建形式展开，与全部系数〔原档〕比对。degree_lower.py 回代并计算 2025 行的有限域秩〔原档〕。

## 三　仅供探索的计算

* prime_scan.py〔原档〕 为 $2l+1\ne0$ 图的辅助筛，完成 13、37 后停止。local_gcd.py〔原档〕 先按投影求公根再用剩余方程筛。输入 special.json 由 special.py 生成。首组输出〔原档〕 来自参数 13 37 61 181，其他输出〔原档〕 来自 5 7 11 17 19 23 31 43 73。pole 仅指必要投影的候选，不能认作原模型。这些结果不作为完全排除证书。
* CubicSearch.cs〔原档〕 检验 $(6,2)$ 型的一元三次图，在 13、37、61、181 的原始计数〔原档〕均无命中。与主证明的模 7 枚举不同。
* 低次数猜测程序和 512 项展开只保留为探索记录，未用来推断精确覆盖次数。高成本整系数完整结果式已经停止；若重启，使用现成 p8.json、p4.json，优先以模素数和插值验证新的几何假设。

## 校验

~~~powershell
python -B check_archive.py --history
~~~

SHA256SUMS.txt 不包含自身。资源记录是运行期间的固定快照，不会随复跑程序更新。所有复跑都与 Lean 内核形式化分开。
