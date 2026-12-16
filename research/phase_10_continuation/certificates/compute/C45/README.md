> **Historical record · 历史档案**  
> See the [release guide](../../../../../verification/README.md) for supported commands. 旧编号、阶段状态和命令按成文时点理解。〔原档〕表示未随本版分发。

> 历史计算说明。文本输出仅选录部分数学证书，运行命令请使用临时副本。

# C45 符号核验和有限高度搜索

判别式为 64S，S 无重根且在 Q 上不可约。S 的多项式判别式为 2^29·3^15·5^4。小整数 Möbius 变换（矩阵元素绝对值 ≤2）保持 S 至标量的仅恒等变换。此有限检查不排除更一般的有理或代数变换。另检查 S 为二次式复合三次式或三次式复合二次式的系数方程，均无解。

高度 ≤3000 的完整约分搜索得到 w=−4,0,2，取 sqrt(S) 非负。对应 q 分别为 {−67/64,0}、{1/2}、{−5/8,0}。无可提升至非零有理 a,h 的点。搜索未扩大高度。

运行命令均为 python -B -X utf8 脚本名。Python 3.13.5，SymPy 1.13.3。symbolic.py 核式及检验小系数变换，transforms.py 检查多项式复合，points.py 搜索并检查 q 到 a,h 的提升。对应输出分别见 symbolic_output.txt、transforms_output.txt、points_output.txt，退出码均为 0。

jacobian.py 计算好素数上曲线的 Fp、Fp² 点数，由 zeta 函数得到 Jacobian 群阶。jacobian_output.txt 各列依次为 p、二次扩张非平方元、N1、N2、a1、a2、#J，退出码 0。模型 y²=S，偶数次无穷远点按首项是否平方计数。仅给出群阶，未计算群结构或最小模型。

gp、sage、magma、pari 未在 PATH 找到，cypari2 模块未发现。未安装软件。输入见 input.txt，SHA256.txt 为文件校验和。
