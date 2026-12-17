# 只测平方变量时，模数的必要与充分尺度

本页是全整数区间的检验，与 [逐行列的原盒](Row_Column_Deletion.md)、[真实因子对](Deletion_Resistance.md) 明确分开。设 $Y\to\infty,\ I=[Y^2,2Y^2]\cap\mathbb Z$。只看整数 s 的模类分布。

**下界。** 任意大 Y 上，可以删除全部平方后给每个剩余整数权 $1+O(1/\log Y)>0$，仍精确保留 I 的等权测量
$$
              \#\{s\in I:s\equiv a\bmod q\},\qquad
              q\le Q=Y/(\log Y)^4
$$
对所有 a,q 同时成立。因此即便允许任意系数，也没有仅用该范围的同余函数的线性组合，能在 I 上逐项下逼近平方指示且给出正的原盒总和。

**证明。** 采用 [校正算子](Row_Column_Deletion.md) §2 的 $d=0$ 情形。这里需在仅有对数间距时建立 (1)，可用下述有限卷积。设 $N=|I|,\ k=\lceil\log Y\rceil,\ L=\lfloor N/(2k)\rfloor$。把长 L 离散均匀概率分布重复卷积 k 次，再与一个长 $\lfloor N/3\rfloor$ 的离散均匀概率分布卷积，平移到 I 内。记结果为 w。总和为一，逐点 $O(1/N)$，且对 $1/Q^2\le\|\alpha\|\le1/2$，
$$
        |\widehat w(\alpha)|\le(1/(2L\|\alpha\|))^k
                       \le (C/(\log Y)^7)^k\ll_A Y^{-A}.
$$
这是几何求和界。取所有模数不超过 Q 的既约指数列 A，则 $A^*\operatorname{diag}(w)A$ 对角为一，非对角及其行和均为任意负幂小量。与原式同样取逆，得
$P(s,s')=w(s)\sum_{q\le Q}c_q(s-s')+O_A(Y^{-A})$。

设 $\rho_l(s)$ 为 $x^2\equiv s\bmod l$ 的根数（此处不用判别式模 $4l$ 的惯例）。对任意整数 s 有一致界
$$
       \sum_{l\le Q}\frac{\rho_l(s)}l\ll (\log Q)^3 .
$$
事实上根数乘性，奇素数的 1 次和 2 次处上界分别为 2 和 p，后者在 $p^2\mid s$ 时达到。$j\ge3$ 时上界 $4p^{\lfloor j/2\rfloor}$，故各奇素位 Euler 因子至多 $1+3/p+O(p^{-2})$。2 处给绝对常数，Mertens 估计即得。对 $B=\{s'\in I:s'\text{ 是平方}\}$，利用 Ramanujan 和的除数公式，包括对角项在内，
$$
 \begin{aligned}
 \sum_{s'\in B}\sum_{q\le Q}|c_q(s-s')|
 &\le\sum_{l\le Q} l\lfloor Q/l\rfloor\,(2Y/l+1)\rho_l(s)\\
 &\ll QY(\log Q)^3 .
 \end{aligned}
$$
故 $\sup_s\sum_{s'\in B}|P(s,s')|\ll1/\log Y$。按同稿 §4 取 $v=(1-L_B^*P L_B)^{-1}\mathbf1_B$，以 $L_B$ 记补零延拓。权 $\mathbf1-(1-P)L_Bv$ 即满足全部要求。若要删去所有距平方 $\le J$ 的点，$J\ge1$ 为整数，只须把 Q 降至 $Y/((2J+1)(\log Y)^4)$，对每个偏移应用上述同一行界再相加即可；限制 $J\le Y/(\log Y)^5$ 以免模数范围为空。根区间稍宽的常数变化可吸收。

**充分尺度。** 反向地，只需全部 $q\le3Y$ 的模类和即唯一恢复任意权。把权写成指数 0 到 $N-1$ 的多项式系数，模类和给出其在全部对应单位根的值（平移 I 的左端仅乘已知相位）。不同根有 $\sum_{q\le3Y}\varphi(q)\sim27Y^2/\pi^2>N$，由多项式根数即得。没有声称此逆运算数值稳定。

因此对于**全区间任意权**，确定平方质量所需的模数上限在对数因子内为 Y。由 [正核公式](Analytic_Review.md) §3 的平方检测使用 $\sqrt D$ 附近模数有相符的自然尺度。不过该公式含随 D 变化的实权，不能用本页的下界排除所有带实权的改进。真实 s 集远比 I 稀疏，其短格标记和乘积条件不在本页模型内。
