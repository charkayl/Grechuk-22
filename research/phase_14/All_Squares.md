# 保护所有真平方的短频等式

这一步处理 [短频筛](Audit_Filter.md) 可能漏掉全部真点的缺陷。再保留 [两素数](Two_Prime.md) 中心权做比较。代价是对邻近水平加入较高阶的同余检验。

## 结论

令 $D=y^4-4x^3+8,\ Y=T^6$。任给固定 $0\le\psi\in C_c^\infty((-1,-1/2)\times(1/2,1))$，且积分 $I>0$。记 $\sum_\psi F=\sum_{x,y\in\mathbb Z}\psi(x/T^4,y/T^3)F(x,y)$。下文构造纯同余权 $W_T(s)$ 和 [三角核](Short_Phase.md) 的系数 $b_h$，定义
$$
 Z=b_0\sum_\psi W_T(D),\qquad
 R=2\Re\sum_{h=1}^H b_h\sum_\psi W_T(D)e(h\sqrt D).
$$
对每个充分大实数 T，无条件有
$$
 \boxed{\displaystyle
 \sum_\psi\mathbf1_{D=\square}=Z+R+O_\psi(T^{-50}),\qquad
 Z\sim \frac I{16}T,\quad H\ll T^{11/3}(\log T)^2 .}
 \tag{1}
$$
不需要先知道哪些 D 是平方，**所有**真点都以原权计入。所用同余项可写成至多 $O(\log T\log\log T)$ 个素数的乘积上的局部指示函数之线性组合，素数均至多 $2T^{7/3}(\log T)^{1/3}$，逐项系数绝对值和 $O(T^{7/3})$，这里计的是有界局部函数，尚未展开为加性 Fourier 系数。最高频率的节省并不等于总复杂度节省。

## 1. 统一的辅助非剩余检验

对 $1\le m\le6T^{12}$，置
$$
 B(m)=\frac1{L_0}\sum_{3\le p\le T^2}\frac{\mathbf1_{(m/p)\ne-1}}p,\qquad
 L_0=\sum_{3\le p\le T^2}1/p,\qquad r=\lceil10000L_0\log T\rceil
$$
（和只取素数）。平方给 $B=1$，所有非平方一致有 $B^r\le T^{-100}$。

