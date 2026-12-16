> **Historical record · 历史档案**  
> See the [release guide](../../../../../verification/README.md) for supported commands. 旧编号、阶段状态和命令按成文时点理解。〔原档〕表示未随本版分发。

> 历史计算说明。文本输出仅选录部分数学证书，运行命令请使用临时副本。

# C53 X.31 参数检查

Python 3.13.5，标准库。确定性整数运算。

运行 python -B -X utf8 search.py
hilbert.csv 列出 R,S,q 模8 的全部组合及方程相容性、Hilbert 符号和负 Jacobi 符号。Hilbert 使用奇单位 u,v 的标准公式 (2u,2v)_2=(-1)^((u−1)(v−1)/4+(u²−1)/8+(v²−1)/8)，其中 v=−S。方程相容行的符号均相等。因 e 奇，|se| 模8 与 S 相同至符号，(2/·) 不受此符号影响。

搜索 |r|,|s|≤80 的非零奇数及全部合格 e，以 2s³ 整除和整数平方根检查 q²，核对 (31.3)、原曲面与 Jacobi。hits.csv 存全部命中。唯一命中 (-1,-1,3,4)，E=1026，二次序导子 3，原点 (-7,8,5)，T=20 对应有根顺序。

运行 verify.py 独立检查命中点、导子与三次式。输出见 verify_output.txt。另一符号点 (-7,8,-69) 满足曲面，所列 T 不为其该顺序三次式的根。search.py 和 verify.py 均退出 0，原始输出见 output.txt 和 verify_output.txt。有限范围不外推。

输入见 input.txt，SHA256.txt 列出文件校验和。
