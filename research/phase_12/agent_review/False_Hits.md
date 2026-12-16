# 短弧上的同余假命中计数

以下不依赖 VQ。这个估计数的是满足同余且处于精确曲面一侧的**非解**，与无穷整点下界没有直接关系。

设 $T$ 大，$y$ 在长 $\asymp T^3$ 的固定比例整区间，$x/T^4$ 在一个避开 0 的固定正或负子区间。允许保留的 x 区间随 y 变化，但其长度须一致 $\asymp T^4$。要求 $D=y^4-4x^3+8\gg T^{12}$ 一致成立。令
$$
 z_0=(-y^2+\sqrt D)/2,\qquad F=x^3+y^2z+z^2 .
$$
模数 M 用不同素数的乘积，素位 2、3 分别允许固定的模 4、9。设 $0<\Delta\le1/3$，且 $M/\Delta\le T^{2/3-\epsilon}$。

## 按 y 计数

对固定 y 及余类 $r\bmod M$，令 $\mathcal C(r)=\{c\bmod M:F(r,y,c)\equiv2\bmod M\}$，$N_y(M)=\sum_r\#\mathcal C(r)$。多重序列取 $(z_0(x)-c)/M\bmod1$，其中 x 在截断中而 $c\in\mathcal C(x\bmod M)$。给定 $x,c$，因 $\Delta<M$，至多一个 $z\equiv c$ 满足 $\Delta/2\le z-z_0\le\Delta$，其条件为序列落在长度 $\Delta/(2M)$ 的区间。端点可由半开区间取极限处理。

记 $B_h(r)=\sum_{c\in\mathcal C(r)}e^{-2\pi i hc/M}$。每个素数模 m 的 z 方程是首一二次式，故在通常素位至少有根时也至多两个，模 4、9 用固定常数。CRT 得 $|B_h(r)|\ll 2^{\omega(M)}=T^{o(1)}$。周期函数的归一化离散 Fourier 系数用 Parseval 和 Cauchy 求和，得
$$
 \sum_{k\bmod M}|\widehat B_h(k)|
 \le \sqrt M\Big(\frac1M\sum_{r\bmod M}|B_h(r)|^2\Big)^{1/2}
 \le \sqrt M\,T^{o(1)} .
$$
在允许区间，
$$
 z_0''(x)=-\frac{6x(y^4-x^3+8)}{D^{3/2}}\asymp_{\rm abs} T^{-2}.
$$
正 x 时分子括号为 $D+3x^3$，负 x 时也显然正且同尺度。故带 Fourier 线性扭曲的相位 $hz_0(x)/M+kx/M$ 的二阶导数绝对值 $\asymp h/(MT^2)$。van der Corput 给每个 k 的指数和上界
$$
 O\!\left(T^3\sqrt{h/M}+T\sqrt{M/h}\right) .
$$
乘上 Fourier 系数和，所有 h 的原序列和分别为 $T^{o(1)}(T^3\sqrt h+MT/\sqrt h)$。Erdős–Turán 用截断 $H=\lfloor T^{2/3}\rfloor$，得每 y 总误差
$$
 T^{o(1)}(T^4/H+T^3\sqrt H+MT)=T^{10/3+o(1)} .
$$
可参见 [Erdős–Turán 与 van der Corput 二阶估计的组合](https://arxiv.org/pdf/1707.05112#page=4)。

零频的**周期平均**恰为 $N_y(M)/M$。在长度 $L_y$ 的 x 区间实际总质量为 $L_yN_y(M)/M+O(N_y(M))$，所以每 y 的主项为 $L_y\Delta N_y(M)/(2M^2)$，端点误差 $\ll T^{o(1)}\Delta$。

## 对 y 求和、局部密度与非解性质

令
$$
 \sigma(M)=M^{-2}\#\{(x,y,z)\bmod M:F(x,y,z)\equiv2\bmod M\}.
$$
由 $N_y$ 对 y 的周期性，一个长 $L'\asymp T^3$ 的 y 区间有
$$
 \sum_y N_y(M)=\big(L'/M+O(1)\big)M^2\sigma(M).
$$
若 $L_y$ 一致 $\asymp T^4$，主项总和 $\asymp T^7(\Delta/M)\sigma(M)$。这里 y 确实需横跨长区间或已给相应余类计数；同样尺度的任意稀疏 y 集不能直接使用该平均。

对 $p\ge5$，固定 y 后计 z 可化为 $p+\sum_x\chi(y^4+8-4x^3)$。当 $y^4+8\ne0$ 时为分离三次式的 Hasse–Weil 界 $p+O(\sqrt p)$；当 $y^4+8=0$ 时用 $\chi(-4x^3)=\chi(-4)\chi(x)$ 直接得 p。故 $\sigma(p)=1+O(p^{-1/2})$。固定小素位密度正，例如原整点 $(1,0,1)$ 在各模数提供解；CRT 给 $\sigma(M)\ge M^{-o(1)}$。总误差为 $T^{19/3+o(1)}$，而假设 $\Delta/M\ge T^{-2/3+\epsilon}$ 使主项为至少 $T^{19/3+\epsilon-o(1)}$，故相对误差趋零。

最后令 $\delta=z-z_0\in[\Delta/2,\Delta]$，则精确恒等式为
$$
 F(x,y,z)-2=\delta(\sqrt D+\delta)>0 .
$$
所有所数对象都不是原整点。这给出了该模数和正间距范围内同余筛假命中的主阶，不能作为原方程的同尺度下界。即使将模数扩大到能强制精确等号，也已超出这里 $M/\Delta$ 的可控范围。

## 任意模数的平均扩展

任取 M 的素数幂分解，令 $\rho_M(r,y)$ 为 z 的根数。仍有
$$
 \sum_k|\widehat B_h(k)|\le \sqrt M\Big(M^{-1}\sum_r\rho_M(r,y)^2\Big)^{1/2}.
$$
对奇 p，配方后平方根同余逐阶给 $\rho_{p^e}^2\le4\gcd(D,p^e)$。若 $p>3$，D 模 p 的零点皆光滑，故 $p^k\mid D$ 的二维平均概率为 $O(p^{-k})$。在 $p=3$ 的可能奇点 $3\mid y,\ x\equiv-1\bmod3$，有 $D\equiv3\bmod9$，不能进一步提升；其他根 $\partial D/\partial y$ 非零，同样给 $O(3^{-k})$。在 2 位，y 奇时 D 为单位；y 偶时直接配方 $z+y^2/2$，$D/4=4(y/2)^4-x^3+2$ 的 2 进阶只可能为 0 或 1，故原平方根数有绝对常数界。

用 $\gcd(D,p^e)=\sum_{k=0}^e\phi(p^k){\bf1}_{p^k\mid D}$ 得二维平均 $O(e+1)$。CRT 将其变成 $M^{o(1)}$ 的全平均。y 的区间长 $\gg M$，故可对上式的平方根再取 y 平均，用 Cauchy 得 Fourier $\ell^1$ 的 y 平均 $\ll\sqrt M\,M^{o(1)}$。ET 的首个质量项用同一点计数界控制。因此原来的总误差 $T^{19/3+o(1)}$ 恢复，对每个 y 的同一无损误差不再主张。主密度在 $p>3$ 的原三变量曲面是模 p 光滑提升，密度与指数 e 无关；在 2、3 位分别用整点 $(1,0,1)$ 的 $\partial_x F=3,\partial_z F=2$ 为单位，得每个幂次局部密度至少 $p^{-2}$。主项胜出条件不变。
