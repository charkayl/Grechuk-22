# X.67　最短变量的原始完全和

沿用 X.64–66，令
$$
 G(q,h)=q^{-2}\sum_{a\bmod q}^{*}\sum_{\mathbf r\bmod q}
          e\big((a(F(\mathbf r)-2)+h r_y)/q\big).
$$
特别地 $G(q,0)=q A_q$。互素 $b,c$ 有
$G(bc,h)=G(b,h\bar c)G(c,h\bar b)$，逆元在相应因子下取。这里的 $h$ 还会随着另一因子而扭转，不能把它当作普通乘性。

## 素数幂

有绝对常数 $C$，对所有 $h\in\mathbb Z,\ \nu\ge2$，
$$
                    |G(p^\nu,h)|\le C p^{\nu/6}.                \tag{70}
$$
先取 $p>3,\ q=p^\nu$。用 $k=2z+y^2$，并用 $a$ 代替原分子除以四所得的单位，内和变成
$$
 q^2 G(q,h)=\sum_{a\bmod q}^* C_3(4a;q) C_2(a;q)
             \sum_{y\bmod q} e\big((h y-a(y^4+8))/q\big),
 \qquad C_j(a;q)=\sum_{x\bmod q}e(ax^j/q).
$$
对 $j=2,3$，$C_j$ 只依赖于单位 $a\bmod p$，因主单位均有 $j$ 次根。对 $\nu\ge2$，按 $x\bmod p^{\nu-1}$ 分块，所有单位 $x$ 的贡献为零，余者若 $\nu\ge j$ 给 $p^{j-1} C_j(a;p^{\nu-j})$，若 $2\le\nu<j$ 则为 $p^{\nu-1}$。素数层由非平凡 Gauss 和得 $|C_2|=\sqrt p,\ |C_3|\le2\sqrt p$，模数一时取 1。因此任意层 $|C_3 C_2|\le2 q^{7/6}$。

写 $T(y)=y^4+8$。先按 $a\bmod p$ 分组，对每组中高位求和，要求 $T(y)=0\bmod p^{\nu-1}$，否则为零。至多四个根，均为单根。每个根写作 $y_0+b p^{\nu-1}$，对 $b\bmod p$ 求和，要求
$aT'(y_0)\equiv h\bmod p$，每根至多一个非零 $a\bmod p$。故计入高位和 $b$ 的总代价至多 $4q$，得 (70)。

$p=3$ 时 $C_3$ 只依赖于 $a\bmod9$，因为 $1+9\mathbb Z_3$ 中的元素都有立方根（展开 $(1+3t)^3$，减一除九后对 $t$ 应用 Hensel）。当 $\nu\ge3$，对单位 $x$ 用平移 $3^{\nu-2}$ 使贡献为零，非单位仍得 $9C_3(a;3^{\nu-3})$。故 $|C_3 C_2|\ll q^{7/6}$。高位求和要求 $T=0\bmod3^{\nu-2}$，根为单位且简单，故模 $q$ 的候选 $y$ 个数有界，已够。小层并入常数。

$p=2,\nu\ge5$，用原坐标。奇数 $y$ 时，$z$ 平移 $2^{\nu-1}$ 使和为零。偶数 $y$ 时配方后得到
$C_3(a;q)C_2(a;q)e((hy-a(2+y^4/4))/q)$。
乘积只依赖 $a\bmod8$，因奇单位有立方根，$1+8\mathbb Z_2$ 中有平方根。对 $a$ 的高位求和要求 $2^{\nu-3}\mid 2+y^4/4$，但右边二进阶恰一，矛盾。故整个和为零。其余有限层可平凡界。

## 素数层与扭转平均

若 $p>3$，将 $N_y=\#\{(x,z)\bmod p:F=2\}$ 视为 $y$ 的函数。加性正交性给
$$
 G(p,h)=p^{-1}\sum_{y\bmod p}(N_y-p)e(hy/p).
$$
$p\equiv2\bmod3$ 时每一项都为零。对 $p\equiv1\bmod3$，写 $T=y^4+8$，用 $k^2+4x^3=T$，得到
$$
 N_y-p=2\operatorname{Re}\big(\chi(4^{-1})J(\phi,\chi)\,(\phi\chi)(T)\big)
$$
（特征如 X.64）。若 $T=0$，因 $\chi^2$ 非平凡，上式仍成立。

