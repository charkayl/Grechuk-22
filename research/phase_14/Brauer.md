# 非立方常数族的 Brauer 群与有限 étale 覆盖

**定理。** 任给 $k\in\mathbb Q^\times\setminus\mathbb Q^{\times 3}$，令
$$
 U_k:\ x^3+y^2z+z^2=k,\qquad V_k:\ X^3+Y^2Z+Z^2T=kT^3 .
$$
则 $\operatorname{Br}(\mathbb Q)\to\operatorname{Br}(U_k)$ 是同构，几何 étale 基本群平凡。特别对 $k=2$，任意整局部元组连同任意实点均通过 Brauer–Manin 和有限 étale 下降合并 Brauer–Manin 的检验。这里 Br 指上同调 Brauer 群。证明不使用 VI.7 或局部密度的迹公式。

## 几何项

偏导直接给出 $V_k$ 光滑。无穷截面 $D$ 是几何不可约的尖点三次，删掉尖点 $P=[0:0:1:0]$ 后是仿射直线，取 $Z=1$ 后参数为 $X=-t^2,Y=t^3$ 并要补入 Z=0 的点，因此使用倒参数 $1/t$ 包含该点。下文横杠表示代数闭包上的对象。光滑三次曲面几何有理，故 $\operatorname{Br}(\bar V_k)=0$。删去余维二的 P 不改变此群。再删去光滑除子 $\bar D-P$，可能的留数在 $H^1_{\rm et}(\mathbb A^1,\mathbb Q/\mathbb Z)=0$，得 $\operatorname{Br}(\bar U_k)=0$。仅在去尖点后使用光滑除子纯性。

几何单位都是常数，因为有理函数的主除子若支在 D 上即为 D 的倍数，与超平面相交给倍数零。令 $M=\operatorname{Pic}(\bar U_k)=\operatorname{Pic}(\bar V_k)/\mathbf Z[D]$，它无扭，因 D 与直线交数为 1。由 Hochschild–Serre 只需证 $H^1(\mathbb Q,M)=0$。Picard 群由几何直线类生成（六点吹起模型的例外线和两点连线即足够）。令 G 为在 27 条线上作用的有限 Galois 像。核在 M 上平凡，向无扭格的连续同态为零，故可改算 $H^1(G,M)$。

## 两个可实现的几何对称

设 $\zeta$ 是本原三次单位根。下列两个对称对 M 的作用都可由 G 实现
$$
 \sigma:(x,y,z)\mapsto(\zeta x,y,z),\qquad
 \tau:(x,y,z)\mapsto(x,-y,z).
$$
先取三条线 $x^3=k,z=0$，再对 $h=1\pm1/\sqrt3$，令
$$
 C_h=(2h-1)(h^2+2h-1)=5\pm26/(3\sqrt3),\quad
 a^{12}=C_h/k,\quad
 y=ax+h/a^3,\quad z=-x/a^2+(2h-1)/a^6 .
$$
代回后，三次、二次项为零，一次项乘 $a^8$ 为 $3h^2-6h+2$，常数项为 $C_h/a^{12}$。所得 27 条线两两不同，故已全。特别 $\sigma$ 将 a 换为 $\zeta^{-1}a$，$\tau$ 将 a 换为 $-a$。

在 $K=\mathbb Q(\zeta_{12})$ 上取两个 a 和 $\sqrt[3]k$。这是三个 Kummer 根，十二次幂依次为 $C_+/k,C_-/k,k^4$。Kummer 对偶说明给定的三个乘数可同时实现，当且仅当每条关系
$$
 (C_+/k)^i(C_-/k)^j k^{4r}\in K^{\times12}
$$
都使相应乘数积为 1。亦可直接用有限群对偶证明，作用群嵌入 $\mu_{12}^3$，其消灭子正是使 $a_+^i a_-^j (\sqrt[3]k)^r$ 固定的指数，恰等于上述关系。取两次消灭子即得。

两 C 之积为 $-1/27$。在不在 3 上方的素位均为单位，在 3 上方取归一化离散赋值，两者赋值均为 $-3$，因 $v(3)=2$。这里 K 中 2、3 分歧指数均为 2，别处为 1。因而在 3 上方模 2 看关系给 $i+j$ 偶，得到 $\tau$。另取一个有理素数使 $v_p(k)$ 不被 3 整除（非立方保证存在），在其上方模 3 看关系给 $-i-j+r\equiv0\bmod3$，得到 $\sigma$。这一步同时核对了两组十二次根与三次根的相容性。

