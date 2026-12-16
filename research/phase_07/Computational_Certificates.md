> **Historical record · 历史档案**  
> See the [release guide](../../verification/README.md) for supported commands. 旧编号、阶段状态和命令按成文时点理解。〔原档〕表示未随本版分发。

# 计算证书和复现

本阶段目录中执行，普通 Python 模式，勿用 -O。原始输出只读复核，大表重建在独立临时目录。没有向历史项目写文件。

~~~powershell
python -B check_archive.py --history
python -B replay.py
python -B replay.py --full13
python -B replay.py --full19 --cores 8
~~~

* 第一行校验本阶段清单、内部链接、16 份继承输入和 VI 至历史证书的只读验证链。
* 第二行以 python-flint 逐行验证两素数的范数余式表、逐命中回乘、分支计数、二次域种子、模 13 变号表和提升。它不重做全部位筛。
* 后两行分别重新编译并重建相应素数的三张范数表、六张正式日志和二次子盘。表按字节、日志按行与归档比对。调小 cores 可减少并发。模 19 初次正式运行各任务分别执行，模 13 还以完整重建入口〔原档〕复验。未为凑次数再次运行模 19 全筛。

环境为 Windows 11、Python 3.12.10、python-flint 0.9.0。Luna 用 Anaconda Python 3.13.5、SymPy 1.13.3 和同版 python-flint。重建需 Windows .NET Framework 64 位 csc.exe（本次 14.8.10001.0，C# 5），编译参数 /optimize+ /checked+ /platform:x64。检查脚本不执行代理日志中的命令。部分原始开发脚本写有本机库或数据绝对路径，可移植复核优先用根目录 [replay.py](replay.py)。

## 模 19 主证书

[方案与穷尽性证明](Degree12_Effective_Enumeration.md) · 轨道的 C# 源码〔原档〕 · 行数和有效对〔原档〕 · 小表〔原档〕 · 位集、开平方及完整命中输出〔原档〕。输入固定 $p=19,\theta^3=2$，分别取 $Q=1,T,T^2-2$ 及小表三种极阶。每行二进制表为 12 字节，前六字节为首一 $D$ 的低六项，后六字节为 $r$ 的六项，均升幂，没有文件头。小表同理每行六字节。PGL 与 Frobenius 的轨道代表不是几何像数量。

|输入|计算记录|独立核验|
|---|---|---|
|[poly.bin](certificates/lead/p19/poly.bin)、[split.bin](certificates/lead/p19/split.bin)、[ns.bin](certificates/lead/p19/ns.bin)|[poly60](certificates/lead/p19/poly60.expected.txt)、[split60](certificates/lead/p19/split60.expected.txt)、[ns60](certificates/lead/p19/ns60.expected.txt)|[重建纵坐标与秩](certificates/lead/p19/lifts19.json)|
|多项式三次〔原档〕、分裂三次〔原档〕、常数 1|[poly30](certificates/lead/p19/poly30.expected.txt)、[split30](certificates/lead/p19/split30.expected.txt)、[split03](certificates/lead/p19/split03.expected.txt)|Luna 重验〔原档〕|
|Child.cs〔原档〕，参数 19|候选〔原档〕 及 722 个源值的检查摘要〔原档〕|显式运算〔原档〕 和 独立 FLINT 实现〔原档〕|

每张日志的第一行是轨道行数、实际测试规模与命中数，随后为全部通过项。空表也保留首行。筛除的非解以确定性位集和可复算的分层计数表示，没有逐一写出数万亿条失败元组。留在表上的 291 行全部通过直接整除、素域平方检验和次数复核。子盘是额外的二次扩域检查。全部六张表的次数判定均无需模 $19^2$ 提升。

## 模 13 和辅助运算

* [31 式](certificates/compute/build_system.py)、[对称测试](certificates/compute/special_family.py)、14 张开图〔原档〕 的输入输出与说明在各自目录。用 Anaconda Python 在临时副本执行，按 README〔原档〕 所示把 stdout 存到新文件。
* 变号商〔原档〕 对 340704 项全分解。另一实现〔原档〕 以 gcd 预筛，随后精确分解。命令为 python -B signcheck.py 13。
* Norm13 说明〔原档〕、Screen〔原档〕、子盘的第二实现〔原档〕、[模 13 候选与提升记录](Residual_13.md)。另存 lift13.py〔原档〕、lift_high.py〔原档〕 和 lift19.py〔原档〕 供逐项检查。模 13 初步的 split01、split02、split31 三张诊断表可用 Screen.exe split 0 1 2、Screen.exe split 0 2 2 和 Screen.exe split 3 1 6 small_split1.bin 另行生成，不作为证明输入。
* 5 进逐步算术〔原档〕 由标准 Python 运行 check_v5.py。局部严格结论也有[手证](certificates/review/Initial_Audit.md)，没有把任意精度的近似等同于有理恒等式。

全部新增定理的证据等级见[登记表](Proven_Lemmas.md)。哈希只能确认文件未被改动。程序完整性、理论归约和独立复核的范围见[审稿表](Independent_Audit.md)。
