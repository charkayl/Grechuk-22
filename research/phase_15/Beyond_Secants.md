# 纯三次域中两个移动因子能否彼此逼近

这条尝试从原方程每个整数点的数域提升出发，希望让两个因子近于成比例，从而把两个三次范数的和降成 Pell 型。所得结论是一条对**全部提升、全部单位倍、正负 x** 的下界。可移动的单位由下界一并处理。逼近到此前设想的有界差时，唯一可能给出 Pell 构造的分支有整性矛盾。该下界不覆盖一般方向，未判定原题。

## 1. 结论及量词

取 $\theta=\sqrt[3]2,\ K=\mathbb Q(\theta),\ \mathcal O=\mathbb Z[\theta]$。用 [XIV 纯三次域提升 §1](../phase_14/Blind_Fibers.md)，任一整数解都能写成
$$
   AB=x-\theta,\qquad NA=-z,\quad NB=z+y^2,\qquad A,B\in\mathcal O .
$$
这里 N 是带号范数。容许所有满足这些关系的 A、B。对 $\delta\in K^\times$ 定义
$$
   D_\delta(A,B)=\max_{\sigma:K\hookrightarrow\mathbb C}
            \frac{|\sigma A-\sigma(\delta B)|}{\sqrt{|\sigma\delta|}} .
$$

**定理。** 给定任意固定 $\tau\in K^\times,\ 0<\epsilon<1/8$，对充分大 $|x|$ 的原方程整数解，有
$$
          \inf_{e\in\mathcal O^\times}D_{e\tau}(A,B)
                      \ \ge\ |x|^{1/8-\epsilon}.                  \tag{1}
$$
阈值可依赖 $\tau,\epsilon$，未给出有效数值。证明只用 $AB=x-\theta,\ NA+NB=y^2$，故不需要对两个范数单独规定符号。特别没有固定任一因子的坐标，也没有预先要求 x 或 y 在特定增长区间。

**先消去任意单位。** 对任意单位 u，
$$
 D_{u^2\delta}(u A,u^{-1} B)=D_\delta(A,B).
$$
取 $u=(\theta-1)^k$ 即可使 $u^2e$ 的实嵌入绝对值落在 $[1,(\theta-1)^{-2}]$，因为 $0<\theta-1<1,\ N(\theta-1)=1$。此时两个非实嵌入的模也有界，整格中只有有限多种 $u^2e$，同时 A、B 各自范数保持。因此只需证明每个固定 $\delta$ 的不等式。

## 2. 同时逼近三个嵌入

反设固定 $\delta$ 下有违反 (1) 的无界序列，取 x 同号，记 $\xi=\operatorname{sgn}(x),\ H=\sqrt{|x|}$。令
$$
   \Gamma=A-\delta B,\qquad Z=A+\delta B,\qquad
   Z^2=4\delta(x-\theta)+\Gamma^2.
$$
三嵌入下 $\Gamma=O_\delta(H^{1/4-2\epsilon})$。两边分别开平方，经过子列可固定每个符号得到
$$
     \sigma_i Z=2H r_i+O_\delta(H^{-1/2-4\epsilon}),\qquad
     r_i^2=\xi\,\sigma_i\delta.                                   \tag{2}
$$
确实，平方差为 $O_\delta(H^{1/2-4\epsilon})$，两个根之间距离 $\asymp_\delta H$。以 $i=1$ 为实嵌入，故 $\xi\delta>0$ 在该处成立，$r_1$ 实，$r_2,r_3$ 共轭。

令 $F=K(\sqrt{-3})$ 为分裂域。若任意两个 $\sigma_i\delta$ 在 $F^\times/F^{\times2}$ 中同类，则由置换三根的作用三个都同类，乘起来见其共同类是 $c=N\delta$。于是 $\delta/c$ 是 F 的平方，且在实嵌入为正。把平方根写成 $a+b\sqrt{-3},\ a,b\in K$，由 $ab=0$ 及实处正性知它在 K 内。因此
$$
                        \delta=c\eta^2,\qquad \eta\in K^\times.   \tag{3}
$$

若 (3) 不成立，则 $r_i$ 属于三个不同平方类的平方根，在 F 上线性无关。理由是合并三个平方根所得多二次扩张的变号群上，三根的特征两两不同，否则两根的比在 F 内。令 M 为把 $1,\theta,\theta^2$ 的系数送到三嵌入的矩阵，故 $M\in\mathrm{GL}_3(F)$。向量 $w=M^{-1}r$ 有三个实代数坐标且在 $\mathbb Q$ 上线性无关。Z 的坐标有固定公分母，清去后得整数向量 $\mathbf a=2c_0H w+O_\delta(H^{-1/2-4\epsilon})$，其中 $c_0>0$ 固定。独立型
$$
   a_1,\qquad a_2-(w_2/w_1)a_1,\qquad a_3-(w_3/w_1)a_1
