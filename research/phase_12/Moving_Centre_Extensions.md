# 移动中心究竟能证明什么

记 $h(P)=\log\max(1,|x|,|y|,|z|,|z'|)$，其中 $z'=-z-y^2$。令
$$
 m(s)=\min_{\substack{b>0,\ (a,b)=1\\bs\ne a}}
          \log\big(\max(|a|,b)\operatorname{rad}|bs-a|\big).
$$
限制 $bs\ne a$ 很重要，固定有限点可以单独处理。壳上 $h(P)=6\log T+O(1)$，由 $z+z'=-y^2,zz'=x^3-2$ 的下界和判别式的上界得到。

## 1　XI.2、XI.3 的适用范围

已完整阅读 [XI.2](../phase_11/proofs/Moving_Centre.md)、[XI.3](../phase_11/proofs/Polynomial.md)。[反向核对](agent_review/Proof_Audit.md) 包含开集的多重次数、垂直边界重合、例外曲面按中心取 Stein 分解、非对称双端 Laurent 系数清分母，以及变系数子簇归纳。证明依赖 VQ、X.48 准确的单端有整种子版本与经典输入。没有重新认证全部 X.48 历史链，常数也没有有效化。

在该前提下，四个坐标同时有 $m(s)\ge\kappa h(P)-O(1)$。因此所讨论的「所有充分大整点都有某个次线性代价的移动中心」若成立就会推出有限性。反之整点有限时该量词真空成立。这给出条件性等价，不能把待证的低代价构造当作独立假设悄悄代入。XI.3 的次数上限必须固定，令次数随 T 增长会失去一致常数。

## 2　XII.2　一般整数的尖锐代价分布

**无条件。** 对 $1\le Y\le X$，
$$
 \#\{|s|\le X:e^{m(s)}\le Y\}\ll_\epsilon YX^\epsilon .
$$
[推导与下界](agent_review/Radical_and_Count.md) 的关键是先固定差值 n 和分母 b。在 $\max(|a|,b)\asymp Q$ 时，可能的非零 n 至多 $O_\theta((Y/Q)(QX)^\theta)$ 个，固定 n 后对 $b\le2Q$ 求和只给 $O(Q\log(2Q))$ 个 s，不能为分子再乘一个 Q。对 $[X,2X]$ 里的 $2^k$ 倍数取 $4X/Y\le2^k<8X/Y$，每个都可取零中心，$16\le Y\le X$ 时有 $\gg Y$ 个。故固定 $0<\theta<1$ 时壳内低于 $\theta\log X$（含等号）的计数为 $X^{\theta+o(1)}$。通常斜率是 1。二维鸽巢法只控制某个光滑模数整除差值，同时得控制剩余商，不能推出通常斜率 $1/2$。

**对方程本身的无条件推论。** 壳内如果 $e^{m(x)}\le Y\le T^4$，则此类原整点只有 $O_\epsilon(YT^\epsilon)$ 个。因为每个 x 的因子分配数不超过常数乘 $\tau(|x^3-2|)$。故仅用 x 实现次线性代价的整点，每壳至多 $T^{o(1)}$ 个。若同时允许 y,z 参与，不能在无条件下沿用这个除数界。对四方向的并集可在 XI.1 的 VQ 前提下给出相同数量估计（适当截断 Y）。一般整数的密度一结论不能直接转给解坐标。

## 3　XII.3　多个坐标共用一次损失

完整证明见 [通用移动除子](proofs/Moving_Budget.md)，独立重推见 [反审](agent_review/Moving_Budget_Audit.md)。只需 VQ、VI.7、X.85 及经典输入。对壳内除 $O_\epsilon(T^{1/2+\epsilon})$ 个整点外，全部预先限定次数、系数高度 $\le o(\log T)$ 的合格 R 同时满足
$$
 \log\big(|R(P)|/\operatorname{rad}|R(P)|\big)
       \le \log T+\epsilon\log T .
$$
R 在仿射曲面上的零除子须几何约化且简单正规交叉，值非零。可取 $xyw$，或同一坐标的多个互异低高度移位。$zz'$ 两个分量在 $y=z=0$ 相切，不能把它当作本定理的实例。更精细的点态上界可将主项 $\log T$ 换成
$\min((h(x)-h(y))_+,(h(y)-h(x)/2)_+)$，另加 $O(1)$。证明可在普通解消上直接按 [X.122 的局部图](../phase_10_continuation/proofs/Excess_Divisors.md) 取 $|z|\le |z'|$ 后用 $c=y/x,d=x^2/(yz)$。靠近第三次中心时 $h_E\le\min(\log|1/c|,\log|1/d|)+O(1)$，而 $|z|\ll |x|^{3/2}$。远离时有界。两种定向只须分别选择 R 再取并。$xy=0$ 的有限情形另计。

## 4　显式的四坐标同时下界

对每个给定的低高度上限函数与任意 $\epsilon>0$，在上述规模的例外点以外，所有既约中心 $c=a/b,\ h(c)\le o(\log T),bs\ne a$ 均满足
$$
 h(c)+\log\operatorname{rad}|bs-a|\ \ge\
 \begin{cases}
 (3-\epsilon)\log T &s=x,\\
 (2-\epsilon)\log T &s=y,\\
 (5-\epsilon)\log T &s\text{ 为绝对值较大的 }z,z',\\
 (3-\epsilon)\log T &s\text{ 为绝对值较小的 }z,z'.
 \end{cases}
$$
这不需要四个坐标都贴着盒边。证明沿用 XI.2 §2 的开集不等式和本期 XII.3 §1 的例外计数。具体有
$h(c)+\log\operatorname{rad}|bs-a|\ge\delta H+\beta h(q)+L-\epsilon'\log T$。
沿 [XI.1 表](../phase_11/proofs/Fibre.md)，$L\ge\beta\log g-O(1)$ 支付约分。x 的商高度加约分至少 $6\log T-O(1)$，y 的至少 $12\log T-O(1)$。较大 z 的至少 $2h(z)-O(1)$。较小者记为 z，则 $h(q)+\log g\ge3h(x)-O(1)=h(z)+h(z')-O(1)$，下界为 $(2/3)h(z)+(1/6)h(z')-\epsilon'\log T-O(1)$。先取 $c=0$ 用 $\log\operatorname{rad}|z|\le h(z)$，得 $2h(z)\ge h(z')-6\epsilon'\log T-O(1)$。再代回即得，取充分小的 $\epsilon'$。这些是低高度中心的定量界，不能对任意高度的中心取最小仍声称同一斜率。

