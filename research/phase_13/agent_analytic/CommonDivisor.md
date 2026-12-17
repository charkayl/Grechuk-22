# 公因子较大时的有符号抵消

这一节固定 $F=x^3+y^2z+z^2=2$，即 $w^2+4x^3-y^4=8$。不改变整数水平，不把两端的绝对值质量当作真解数。考虑 [X.68](../../phase_10_continuation/proofs/Extended_Arcs.md) 先合并同一分母的全部既约分子并积完整弧后，最短变量 $y$ 的非零对偶频率。

设 $0<\delta<1$ 固定，
$$
 Q=T^{3+\delta},\qquad Y=T^3,\quad H=Q/Y=T^\delta,\quad
 D=H^{1-\sigma},\quad R=Q/D=YH^\sigma,\qquad 0<\sigma<1.
$$
使用 [FourierMoments](FourierMoments.md) 的实支集与非负光滑权 $W$，令
$$
 I(t,\xi)=\int W(X,V,Z)e(tF(X,V,Z)-\xi V)\,dX\,dV\,dZ,\qquad
 \Phi_T(s,\xi)=\int_{-1/s}^{1/s} e(-2t/T^{12})I(t,\xi)\,dt .
$$
因 $F_X$ 在支集上离零，$I$ 在 $(t,\xi)$ 上为 Schwartz 函数。定义有符号部分
$$
 \mathcal E_D=T\sum_{q\le Q}\frac1q
    \sum_{\substack{h\ne0\\(q,h)\ge D}}G(q,h)
                 \Phi_T(q/Q,hY/q).                                   \tag{C1}
$$
同时记 $\mathcal A_D$ 为只将式中每一对 $(q,h)$ 的乘积 $G\Phi_T$ 换成绝对值的量。

**命题。** 在原始整弧上，
$$
 |\mathcal E_D|\ll_{\epsilon,W,\delta,\sigma}
     T Q^\epsilon\,\frac{H^\sigma}{D^{1/3}}
   =T Q^\epsilon H^{(4\sigma-1)/3},\qquad
 \mathcal A_D\gg_{W,\delta,\sigma}\frac{T H^\sigma}{(\log Q)^2}.        \tag{C2}
$$
尤其 $0<\sigma<1/4$ 时，有符号和为 $O(T^{1-c})$，某 $c>0$，而相应绝对质量远大于 $T$。上界也适用于对 $q$ 再加任一子区间截断。将指标 $(q,h)\ge D$ 换成 $w((q,h)/D)$，其中 $w$ 固定光滑，在 $[0,1]$ 为零、在 $[2,\infty)$ 为 1，并把弧半宽乘固定光滑 $\rho(q/Q)$，其中 $\rho=1$ 于 $[0,1/2]$，$\rho=0$ 于 $[1,\infty)$，两函数均在 $[0,1]$ 取值，则有
$$
 |\mathcal E_D^{\,\mathrm{sm}}|\ll T Q^\epsilon
         \frac{H^\sigma}{D^{1/2}}=TQ^\epsilon H^{(3\sigma-1)/2}.        \tag{C3}
$$
此处亦有相同量级的绝对下界，从 $q\le Q/2$ 的固定内层取即可。光滑命题的非平凡范围为 $0<\sigma<1/3$，它同时改变公因子切口与分母上端弧宽，不是原始硬截条件下的指数。

## 1. 约分后相位完全相同

写 $d=(q,h),\ q=dr,\ h=dk,\ (r,k)=1$。这时 $hY/q=kY/r$，固定 $r,k$ 后短频方向的相位不再依赖 $d$。

必要的局部零值为
$$
 G(p^\nu,h)=0\qquad(p>3,\ \nu\ge2,\ p\mid h).
$$
由 [X.67](../../phase_10_continuation/proofs/First_Harmonic.md) 的配方和，在单位分子 $a$ 的模 $p$ 类内先对高位求和，强制 $y^4+8\equiv0\bmod p^{\nu-1}$。再将 $y$ 平移 $p^{\nu-1}$，$h-4ay^3$ 是单位，故为零。对 $p=3,\ \nu\ge3,\ 3\mid h$ 也为零，因分块按 $a\bmod9$，先强制 $y^4+8\equiv0\bmod3^{\nu-2}$，同一平移仍适用。$p=2,\ \nu\ge5$ 全零，理由同 X.67。

