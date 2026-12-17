# 奇异不可约分支的有理正规化

沿用 [满秩模型](Full_Rank_Norm.md) 的 (1)(2)，以下 $z_0$ 是三次域元素，与原方程坐标 z 无关。设平面三次曲线 H 几何不可约且奇异。

## 1. 奇点给出的约束

奇点唯一，因两个重数至少二的点会迫使过它们的直线为分量。故为有理点，用 $a\in K^\times$ 表示，并令 $b=1/(Ma)\in K^\times,\ z_0=a/b$，乘除均按嵌入逐项计算。由 H 值和三个一阶导数为零有
$$
      Ma=b^{-1},\quad M^{\mathsf t} b=a^{-1},\quad D=-1/N(ab) .
$$
所以
$$
 \operatorname{Tr}z_0=(\operatorname{Tr}a)^2,\quad
 \operatorname{Tr}(1/z_0)=(\operatorname{Tr}b)^2,\quad
 (2-r^3)N(ab)=108/(d')^2.                                      \tag{3}
$$
当 a,b 有理线性无关时，前两个迹条件足够唯一确定斜对称部分 S，使前两个向量等式成立。确实 $Sa=b^{-1}-\mathbf1\operatorname{Tr}a,\ Sb=\mathbf1\operatorname{Tr}b-a^{-1}$，两条自配对由迹条件保证为零，交配对之和为 $3-3=0$。扩成一组基即有唯一斜对称双线性型，由迹配对识别为 S。仍须检查 M 可逆及接触条件。

## 2. 排除比例情形

若 b 为 a 的有理倍数，则 $Ma=M^{\mathsf t}a$，故 $Sa=0,\ a$ 的三个分量相等，$c_i=c\in\sqrt{-3}\mathbb Q^\times,\ D=-27$。这时 $2-r^3=(54/d')^2$，故 $r\ne0$。写
$$
 q=A+B\theta+C\theta^2,\qquad p=3A+e B\theta-e C\theta^2,\qquad e\in\mathbb Q^\times .
$$
这是因为 S 在两个非平凡循环特征方向上的特征值为 $\pm c\sqrt{-3}$。展开得
$$
 H=2(e^3-27)B^3-4(e^3+27)C^3+18(e^2+9)ABC,
$$
$$
 \mathcal C:\ 3r^2 A^2+2A((3+e)B+r(3-e)C)+2e(r B^2-2 C^2)=0 .
$$
由不可约性 $e\ne\pm3$。奇点不在 $\mathcal C$ 上。H 的正规化为
$$
 A=a_0s^3+b_0t^3,\quad B=s^2t,\quad C=st^2,\quad
 a_0=\frac{27-e^3}{9(e^2+9)},\quad b_0=\frac{2(27+e^3)}{9(e^2+9)} .
$$
参数无基点，且由 B/C 可逆。光滑交点处两种限制的零阶均为局部交数，故 $\mathcal C$ 拉回的六次式全偶。除以 $3r^2$，令 $p_0=(3+e)/(3r^2), q_0=(3-e)/(3r)$，由两端各两项系数比较，必有
$$
 A^2+2Ast(p_0s+q_0t)+\frac{2e}{3r^2}s^2t^2(rs^2-2t^2)
 =(a_0s^3+p_0s^2t+\epsilon q_0st^2+\epsilon b_0t^3)^2
$$
其中 $\epsilon=\pm1$。正号时 $s^3t^3$ 项迫 $p_0 q_0=0$。负号时 $s^2t^4$ 项迫 $q_0^2-4b_0 p_0=-4e/(3r^2)$，即 $b_0=(3+e)/12$。消去 $e+3$ 得 $5e^2-24e+45=0$，判别式为负。故比例情形不可能。

## 3. 奇点落在二次曲线上，排除 $x=1$

设唯一奇点 a 在 $\mathcal C$。H 在两端非零，故 $J(a)\ne0$，缩放至 $J(a)=1$。此时令 $x=x(a)$，则 $u(a)+v(a)=0,\ 2-x^3=u(a)^2\ne0$ 且
$$
 z_0=\frac{(r-\theta)(x-\theta)}{3\theta^2},\qquad
 \operatorname{Tr}(1/z_0)=
 \frac{18(rx(x+r)+2)}{(r^3-2)(x^3-2)} .
$$
这由 $\operatorname{Tr}(3\theta^2/(r-\theta))=18r/(r^3-2)$ 做差得出，有理恒等式也适用于 $x=r$。由 (3)，
$$
                  2(rx(x+r)+2)(2-r^3)\in\mathbb Q^2.                  \tag{4}
$$

**若 $x=1$ 则 (4) 无解。** 写 $r=i/j,\ (i,j)=1,\ j>0$，则
$$
 A=i^2+ij+2j^2,\quad B=2j^3-i^3,\qquad 2ABj\text{ 是非零平方}.
$$
$A>0$，所以 $B>0$。若 $3\nmid j$，则 $r\equiv0,1\pmod3$ 时 (4) 左边为 2 模 3，$r\equiv-1\pmod3$ 时 $2-r^3\equiv3\pmod9$，另一因子为单位，均不可能。故 $3\mid j$。

A、B 都与 j 互素，又 $B\equiv ij^2\bmod A$，故 $\gcd(A,B)\mid2$。三者各为平方或二倍平方。因 $A\equiv i^2\equiv1\pmod3$，A 是平方。

* 若 j 为平方，则 B 为二倍平方。于是 i 偶、j 奇。A 为偶平方迫 $i\equiv2\pmod4$。此时 $B/2=j^3-4(i/2)^3\equiv5\pmod8$，矛盾。
* 若 $j=2\ell^2$，则 i 奇，$B=h^2=16\ell^6-i^3$ 为奇平方。两个非零奇数 $4\ell^3+h,4\ell^3-h$ 的积为 $i^3$，公因子又整除 $8\ell^3$，故互素。它们各为带符号整数立方，和为 $(2\ell)^3$，违反费马三次定理。

此结论同时处理 $u(a)=\pm1$。它没有要求其他接触点简单，也没有假设奇点处有有理的覆盖提升。它不排除别的有理 x，亦不排除整种子在另一点。

## 4. 任意奇点的二元接触检验

置 $q=aX,\ G=\operatorname{diag}(b)M\operatorname{diag}(a)$，G 的行和、列和均为 1。故
$$
 X=A+B\theta+C\theta^2,\quad GX=A+B'\theta+C'\theta^2 ,
$$
其中 $(B',C')$ 是 $(B,C)$ 的有理可逆线性变换。由 $p=b^{-1}GX$ 和 (3)，H 可写成
$$
 N(GX)-N(X)=6(R-AT),\quad
 T=B'C'-BC,\qquad 3R=B'^3-B^3+2(C'^3-C^3).
$$
不可约性保证 $T\ne0$ 且二元型 $T,R$ 无公因子。因此令 $[A:B:C]=[R(s,t):sT(s,t):tT(s,t)]$ 即正规化。把 $\mathcal C$ 写为
$$
 E=\operatorname{Tr}\big(z_0 X(GX)/(r-\theta)\big)=E_0 A^2+2A L+F .
$$
L 一次、F 二次。还恒有 $\operatorname{Tr}(z_0 X(GX))=(\operatorname{Tr}(aX))^2$。

**奇点在外。** 若 $E_0\ne0$，则偶交迫使 T 可分，即奇点为普通结点。设在分裂域中作二元线性换元，使 $T=kst$，写
$$
 U=R+(L/E_0)T=c_3s^3+c_2s^2t+c_1st^2+c_0t^3 .
$$
偶交的充要条件是
$$
           F/E_0-(L/E_0)^2=-4(c_3s+c_2t)(c_1s+c_0t)/k^2 .         \tag{5}
$$
特别地，左边二次型的两根和 T 的两根有相同的分裂域，允许均有理。

证明。置 $F_*=F/E_0-(L/E_0)^2$，光滑性给出它非零可分。所需六次式全偶等价于在代数闭包中 $U^2+F_*T^2=V^2$。T 与 U 互素，故 T 的每个根只能分给 $U+V,U-V$ 之一，并至少二倍计入。若 T 为重根，则一个非零三次式会有四重根，不可能。可分时，两根必须分别分给两个三次式，每式除去重根后恰有一次因子。因此调换 V 的符号后这两式分别是 $2s^2(c_3s+c_2t)$ 和 $2t^2(c_1s+c_0t)$。相乘给 (5)，反向取半差亦成立。两根对应由各自所属的三次因子唯一确定，Galois 群可以交换两因子，故分裂域相同。这里没有把 V 当作有理三次式。

**奇点在内。** 若 $E_0=0$，则 L 非零，且偶交等价于四次式 $2LR+FT$ 在代数闭包中为平方。事实上拉回是 $T(2LR+FT)$。除 T 的根外，全偶是必要条件。公共根只可能为 L 的唯一根。四次式非零，总次数偶，所以该根如出现也必偶重。反向时所有光滑交点偶重，奇点处交数由总数六也必偶。此处并未要求结点的两支各自偶交。
