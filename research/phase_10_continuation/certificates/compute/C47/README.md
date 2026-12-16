> **Historical record · 历史档案**  
> See the [release guide](../../../../../verification/README.md) for supported commands. 旧编号、阶段状态和命令按成文时点理解。〔原档〕表示未随本版分发。

> 历史计算说明。文本输出仅选录部分数学证书，运行命令请使用临时副本。

# C47 二次共轭弦

Python 3.13.5，SymPy 1.13.3。运算为精确有理符号运算。无随机搜索。

运行 python -B -X utf8 compute.py
输出 P0、R、A、B、坐标约分、分子分母普通总次数最高形式、分母关于 b 的判别式及曲面恒等式。权为 (1,1)。

运行同样命令 branches.py
共同分母核代入 a=tb 后为 b⁴[dF(t)−G(t)]，d=b⁶，
F=16t(11t⁸+120t⁶+168t⁴+96t²+48)，G=(3t²+2)²，互素。
固定 a 或 b 时，若各坐标都为另一变量的多项式，则非恒定分母的根必须是分子分母结式公共根。公共结式的有理根仅 0。a=0 时 y,z 有极点。b=0 时 A 恒为零，公式未定义。

运行 samples.py 检查 8 组同分母高度 ≤35 的有理输入。所有输出非整，列出指定素数处三个坐标的最小赋值。这是有限样本，不排除其它整值或局部整值。

输出分别为 output.txt、branches_output.txt、samples_output.txt，退出码均 0。输入见 input.txt，校验和见 SHA256.txt。
