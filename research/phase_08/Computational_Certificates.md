> **Historical record · 历史档案**  
> See the [release guide](../../verification/README.md) for supported commands. 旧编号、阶段状态和命令按成文时点理解。〔原档〕表示未随本版分发。

# 复算说明

整包核验〔原档〕 读 SHA256SUMS.txt、核对文件集合、文件内容和本地文件链接。加 --history 时另验 16 个第七阶段输入〔原档〕 与历史递归校验链。独立解压时同级历史项目不存在，可省略此参数。对归档的哈希检查只说明文件完整。

重跑器〔原档〕 在临时目录工作，脚本全部用 -B，禁止 -O。核心模式需 Python 3.12 与 python-flint 0.9.0。完整模式还用 Python 3.13.5 的 SymPy 1.13.3、NumPy 2.1.3、Numba 0.61.0。可令两个解释器指向同一个安装齐依赖的兼容环境。当前工作站自动查找既有 mathlibs 及 Anaconda。可用 --flint-path 和 --math-python 明示依赖位置。运行入口如下。

~~~powershell
python -B check_archive.py
python -B replay.py
python -B replay.py --full
~~~

本机已执行完整模式。原始重跑日志〔原档〕 记录版本及每项 PASS。重跑时不会反序列化归档的 pickle。完整模式在临时目录重新生成并仅核验新生成的副本。核心模式仅依赖透明的 JSON、文本和脚本。以下路径相对本目录的 certificates 子目录。

|入口|对应输出和验收|
|---|---|
|[lead/conic13_v2.py](certificates/lead/conic13_v2.py)|[32 项 JSON](certificates/lead/conic13_v2.json)。完整枚举并检查 GCD 筛，常数与零多项式在代码中分别处理。|
|[lead/confirm13_v2.py](certificates/lead/confirm13_v2.py)|双根检验〔原档〕。四个满次代表的共同中心、两单五双及互素。|
|compute/conic/enumerate.py〔原档〕|另一整表〔原档〕，5,260,645 个规范候选，222 项。重跑逐行比对，略过耗时行。|
|compute/conic/verify_p13.py〔原档〕|SymPy 分解〔原档〕，逐项核对奇重性及种子。|
|lead/orbits13.py〔原档〕|规范比对〔原档〕。对 32 个代表展开后与 222 项直接做集合相等检查。|
|[lead/cubic13.py](certificates/lead/cubic13.py)|[四个三次商命中](certificates/lead/cubic13.json)，共 2,599,051 项。复跑器还检查每一命中的常数平方类与判别式。|
|[lead/primitive.py](certificates/lead/primitive.py)|[高度穷尽](certificates/lead/primitive.json)。两个目标，三种 Mordell 纤维与固定 $x$ 的因子对。|
|[lead/predecessors.py](certificates/lead/predecessors.py)|[通用前驱自测](certificates/lead/predecessors.json)。三整数命令行模式另见 VIII.27。|
|compute/compute.py〔原档〕|商函数〔原档〕。代数扩张中精确除法多项式。|
|compute/words.py〔原档〕 与 examples.py〔原档〕|短词输出〔原档〕、分数例子〔原档〕。种子列表总数 12，遍历取前 7 个，字母为四纤维乘 2、3、5，词长至多 2。不把 0 个全局回整样本解释为定理。|
|[compute/conic/replay_two_hop.py](certificates/compute/conic/replay_two_hop.py)|[两个三倍](certificates/compute/two_hop_exact.txt)，复算精确大整数和 11 处三组赋值。|
|compute/vii22_generator.py〔原档〕|完整表达式〔原档〕、原始输出〔原档〕。共 25 槽，E17 至 E24 恒零。|
|assist/bridges.py〔原档〕|全部数据〔原档〕。有限盒和模良素数的点表核对。|

原始报告见计算代理〔原档〕和独立规范说明〔原档〕。原始笔记的局限与纠正由[审计汇总](Independent_Audit.md)说明。不存在依赖未归档数值近似的证明。未调用 SageMath、PARI/GP 或 Lean 作为验证依据。