**证明。** 非平方 m 的 Jacobi 特征 $\chi(n)=(m/n)$ 在奇 n 上取通常值，在偶 n 上取零，是模 $8m$ 的非平凡二次特征。由二次互反律和 CRT 可见，若有奇素因子为奇次，在它一个素位选非剩余，其他奇素位选 1，模 8 选 1 即给负值。若仅 2 为奇次则模 8 选 3。对 $V=T^{31/10}$，用 [Pollack 命题 2.1 所引 Norton 形式的 Burgess 界](https://arxiv.org/pdf/1508.05035#page=3)，阶为二时修正因子有界，取指数参数 60、$\epsilon=10^{-6}$ 得
$$
 \sum_{n\le V}\chi(n)\ll V^{1-1/60}(8m)^{61/(4\cdot60^2)+\epsilon}
 \ll VT^{-.0007}.
$$
记 $d=\varphi(8m)/(8m)\gg1/\log\log(10T)$。互素计数用 Möbius 反演为 $Vd+O(\tau(8m))$。故有 $(1/2+o(1))Vd$ 个 n 取负值。令 $E=\{3\le p\le T^2:(m/p)=-1\}$，仍只取素数。由完全积性，负值 n 至少有一个属于 E 或大于 $T^2$ 的素因子。

需注意不能把每个大素数计数的取整误差直接相加。取 $U=V\exp(-\sqrt{\log T})$。超过 U 的素数给出的倍数总数由 Mertens 估计为 $O(V/\sqrt{\log T})=o(Vd)$。对每个 $p\le U,\ p\nmid 8m$，计数互素倍数时，仅筛去 $8m$ 的不超过 $z=(\log T)^2$ 的素因子。大于 z 的素因子倒数总和 $O(\log T/z)=o(1)$，小素数 Euler 积为 $(1+o(1))d$。用 Bonferroni 取至偶数 $k=2\lfloor(\log\log T)^2\rfloor$，每个 p 的计数上界为
$$
 (1+o(1))Vd/p + O((1+z)^{k+1}).
$$
确实，截断 Euler 和与全积的差由 $(\sum_{\ell\le z}1/\ell)^{k+1}/(k+1)!$ 控制，为 $o(d)$，取整项数至多 $(1+z)^{k+1}$，与 p 无关。于是总取整损失 $O(U\exp(O((\log\log T)^3)))=o(Vd)$。超过 U 的尾部按上段 Mertens 界。合并后
$$
 1/2+o(1)\le(1+o(1))\left(\sum_{p\in E}1/p+\log(31/20)+o(1)\right).
$$
可直接除去右侧公共乘数。因此对大 T 有 $\sum_{E}1/p>.05$。这证明所需一致估计。

## 2. 构造和质量

令 $P=T^{7/3}(\log T)^{1/3}$，$\mathcal P=\{p\in[P,2P]:p\equiv2\bmod3\}$，$L=\#\mathcal P\sim3P/(14\log T)$，
$J=\lfloor T^{7/3}/\log T\rfloor=o(L)$。用两素数稿的 $f_p$ 定义
$$
 G(s)=J^{-1}+(1-J^{-1})\left(L^{-1}\sum_{p\in\mathcal P}f_p(s)\right)^2,\qquad
 W_T(s)=G(s)\left(1-\sum_{1\le |j|\le J}B(s-j)^r\right).
 \tag{2}
$$
只需 $s=D$ 在指定盒内，故所有 $s-j$ 都在引理的正范围。由相邻平方间距 $\gg Y$，至多一个 j 给平方。当 D 是平方时 $W_T(D)=1+O(JT^{-100})$。当 $D\ne\square$ 且 $|D-b^2|\le J$ 对某整数 b 成立时 $W_T(D)=O(JT^{-100})$。其余情形 $W_T(D)=G(D)+O(JT^{-100})$。系数绝对和由展开两个归一化平均与 $2J$ 个减项直接得到。此处 B 仅作用于非零平移，中心没有用 B。

由 [二维补全](Audit_Filter.md) §3 式 (4)，
$$
 \sum_\psi (G(D)-1/J)\ll_\psi T^7/L=o(T^7/J).
$$
具体说，$L^{-1}\sum f_p(D)=2a_0(D)-1$，用 $\|\psi\|_\infty$ 即可。这里需要该文的 Fu 完整和估计，并不需要用不光滑盒去逐项补全。

盒内存在 $0<|j|\le J$ 且 $D-j$ 为平方的样本总数至多 $O_\epsilon(JT^{4+\epsilon})=o(T^7)$。因为固定 x 和 j，$(m-y^2)(m+y^2)=8-4x^3-j\ne0$，右端为 $O(T^{12})$，逐个带号因子决定至多一个正 y。故这批样本中常数 $1/J$ 的损失为 $o(T^7/J)$，而 $G-1/J$ 在全盒的非负总量本来就为 $o(T^7/J)$。由 Riemann 和，$\sum_\psi W_T(D)\sim IT^7/J$。

## 3. 恢复原始计数及局限

用 [Short_Phase.md](Short_Phase.md) §2 中 $a=J/(32Y)$ 的有限三角多项式。上述三种情形分别给出 $W_T(D)K(\sqrt D)$ 为 $1+O(JT^{-100})$、$O(JT^{-100})$、$O(T^{-100})$。最后一种用了离最近平方超过 J。乘权求和即得 (1)。零频由 $b_0=J/(16Y)$ 给出，所有真点的权都恢复了。

该公式有一个可严格定位的困难。拿掉中心二次矩，仅留 $1/J$ 乘 (2) 括号，零频仍有同一主项，全频总和却只剩真计数的 $1/J$ 加可忽略量。此总和由逐 x 除子界至多 $O_\epsilon(T^{4+\epsilon}/J)$，并不能直接说明它是 $o(T)$。若原盒真计数如模型为 $O(T)$，那么这个版本必出现几乎完全的负抵消。原式中 $G-1/J$ 的零频虽小，却承担了几乎全部真实计数。不能把它按零频大小批量删除。

代价同样明确。每个 $B(s-j)^r$ 展开后涉及高阶剩余类，同一 B 检验若直接用在中心，已可以逐个识别平方。这里并未获得求和该高阶权的解析估计，不能据频率缩短宣称解决平方分布。只要在无界尺度证明 $R+Z\ge T^{-10}$，就已足够判定无限性；目前没有得到该单侧估计。
