# X.15 同时通过全部乘积素位、辅助素位和缩小实窗口的非平方

设 $a,c,\sigma>0$ 为固定实数，$7a+4c+3\sigma<1/2$。当 $N$ 充分大时，有至少 $N^{1-2a-c-\sigma-o(1)}$ 个不同的 $x\in[N,2N)$ 具有下述**同一分配**。存在素数 $p\in[N^a,2N^a]$，
$$
 u=p^2,\quad v=(x^3-2)/p^2\in\mathbb Z_{>0},\quad (u,v)=1,\quad w=u+v,
$$
满足

1. 对所有 $\ell\mid x^3-2$ 及 $\ell\le c\log N$ 的两个素数集合之并，$w\in\mathbb Z_\ell^2$（这里指平方集合）。因此通过 IX.1 的全部线性检验。
2. 对某个整数 $y$，
$$
 \tfrac12 N^{-\sigma}\le\sqrt w-y\le N^{-\sigma},
 \qquad y^2\equiv w\bmod pQ,
$$
其中 $Q$ 为所有 $\ell\le c\log N$ 的素数乘积，允许对 2、7 再多取固定幂，$Q=N^{c+o(1)}$。因此这是一个有显式下界的近似构造，并且每项都**不是真平方**。未要求这个最近的 $y$ 同时匹配所有较大 $\ell\mid v$ 的局部根。

### 证明

只取 $p\equiv2\bmod3$。由固定进程素数定理，有 $N^{a-o(1)}$ 个 $p$，均大于辅助素数。$x^3=2\bmod p$ 有唯一简单根，提升到 $p^2$，再在模 $p^3$ 的 $p$ 种提升中，$v\bmod p$ 遍历全域，因导数 $3x^2$ 可逆。保留其中 $(p-1)/2$ 个非零平方。于是 $w$ 为 $p$ 进单位平方。任何其他 $\ell\mid v$ 都满足 $w\equiv p^2\bmod\ell$，奇素数处即为单位平方。2 处由下一段处理。

令 $Q$ 在 2、7 处分别取 $2^5,7^3$，其他取一次。对所有辅助素数仿 X.14，$u=p^2$ 为单位。对 $3,5,11$ 取单位平方值，2、7 取 X.14 的相应类，对 $\ell\ge13$ 取所有非零平方值，至少 $\ell/10$ 类。总容许比例 $\ge N^{-o(1)}$。注意 $w\bmod Q$ 只由 $x\bmod Q$ 决定。用 CRT 合到 $m=p^3Q$，至少得到 $pQ N^{-o(1)}$ 个 $x$ 类。每类 $x=s+mt$ 上 $w\bmod pQ$ 不变，选定一个根 $y_0\bmod pQ$，并写
$$
 g(t)=\frac{\sqrt{(s+mt)^3+p^4-2}/p-y_0}{pQ}.
$$
$t$ 落在长度 $H=N/m$ 的区间。对 $F(x)=(x^3+p^4-2)^{1/2}$，
$$
 F''(x)=\frac{3x(x^3+4(p^4-2))}{4(x^3+p^4-2)^{3/2}}\asymp N^{-1/2}.
$$
故 $g''(t)\asymp\Lambda=p^4 Q N^{-1/2}$，一致于所有保留类。这里 $\Lambda\to0,\ H\to\infty$。[van der Corput 二阶导数估计](https://spectrum.library.concordia.ca/id/eprint/978881/4/ChicheLapierre_MSc_F2014.pdf#page=36) 对频率 $h\ge1$ 给
$$
 \left|\sum_t e(hg(t))\right|\ll H\sqrt{h\Lambda}+1/\sqrt{h\Lambda}.
$$
Erdős–Turán 截到 $\lfloor\Lambda^{-1/3}\rfloor$，归一化弧误差为
$O(\Lambda^{1/3}+1/(H\sqrt\Lambda))$。第二项等于 $p\sqrt Q/N^{3/4}$。给定的严格不等式使两项均为 $o(N^{-\sigma}/(pQ))$，第一项比较正好给 $7a+4c+3\sigma<1/2$。于是取
$$
 \{g(t)\}\in [N^{-\sigma}/(2pQ),\, N^{-\sigma}/(pQ))
$$
每个类至少有常数乘 $H N^{-\sigma}/(pQ)$ 个命中。置 $y=y_0+pQ\lfloor g(t)\rfloor$。开方距离正且小于半个单位，故绝非另一整数的平方。将各剩余类及 $p$ 相加，得到所述指数。固定 $x$ 对应的 $p$ 数至多 $O_a(1)$，因为不同的 $p^2$ 都整除 $|x^3-2|\le8N^3$，故得到的是不同的底数。

例如 $a=1/50,\ c=3/100,\ \sigma=7/100$ 给至少 $N^{0.86-o(1)}$ 个不同底数。附近真平方的误差为 $w-y^2\asymp N^{3/2-a-\sigma}$，尚很大。若把区间改为从零开始并希望靠 $pQ\mid w-y^2$ 强迫误差为零，以所给幂界得到严格指数节省需要 $\sigma>3/2-2a-c$，临界等号单凭此幂界未判。这与目前导数法的允许范围不相交。该证法不排除这些底数另有分配产生真整点。
