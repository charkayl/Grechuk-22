# B35r · X.93–95 复审记录

此件由主代理根据只读交付的独立报告归档整理，保留审定范围和核算理由。常规审查先于本次复审交付。中断前的 B35 未取到完稿，不与 B35r 合计两次完成。

**判断。** 在 SharpHigherABC 指定形式目标为外部输入时，Six_Term_Repulsion、Short_Interval_Supplement、Iterated_Common_Divisor、Primitive_Six_Terms 的上界证明可通过。独立检查没有重编 Lean 解答，也不主张项目推导已形式化。

1. 对照[固定目标](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/ComparatorChallenges/SharpHigherABC.lean#L30-L63)、[Mathlib 有理本原高度](https://github.com/leanprover-community/mathlib4/blob/d13f23b7/Mathlib/NumberTheory/Height/NumberField.lean#L453-L471)和[校验和](https://math.mit.edu/~drew/abc/logs/challenge-files.sha256)。取 $n=5,b=u=1,F=E=\mathbb Q$。前五项作齐次坐标，比值域次数一，charge 为 0，cost 为 1。可直接对 $T/J$ 应用。除以 J 不改变非零齐次式的非消失和赋值不全等，最大坐标则除以 J。容差固定后再选点，无符号或子和条件。独立检查的对象是挑战对应解答，不能把挑战占位证明本身当作证明。
2. 小因子换向恢复至多乘二，$y^2|z|\ll N^3, |z|^2\ll N^3$ 给 $|xyz|\ll N^{13/4}$。每个 $x$ 的解数至多 $4\tau(|x^3-2|)$。$y=0$ 可用次数二投影，有限小尺度另计。曲面在几何上整，因为关于 z 的判别式在 x 无穷处有奇数阶。六项和为 $2ad+ac(2-a)-a^2(2-c)$，第三、四项给高度下界。以两点的 $a,b,c,B$ 为几何独立量，文中修正后的 r,q 反解成立，故拉回非零。按第二因子坐标环基展开，坏锚点及好锚点的每条例外纤维均有一致次数界。非零常数只给空集。
3. 置 $W=|xyzXYZ|,h=v_p(g),D=v_p(d),S_p=v_p(W)$。奇素数且 $h=0$ 时恰除一个底数则首项是单位，否则第二项给 $v_p(J)\le D$。若 $p\nmid W$ 则第三项是单位，只有除 d 时才有根基。奇素数且 $h>0$ 时两底数赋值不同用首项，相同用第三项，给 $v_p(J)\le6h$。结合 $D\ge3h,\ S_p\ge2h$ 得 $D+h+S_p\ge6h$。若刚取等，六项赋值全为 $6h$，根基不计此素数，否则预算至少 $6h+1$。2 处 $v_2(z)\le1$ 给 $v_2(JR)\le6h+3$。临界例在 $\mathbb Z_3$ 可取 $x=12,X=15,z=Z=1$。两个 y 的平方均模 3 为 1 可提升，故 $D=3,S_p=2$，六项赋值均为 6。此为局部检验。用 $R\ll N^{54}$ 可取 $0<\eta\le\rho/54$。间距指数为 $9-2-13/2=1/2$。
4. 非有理分量由共轭相交处理。次数一时若两坐标皆为 x 的多项式，因子三次不可约与和为平方矛盾。取有分母的坐标，平面像的系数由最大子式控制，对应非零结式在原盒内有多项式高度，逐个计其除数即可。次数 $r\ge2$ 以有界整线性式避开无穷处和泛纤维碰撞。$s=x/D_0-m$ 在新盒的大小为 $N^{\lambda-b}$。坏素数利用本原方程偏导的大小排除。模 $\ell\asymp N^{(\lambda-b)/r+\eta/2}$ 的光滑类里，$n=r(I+1)$ 行列式的素数赋值至少 $n(n-1)/2$，换为 N 次幂后二次主系数超过实界 $\eta r^2/4$。先固定 I 后放大 N，各类有独立附加式，Bézout 给一致常数。变动区间中心与固定除数不会进入系数常数。
5. X.93 短段取 $N^{1/4}$，得到 $7/8$。两次加强在 $b_j\le\gamma$ 时总有 $\lambda_j=2\gamma-b_j+\delta>b_j$，每层保留指数比曲线指数大 $\delta/2$，坏锚点、例外纤维和同底数均可扣除。按一个底数的 $N^{o(1)}$ 个因子分组，所得固定因子为前一个的倍数。X.94 每轮增量至少 $1/4-3\gamma/2-3\delta/2$，X.95 则为 $1/2-2\gamma-3\delta$。有限步越过 $\gamma$，段内倍数个数与保留数矛盾。尺度求和和固定矩都只用除数界。最强结论为 $\sum R(x)^k\ll_{k,\epsilon}N^{3/4+\epsilon}$（固定实数 $k\ge1,\epsilon>0$）。

没有核定有效例外方程、绝对高度上限、正下界或整点有限性。
