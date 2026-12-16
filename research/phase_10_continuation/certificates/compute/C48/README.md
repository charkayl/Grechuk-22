> **Historical record · 历史档案**  
> See the [release guide](../../../../../verification/README.md) for supported commands. 旧编号、阶段状态和命令按成文时点理解。〔原档〕表示未随本版分发。

> 历史计算说明。文本输出仅选录部分数学证书，运行命令请使用临时副本。

# C48 参数核验与有限搜索

Python 3.13.5，SymPy 1.13.3。确定性精确整数与有理运算。

运行 python -B -X utf8 symbolic.py
核对 theta²=2 下的分解、曲面恒等式，输出 R、V、R²−Vq⁴、V−R²/q⁴ 和两次多项式除法。V=(C²−z0)q²−3x0p²。

运行同样命令 search.py
枚举所有指定 s 和 d。先用小模数 gcd(A0,m) | (V-d¹²) 筛选，再做精确整除和 d⁶ 条件。共 112545 对。唯一整数 lambda 对应 (s,d,lambda)=(0,1,0)，得到 (X,Y,Z)=(1,0,-1)。

运行 verify.py 独立用试除枚举因子，不采用同余预筛。计数一致，并核对通过者的曲面恒等式及坐标整性。所有脚本退出 0。输出分别见 symbolic_output.txt、search_output.txt、verify_output.txt。结论限于指定范围。

输入见 input.txt，SHA256.txt 保存文件校验和。
