> **Historical record · 历史档案**  
> See the [release guide](../../../../../verification/README.md) for supported commands. 旧编号、阶段状态和命令按成文时点理解。〔原档〕表示未随本版分发。

> 历史计算说明。文本输出仅选录部分数学证书，运行命令请使用临时副本。

# C52 X.19 整数搜索

Python 3.13.5，SymPy 1.13.3。确定性。

运行 python -B -X utf8 search.py
检查 |s|≤150、|r|≤50000。模 2 得 r,s 均奇，因此只枚举奇数。以 2s³ 整除检查 q²，再用整数平方根验证 q>0。每个命中按 X.19 恢复 x,y,l,z 两个符号并回代。结果 0 命中，hits.csv 仅表头。未限制 q 的大小。

运行同样命令 local.py
对指定模数查找 s,q 为单位的一个解，均存在，见 local.csv。另输出多项式求导及次数必要条件。

设 R,S,Q 为非零多项式 r,s,q 的次数，首系数 r0,s0,q0。非常数解中，R<S 不可能。R>S 时必须 3R=2Q+3S，r0³=q0²s0³，故 r0/s0>0，R−S 为偶数。R=S 时必须 Q=0 且 2r0³+3r0s0²−2q0²s0³=0，故 r0/s0>0。求导得
6r²r′+3s²r′+6rs s′−4q s³q′−6q²s²s′=0。
最高次数项须相消，形式为
6R r0³+3(R+2S)r0s0²−2(2Q+3S)q0²s0³=0
（仅保留达到最高次数的项）。这些是必要条件，未声称存在或不存在非恒定解。

输出 search_output.txt、local_output.txt，退出码均 0。输入见 input.txt，SHA256.txt 列出文件校验和。
