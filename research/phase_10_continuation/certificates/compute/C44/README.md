> **Historical record · 历史档案**  
> See the [release guide](../../../../../verification/README.md) for supported commands. 旧编号、阶段状态和命令按成文时点理解。〔原档〕表示未随本版分发。

> 历史计算说明。文本输出仅选录部分数学证书，运行命令请使用临时副本。

# C44 五个剩余素数的真解

所有五个素数均找到 d=4、导数矩阵满行秩 24 的样本。无未覆盖素数。results.json 存储构造参数及升幂系数，末尾可有零填充。种子 (x(0),y(0),K(0)) 分别为 p=5:(2,0,4)，7:(0,0,6)，11:(2,0,8)，37:(18,0,8)，193:(2,0,13)。

Python 3.13.5，标准库，确定性。运行 python -B -X utf8 search.py
按 a,h,b 枚举，预先建立 h² 和非零四次幂查表。按给定关系计算 d1,e，筛选常数约束、A5 非零及 4A5s 为四次幂，s 取 ±4。构造多项式并检验恒等式和秩，首个满秩样本即停止。未穷尽所有真解。

运行 python -B -X utf8 verify.py
独立核验 results.json 中的次数顶项、残差零和 24×26 导数矩阵秩。矩阵列为 12x²t^i (i=0..7)、−4y³t^i (i=0..5)、2Kt^i (i=0..11)。输出见 verify_output.txt。搜索与验证均退出 0。

输入见 input.txt，原始搜索输出见 output.txt，SHA256.txt 为文件校验和。
