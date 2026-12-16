> **Historical record · 历史档案**  
> See the [release guide](../../verification/README.md) for supported commands. 旧编号、阶段状态和命令按成文时点理解。〔原档〕表示未随本版分发。

# 计算证书与重放

## 从项目目录运行

在解压出的 Grechuk22_PhaseIX_20261214 中，用 Python 3.12 或 3.13，保留断言。核心重放只需标准库。

~~~powershell
python -B check_archive.py
python -B replay.py
~~~

若历代目录仍按原名位于同一父目录，可追加历史核验。独立解压不要求同级历史目录。

~~~powershell
python -B check_archive.py --history
~~~

完整重放还需 python-flint 0.9.0 和 SymPy 1.13.3，可位于不同解释器。二者都在当前解释器时使用第一条即可。第二条是本机实际配置示例。

~~~powershell
python -B replay.py --full
~~~

[主重放器](replay.py) 只向临时目录写数据，对数学字段作等值比较，不比较平台名、路径、耗时。重放器将历史绝对库路径从临时副本中去掉。部分子代理的独立脚本默认写在其当前目录，直接调用请先复制到临时目录，优先用总入口。核对完整重放日志〔原档〕 及第八阶段核心检查〔原档〕。SHA256 清单覆盖压缩目录中除清单自身外的所有文件。历史输入的 15 个摘要在继承记录〔原档〕。

## 各证书的输入、算法和结论

* [因子及矩阵原始 JSONL](certificates/compute/final/factor_matrix.jsonl) 共 10,001 行，覆盖 $-5000,\ldots,5000$。生成器〔原档〕 使用 FLINT。[独立检查](certificates/lead/verify_fibers.py) 用筛出的素数试除核对分解，重新生成所有有符号因子，直接枚举二元向量核，对照完整原始表。$R$ 最大 8，零度最大 3，均为这个范围的观察。
* [判据](certificates/compute/primitive/check.py) 重建全部 40 类的三个 $D$ 及精确整数比较。[前驱程序](certificates/inherited/predecessors.py) 和[六样本](certificates/inherited/predecessors.json) 是 VIII.27 原件副本。先核对[六类闭包](certificates/compute/final/bfs_audit.json) 和[补充六类](certificates/compute/closure/closure.json)，再由独立检查对全部 12 个代表直接重算边，核对每个标签。原始 16 条记录中有扭点同余类，见[合计](certificates/lead/verify_fibers.json)。
* 三倍结果式〔原档〕 只提取必要计算。四次式〔原档〕 由多项式数组给主项和次数，对照[两组完整样例](certificates/compute/final/discriminant.json)。一般性还依赖 IX.16 的齐次主项证明。
* 两步完整枚举〔原档〕 从 [Pratt 树](certificates/compute/two_step/inputs_and_certificates.json) 出发，以素数递归证书和整数除法重建全部 528 个候选。[原始结果](certificates/compute/two_step/results.json) 有超过 4300 位的整数，重放器仅为本地已核验文件调整进程内位数限制。另一条路线用 [24 个直接群律计算](certificates/lead/short_steps.json)。该表最后一列是非立方见证模数，空值只给 $x=0$。
* 模 13 生成器〔原档〕 与行列式〔原档〕 分别重建[全部保留项](certificates/assist/symmetry/results.json) 和[每个矩阵](certificates/assist/symmetry/rank.json)。[扩域范数复验](certificates/lead/norm13.py) 不使用 FLINT。生成分解、比对键和临界半径的逻辑连接见 [IX.17](Degree12_Nonsymmetric_Quartic.md)。
* 单素数状态〔原档〕 用修正后的交换方向。[同步程序](certificates/lead/switch_product.py) 及[八标签检验](certificates/lead/switch_tail.py) 独立按整数方程生成所有模状态，输出[较小集合](certificates/lead/switch_product.json) 与[五模数逐层消去](certificates/lead/switch_tail.json)。不可把单个模数上的循环直接拼接为统一路径。

所有正式脚本输入、最终原始输出以及九份审稿记录随档提供。弃用的错误版本只留在对应工作区，未作为有效证书分发。计数主定理的分析部分有[完整书面推导](Integral_Point_Counting.md)，不靠有限范围枚举。