$$
的值的绝对值乘积为 $O_\delta(H^{-8\epsilon})$，且 $\|\mathbf a\|\asymp H$。由 [Schmidt 子空间定理，Bugeaud 讲义](https://www.renyi.hu/conferences/erdos100/slides/bugeaud.pdf#page=18)，这些向量落在有限个真有理子空间内。任取含无界子列的一个，除以 $2c_0H$ 取极限，迫使 w 也在其中，矛盾。

若 (3) 成立，调 $\eta$ 的符号使 $N\eta=1/c$。由 (2)，$Z/\eta$ 在三个嵌入的首项是 $2H\sqrt{|c|}$ 乘三个符号，后两者相同。若实处与非实处异号，取
$$
                    D=Z/\eta-\operatorname{Tr}(Z/\eta).
$$
D 在实处绝对值 $\asymp_\delta H$，在非实两处均为 $O_\delta(H^{-1/2-4\epsilon})$。所以 $0<|ND|\ll_\delta H^{-8\epsilon}$，与 D 有固定分母矛盾。若三个符号相同，则 $Z/\eta$ 的后两个基坐标都趋零，也因分母固定而最终严格为零。尚须处理 $Z=t\eta$，其中 $t\in\mathbb Q$ 分母有界。

## 3. 共线首项下的两个三次式

在上述余支，置
$$
  q=t^2/c-4x,\qquad \Gamma^2=\delta(q+4\theta),\qquad
                         (N\Gamma)^2=c(q^3+128).
$$
两坐标 $q,N\Gamma$ 都是有界分母的有理数。因三次多项式可分，由 [Siegel 定理，Silverman 第 IX 章 §3](https://www.pdmi.ras.ru/~lowdimma/BSD/Silverman-Arithmetic_of_EC.pdf#page=290) 只有有限多种取值。故 $\Gamma$ 也只取有限多值。以下固定一种。写
$$
  \kappa=\Gamma/\eta,\quad \kappa^2=c(q+4\theta),\qquad
  A=\eta(t+\kappa)/2,\quad B=(t-\kappa)/(2c\eta).
$$
从而
$$
              8c^2 y^2=cN(t+\kappa)+N(t-\kappa).                   \tag{4}
$$
为了不漏三次式退化，写 $\kappa=a+b\theta+d\theta^2$，则 $b^2+2ad=0,\ ab+d^2=2c$，必有 $d\ne0$。以 $u=b/d,\ h=-d/2$ 重写为
$$
     \kappa=h(u^2-2u\theta-2\theta^2),\quad
     c=h^2(2-u^3),\qquad cq=h^2(u^4+16u).
$$
设 $w=t/h$。记
$$
  a_1=3u^2,\qquad a_2=3u(u^3-8),\qquad a_3=u^6-40u^3-32,\qquad
  f_\pm(w)=w^3\pm a_1 w^2+a_2 w\pm a_3 .
$$
则 $N(t\pm\kappa)=h^3 f_\pm(w)$，由三次范数直接展开。

**当 $c\ne-1$ 时，$c f_++f_-$ 必可分。** 否则这个有理三次式有有理重根 w。消去 c，得
$$
   a_1 w^4+(3a_3-a_1a_2)w^2+a_2a_3=0.
$$
当 $u=0$，原式为 $(1+c)w^3+32(1-c)$，重根要求 $c=1$，与 $c=2h^2$ 矛盾。其余情形，上式视为关于 $w^2$ 的二次式，其判别式为
$$
 (3a_3-a_1a_2)^2-4a_1a_2a_3
          =48^2(u^3-2)^2(u^3+1).
$$
因此 $u^3+1$ 是有理平方。[椭圆曲线 36.a4](https://www.lmfdb.org/EllipticCurve/Q/36/a/4) 的有理点群秩零、挠群阶六，已由无穷点及 $(-1,0),(0,\pm1),(2,\pm3)$ 穷尽。对 $u=-1$，上式为 $3(w^2-9)^2=0$，代入 $w=\pm3$ 都要求 $c<0$，与 $c=3h^2$ 矛盾。对 $u=2$，上式为 $12w^2(w^2-72)=0$，唯一有理可能 $w=0$ 要求 $c=1$，与 $c=-6h^2$ 矛盾。至此证明可分。由 (4) 及同一 Siegel 定理，t 有界分母时只有有限多点。

## 4. 降成二次的唯一分支

若 $c=-1$，置 $v=-1/h$，则 $v^2=u^3-2$。注意 (4) 的右端是 $N(t-\kappa)-N(t+\kappa)=-2(3u^2ht^2+a_3h^3)$，故得
$$
 4y^2=3u^2 t^2/v+(u^6-40u^3-32)/v^3,\qquad
 t^2=-4x+(u^4+16u)/v^2.
$$
合并后是
$$
                     3u^2 x=u^3+4-v y^2 .                         \tag{5}
$$
这正是 [XIV 初案中的退化 Pell 尝试](../phase_14/Independent_Blind_Approach.md)。在这里它由任意 $\delta$ 的共线余支推出。写 $u=m/k^2,\ v=n/k^3$，其中 $k>0,\ (m,k)=1$，这种分母形式逐素比较 $v^2=u^3-2$ 即得。把 (5) 乘 $k^6$，若 $k>1$，在 k 的任一素因子处将有 $m^3\equiv0$，矛盾。

故 $u,v$ 都是整数。方程 $v^2+2=u^3$ 先给 v 奇，再于 $\mathbb Z[\sqrt{-2}]$ 分解。该环按范数 Euclid，因为两个坐标各取最近整数后范数误差至多 $3/4$。两个共轭因子互素，公因子只能在 2 上而 u 为奇数。单位 $\pm1$ 均为立方，故 $v+\sqrt{-2}=(a+b\sqrt{-2})^3$。比较得 $b(3a^2-2b^2)=1$，只有 $b=1,\ a=\pm1$。于是 $u=3,\ v=\pm5$。当 $v=5$，(5) 模三要求 $1-2y^2\equiv0$，不可能。当 $v=-5$，(5) 给 $x\ge31/27>1$，但 $t^2=-4x+129/25$ 要求 $x<2$，与整数性冲突。二次分支无整点，(1) 证毕。

**不足。** (1) 表明即使把单位自由度全部放开，固定比例的近消去也不能使范数恒等式产生所求序列。逼近条件涉及三个嵌入，不能仅由两个范数很接近推断，尤其没有证明任意大解都在某个被排除的集合里。没有把有限多固定比例外推到随解改变的非单位部分。
