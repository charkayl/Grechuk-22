# 与真点同余却在实方向上一致远离平方

**定理。** 固定 $0<\lambda\le2/321$ 和 $0<\delta<\lambda/4$，采用 [空区定理](Genuine_Divisor_Hits.md) 中的 $\mathcal C,X,U$。任给整数 $1\le m\le X^\delta$，对每个 $\epsilon>0$，所有充分大的 X 上，至少有
$$
             \gg_{\lambda,\delta,\epsilon}
                 X^{1/3-\lambda/6-\epsilon}m^{-3}                 \tag{1}
$$
个不同的 n 具有某个 $(n,u,v)\in\mathcal C$ 满足
$$
 (n,u,v)\equiv(7,5,69)\pmod m,\qquad
 \min_y |v-u-y^2|>X^{1/10}.
$$
最后的最小值遍历所有整数 y。三元组 $7,5,69$ 来自真点 $(-7,8,5)$。这些伪样本是原乘积的整数因子，固定的平方检验失败，未排除同一 n 的其他因子。这里不把 (1) 当作 N 的下界。

**证明。** 令 $L=X^{\lambda/4}$。取
$$
 .99 L<a<L,\quad .15L<b<.16L,\quad
 a\equiv1,\ b\equiv0\pmod{2m},\quad (a,b)=1 .
$$
设 $c=a^2+2b^2$，则 $1.02 X^{\lambda/2}<c<1.06 X^{\lambda/2}$，$c\equiv1\bmod 2m$。每个 b 上对 a 用 Möbius 容斥，得项数
$$
 \frac{.01L}{2m}\prod_{p\mid b,\ p\nmid 2m}(1-1/p)+O(\tau(b)).
$$
主项至少 $.01L/(2m\tau(b))$，由 $L/m\ge X^{\lambda/4-\delta}$ 和初等除子界，合计有 $\gg L^2m^{-2}X^{-\epsilon'}$ 对，$\epsilon'>0$ 可任意小。

每对给出 $a/b\bmod c$ 为 $-2$ 的平方根，因为 $(b,c)=1$。同一 c 的两对若给同一根则 $c\mid ab'-a'b$，行列式绝对值小于 c，故共线，由互素性相同。c 奇，根数至多 $2^{\omega(c)}\le\tau(c)$，这是重复数上界。每个 c 固定选一个根，并提升为模 $c^2$ 的根 $\rho$，因根的两倍为单位。取
$$
 r<0,\quad 1.26U<-r^3/2<1.32U,\qquad
 r\equiv\rho\bmod c^2,\quad r\equiv-2\bmod 2m .
$$
CRT 给每个 c 至少 $\gg U^{1/3}/(c^2m)$ 个 r，因该量按幂趋无穷。令
$$
              u=(2c^6-r^3)/2,\qquad n=(u-r)/c^2 .
$$
r 偶，u 整且 $2(u-r)\equiv-r(r^2+2)\equiv0\bmod c^2$，故 n 整。$c^6=o(U)$，上述常数留出固定余量，故 $U<u\le2U,\ X<n\le2X$。由 $(c,r)=1$ 及 c 奇，$(c,u)=1$。再由 $c^6(n^3+2)\equiv-r^3+2c^6\equiv0\bmod u$，得 $v=(n^3+2)/u$ 整。还有
$$
                 c^6 v=u^2-3ru+3r^2+2 .
$$
这说明即使 $5\mid m$，也有 $u\equiv5,\ n\equiv7,\ v\equiv69\bmod m$，未对可能非单位的 u 取逆。此时 $d=1,\ |u/c^2-n|=|r|/c^2\ll X^{1/3-2\lambda/3}$，满足空区定理的假设。

同一 n,u 至多对应一个 c。事实上 $|c^2-u/n|=|r|/n=o(1)$，再由 $r=u-c^2n$ 恢复 r。同一 n 至多有 $\tau(n^3+2)$ 种 u。合并以上各下界和任意小的除子损失，
$L^2 U^{1/3}/X^\lambda=X^{1/3-\lambda/6}$，得到 (1)。

**局部强度。** 例如取 $m=2^9\prod_{3\le p\le c_0\log X}p$，只取素数，固定 $0<c_0<\delta$，由素数定理最终满足 $m\le X^\delta$。此时 s 在各所列奇素位与 $64$ 同余且为单位，2 处 $s/64\equiv1\bmod8$，故对每个所列素位都在 $\mathbb Z_p$ 中有平方根。所有这些条件同时成立仍与 (2) 的大实间隙相容。历史 [XIII.24](../phase_13/Rough_Square_Test.md) 可给更多通过小素位的伪样本，那里用另一素数故意排除。这里给出显式二参数构造及大实间隙，不依赖该计数定理。
