# 真实乘积分解能逼近平方到什么程度

## 结论

固定 $0<\lambda\le2/321$，$0<\delta<\lambda/18$。沿用 [基本区间](Genuine_Divisor_Hits.md)。要求存在既约 $a=c/d>0$，其中 $c,d$ 为正整数，
$$
 d\le X^{1/100},\qquad t=u/a^2-n,\qquad |t|\le X^{9/20}.            \tag{1}
$$
记 $\Delta(P)=\min_{y\in\mathbb Z}|s-y^2|,\ s=v-u,\ Z=X^{2/3-8\lambda/9}$。

**定理一。** 对充分大的 X，(1) 内每个真实因子对都有 $\Delta(P)\gg Z$。存在绝对常数 $C_*>0$ 使得每个充分大的 X 都能达到 $\Delta(P)\le C_* Z$。

**定理二。** 取 $1\le m\le X^\delta$，令 $L_m$ 为同时满足 (1)、
$$
 \Delta(P)\le C_* Z,\qquad
        (n,u,v)\equiv(2,1,10)\pmod m                              \tag{2}
$$
的不同 n 数。每个固定 $\epsilon>0$，一致有
$$
 L_m\gg X^{1/3-17\lambda/18-\epsilon}m^{-2}.
$$
若 m 平方自由或 m 除以其无重素因子积有固定上界，则还有
$$
 L_m\ll X^{1/3-17\lambda/18+\epsilon}m^{-2}.
$$
常数允许依赖 $\lambda,\delta,\epsilon$ 及上述固定上界。上界适用于任一固定 $C_*$，且可数全部表示 $n,u,v,c,d$。下界取 $C_*$ 足够大即可，例如 100。在模型尺度上，此处 $\|\sqrt{s}\|\asymp Z/Y=X^{-1/3-7\lambda/18}$ 可达，$\|\cdot\|$ 为到最近整数的距离。实相位趋近零，仍然排除了真点。

## 整格强制与间距下界

只需研究 $\Delta\le C_* Z$。取达到最小的 $y\ge0$。写 $q=n+t,\ C=a^4,\ k=(2-t^3)/q$。直接除法给
$$
   4a^2s=(2n-t-C)^2+3t^2-6Ct-C^2+4k .                          \tag{3}
$$
有 $a\asymp X^{\lambda/2}$，$q\asymp X$，$2n-t-C\asymp X$。由 (3)
$$
 |y-(2n-t-C)/(2a)|
 \ll Z/Y + (t^2+C^2+1)/(aX)
 \ll X^{-1/10}.
$$
右边乘 $2c^3d^3\ll X^{.06+3\lambda/2}$ 趋零。因为
$$
 (2n-t-C)/(2a)=(3nc^2d^4-d^6u-c^6)/(2c^3d^3)
$$
具有所列分母，强制精确相等。于是 $d=1$，否则分子在 $d$ 的某个素因子处为单位。再有 $t=2n-c^4-2cy$ 是整数。

现在 $u=c^2q,\ q=n+t$ 为正整数，$c^2\mid n^3+2$。故 $(c,6n)=1$，因为模 4、9 分别没有 $-2$ 的立方根，任何同时整除 c,n 的素数只能为 2。由 $q\mid n^3+2$，
$$
 K=(2-t^3)/q\in\mathbb Z\setminus\{0\},\qquad
 t\equiv2n,\quad q\equiv3n,\quad K\equiv6/n\pmod c.
$$
最后一式用 $2-8n^3\equiv18$。从而
$$
 c\mid K^3+108,\qquad |K|\gg c^{1/3}\gg X^{\lambda/6},\qquad
 |t|\gg X^{1/3+\lambda/18}.
$$
这里 $K^3+108\ne0$。由 (3) 及 $C=o(|t|),\ |K|=o(t^2)$，
$$
              s-y^2=(3+o(1))t^2/(4c^2)\gg Z.                    \tag{4}
$$
因此若落入 (2)，必有 $|t|\asymp T_0=X^{1/3+\lambda/18}$，$|K|\asymp L=X^{\lambda/6}$ 且 $h=(K^3+108)/c$ 为有界非零整数。

## 上界

固定 h。模 m 有 $c^2q\equiv1,\ t\equiv c^{-2}-2$，因而
$$
 c^4K\equiv f(c)=10c^6-12c^4+6c^2-1,\qquad
 f(c)^3+108c^{12}-hc^{13}\equiv0\pmod m .
$$
后式常数项为 $-1$，对每个素数至多 18 根，每根确定 K 的剩余类。因此在 m 满足所列上界假设时 K 仅有 $X^{o(1)}$ 个模 m 类，候选 $\ll X^{o(1)} L/m$，再由 K,h 确定 c。

固定 K,c。因 $(K,c)=1$，$n\equiv6/K\bmod c$，此根唯一提升至模 $c^2$ 为 $n^3\equiv-2$ 的根 $\rho$。而 $t\equiv2\rho\bmod c$ 也唯一提升到
$$
              2-t^3-K(t+\rho)\equiv0\pmod{c^2}
