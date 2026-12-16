# 一次保留 y 的二倍回整，分子指数 1/15 的短审

**结论。** 按 [X.127 的输入及坐标](../../phase_10_continuation/proofs/Double_Window.md) 与 [X.130 L3–37 的归约及前提](../../phase_10_continuation/proofs/Double_Curves.md)，对 $y$ 型一次二倍回整点对，有统一的
$$
             \frac{|J|}{\gcd(|J|,|X|)}\gg |J|^{1/15}.
$$
允许两种倍点符号。常数未算出。可据此排除无限多个不同点对的 $J$ 平方自由，不能将渐近结论加强成逐点无例外。

## 1. 阶数估计

只需逐一考察无限贡献的固定归一化曲线。它的完备化是 $\mathbb P^1_{\mathbb Q}$，端点数 $s=1,2$，后一种为两个实二次共轭点。沿 X.130 的记号，$L,X,J$ 的每端极阶依次为 $n,m=4n/3,w$，
$$
 5n/6+\rho/2\le w\le n-\rho,\qquad
 \rho=1\ (s=1),\quad \rho=0\ (s=2).
$$
$\partial$ 取 $d/dt$ 或 $t\,d/dt$。$eJ^2=4X^3+8+cL^4$，本页取 $e=c=1$。令
$$
 F=3L\partial X-4X\partial L,\quad G=(\partial L)/J,\quad
 W=eFJ+48GX .
$$
$G$ 在端点外正则。微分原式得 $e\partial J=6X^2\partial X/J+2cL^3G$，从而有精确恒等式
$$
 W=3eL(J\partial X-X\partial J)
       +18LX^3\partial X/J+(2eJ^2-24X^3)XG .
$$
在一个内点记 $j=\operatorname{ord}J>0$，$r=\operatorname{ord}X\ge\lceil j/2\rceil\ge1$。这里 $L$ 为单位，$\partial$ 是普通局部导数乘单位。当 $r=j$，第一括号的首项相消，阶至少 $2j$。当 $r\ne j$，其阶至少 $j+r-1$。其余两项的阶分别至少 $4r-j-1$ 与 $\min(2j,3r)+r$。逐项代入得到
$$
       \operatorname{ord}W\ge 2j-3(j-r)_+ .
$$

## 2. 双端 $w=n$ 不能省略

$eFJ,\ GX$ 的每端极阶依次为 $3w-5n/3-\rho,\ 7n/3-w-\rho$。$w<n$ 时后者严格较大，故 $W\ne0$。若 $w=n$，只能是双实端型。此时可在端的实局部坐标 $u$ 写
$$
  L\sim l u^{-n},\qquad J\sim j_0 u^{-n},\qquad l j_0\ne0 .
$$
利用 $F=XL\partial\log(X^3/L^4)$，
$$
 \frac{eFJ}{GX}
  = eJ^2\frac{\partial\log(X^3/L^4)}{\partial\log L}
  \ \longrightarrow\ \frac{2e^2}{c}\left(\frac{j_0}{l}\right)^4.
$$
具体地 $4X^3/L^4=-c+e j_0^2l^{-4}u^{2n}+\cdots$，$d\log L/du$ 的首项为 $-n/u$。对 $y$ 型该极限为正，不能与 48 抵消。这个符号判断没有自动覆盖 $c<0$ 的其他纤维。

设 $A$ 为 $J/X$ 的**内部**零除子，$a=\deg A=\sum(j-r)_+$，按几何点计重数。$W$ 在端点以外没有极点，故
$$
  2sw-3a\le \deg(W)_0=\deg(W)_\infty
      \le s(7n/3-w-\rho).
$$
于是 $a\ge s(w-7n/9+\rho/3)\ge sw/15$，最后仅用 $w\ge5n/6$。

## 3. 一次性处理分子、有限位与无穷位

以下取归一化上的有理点 $Q$，原图整坐标，$J(Q)\ne0$。在本节中 $X(Q)=0$ 另列于有限例外。设 $g=J/X$，$E$ 是全部端点的约化和。因 $m>w$，零除子为
$$
                 (g)_0=A+(m-w)E,\qquad
                 \deg g=a+s(m-w).
$$
在 $\mathbb P^1$ 上按次数比较固定有理函数高度，若 $h_0$ 为任一固定有理参数高度，则
$$
 \log|J(Q)|=h(J(Q))=sw\,h_0(Q)+O(1),\qquad
 h(g(Q))=(a+s(m-w))h_0(Q)+O(1).
$$
第一式的第一处等号用到了 $J(Q)$ 是非零整数。由此有界 $|J(Q)|$ 只给有限个 $Q$。当 $|J(Q)|$ 充分大，$Q$ 在实射影线紧空间上必接近某个端点，因为全部极点恰在端点。每一端的 $X,J$ 首项都非零且极阶相同于另一个端的相应极阶，所以
$$
     \log |g(Q)|=-\frac{m-w}{w}\log|J(Q)|+O(1).
$$
对任一非零有理数 $g(Q)=a_0/b_0$ 取既约表示，$b_0>0$。恒有
$\log |a_0|=h(g(Q))+\min(0,\log|g(Q)|)$。代入前两式，端点的额外次数恰好消去，得到
$$
 \boxed{\quad
  \log\frac{|J(Q)|}{\gcd(|J(Q)|,|X(Q)|)}
   =\log |\operatorname{num}g(Q)|
   =\frac{a}{sw}\log|J(Q)|+O(1)=h_A(Q)+O(1).
 \quad}
$$
这里 $h_A=a h_0+O(1)$ 由 $\mathbb P^1$ 的线性等价。该方法直接使用有理数分子的恒等式，不要求逐一选取坏位模型。

若采用原局部高度写法，须区分“避开好位端点”与“坏位端点贡献有界”。每个好素位上 $J$ 整意味着不能约化到其极点除子；固定坏素位上由 $|J(Q)|_p\le1$ 及局部极点展开知 $Q$ 不能任意接近端点，所以上述额外零因子的局部高度一致有界。实处 $Q$ 逼近端点时，$A$ 的支撑与端点不交，故 $A$ 的局部高度有界。有限位总和才可与 $\log|\operatorname{num}g(Q)|$ 在有界量内等同。两套做法结论相同。

## 4. 统一性与小例外

X.130 只给有限多条固定曲线，取各常数的最小正值即可统一。有限例外及 $X=0$ 时左侧仍为正，故下界可同时成立。由 $J\mid3X^2$ 还得 $\operatorname{rad}|J|\mid3\gcd(|J|,|X|)$，所以 $\operatorname{rad}|J|\ll |J|^{14/15}$。若 $|J|$ 平方自由，则 $|J|/\gcd(|J|,|X|)\le3$，从而 $|J|$ 有界，只有有限多个点对。若未剔除扭点，例 $(x,y,z)=(0,1,1)$ 给 $X=0,J=3$，正二倍为 $(0,1,-2)$，两点互异且都整。因此不能只因平方自由就断言没有一个点对。
