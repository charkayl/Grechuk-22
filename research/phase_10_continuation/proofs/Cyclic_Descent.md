# X.22 · 有理三扭在循环分歧塔上的阻碍

以下常数域为 $\mathbb Q$。取 $a\ne0,\ n=3^s,\ s\ge1$，令 $H_n$ 是
$$
 W^2=(1+at^n)^4+8
$$
的光滑射影模型。令 $J_n=\mathrm{Pic}^0H_n,\ K=\mathbb Q(\zeta_3)$，记 $Y=1+at^n$。则
$$
 J_n(K)[3]=\left\langle \tfrac13\operatorname{div}\big((W+Y^2)/2\big)\right\rangle
 \simeq\mathbb Z/3.
 \tag{25}
$$
特别地，任意次数 $d\ge1$ 上，若 $Y=1+at^d$，则原曲面在 $\mathbb Q(t)$ 上的解都**不可能在 $t=0$ 同时正则**。这对 $-1+at^d$ 也成立。故平移单项式即使从真实整点 $(0,1,1)$ 或 $(0,1,-2)$ 引出，仍不能给出整多项式轨道。以下证明不需要对参数高度或另两坐标的次数作限制。

## 一、几何不变部分

以下把分歧点与其下方的点按顺序编号。基曲线 $B: W^2=Y^4+8$ 是
$$
 U=(W+Y^2)/2,\quad V=YU,\quad V^2=U^3-2U.
$$
在 $Y=1$ 以上的 $P_+=(2,2)=P,\ P_-=(-1,-1)=T-P$，以及两端 $I_+=O,\ I_-=T=(0,0)$ 都有理。这里无穷远的正负由 $W/Y^2$ 决定。$U$ 的除子为 $2(I_--I_+)$。覆盖 $\pi:H_n\to B$ 由 $t^n=(Y-1)/a$ 给出，在这四点全分歧，在其余点不分歧，四点上方的 $R_i$ 也有理。右侧多项式各零点单，仿射模型光滑。写 $\varepsilon=(1,1,-1,-1)$，则 $\operatorname{div}t=\sum\varepsilon_iR_i$。在 $K_n=\mathbb Q(\zeta_n)$ 上取生成元 $\sigma$ 在函数上把 $t$ 送到 $\zeta_n t$，除子也按拉回作用。

先说明 $\pi^*$ 在几何 Picard 群上单射。若 $\pi^*A=\operatorname{div}g$，则 $\sigma g/g$ 为常数，$g=t^i\phi,\ \phi\in\overline{\mathbb Q}(B)^\times$。分歧点的阶迫使 $n\mid i$，故 $A$ 本来就主。又，每个几何 $\sigma$-不变类都有不变除子代表。若 $\sigma D-D=\operatorname{div}g$，则 $g$ 的循环范数为常数，在代数闭常数域调整成 1 后由 Hilbert 90 消去此差。

取 $d_0\in J_n(K)[3]$ 被 $\sigma$ 固定。取上述代表 $D=\pi^*A+\sum c_iR_i$，在未分歧处轨道和就是拉回。由于 $3D$ 主且不变，其函数为 $t^j\phi$。有 $3c_i\equiv j\varepsilon_i\bmod n$，故 $3\mid j$。减掉 $(j/3)\operatorname{div}t$ 后可写
$$
 D=\pi^*A+\tfrac n3\sum b_iR_i,\qquad 3A+\sum b_i P_i\ \text{主}.
$$
（此式 $P_i$ 顺次为 $P_+,P_-,I_+,I_-$。）由单射，$A$ 的类定义在 $K$ 上。取次数和椭圆群和得到
$$
 \sum b_i\equiv0\bmod3,\qquad (b_+-b_-)P\in3B(K).
$$
这里 $T$ 是二扭。$P\notin3B(K)$，否则取二次迹得 $2P\in3B(\mathbb Q)$，故 $P\in3B(\mathbb Q)$。然而在 11 上好约化，群阶 12，$P$ 恰为 12 阶，矛盾。另一方面 7 在 $K$ 分裂，约化群阶 8，故 $B(K)[3]=0$。这两个小群的阶和点阶可由小群验算程序〔原档〕及其原始输出〔原档〕直接验证。

所以 $b_+=b_-\bmod3$。减去 $\varepsilon$ 的倍数不改变类，因对应 $(n/3)\operatorname{div}t$。扣去
$$
 D_U=\tfrac13\operatorname{div}U=\tfrac{2n}{3}(R_{I_-}-R_{I_+})
