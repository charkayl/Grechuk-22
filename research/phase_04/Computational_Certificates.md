> **Historical record · 历史档案**  
> See the [release guide](../../verification/README.md) for supported commands. 旧编号、阶段状态和命令按成文时点理解。〔原档〕表示未随本版分发。

# 计算证书和复现

## 本轮核心复算

在第四阶段目录运行以下命令。第一条使用 Python 3.12.10 标准库，保留断言。第二条另需能编译 C# 的 Windows .NET Framework，使用临时目录重建全枚举。计算代理已经单独重建过全枚举，通常只需执行第一条。

~~~powershell
python -B certificates/reproduce.py
python -B certificates/reproduce.py --rebuild
~~~

本轮复算原始输出〔原档〕 · [统一入口](certificates/reproduce.py)。证书含原始大整数，程序以整运算或有限域运算检查，未使用浮点近似。脚本会对照存档输出，记录文件按内容检查，换行兼容 Windows。

## 规范多项式与证据边界

令 $H=h^3,\ W=K^2,\ C=-s/(8K(H-2))$，以下 $v$ 是源变量。
$$
\begin{aligned}
 F&=H^2(v+1)^3-24Hv-40H-32,\quad G=-F(-v),\quad V=Hv^2-H-16,\\
 \Phi&=G+12HCV^2+48HC^2VF+64HC^3F^2-64WC^2(H-2)F,\\
 \operatorname{disc}_v\Phi&=2^{32}3^6H^{22}(H-2)^4 C^{10}E(C,W,H).
\end{aligned}
$$
$M(C,H)$ 为 $\operatorname{disc}_W E$ 的 385 项、双次数 $(28,25)$ 的碰撞因子，$U(W,H)$ 为 $\operatorname{disc}_C E$ 的 509 项、双次数 $(28,28)$ 的因子。二者的必要性要用 [第一阶段差商证明](../phase_01/PellCritical.md)、[独立恒等式审计](../pell_audit/Algebra.md) 及 [III.13 的特殊点论证](../phase_03/High_Genus_Rational_Points.md)。单凭一个判别式等于零无法选定所需因子。历史大消元、数域特化及 J1 全枚举在本阶段沿用原证书。

| 文件 | 核验内容 |
| --- | --- |
| [输入快照](certificates/inputs/) | 与独立审计、原项目同一份 $M,U$ 整系数表，及 $E$ 文本。表内单项为两个指数与整数系数。 |
| [主证书](certificates/verify_valuations.py) · [输出](certificates/newton.json) | 全支撑线、特殊半轴、平移面、范数恒等式、结式的无分数消元、末因子素性和例外根。首个面常数是 $2^{63}$，另一面为 $-2^{37}3^{10}$。 |
| [审稿复算](certificates/review/verify_iv.py) · [输出](certificates/review/verify_iv_raw.txt) | 逐项展开 $E$，检查 $R$ 无负幂，核对 2、3 进输入和 Runge 所需范数。交付副本只调整了数据路径和路径说明。 |
| [六次判别式独立复算](certificates/verify_discriminant.py) · [输出](certificates/direct_discriminant.json) | 从 $\Phi$ 直接重建 53、317 的七次多项式，独立于 $E$ 文本。 |
| 计算代理说明〔原档〕 · 环境与退出码〔原档〕 | Python 3.13.5、SymPy 1.13.3、C#。用于边分解、例外素数、模 13 代表和九阶子式。复算会写入子式表，使用复制出的工作目录。 |
| 原档清单〔原档〕 · 定理索引〔原档〕 | 29 项历史文件可用性和哈希。清单脚本使用原工作站路径，属于环境记录。 |

### 直接判别式的插值界

置 $\tau=H-2,\ Z=1/(C\tau)$，取 $P=(\tau Z)^3\Phi$。则
$$
 P=(\tau Z)^3G+12H(\tau Z)^2V^2+48H\tau ZVF+64HF^2-64W\tau^2ZF .
$$
$P$ 关于 $v$ 六次，首项 $64H^5$。各系数关于 $\tau$ 次数至多五、关于 $W$ 至多一。六次判别式对系数齐次十次，因此两种次数至多 50 和 10。又有
$$
 \operatorname{disc}_v P=2^{32}3^6H^{22}\tau^{16}Z^6 R,\qquad
 R=\tau^8 Z^{14}E(1/(\tau Z),W,2+\tau).
$$
在每个例外素数，固定相应 $\bar Z$，分别取 $\tau=0,\ldots,50$ 与 $W=0,\ldots,10$。所有节点 $H\ne0$，可以用一元结果式除以首项计算判别式。两个次数界保证精确插值。取 $\tau^{16}$ 系数并除以 $2^{54}3^6Z^6$ 后所得升幂系数分别是
$$
 (7,16,34,47,32,18,42,11),\qquad(157,206,53,193,275,119,39,97).
$$
前七个及最高次项均按实际数组记录。两组与审稿代理使用 $E$ 直接展开的结果一致。一般 $R$ 的整性由整系数展开证明，两个剩余域插值核对的是例外处的特化。

### 复算口径

计算代理的原始 compute.log 摘要有一处把 $L=HC=\infty$ 处的交重数 14 写成 14 条分支。按边 $3/5$ 与 $1/3$，真实为一条指数五和三条指数三的分支，共四条，交重数 $5+3\cdot3=14$。本报告和 Runge 计算使用这四条。保留原始日志供检查。原脚本的 $m=\pm1$ 系数扫描是计算观察，所有非零 $m$ 的结论另由主证书的仿射支撑不等式给出。
