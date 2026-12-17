# 远分母上的素数加性相位，含分歧样本

## 1. 主结论

设 $X=T^4,\ Y=T^3,\ Z=T^6,\ D=y^4-4x^3+8,\ d=\sqrt D/Z$。固定任意光滑紧支权 $V(u,v)$ 支于 $v^4-4u^3>0$，允许非负权。取 $W\in C_c^\infty((1,2))$，不要求均值零。记
$\lambda_n(D)=\sum_{b^2q=n}a_q(D)$，其中 $a_q$ 为 [原 z 格的合并系数](Analytic_Review.md) (1)。令 $e(t)=e^{2\pi i t}$。固定 $0<\rho<3/2$，
$$
 T^{9+\rho}\le Q\le T^{12-\rho},\qquad L=Z^2/Q,\qquad
                  p\le T^{\rho/3},\quad p\equiv11\bmod12
$$
且 p 是素数。对一切 $1\le b<p$ 和任意固定 $A>0$，一致有
$$
 \boxed{\displaystyle
 \sum_{x,y} V(x/X,y/Y)\sum_{n\ge1}\lambda_n(D) W(n/Q)
                         \cos(2\pi b n/p)=O_{A,\rho,V,W}(T^{-A}).}  \tag{1}
$$
没有假设 GRH，未剔除 $p\mid D$，也不需要先知道真点数。本页处理偶相位。模 p 的任意有界偶函数减去其全模平均也满足同一估计，损失的至多 p 个频率可吸收。特别 n 为 p 的倍数时的加权和是全和的 $1/p$ 加任意负幂误差。

## 2. 自对偶的局部规则

正判别式的 $\lambda$ 延拓到整数如 [Analytic_Review §3.2](Analytic_Review.md) (3)。也对负判别式 $\Delta=d_0 m^2$ 定义
$$
 \lambda_j(\Delta)=\sum_{\substack{a c\mid m\\ ac^2\mid j}}
  \mu(a)\chi_{d_0}(a)c\,\chi_{d_0}(j/(ac^2)).
                                                                  \tag{2}
$$
$d_0$ 为基本判别式，$\chi$ 为 Kronecker 特征。负判别式只需这个定义，不用其函数方程。各项周期 $|d_0|ac^2$ 整除 $|\Delta|$，故关于 j 周期为 $|\Delta|$ 的因子。正判别式给偶函数，负判别式给奇函数，后者的零项恒为零。关于正 D，对于非零 j，$\lambda_j(D)$ 只读 $D\bmod4|j|$，由模根数公式即得。并有 $|\lambda_j(D)|\ll_\epsilon |j|^{1/2+\epsilon}$，由该处 $a_q$ 界及除数界得到。

记 $\chi(t)=(t/p)$。下列三个式子只涉及已有的乘性和周期。

- $p\nmid D$ 时，$\lambda_{pm}(D)=\chi(D)\lambda_m(D)$，因 p 不整除 (2) 的缩放因子。
- 若 $D=pD_1,\ p\nmid D_1$，则 $-D_1$ 是负判别式，且
$\lambda_m(D)=\chi(m)\lambda_m(-D_1)$。的确，D 的基本部分是 $-p$ 乘 $-D_1$ 的基本部分，导子互素。$\chi_{-p}=\chi$ 由二次互反律，(2) 的 $\chi(a)\chi(m/(ac^2))$ 合成 $\chi(m)$。
- 若 $D=p^2D_2$，则
$$
 \lambda_m(D)=\mathbf1_{p\nmid m}\lambda_m(D_2)
                +p\mathbf1_{p^2\mid m}\lambda_{m/p^2}(D_2).         \tag{3}
$$
由 [Analytic_Review (4)](Analytic_Review.md) 除 $1+u$ 后，p 处局部级数满足
$\sum_{a\ge0}\lambda_{p^a}(D)u^a=1+pu^2\sum_{a\ge0}\lambda_{p^a}(D_2)u^a$。
故 (3) 对非零 m 成立，零项用 $\sqrt D\,\mathbf1_\square(D)$ 验证。右侧末项仅在 $p^2\mid m$ 时求值。

## 3. 对偶频率的逐层消去

令
$$
 F_j(D)=\mathbf1_{p\mid j+bD}\lambda_{(j+bD)/p}(D),\qquad
 C_j(D)=F_j(D)+F_{-j}(D)\quad(j\ge1)
$$
未整除时按零处理。则
$$
 F_0(D)=0,\quad C_j(D)\text{ 只依赖 }D\bmod4pj,\quad
 |C_j(D)|\ll_\epsilon j^{1/2+\epsilon}.                             \tag{4}
