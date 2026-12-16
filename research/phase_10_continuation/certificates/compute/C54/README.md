> **Historical record · 历史档案**  
> See the [release guide](../../../../../verification/README.md) for supported commands. 旧编号、阶段状态和命令按成文时点理解。〔原档〕表示未随本版分发。

> 历史计算说明。文本输出仅选录部分数学证书，运行命令请使用临时副本。

# C54 Mordell 商映射

Python 3.13.5，SymPy 1.13.3。确定性精确运算。

运行 python -B -X utf8 verified.py
从标准除法多项式 ψ1..ψ6 得 φ_n=xψ_n²−ψ_(n−1)ψ_(n+1)，
X_n=φ_n/ψ_n²。令 D=1 后将 φ_n³、ψ_n⁶ 中 x³ 替换为 s，
再恢复齐次式。一般 D 由权齐次性得到同一商公式。
R3=(a³−96a²b+48ab²+64b³)³ / [729 b a²(a+4b)⁶]。
R5=a f8(a,b)³ / [b P5(a,b)⁶]，其中 f8 的系数见 verified_output.txt。

运行 resultants.py
P5=5a⁴+380a³b−240a²b²−1600ab³−256b⁴。
Res_a(f8,P5)=−2^64 3^50 b^32，Res_a(a,P5)=−256b⁴。
Res_a(P5,∂aP5)=2^24 3^18 5^4 b^12。
disc(P5(a,1))=2^24 3^18 5³。无有理根，平方自由。
factors_output.txt 保存整数因子核对结果。

27x0³+c⁹lambda³=4(a+b)c⁶lambda³(7a²−4ab+16b²)，故模 a+b 为零。

原 compute.py 首次因错误的幂次分类断言失败，退出 1。make_verified.py 生成修正后的 verified.py，后续核验退出 0。原始输出保留。公式视为有理函数恒等式，分母为零处不作为仿射商值。

输入见 input.txt，输出见对应 *_output.txt 和 output.txt，SHA256.txt 为文件校验和。