非零加性频率用乘加混合 Weil 界，得 $|G(p,h)|\ll1$。具体见 [Winger, 定理 1.1](https://people.math.ethz.ch/~pinkri/Theses/2020-Bachelor-Moritz-Winger.pdf#page=3)。多项式 $y^4+8$ 有四个不同几何根，$T_1^6-y^4-8$ 在任一单根处 Eisenstein，线性相位 $hy$ 给出的 $T_2^p-T_2-hy$ 对 $y$ 是一次且首项为单位，两个覆盖均几何不可约。每一混合和至多 $4\sqrt p$，故 $|G(p,h)|\le8$。零频率用 (65)。进一步由 Parseval，
$$
 \frac1{p-1}\sum_{h\ne0\bmod p}|G(p,h)|^2
 \le\frac{1}{p(p-1)}\sum_y |N_y-p|^2\le 2+O(p^{-1/2}).
$$
最后一步，展开两个共轭项的平方，交叉部分至多 $2p^2$，另两项分别是模长 $p$ 的常数乘一个三次特征在 $T$ 上的和。普通乘法特征 Weil 界适用，因为 $T$ 无重根。也可按 $y^4$ 的原像数用至多三个 Jacobi 和得到同阶界。

## 分母平均

令 $\kappa=1-1/\sqrt2$。对固定 $C_0>0,\ \epsilon>0$，一致于 $1\le |h|\le X^{C_0}$，有
$$
           \sum_{q\le X}|G(q,h)|\ll_{\epsilon,C_0}
                   X(\log X)^{-\kappa+\epsilon}.                \tag{71}
$$
这是固定非零频率，不含 $h=0$。证明如下。取 $L_0=\log\log X,\ P=X^{1/L_0^2}$，只考虑充分大 $X$。将 $q=mab$ 唯一分解，$m$ 包含所有指数至少二的完整素数幂以及 2、3 的完整幂，$a,b$ 无平方因子且分别取剩余的 $\le P$ 和 $>P$ 素数。各因子两两互素。取足够大的固定 $C$。由 (70) 和素数界，定义
$$
 M(m)=C^{\omega(m)}m^{1/6},\qquad
             |G(q,h)|\le M(m) C^{\omega(a)+\omega(b)}.
$$
这里 $m$ 始终限制在所述集合。故 $\sum M(m)m^{-s}$ 在 $s>2/3$ 绝对收敛。$m>X^{1/10}$ 的贡献可用 $s=5/6$ 及 $\sum_{n\le X}C^{\omega(n)}/n\ll(\log X)^{O(1)}$ 得 $O(X^{1-1/60}(\log X)^{O(1)})$。$a>X^{1/10}$ 时取 $\sigma=1/\log P$，在 Euler 上界加入 $a^\sigma X^{-\sigma/10}$。因 $\sum_{p\le P}(p^\sigma-1)/p\ll1$，该段至多 $X e^{-L_0^2/10}(\log X)^{O(1)}$。

现固定 $m,a\le X^{1/10}$。保留 $G(a,h\overline{mb})$ 这一扭转，按 $b\bmod a$ 分单位类。对 $Z=X/(ma)$ 及每一类，应用 [Shiu 定理，见 Pollack 定理 A](https://www.pollack-math.net/brunmultiplicative4.pdf#page=1) 到 $C^{\omega(b)}\mathbf1_{p\mid b\Rightarrow p>P}$。这个非负乘性函数在素数幂处至多 $C$，整体对任意 $\eta>0$ 被 $O_{\eta,C}(b^\eta)$ 一致控制。取整段 $b\le Z$，定理的两参数取 $1/4$，有 $a\le X^{1/10}<Z^{3/4}$。可放宽 $b$ 与 $m$ 互素和无平方因子的要求。所得权和至多
$$
 \ll \frac{Z}{\varphi(a)\log Z}
        \exp\left(C\sum_{P<p\le Z}1/p\right)
 \ll \frac{Z}{\varphi(a)\log X} L_0^{2C}.
$$
$a=1$ 用同一定理的模一形式。随后求和单位类，CRT 使 $|G(a,h\overline{mb})|$ 的平均等于逐素数扭转绝对值平均的乘积。对 $p>3,\ p\equiv2\bmod3$ 该因子为零，对 $p\equiv1\bmod3,\ p\nmid h$ 至多 $\sqrt2+O(p^{-1/2})$，对 $p\mid h$ 至多 6。故按 $1/a$ 对全部 $a$ 求和至多
$$
  \exp\left(\sqrt2\sum_{\substack{p\le P\\p\equiv1\bmod3}}\frac1p+
                  6\sum_{p\mid h}\frac1p + O(1)\right)
   \ll (\log X)^{1/\sqrt2}(\log\log X)^{O_{C_0}(1)} .
$$
这里用固定模三的素数 Mertens 公式，且对 $h\ne0$ 可把 $p\mid h$ 在 $\log(3|h|)$ 分段，较大素数倒数和有界。最后 $\sum M(m)/m$ 有界，吸收 $\log\log X$ 的固定幂即得 (71)。不将 CRT 的平均假设为对原整数解独立的随机选择。
