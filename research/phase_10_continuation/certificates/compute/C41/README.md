> **Historical record · 历史档案**  
> See the [release guide](../../../../../verification/README.md) for supported commands. 旧编号、阶段状态和命令按成文时点理解。〔原档〕表示未随本版分发。

> 历史计算说明。文本输出仅选录部分数学证书，运行命令请使用临时副本。

# C41 接触族与模 13 检查

Python 3.13.5，标准库，确定性。运行命令均在本目录使用 python -B -X utf8。

- compute.py 计算有理接触参数及小素数阻碍。output.txt 为长输出，原精确遍历在 n=169 后停止，退出码 1，未完成全程。
- concise.py > concise_output.txt，退出 0。n=1..12 两支精确核验 −z(0)=U(3P)，且 4(−A/M²)/U(3P) 为有理立方。仅为这些样本的恒等式检查。素数取 p≤1000，试除判素并用模幂判断非立方，赋值由分子分母反复整除得到。
- mod13.py > mod13_output.txt，退出 0。n=1..250。先计算 G mod13 的阶 h=3，D=v13(参数(hG))=1。良约化形式群在 13 上满足 v(param(m hG))=D+v13(m)。当 3nG+sT 的约化为 O 或 T 时，倍点为 2(3n)G，取其形式参数赋值。O 附近 U 的赋值为 −2 倍参数赋值，T 附近为正 2 倍。其余约化点 U 为单位。脚本对 n≤12 用精确有理数交叉核验。首个通过 v13(U(3P))≡0 mod 3 的 n=169，两支分别为 −6、+6。此条件仅为必要筛选，未据此判定全局立方条件。

所有输入见 input.txt 和脚本常量。SHA256.txt 列出文件校验和。
