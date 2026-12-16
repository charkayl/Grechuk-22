# X.95　只按不等赋值付费的六项式

在 [X.93](Six_Term_Repulsion.md) 完全同样的外部 HA₆ 输入及记号下，进一步有
$$
              J R(T)\le 8 |d|\,g\,|xyzXYZ|.                    \tag{95.1}
$$
因此固定任意 $\rho>0$，在 X.93 的同尺度及非零条件下，某一固定真闭集外
$$
                    |x-X|\,\gcd(x,X)\gg_\rho N^{1/2-\rho}.
$$
由此
$$
       M(N)\le A(N)\le\sum_{|x|\le N}R(x)^k
                         \ll_{k,\epsilon}N^{3/4+\epsilon}         \tag{95.2}
$$
对任意固定实 $k\ge1,\epsilon>0$ 成立。没有使用一般 Vojta 或历史低次曲线排除。

## 证明

在 $p\nmid g$ 的素数用 (93.5) 即可。若 $p\mid g$，置 $h=v_p(g)>0,\ D=v_p(d),\ S=v_p(xyzXYZ)$。已知 $D\ge3h,\ S\ge2h$。在 2 处，$v_2(JR(T))\le6h+3\le D+h+S+3$。奇素数上 $v_p(JR(T))\le6h+1$，因此只须处理同时 $D=3h,\ S=2h$ 的情形。此时 $v_p(x)=v_p(X)=h$，四个其他坐标都是单位。六个赋值依次为
$$
                  (6h,6h,6h,6h,6h,6h).
$$
**这个素数不计入 $R(T)$**。于是左边赋值为 $6h$，恰等于 $D+h+S$。这证明 (95.1)。该观察来自 C34 对原较粗估计等号的检查。

如原推导，$N^9\ll_\rho N^\rho J R(T)$，而 $|d|\ll N^2|x-X|,\ |xyzXYZ|\ll N^{13/2}$，得所述间距。

现在照 [X.94](Iterated_Common_Divisor.md) 的 (94.1) 和缩段证明。为明确新指数，固定 $0<\gamma<1/4$，取 $0<\delta$ 使 $1/2-2\gamma>3\delta,\ 2\gamma+\delta<1$。从 $b_0=0$ 起，只要 $b_j\le\gamma$ 就取
$$
   \lambda_j=2\gamma-b_j+\delta,\qquad
   b_{j+1}=1/2-\lambda_j-2\delta=b_j+1/2-2\gamma-3\delta.
$$
增量严格为正且固定，故有限步达到 $b_{j+1}>\gamma$。在每步的段中点数指数为 $\lambda_j-\gamma-o(1)$，比带固定除数的曲线计数指数 $(\lambda_j-b_j)/2$ 高 $\delta/2-o(1)$。删例外后，取 $\rho=\delta$ 有 $g\gg N^{1/2-\lambda_j-\delta}>N^{b_{j+1}}$，所以仍可按一个固定点的公因子保留同量级的点。末步矛盾及二进求和与 X.94 完全相同。令 $\gamma$ 任意接近 $1/4$ 即得 (95.2)。

此处使用的根基是本原六项组的根基。若把它替换为原始乘积的根基，上述节省就会消失。
