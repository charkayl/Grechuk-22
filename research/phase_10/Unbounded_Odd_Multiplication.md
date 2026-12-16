# 无界奇倍后的偶倍回整

## X.8 指数中非 Wieferich 部分

严格保留 IX.12–14 的路径。整点 $P_0$ 在固定 $x$ 上作绝对值为奇数 $n\ge3$ 的非扭倍点，允许二扭及基本对称，得到有理非整点 $P_1$。随后固定 $t=z$ 或 $z'=-z-y^2$ 作 $2k,\ k\ne0$ 倍得到仿射整点 $Q$。于是
$$
 t=eL^2,\quad e=1,-2,\quad L>1,\quad y_1=W/L,\quad
 (L,6A)=(L,W)=1,\quad W\ne0,\quad W\mid3x^2,\quad x\ne0,
$$
$$
 A=x^3-2=-e(m^2+e)J^4=-eW^2-e^2L^4,\quad
 a=-e,\quad b=m^2+e,\quad m>0\ \text{奇},\quad g_0=J^2.
$$
$J,L$ 分别是 IX.13 的 $|G_n(a,b)|,|G_n(b,a)|$，由 $e,m,n$ 完全决定。所有结论都要求这些等式及实际倍点动作。令 $E=n^2-2$ 对应 $e=1$，$E=2n^2-1$ 对应 $e=-2$。对 $p>3$ 令 $d_p=\operatorname{ord}_p(2),\ c_p=v_p(2^{d_p}-1)=v_p(2^{p-1}-1)$。

若 $p^a\parallel m,\ p>3$（这里 $a$ 为局部指数），IX.14 与 LTE 给
$$
 d_p\mid E,\qquad f(a)=\min(3\lceil a/2\rceil,2a)\le c_p+v_p(E).
$$
$E$ 为奇，故 $(2/p)=1$。每个奇素数 $\ell\mid E$ 也满足 $(2/\ell)=1$，由 $n^2=2$ 或 $(2n)^2=2\bmod\ell$ 得。特别地 $p$ 和 $d_p$ 的所有素因子均为 $\pm1\bmod8$（对 $p$ 本身用阶为奇）。若 $c_p=1$，则 $f(a)\ge a+1$ 给 $p^a d_p\mid E$，因为 $p\nmid d_p$。故
$$
 \prod_{\substack{p^a\parallel m\\p>3,\ c_p=1}}p^a\ \mid E.
$$
更一般地 $m\mid 3E\prod_{p>3,\,p\mid m}p^{c_p-1}$，用 $v_3(m)\le1$。$p>3$ 整除 $W$ 时还必须有 $e^2L^4=2\bmod p$。$e=1$ 直接给 2 为四次幂，$e=-2$ 则 $L^{-4}=2\bmod p$。未排除无界的 Wieferich 素因子。

## X.9 以起点高度计数，末点不截断

在上述完整假设下，对 $|x(P_0)|\le N$ 的全部路径，连同两个倍数标签及不同终点一起计，数目至多
$$
 \exp\!\left(O\left(\sqrt{\log N/\log\log N}\right)\right)\quad(N\to\infty).
$$
若 $m$ 所涉及的 $c_p>1,\ p>3$ 全落在预先固定有限集内，则为 $O_\epsilon((\log N)^{1+\epsilon})$，常数还依赖该集合。对路径的符号、基本对称和第一步二扭只计各位置的有限选择。

**第一倍数。** 由 $W\mid3x^2$ 和 $A=-eW^2-e^2L^4$，有 $L\ll N$。固定 $x$ 的比值商在输入为 $s=a/b$，中间为 $s_1=t^2/A$ 或其倒数，故 $H(s_1)\ll N^4$。IX.18、VIII.3 的四阶商正规高度满足 $\lambda_x(s)=\log H(s)+O(1)$，乘 $n$ 后乘 $n^2$，非扭有统一正下界。于是
$$
 n\ll\sqrt{\log(2N)},\qquad
 \log(2m)\ll 1+\log(2N)/n^2 .
$$
后式由 $(a,b)=1,\ |b|=|m^2+e|$ 得。固定 $e,m,n$ 时 $J,L$ 已定，$x^3$ 已定，$y_0=\pm Jm$ 且第一因子为 $-eJ^2$，剩余仅有限符号与位置。

**第二倍数不产生扭标签。** 在 $Y^2=X^3+D,\ D=2-t^2,\ X=-x,\ Y=\sqrt e W$ 上看 $P_1$。选 $p\mid L$，有 $p\ge5,\ p\nmid D$，良约化。在含 $\sqrt e$ 的局部域中，整输出因 $Y_Q=\sqrt e L y_Q$ 约为零而约到非零二扭，仍为仿射点。若 $P_1$ 是扭点，输出阶为偶数，故 $P_1$ 阶被 4 整除。但 $(eX,e^2W)$ 是有理曲线 $B^2=U^3+e^3D$ 上的有理点，变换即横纵坐标乘 $e,e\sqrt e$。任何非奇异有理 Mordell 曲线无有理四阶点。事实上二倍若为 $(r,0)$，常数项为 $-r^3,\ r\ne0$，二倍公式化为
$(U^2-2rU-2r^2)^2=0$，无有理根。故此处确实非扭。

**第二倍数界。** 设 $j=2|k|$，六阶商 $s_t=X^3/D$ 的输入高度 $H(s_t)\ll N^4$。在 $D^{1/6}$ 扩域上缩放到 $v^2=u^3+1$；加入 $\sqrt e$ 和复乘域后次数至多 24，统一有界。令 $h_0$ 为该输入的规范高度，有统一正下界，且 $\log H(s_t)=6h_0+O(1)$。调用 VIII.3 式 (2) 的固定 CM 曲线估计（域次数上限改为 24，周期和椭圆曲线不变），得
$$
 \log^+|s_{t,\rm out}|_\infty\ll (1+h_0)\log(2j).
$$
[Ably–Gaudron 定理 1.1 式 (6)](https://www.numdam.org/item/10.1016/j.crma.2003.09.018.pdf#page=3) 的使用方式是对一个有界平移基本域内的输入对数和两固定周期，取系数 $j,-a,-b$ 的非零线性形式，最近周期满足 $|a|+|b|\ll j+1$。仅输入点有变高度，输出仿射，故商极点处的六阶代价可吸收。既约输出分母整除 $|D|\ll N^4$。从而
$$
 6j^2h_0\le O(1)+\log|D|+O((1+h_0)\log(2j)).
$$
除以 $h_0$ 并吸收对数，得 $j\ll\sqrt{\log(2N)}$。未借用末点的坐标截断。

**两种独立成本取小。** 固定 $e,n$ 由 IX.14 有 $m\mid6(2^E-1)$。普通除数界 $\log\tau(B)\ll\log(2B)/\log\log(3B)$ 与第一倍数的高度界给 $m$ 的选择数至多
$$
 \exp\!\left(O\!\left(1+\min\{n^2/\log(2n),\,\log(2N)/n^2\}\right)\right).
$$
按 $n^2$ 在 $\sqrt{\log N\log\log N}$ 切开即得所称指数，$n,j$ 的选择因子 $O(\log(2N))$ 可吸收。若 X.8 的额外乘积落在预定素数集，则它整除只依赖该集合的常数，$m\mid C E$。每个 $e,n$ 仅有 $O_\epsilon((\log N)^\epsilon)$ 种选择，得第二结论。该结论既未假定一般 Wieferich 猜想，也没有得出无条件有限性。