$$
更重要的是，对每个 j，固定 $D\bmod 4j_{(p)}$ 后，$C_j$ 在 D 的 p 部分均匀平均为零，$j_{(p)}=j/p^{v_p(j)}$。

**证明。** 若 $p\nmid j$，则只会出现 $p\nmid D$，由周期及第一条规则
$$
 C_j(D)=\lambda_j(D)\chi(D)
           (\mathbf1_{D\equiv -j/b\bmod p}+\mathbf1_{D\equiv j/b\bmod p}).
$$
两类特征相反，得结论。

若 $j=pr,\ p\nmid r$，则只看 $D=pD_1$。在 $p\nmid D_1$ 时，
$$
 F_{pr}(D)=\chi(r+bD_1)\lambda_r(-D_1)
          =\chi(r+bD_1)\chi(r)\lambda_r(D)
$$
由负判别式周期得出。当 $p\mid D_1$，(3) 给 $F_{pr}=\lambda_r(D_2)=\lambda_r(D)$，故上式末项仍有效。对负 r 也一样。固定非 p 部分后，$\lambda_r(D)$ 固定，$D_1\bmod p$ 均匀，分别平均为零。

若 $p^2\mid j$，则 $p\parallel D$ 时两项分别为
$\chi(bD_1)\lambda_{\pm j/p}(-D_1)$，因负判别式的奇性恰相消。在 $p^2\mid D$ 时 (3) 直接给
$$
                 C_j(D)=p\, C_{j/p^2}(D/p^2).
$$
这是递降式，保持周期界、均值零及大小界。$F_0$ 在 $p\nmid D$ 时为零，在 $p\parallel D$ 时用负判别式零项为零，在 $p^2\mid D$ 时同样递降，故恒零。证毕。

对于原多项式 D，模 p 的每个值有 p 个 $(x,y)$ 原像，因为 $p\equiv2\bmod3$。在 $D\equiv0\bmod p$ 上梯度 $(-12x^2,4y^3)$ 不可能全零。因此给定每一位 D 的提升，恰有 p 种坐标提升。第一种情形只用模 p 均匀，后两种只用零类上的均匀提升。结合 CRT，对所有 $j\ge1$
$$
              \sum_{x,y\bmod 4pj} C_j(y^4-4x^3+8)=0 .             \tag{5}
$$
模类上取其正判别式代表定义 $C_j$，与代表无关。没有假定在 $D\equiv8\bmod p$ 上均匀提升。

## 4. 跨分母估计

偶延拓 W，记 $g=\widehat W$。对每个支集内 D，使用自对偶式于 $W(t\sqrt D/Q)e(bt\sqrt D/p)$，得
$$
 \begin{aligned}
 2\sum_{n\ge1}\lambda_n(D) W(n/Q)\cos(2\pi bn/p)
 &=\frac Q{\sqrt D}\sum_{m\in\mathbb Z}\lambda_m(D)
                         g\big(Q(m-bD/p)/D\big)\\
 &=\frac Q{Zd}\sum_{j\ge1}C_j(D)g\big(j/(pLd^2)\big).
 \end{aligned}                                                      \tag{6}
$$
负频率的变号已由 g 的偶性处理，中心项 (4) 消失。

由 (4) 和 g 的急降，可舍去 $j>pLT^{\rho/6}$ 至任意负幂，含 $Q/Z$ 及全部格点数的多项式成本。其余各 j 的模数
$$
                 4pj\le4p^2LT^{\rho/6}\le4Y T^{-\rho/6}.
$$
对 x、y 按该模数 Poisson。归一化后的实权 $V(u,v)d^{-1}g(j/(pLd^2))$ 各阶导数一致有界。零频由 (5) 为零。非零频至少有一坐标的绝对值 $\gg T^{\rho/6}$，任取光滑衰减阶数，吸收 (4) 的大小、模数、频率和 j 个数即得 (1)。

## 5. 适用性和缺口

1. $n$ 是 Zagier 系数下标，展开时 $n=c^2 q$。此时相位为 $\cos(2\pi b c^2q/p)$，原格合并分子的分母为 q。本结果不声称原先 $q\asymp T^4,\ q\equiv7\bmod12$ 的素数弧片得到相同估计。
2. 可取非负 V、W，且前者在任意内部小矩形支撑。这里的抵消来自完整 D 的整数同余、$\chi(-1)=-1$、立方在模 p 上置换以及零类光滑提升。若在 $(x,y)$ 上任意删点补权，(5) 不够用，第四节的长周期求和没有这种稳定性。
3. 对 [Long_Bands](Long_Bands.md) 的有符号 $\phi$，把 n 限制到任意成对剩余类，只是把未知均值按全模比例分配。若没有真点，非平凡偶相位仍可满足 (1)。因而此处无开放问题的下界。
