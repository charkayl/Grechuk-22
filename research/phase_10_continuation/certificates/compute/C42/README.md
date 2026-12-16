> **Historical record · 历史档案**  
> See the [release guide](../../../../../verification/README.md) for supported commands. 旧编号、阶段状态和命令按成文时点理解。〔原档〕表示未随本版分发。

> 历史计算说明。文本输出仅选录部分数学证书，运行命令请使用临时副本。

# C42 真解

在 F13[t] 上，升幂系数如下。

- x = 11 + 3t^4 + 10t^8
- y = 3t + t^5
- K = 1 + t^4 + 6t^8 + 11t^12
- d=4，x8=−d²=10，K12=2d³=11。种子 (x(0),y(0),K(0))=(11,0,1)。

## 复现

Python 3.13.5。搜索使用 NumPy 2.1.3，独立验证仅用标准库。均为确定性计算。

在本目录运行 python -B -X utf8 restore.py
会先执行 sieve.py 中的 13^4 个规范化 y 的线性筛，再按 X.15 逐阶恢复，遇到 j=8 枚举全部 13 个值，并回代恒等式和 L 定义。首次找到秩 23 的候选即停止。搜索未穷尽全部真解。restore_output.txt 为输出，退出码 0。单独执行 sieve.py 的输出见 sieve_output.txt，退出码 0。

独立执行 python -B -X utf8 verify.py
核对全部残差系数，构造导数矩阵并在 F13 上消元。冻结常数、顶项的矩阵使用行 1..23，列依次为 12x² t^i (i=1..7)、−4y³ t^i (i=1..5)、2K t^i (i=1..11)。秩 23。放开常数项后使用行 0..23，列指数分别为 0..7、0..5、0..11，秩 24。verify_output.txt 保存主元列及退出码 0。

SHA256.txt 列出文件校验和。输入见 input.txt。