因此将 $d=e n$，其中 $e$ 只含素因子 2 和 3，凡有贡献必有
$$
 e\mid 2^4 3^2,\qquad (n,6r)=1 .
$$
即使 $e$ 与 $r$ 不互素，CRT 也给
$$
 G(e n r,e n k)=G(er,ek)\,G(n,0).
$$
这里前一个因子中的 $n$ 与 CRT 逆元相消，后一个因子的加性频率模 $n$ 为零。设 $A_n=G(n,0)/n$ 为 [X.65](../../phase_10_continuation/proofs/Singular_Series.md) 的既约分母系数，则 (C1) 精确化为
$$
 T\sum_{e\mid144}\frac1e\sum_{r\le R}\frac1r
 \sum_{\substack{k\ne0\\(r,k)=1}} G(er,ek)
  \sum_{\substack{D/e\le n\le Q/(er)\\(n,6r)=1}}
    A_n\Phi_T(enr/Q,kY/r).                                         \tag{C4}
$$
改变分子或积分区间使其随 $a$ 的同余类变化时，以上化简不一定成立。

## 2. 去掉 $6r$ 上方的素因子仍有一致尾界

记 $g_r(n)=nA_n\mathbf1_{(n,6r)=1}$。用 X.65 的两条固定射线类特征系数 $c_K,c_L$，仍可写
$$
 g_r=c_K*c_L*h_r.
$$
在 $p\nmid6r$ 处 $h_r$ 的局部多项式是原式 $(1+a_p Z)\det(1-Z\rho_p)$，一次项消失。这里 $\rho_p$ 为 X.65 两个诱导表示的直和在 Frobenius 上的取值。在 $p\mid r,\ p>3$ 处只保留 $\det(1-Z\rho_p)$，在 2、3 处置为 1。因次数与系数一致有界，对任何固定 $\alpha>1/2$ 有
$$
 \sum_m |h_r(m)|m^{-\alpha}
  \ll_\alpha\prod_{p\mid r}(1+C p^{-\alpha})\ll_{\alpha,\epsilon} r^\epsilon .
$$
这种直接替换避免了在小素数处形式倒置一次 Euler 因子可能遇到的收敛问题。由 X.65 的双曲线拆分得 $\sum_{n\le U}g_r(n)\ll_\epsilon r^\epsilon U^{5/6}$。进一步把固定的两个 Hecke 函数分开作均方，[硬截断短证](HardTail.md) 将 $U^{5/6}$ 改进为 $U^{2/3+\epsilon}$。部分求和即给
$$
 \sum_{L\le n\le U,\ (n,6r)=1} A_n
    \ll_\epsilon r^\epsilon L^{-1/3+\epsilon},\qquad U\ge L\ge1.             \tag{C5}
$$

紧支光滑版本设 $B$ 支于 $[1/2,2]$。则
$$
 \sum_{(n,6r)=1} A_n B(n/L)
   \ll_{\epsilon,B} r^\epsilon L^{-1/2+\epsilon},\quad L\ge1,        \tag{C6}
$$
常数只需 $B$ 的有限个导数界。为明确此处不是直接套用一个改变弧宽的结论，说明 [X.69 的双 Poisson 论证](../../phase_10_continuation/certificates/recheck/Singular_Series_Recheck.md) 如何用于它。对 $c_K*c_L$ 的和先在两个理想范数取光滑二进分块 $M_1,M_2$，$M_1 M_2\asymp L/m$。在二次域的平面格与四次域的双复平面格，按各自的固定射线模数分剩余类。四次域按 $\log(|z|/|w|)$ 对固定单位作用取光滑紧支分割，单位轨道上平移和恒为 1，补以常数重数，保证两个复半径都离开零。分别缩放 $M_i^{1/[J_i:\mathbb Q]}$ 后，被积函数的各阶导数统一有界。两个剩余类权和都为零，故 Poisson 后任一块的零对偶向量均消失。其余由分部积分界得
$$
 O_{B,A}\big(M_1 M_2(1+M_1^{1/2})^{-A}
                            (1+M_2^{1/4})^{-A}\big)
$$
的未除范数分块界，任给固定 $A$。对 $B(x)/x$ 作同一估计并补 $1/L$，同 $h_r(m)$ 卷积，用 $\alpha=1/2+\epsilon$ 的绝对和界即得 (C6)，二进对数可通过先取更小 $\epsilon$ 吸收。这里所有模数依赖只在 $h_r$，各理想格的模数固定。

## 3. 有符号上界

