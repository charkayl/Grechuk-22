> **Historical record · 历史档案**  
> See the [release guide](../../../../../verification/README.md) for supported commands. 旧编号、阶段状态和命令按成文时点理解。〔原档〕表示未随本版分发。

> 历史计算说明。文本输出仅选录部分数学证书，运行命令请使用临时副本。

# C49 平方差及次数 10

Python 3.13.5，SymPy 1.13.3。运行 python -B -X utf8 symbolic.py 核式及 R=D-H²。factor_output.txt 保存分解，F 在 Q 上不分解，在 Q(√3) 上为 (t¹²+270+156√3)(t¹²+270−156√3)。

对 d=10，h-H=δ= u/t+v/t²+z/t³。∞ 的次数比较使 u=v=0，0 的最低项给 z=2B²/27。比较最高项得 w 的首项 78t¹⁰/B。归一化取 β⁶=B，t=βτ，w=β⁴W，h=β⁹J。常数项 -2 必须变成 -2/B²。最高各项递推不受该常数影响，得到 W=78τ¹⁰+(895/26)τ⁴。因此 w=78t¹⁰/B+(895/26)t⁴。

运行 d10_verified.py 验证一般 B 的残差 2Hδ+δ²−R=4B³+6577B²t⁶/169−8B，B≠0 时不可能恒零。eliminate.py 在 B=1 下还计算了 d=8,9 的辅助消元，不能直接推广至任意 B。

输出见对应 *_output.txt。d10_general.py 首次运行末行多余标记导致退出 1，d10_verified.py 已修正并退出 0。SHA256.txt 列出校验和。
