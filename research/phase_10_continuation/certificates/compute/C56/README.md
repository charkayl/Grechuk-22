> **Historical record · 历史档案**  
> See the [release guide](../../../../../verification/README.md) for supported commands. 旧编号、阶段状态和命令按成文时点理解。〔原档〕表示未随本版分发。

> 历史计算说明。文本输出仅选录部分数学证书，运行命令请使用临时副本。

# C56 形式级数递推证书

Python 3.13.5，SymPy 1.13.3。精确有理运算。

运行 python -B -X utf8 coeff.py
设 z=1/t，L=t^n M(z)，N=nM−zM'。J=t^(n−d)N，其中 d=2 或 1。
E=t^(3n−2d−1) [M N ((n−d)N−zN')−2N³]。
首项为 −n²(n+d)，n18 得 −6480 t^49，n9 得 −810 t^24。
线性化 M=1+u z^j，残差 E 加上右侧移项后的系数为
n(6dj−dn+3j²+9jn−n²)/3。
n18 为 18(j−2)(j+60)，n9 为 9(j−1)(j+30)。

运行 certificate.py
n18 W=t−1 的 a1=−360/61，j=2 共振相容条件为 −8164800/3721=0，不能满足。故不存在该形式解，a17 无定义。
W=t 时 a1=0，a2=u 自由，其后系数由非零线性系数唯一决定。候选 L=(t²+u/9)^9 直接代回为恒等式，涵盖全部单首多项式，a17=0。
n9 W=1 时 a1=u 自由，候选 L=(t+u/9)^9 直接代回，后续系数唯一。居中 a1=0 得 t^9。

series.py 输出逐阶系数。注意 W=t−1 的 j=2 已不相容，其后打印的系数仅为机械续算，不能作为解。certificate.py 的非零障碍与两族直接代回是有效证书。
输出见 coeff_output.txt、series_output.txt、certificate_output.txt，均退出 0。输入见 input.txt，SHA256.txt 列出校验和。