$$
的合适倍数，即可使 $b_i$ 全被 3 整除，剩余类来自 $\pi^*B(K)[3]=0$。$D_U$ 非主，因为如主，其四个阶模 $n$ 必同时为同一 $j\varepsilon_i$，显然不可能。这证明不变部恰有三个元素。

## 二、不能提升的分歧点值

设 $d_0\in J_n(K)[3]$ 任意。因 $n$ 为 3 幂，$N=\sigma-1$ 在几何三扭上满足 $N^n=0$。若 $d_0$ 不被固定，取最大 $j\ge1$ 使 $N^j d_0\ne0$。其值被 $\sigma$ 固定，也定义在 $K$ 上。确实对任意 $\tau$ 固定 $K$，有 $\tau\sigma\tau^{-1}=\sigma^r,\ r\equiv1\bmod3$，故 $(\sigma^r-1)^j d_0=r^j N^j d_0=N^j d_0$。从而有
$$
 e=N^{j-1}d_0\in J_n(K_n)[3],\qquad (\sigma-1)e=b[D_U],\quad b=1\ \text{或 }2.
$$
曲线有有理点，故可取 $K_n$ 上的除子代表 $E$，$3E=\operatorname{div}g$，以及
$\sigma E-E=bD_U+\operatorname{div}h$，函数可定义在 $K_n$ 上（有理主除子的函数可经常数下降）。因此
$$
 \sigma g/g=c\,U^b h^3,\quad c\in K_n^\times.
$$
在 $R_+,R_-$ 两点，$t$ 是统一化元，左边的值分别为 $\zeta_n^{3\operatorname{ord}_{R_\pm}E}$，均为立方。两值的比在右边为 $(-2)^b$ 乘立方，因为 $U=2,-1$，$h$ 在两点是单位。这不可能，2 在 $K_n$ 不分歧。由此得 (25)。这里没有假定中间类 $e$ 已在 $K$ 上定义。

## 三、回到曲面

令 $k=2z+Y^2,\ G=Y^4+8=k^2+4x^3$。若在 $t=0$ 都正则，由 [X.1](Trace_Fibres.md)，纤维 $B_1^2=A_1^3+144$ 上的 $(-4x,4k)$ 是非零有理扭点，阶整除 $d$ 和 6。二扭要求 $-144$ 是立方，三扭要求 $A_1=0$ 或 $A_1^3=-576$。故 $3\mid d$，且 $x(0)=0,\ k(0)=\pm3$。写 $d=nm,\ n=3^s,\ (3,m)=1$，在 $t^m=T$ 的扩张上作群迹，得到 $Y=1+aT^n$ 上的有理点，特化为原三扭点的 $m$ 倍，仍是非零三扭。所以只需处理 $d=n$，并可换 $k$ 的符号令 $k(0)=3$。

在 $H_n$ 上令 $\beta=(k+W)/2$。其与 $W\mapsto-W$ 下的共轭乘积为 $-x^3$。$x$ 不恒零，因为 $G$ 有单根。断言 $\operatorname{div}\beta$ 各阶均为 3 的倍数。在有限处，若有极点则 $2v(k)=3v(x)<0$，无极点而 $W\ne0$ 则两共轭不能同时为零。在 $W=0$ 时 $G$ 的单根阻止正则的 $x,k$ 同时为零。无穷处 $W$ 的极阶为 $2n$，为 3 的倍数。若 $k$ 极阶更大，则其阶也是 3 的倍数。否则至少有一个共轭的极阶为 $2n$，由范数得另一个阶也被 3 整除。断言得证。因此由 (25)
$$
 \beta=c\,U^b h^3,\quad c\in\mathbb Q^\times,\quad b=0,1,2,\quad h\in\mathbb Q(H_n)^\times .
$$
在 $R_+$ 处 $\beta=3$，在 $R_-$ 处相对于同一 $t$ 的首系数为 $-x_{\rm lead}^3/3$，由范数即得。比值模有理立方为 $-9$，而右边的比值模立方为 $(-2)^b$。两者在 3 的阶模 3 不同，矛盾。这一比较使用的是首系数，避免用零作分母。

故不存在如此正则的解。若只问像曲线，则原坐标在 $0,\infty$ 各有极点，两处 $Y$ 值不同，像的归一化至少删去两个不同有理点。X.1 的分母界适用，因此像曲线也只含有限整点。
