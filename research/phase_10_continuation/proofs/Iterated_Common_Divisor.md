# X.94　反复缩短一个坐标并保留公共除数

在 [X.93](Six_Term_Repulsion.md) 的同一 HA₆ 输入下，有
$$
 M(N)\le A(N)\le\sum_{|x|\le N}R(x)^k\ll_{k,\epsilon} N^{5/6+\epsilon}
 \qquad(k\ge1\text{ 固定},\ \epsilon>0).
$$
本证明只在 X.93 的 93.6 之后改变选段方式，仍无一般 Vojta 输入。

## 保留进度的曲线界

在 (93.7) 中另要求 $x$ 是某一正整数 $D_0\ge N^b$ 的倍数，$0\le b<\lambda$。则界改进到
$$
                       O_\eta(N^{(\lambda-b)/2+\eta}).          \tag{94.1}
$$
对 $x$ 次数至少二的情形，把证明中的 $s$ 改成 $x/D_0$ 后再平移一整数，使之为大小 $O(N^{\lambda-b})$ 的整数。平面投影次数、$x$ 函数次数和有界网格要求均不变。方程高度仍由新盒的点直接控制。对次数零或一，用原证明的 $O_\eta(N^\eta)$ 即可。特别强调，$D_0$ 可随段和点集而变。

## 反证

只需对趋于 $1/6$ 的固定 $0<\gamma<1/6$，排除任意大的尺度上有 $\ge N^{1-\gamma}$ 个本段定向点。固定小正数 $\delta$，使
$$
  1/4-3\gamma/2>2\delta,\qquad 2\gamma+\delta<1 .
$$
令 $b_0=0$。直至首次 $b_{j+1}>\gamma$，依次规定
$$
 \lambda_j=2\gamma-b_j+\delta,\qquad
 b_{j+1}=1/4-\lambda_j/2-\delta
        =1/4-\gamma+b_j/2-3\delta/2 .
$$
当 $b_j\le\gamma$，增量 $b_{j+1}-b_j\ge1/4-3\gamma/2-3\delta/2>\delta/2$。故步骤数只依赖 $\gamma,\delta$，各 $\lambda_j$ 严格下降，且 $\lambda_j\ge\gamma+\delta>b_j$。取 X.93 的 $\rho=\delta$，所有层共用一个例外多项式。

开始在 $N<|x|\le2N$ 的一个符号区间内，取 $D_0=1$，初始区间长度至多 $N$。以下 $o(1)$ 只来自常数及有限次固定区间的除数函数界。若上一层已保留长度 $\le N^{\lambda_{j-1}}$ 的区间，内有 $\ge N^{\lambda_{j-1}-\gamma-o(1)}$ 个点，$x$ 都被某一 $D_j\ge N^{b_j}$ 整除，则以长度 $N^{\lambda_j}$ 再切，必有一个新段至少含
$$
                         N^{\lambda_j-\gamma-o(1)}
$$
个这样的点。初次同取 $\lambda_{-1}=1$。

选该段中一点 $P$ 使 $G(P,\cdot)$ 不恒零。若不存在，全部在 (93.7) 证明的固定曲线上，与 (94.1) 矛盾。确实
$$
      \lambda_j-\gamma-(\lambda_j-b_j)/2=\delta/2,
$$
可取 $\eta=\delta/4$。同理，删去 $G(P,Q)=0$ 以及 $X=x$ 的点后仍有上述数量级。对余下每个 $Q$，(93.6) 给
$$
 \gcd(x,X)\gg N^{1/4-\lambda_j/2-\delta/2}> N^{b_{j+1}}
$$
（最后一步对充分大 $N$）。该公因子只有 $N^{o(1)}$ 种，故一个固定值 $D_{j+1}$ 仍保留 $\ge N^{\lambda_j-\gamma-o(1)}$ 点。它是原 $D_j$ 的倍数。至此可继续归纳。

到 $b_{j+1}>\gamma$ 时，长度 $N^{\lambda_j}$ 的段中 $D_{j+1}$ 的倍数只能给
$$
               O((1+N^{\lambda_j-b_{j+1}})N^{o(1)})
$$
个点，与 $\lambda_j>\gamma,\ b_{j+1}>\gamma$ 矛盾。二进尺度求和及固定矩如 X.93。这里反复细分的层数不随 $N$ 变；没有让外部 HA₆ 的容差或次数在归纳中趋于极限。
