> **Historical record · 历史档案**  
> See the [release guide](../../../../../verification/README.md) for supported commands. 旧编号、阶段状态和命令按成文时点理解。〔原档〕表示未随本版分发。

> 历史计算说明。文本输出仅选录部分数学证书，运行命令请使用临时副本。

# C43 有限素数证人

3243 个素数。d=-1 与 d=4 分别覆盖 3237 个。两者未覆盖均为 5,7,11,13,37,193。额外 d=2 在 p=37 给出证人。

Python 3.13.5 标准库，确定性。运行 python -B -X utf8 search.py 生成 witnesses.csv 和 missing.txt。运行 d4.py 生成 witnesses_d4.csv。运行 extras.py 生成 extra.csv。运行 verify.py 独立校验两套证人、额外证人及缺失素数的全域无证人。各命令退出 0，输出见对应 *_output.txt。

搜索使用平方根模素数算法建立 r,H 的 λ 查表，先尝试小范围，再扩展至全域。没有对所有 t,r 做二次方遍历。独立验证对少数未覆盖素数直接穷举检查。证人 CSV 列包含全部中间值。结论仅适用于所列有限范围及 d。

input.txt 为输入，SHA256.txt 为文件校验和。
