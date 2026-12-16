# Legendre 矩阵计数初审

## 线性系统与对角平均

设 $d$ 由一组 $p\ge5,\ p\parallel A=x^3-2$ 的素数构成。固定块外因子及符号，以 $t_p=1$ 表示 $p$ 分给 $u$。设 $\chi_p$ 对应 Legendre 符号的二值指数。每行准确为
$$
 \sum_{q\ne p}\chi_p(q)t_q+\chi_p(A/p)t_p=\chi_p(u_0).
$$
两个值分别检查未领到 $p$ 的因子。模 $p^2$ 的根提升使 $A/p$ 遍历模 $p$ 的值，删去零后两种对角值严格平衡。CRT 联合不同 $p$。对固定非零向量 $t$ 的支集，若上三角及对角均独立无偏，支集内各行由各自对角提供随机性，支集外各行由不同跨支集边提供随机性，故 $\Pr(Mt=0)=2^{-\omega(d)}$，一阶核大小期望为 $2-2^{-\omega(d)}$。

将所有对角平均后或可直接展开一阶矩
$$
 \mathbb E_{\rm diag}2^\nu
 = 1+2^{-\omega(d)}
 \sum_{\varnothing\ne S\subseteq\{p:p\mid d\}}\ 
 \sum_{T\subseteq\{p:p\mid d\}\setminus S}
 \left(\frac{\prod_{q\in S}q}{\prod_{p\in T}p}\right).
$$
其中 $T=\varnothing$ 给 $1-2^{-\omega(d)}$，其余可转成 Jacobi 双线性和。没有必要为逐个候选 $d$ 建立概率独立性。

## 二阶块矩与坏秩

写 $M=[A_0,B;C,D]$。当小块大小为 $s$，且 $\operatorname{rank}B\ge s-k$ 时，互反律给 $\operatorname{rank}C\ge s-k-1$。上半方程至多 $2^{m+k}$ 个候选，中坐标为零的核至多 $2^{k+1}$ 个。对两个中坐标线性无关的候选，随机对称矩阵的两指定像同时命中的概率至多 $2^{1-2m}$。对张成一维的候选，至少一个向量或其和是零中坐标核向量，故候选数至多 $3\cdot2^{m+k}2^{k+1}$，命中概率 $2^{-m}$。两中坐标都零的候选至多 $4^{k+1}$。于是 $\mathbb E 4^\nu\ll4^k$。

若交叉块亏秩至少五，五个线性独立的小素子集给五个独立字符，准许中素占合成模数的 $1/32$ 既约类。该模数的对数 $O((\log\log N)^5)$，由 Brun–Titchmarsh 在 $p\ge\exp((\log\log N)^6)$ 上估出的权重和前导比例至多 $6/32+o(1)$。主文先对中块平均，坏秩时只承担小块权，所以五字符也可统一处理任意固定高矩。

## 截断与筛

短乘积限制 $d\le N^\eta$ 下，应保留未选素数 $p\le Z$ 不恰一次整除的筛，才能得到 $1/\log Z$。CRT 按对角类给上界筛计数权，然后只放宽非负主项中的乘积限制。这令 Jacobi 双变量和既无乘积截断，又避开因排序造成的三角域，方法是给中素数编号后除以阶乘。

若 $d_Z>N^\eta$，取子积 $D\in(N^\eta/Z,N^\eta]$。令 $\sigma=\log u/\log Z$。以 $\prod_{p\mid r}(p^\sigma-1)$ 为权的截断除数和包含 $D$ 的全部除数，故至少为 $D^\sigma$。平均 Euler 积为 $\exp(O(u))$，从而给 $\exp(-cu\log u)$ 概率。权中的减一能除掉会妨碍小 $u$ 档位的 $\log Z$ 基线。档位平均时，用 Hölder 分开核、重复部分与上一档失败事件。

关于已落盘主文、确切 Selberg 筛权、极不平衡双线性引理及任意固定矩的完整复核，见同目录 All_Moments_Audit.md。