对 $0<s\le1$，$\Phi_T(s,\xi)$ 的大小与关于 $s$ 的总变差都为 $O_{A,W}((1+|\xi|)^{-A})$。这是积分上端微分与 $I$ 的联合快速衰减直接给出的。故 (C4) 内和用 (C5) 及部分求和得
$$
 \ll_{\epsilon,A} Q^\epsilon D^{-1/3}(1+|k|Y/r)^{-A}.
$$
光滑版本把 $s^{-1}$ 换成 $\rho(s)/s$，乘 $w(en/D)$，按 $n$ 光滑二进分块。缩放后各固定阶导数都受同一快速衰减控制，用 (C6) 后几何求和给 $D^{-1/2}$ 替代 $D^{-1/3}$，另付 $Q^\epsilon$。

对余下的 $G(er,ek)$，只需一致的粗平均 $\sum_{r\le X}|G(er,ek)|\ll_\epsilon X^{1+\epsilon}$。它直接由 [X.67](../../phase_10_continuation/proofs/First_Harmonic.md) 的高次素幂分解与单素数层统一常数界给出，$e\mid144$ 始终有界。更明确地，若 $m$ 取 $er$ 中所有指数至少二的完整素幂与 2、3 完整幂，则 $|G(er,ek)|\le C^{\omega(er)}m^{1/6}$，这个上界与 $k$ 无关，按 $m$ 的 Euler 绝对和即得所需平均。又
$\sum_{k\ne0}(1+|k|Y/r)^{-A}\ll_A r/Y$ 对 $A>1$ 成立。因此 (C4) 的外层代价为 $O_\epsilon(TQ^\epsilon R/Y)$，得到 (C2) 的上界及 (C3)。

## 4. 为什么该子族本来就有很大的绝对质量

取 $(1/4,1/2)$ 内一个固定闭子区间 $J$，使 $|\Phi_T(s,\xi)|\gg1$ 对 $s\in J,\ |\xi|\le c$ 成立。这样的区间存在，因为极限 $\Phi_\infty(s,0)$ 作为 $1/s$ 的整函数在 0 处导数为 $2\int W>0$。两种弧宽在这里相同。

让 $d$ 取 $[2D,3D]$ 内一个固定正相对长度子段上的 $1\bmod3$ 素数。取 $r$ 落在固定正相对长度的 $R$ 量级子段，使每对都有 $dr/Q\in J$。令 $1\le k\le c'R/Y$ 使 $kY/r\le c$。用 [XIII.6 的短区间相关证明](../Minor_Arc_Analysis.md) 中小因子取 1 的构造，在该段选 $\gg R/\log R$ 个 $r$，每个为固定多个不同的 $1\bmod3$ 大素数积，且
$$
 \sum_{1\le k\le c' R/Y}|G(r,k)|\gg R/Y.
$$
具体可用 $R/Y=R^{\delta\sigma/(3+\delta\sigma)}$ 作为该证明中的短区间长度幂次，素因子个数固定且足够大，使所有素因子小于短区间长度的四次方根、同时至少为 $R$ 的某个固定正幂。XIII.6 给出的二次均值和点态上界只用这两个幂次条件，选 $r$ 的区间可为任意固定正比例段。可以删掉 $(r,k)>1$ 的项，因为其比例至多各大素因子倒数之和加 $O(1/(R/Y))$，而 $|G|$ 在所选族有固定上界。对每个 $r$ 还可删去 $d\mid r$ 的有限个选择，余下 $\gg D/\log D$ 个 $d$。

现令 $q=dr,\ h=dk$，则 $(q,h)=d$，参数可唯一恢复。分裂素数上 $G(d,0)=a_d=d_d(1+b_d)$ 满足 $|a_d|\ge1$。故
$$
 \mathcal A_D\gg \frac{T}{RD}
          \frac{D}{\log D}\frac{R}{\log R}\frac RY
       \gg \frac{T H^\sigma}{(\log Q)^2}.
$$
绝对下界使用了上述独立的短区间相关结论，**有符号上界不依赖这个下界**。

## 5. 尚存的固定目标障碍

对 $H=T^\delta$，若只把公因子下限降至常数，则 (C5)、(C6) 不再给出小量。尤其 $d=1$ 没有可供平均的 n。上述方法严格消去一批本来足以盖过主项的频率，但没有控制原始分数 $h/q$ 或整个 $d<D$ 部分，也未改变余弧下界的未决状态。
