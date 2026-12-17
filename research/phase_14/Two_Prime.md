# 两素数的固定目标下逼近

目标是把 [短频公式](Short_Phase.md) 的超多项式周期换成可显式展开的权，每项最多两个素数。结论为无条件估计。仍取该文的 $\mathcal B,Y=T^6,D$，这里另选 J。

## 定理

令 $P=T^2/\log T$，$\mathcal L$ 为 $[P,2P]$ 中全部 $2\bmod3$ 素数，$L=\#\mathcal L,\ J=\lfloor\sqrt{L/8}\rfloor\asymp T/\log T$。取 $\mathcal S$ 为 $[T,10T]$ 中最小的 J 个 $2\bmod3$ 素数。两组存在且不交，由固定模素数定理，$L\sim T^2/(4\log^2 T)$。记
$$
 f_p(s)=(s/p)+\mathbf1_{p\mid s},\quad
 G_I(s)=\bigg(\frac1{|I|}\sum_{p\in I}f_p(s)\bigg)^2,\quad
 W(s)=G_{\mathcal S}(s)-\sum_{1\le |j|\le J}G_{\mathcal L}(s-j).
$$
$(s/p)$ 是 Legendre 符号，故 $f_p$ 恒取正负一。仍用短频公式第二节的 K，$a=J/(32Y), b_0=2a$。写
$$
 Z=b_0\sum_{\mathcal B}W(D),\quad
 R=2\Re\sum_{1\le h\le H} b_h\sum_{\mathcal B}W(D)e(h\sqrt D).
$$
则
$$
 H\ll T^5\log^2 T,\qquad Z=(3/256+o(1))T,\qquad
 \#\{(x,y)\in\mathcal B:D=\square\}\ge Z+R-O(T^{-50}).
 \tag{1}
$$
展开 W 后逐项是常数或模 $pq\le4P^2$ 的两个不同素数符号的乘积，连同平移 j 的系数绝对值总和至多 $1+2J$，无需大模数联合分布。各项的周期分别有界，和函数的最小公周期可远大于此。

## 证明

对任意整数 j、固定盒内 y，$x\mapsto f_p(D-j)$ 模 p 的平均为 $1/p$，二阶矩为 1，因为 x 的立方置换剩余类。对 $I=\mathcal S,\mathcal L$ 一致有
$$
 \mathbf E_x G_I(D-j)=(1+o(1))/|I| .                                  \tag{2}
$$
这里 x 在盒内取均匀整数。置 $B=\#\mathcal B_y\asymp T^4$。各项减去均值后作模 p 的加性 Fourier 展开，非零频率间距至少 $1/(4P^2)$，归一化后的系数平方和为 $|I|^{-2}\sum_{p\in I}(1-p^{-2})$。将 x 平均展开，对任意一行，其余频率的几何级数绝对均值之和
$$
 \ll (4P^2/B)\sum_{i\le 4P^2}1/i\ll 1/\log T
$$
由间距和圆周两侧分别求和得到。故用 $2|c_ic_j|\le|c_i|^2+|c_j|^2$ 即得非对角为对角的 $o(1)$ 倍。删去的常数项可作为频率零并入，最小间距仍成立，其系数平方不超过 $1/(\min I)^2=o(1/|I|)$。所有估计与 j 和 y 无关。这证明 (2)。

因此 $\mathbf E_{\mathcal B} W(D)=(1+o(1))/J-(1+o(1))2J/L=(3/4+o(1))/J$，且 $\sum |W|\ll |\mathcal B|/J$。利用 $\#\mathcal B\sim T^7/4,\ b_0=J/(16Y)$ 得 Z。

若 $s=D$ 为平方则 $W(s)\le1$。若为非平方而 $0<|s-m^2|\le J$，对应 j 的减项是 1，故 $W(s)\le0$。其他非平方有 $\|\sqrt s\|>J/(7Y)$，由 K 的尾界逐项损失 $O(T^{-100})$ 即足（$W\le1,\ K\ge0$）。求和即得 (1)。没有把所有真平方的权当作正数。

## 检验范围与进一步归约

若 $R\ge-Z+T^{-10}$ 沿无界序列成立，原题无限。若 $\limsup R/T>-3/256$ 则有子序列线性下界。逐项绝对值上界由 $H b_0\ll\log T$ 及上述一阶绝对矩至多 $O(T^6\log^2 T)$，仍差五次幂。该数值只针对取绝对值的这一步。

对每个 $p\ne q\in\mathcal L$，可先把 $f_p(s)f_q(s)$ 展开为模 pq 的 Fourier 级数。非零模 p 的归一化系数由二次 Gauss 和得绝对值至多 $p^{-1/2}+p^{-1}$，零频为 $1/p$。CRT 给合成系数 $O((pq)^{-1/2})$。平移求和的乘子在频率 $b/(pq)$ 为 $O(\min(J,\|b/(pq)\|^{-1}))$，故全部系数的绝对值和为 $O(\sqrt{pq}\log(2pq))$，直接求和则会多付 J。这给一项真实的合并节省，仍未评估余下的混合相位 $h\sqrt D+bD/(pq)$。特别不能用无扭曲的平方根指数和估计直接替换它。