$$
的根，导数 $-12\rho^2-K\equiv-9\rho^2\bmod c$ 为单位。再用 $2-t^3-K(t+2)\equiv0\bmod m|K|$。对 $p\mid K,\ p>3$ 此式模 p 有至多三个简单根，任意高次仍至多三个。2、3 在 K 中至多一次，因 $t^3\equiv2\bmod |K|$，再用已知 $t\bmod m$ 至多各损失一个素数因子。对 $p\mid m,\ p\nmid K$ 直接用 $t\bmod m$。由于 $(c,mK)=1$，可选 t 仅有 $X^{o(1)}$ 个模 $c^2m|K|$ 类。$T_0/(X^\lambda mL)$ 按幂趋无穷，故每个 K 至多给 $X^{o(1)} T_0/(X^\lambda mL)$ 个 t，逐个决定 q,n,u,v。乘以上一段所得并对有界 h 求和就是上界。

## 下界所需的可变范数

令 $P_0=(5\cdot1.04)^{1/3}L$。需要至少 $L m^{-1}X^{-o(1)}$ 个不同的整数 P 使
$$
 .997P_0<P<1.003P_0,\qquad P\equiv1\bmod 30m,\qquad
 \exists\,r:\ r^3\equiv2\bmod P .                              \tag{5}
$$
这里 P 为辅助整数，不限制为素数。本段使用 [移动范数计数](Tubes_Audit.md) §2–3 中的初等构造，说明替换的全部条件。

置 $M=P_0^{1/3}$，取 $M<A<1.0001M,\ .001M<B,C'<.002M$。下文以 b 表示 $C'$。设
$P=A^3+2B^3+4b^3-6ABb,\ F=B^2-Ab$，大小满足 (5)。在模 $q_0=30m$ 上取 $P\equiv1$，并要求每个 $p\mid q_0$ 不同时整除 B,b。由该稿 §2 有 $\ge q_0^{2}X^{-o(1)}$ 个模类。具体地，$p>3$ 的非零范数一纤维至少有 $(p-1)^2$ 个点，去掉至多三个标量。2 处取 A 奇，3 处取 $(-1,1,0)$ 并在高幂上按 $A=-1+3l,\ B\equiv1,\ b\equiv0\bmod9$ 提升 $(P-1)/9$。其余素数升幂由标量方向导数 3 可逆。此处目标 1 满足 3 处假设。
因 $M/q_0\gg X^{\lambda/18-\delta}$，各类中先选 b，再对 B 排除 $(B,b)>1$ 的外部素因子，最后对 $p\mid B^3-2b^3,\ p\nmid q_0$ 排除 A 使 $F=0\bmod p$ 的一类。两次容斥均保留 $X^{-o(1)}$ 比例，误差至多相应除子数。由 $b^3P\equiv(B^3-2b^3)^2\bmod F$ 得 $(F,P)=1$。这个过程产生 $\gg Lm^{-1}X^{-o(1)}$ 组参数。
取 $r=(2b^2-AB)/F\bmod P$，由乘积恒等式有 $r^3\equiv2,\ A+Br+br^2\equiv0\bmod P$。根数 $\le 3^{\omega(P)}=X^{o(1)}$，固定 P 和 r 的任两参数之差的非零三次范数为 P 的倍数，故最大坐标差 $\gg M$，装箱只损失常数。得到 (5)。

## 同时实现平方逼近及真点模类

对每个 (5) 中的 P，置
$$
             K=3P,\qquad c=(P^3+4)/5 .
$$
有 $K^3+108=135c,\ c\equiv1\bmod 6m,\ (c,K)=1$，且 $1.02X^{\lambda/2}<c<1.06X^{\lambda/2}$。取 $\rho\equiv6/K\bmod c$，则 $\rho^3\equiv-2\bmod c$，如上提升到 $c^2$。再将 $2\rho\bmod c$ 提升为 $2-t^3-K(t+\rho)\equiv0\bmod c^2$ 的根。令 t 同时满足此类和
$$
 t\equiv-1\bmod 6m,\qquad t\equiv r\bmod P,\qquad
 t<0,\qquad 1.22X<-t^3/K<1.32X .
$$
三模数互素。故有 $\gg T_0/(X^\lambda mL)$ 个 t。设
$q=(2-t^3)/K,\ n=q-t,\ u=c^2q$。因 P 和 3 均整除分子，q 为整数。由 $Pq=(2-t^3)/3$ 得 $q\equiv1\bmod 2m,\ n\equiv2\bmod m$。由提升得 $n\equiv\rho\bmod c^2,\ q\equiv3\rho\bmod c$，故 $(q,c)=1$。又 $q\mid n^3+2$，遂 $u\mid n^3+2$，商 v 满足 $v\equiv10\bmod m$。各参数区间保证 $X<n\le2X,\ U<u\le2U$。

因为 $t\equiv2n\bmod c$，且 c,t 奇，$y_0=(2n-t-c^4)/(2c)$ 为整数。代入 (3) 给 $s-y_0^2=(3+o(1))t^2/(4c^2)\le 100 Z$，为正且 $o(Y)$，故确为最近的平方。每对 n,u 唯一决定 c，因为 $u/n=c^2+o(1)$，再依次得到 t,K,P。同一 n 的 u 至多 $X^{o(1)}$ 个，乘 (5) 即得下界。

## 限制

可令 $m=2^4 3^4\prod_{5\le p\le c_0\log X}p$（只取素数，固定 $0<c_0<\delta$）。由素数定理及 (2)，此时 $s\equiv9\bmod m$ 在各所列素位均为局部平方，3 处先除 9。所有样本保留原乘积、整数权和与真点相同的这些局部数据。这个机会窗口的最佳实相位仍比精确命中所需的 $O(1/Y)$ 宽一个 Z 因子。定理不覆盖一般无理方向，也不排除同一 n 的其他真点。