## 5　精确门槛实验

[代码](scripts/centres.py) 与 [625 行中心证据](checks/T38/centres.csv)、[摘要](checks/T38/centres.json)。对 125 个轨道的 $x,|y|,z,z',w$ 检查 $e^{m(s)}\le1444$，命中时给精确最小值和一组证人，空白仅表示超过门槛。对 s 取绝对值后可以只枚举 $n=bs-a>0$，因为负差可反射分子为 $2bs-a$，保持互素且不增代价。对平方自由 $r\le1444$，令 $H=\lfloor1444/r\rfloor$，预生成根基恰 r 且 $n\le(\max |s|+1)H$ 的全部正整数。对 $1\le b\le H$ 二分定位 $[bs-H,bs+H]$。这免去枚举全部分子分母对。共生成 113,535 个差值，另对 $-35\le s\le35$ 暴力交叉核对。

以 t 为首次进入的整数 T。从 $20<t\le38$ 的 57 个轨道中，四坐标至少一处预算 $\le t$ 的仅两轨道。例一 $z=-1642,\ c=-7/4$ 给差 $-6561=-3^8$，代价 21。例二 $z=1999,\ c=-1$ 给差 2000，代价 10。$30<t\le38$ 的 22 个轨道全部未达到 t，全部在 y 达到 $t^2$。选择这两条门槛只是探索有限样本。
