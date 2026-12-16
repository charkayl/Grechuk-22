> **Historical record · 历史档案**  
> See the [release guide](../../../../../verification/README.md) for supported commands. 旧编号、阶段状态和命令按成文时点理解。〔原档〕表示未随本版分发。

> 历史计算说明。文本输出仅选录部分数学证书，运行命令请使用临时副本。

# C51 二次变换与有限域诊断

Python 3.13.5，SymPy 1.13.3。确定性精确运算。

运行 python -B -X utf8 symbolic.py
得到 G、Delta、S²−Delta、在 B=∞ 取首项 B² 的平方根截断 L0，以及 Delta−L0² 的分解。G 关于 W 为二次，S²−Delta=(LC_W G)G/81。

运行同样命令 remainder.py
代 W=W0，B=cF 后按 F 取余，得到 −(S+L0) 的余式。输出见 remainder_output.txt。

运行 diagnostics.py
对每个指定 p、每个非零 c 和全部 t 枚举 w，检查 D 是否为平方。B=0 时强制 w=w0。diagnostics.csv 保存逐 c 覆盖数及失败 t；witnesses.csv 保存逐 t 的首个证人。指定素数的每个非零 c 均通过。仅有限域诊断，不推断有理数情况。

输出见对应 *_output.txt，各命令退出 0。输入见 input.txt，SHA256.txt 列出文件校验和。