## 整格上同调

商 $\bar U_k/\langle\sigma\rangle=\mathbb A^2_{y,z}$。有限商的除子推拉满足 $\pi^*\pi_*=\sum_g g$，分歧的重数包含在拉回中。光滑商的类群为零，因而 $1+\sigma+\sigma^2=0$ 作用于 M，进而 $M^{\langle\sigma\rangle}=0$。$\langle\sigma\rangle$ 在 G 中正规，因为共轭只将 $\zeta$ 换为它或其逆。限制与膨胀给单射 $H^1(G,M)\hookrightarrow H^1(\langle\sigma\rangle,M)$，右侧被 3 杀死。

$\tau$ 在 G 中中心化全部 G，因其定义在有理域上。局部化于 3，写 $R=\mathbf Z_{(3)}$。有限群上同调与此平坦局部化可交换。因为 2 可逆，对 $\langle\tau\rangle$ 先取不变量，
$$
 H^1(G,M)\otimes R = H^1(G/\langle\tau\rangle,(M\otimes R)^\tau).
$$
商面为 $B:uv=x^3-k$，其中 $u=-z,v=z+y^2$。它光滑，商映射有限二次。除子推拉的双向复合分别为 2 和 $1+\tau$，故 $(M\otimes R)^\tau=\operatorname{Pic}(\bar B)\otimes R$，同构与 Galois 作用相容。删去 $u=0$ 得 $\mathbb A^1\times\mathbb G_m$，类群为零，单位模常数仅由 u 生成。被删去的三条直线对应 k 的三个立方根，u 在每一条上零阶为一。因此该格为 $R^3/R(1,1,1)$。作用通过 $S_3$，因为三次式不可约且判别式 $-27k^2$ 非平方。作用核有限，仍由无扭性去掉。由 Shapiro，$H^1(S_3,R^3)=H^1(S_2,R)=0$。又
$H^2(S_3,R)=\operatorname{Hom}(S_3,\mathbb Q/R)=0$，因交换化为二阶。因此商格的 $H^1$ 为零。结合被 3 杀死得 $H^1(G,M)=0$。又 $M^G=0$，低阶正合列给 $\operatorname{Br}(\mathbb Q)\to\operatorname{Br}(U_k)$ 也单射。

## 有限下降与实际意义

在复数上配方、缩放后是 $a^2+b^3+c^4=1$。取加权实伸缩 $(r^6a,r^4b,r^3c)$，每条非零轨道恰交固定小球面一次。它把本曲面微分同胚到该球面上多项式辐角为零的纤维，逆用正实函数值的负十二分之一次幂。多项式只有原点为孤立临界点，Milnor 纤维是二维球面的楔和的同伦型，因而单连通。由复数比较及代数闭域扩张下的特征零不变性，几何 étale 基本群平凡。对 k=2 有点 (1,0,1)，故常数类单射，且有限 étale 群概形下的任一扭子都来自基域（几何上是平凡覆盖，下降数据为常数）。扭去该基域类后有全局截面。把任意局部元组沿此截面提升，对提升空间的任意 Brauer 类，拉回即为原面上的常数类，由全局互反配对为零。

这排除了由曲面本身的 Brauer 类或有限 étale 扭子强加额外筛损的可能。它没有证明任何强逼近结论，无法断言某个局部元组可由整点逼近。开子集、带分歧的覆盖、无限群下降和曲线上的 Brauer 群并不在此结论内。

## 依赖与反审

用到光滑三次曲面的 27 条线与吹起模型、除子局部化、[Brauer 群纯性和 Hochschild–Serre](https://www.imo.universite-paris-saclay.fr/~jean-louis.colliot-thelene/BGgroup_book.pdf)、有限群上同调、[Milnor 纤维定理](https://arxiv.org/pdf/1606.09271#page=4) 和 étale 比较定理。可与 [历史直线复核](../phase_13/agent_geo/VI7_Audit.md) 交叉，但全族证明直接列线。见 [独立反审](Audit_Brauer.md)，其中用有限系数比较和格秩另证几何 Brauer 群消失。
