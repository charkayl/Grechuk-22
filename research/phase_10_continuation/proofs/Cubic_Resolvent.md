# X.31 · 有理立方根、整三次方程和原方程之间的双向构造

令 $u=-z,\ v=z+y^2,\ uv=x^3-2$，允许交换这两个有符号因子。固定其顺序。记
$$
 P_{x,v}(T)=T^3-6xT-2(x^3+2+v^2).
$$
称该顺序有根，若 $P_{x,v}$ 有有理根。以下给出不预设 $\gcd(x,2z+y^2)$ 的判据。

## 两个数域接口

根必整且唯一，因为判别式为
$-108v^2((u+v)^2+8)<0$。范数表示为
$$
 N_{\mathbb Q(\theta)/\mathbb Q}(T-x\theta-\theta^2)=2v^2,\qquad \theta^3=2 .
$$
这用到 $N(a+b\theta+c\theta^2)=a^3+2b^3+4c^3-6abc$。若 $y$ 奇，则 $x$ 偶，根必须偶。此时 $T^3-6xT$ 是 8 的倍数，而 $2(x^3+2+v^2)$ 在 $v$ 奇时不被 4 整除，在 $v$ 偶时模 8 等于 4。故无根。

若 $y=2q$，必有 $x$ 奇，因为 $u,v$ 同奇偶而 $x$ 偶会给 $v_2(uv)=1$。于是 $u,v$ 都奇。取
$$
 A=y^2/2,\quad l=(v-u)/2,\quad E=A^2+2,\quad
 \lambda=A+\sqrt E,\quad \epsilon_A=\lambda^2/2=1+A^2+A\sqrt E,\quad
 \beta=l+\sqrt E .
$$
$E\equiv2\bmod4$ 不是平方，$\epsilon_A$ 是单位，$N\beta=-x^3$。则
$$
 P_{x,v}\text{ 有根}\quad\Longleftrightarrow\quad
 \beta/\epsilon_A\in\mathbb Q(\sqrt E)^{\times 3}.                 \tag{31.1}
$$
因为 $2\lambda\beta=2(A^2+Al+2)+2v\sqrt E$ 的迹为 $2(x^3+2+v^2)$，范数为 $8x^3$。若右端成立，令 $r=\lambda(\beta/\epsilon_A)^{1/3}$，则 $r^3=2\lambda\beta,\ Nr=2x$，取 $T=\operatorname{Tr}r$。反之任何根 $T$ 给 $R^2-TR+2x$ 的两个根。它们的立方有上述迹与范数，因而为 $2\lambda\beta$ 与其共轭，两者不同且均非有理。故原二次式的分裂域恰为 $\mathbb Q(\sqrt E)$。取立方为 $2\lambda\beta$ 的根 $r$，则 $(r/\lambda)^3=\beta/\epsilon_A$。

## 充要的整数参数式

两顺序取并，忽略 $y$ 变号。给定 $q\ge0$，允许 $A=\pm2q^2$。先在带符号的 $u_*=A-l,\ v_*=A+l$ 上运算；$A<0$ 时同时取反得到原方程的因子，$A=0$ 时可保留两种顺序。条件为
$$
 \begin{split}
 & W,e>0,\quad B\in\mathbb Z,\quad \gcd(W,B,e)=1, \quad e\mid W^2+2B^2,\\
 & AW^3+3BW^2+2B^3=e^3 .                                      \tag{31.2}
 \end{split}
$$
定义
$$
 a=(W^2+2B^2)/e,\quad
 x=(2Be-a^2)/W^2,\qquad
 l=A+(W^3+6WB^2-4AB^3)/e^3,\quad T=2(e^2-aB)/W^2 .             \tag{31.3}
$$
全部为整数，且恰产生一个顺序有根的整点（全体输出允许换序）。不主张参数到无序点严格单射。

**必要性。** 将 (31.1) 的立方根写作 $c+b\sqrt E$。它是代数整数，因 $\beta/\epsilon_A$ 整。写 $E=f^2d$，$d$ 正平方自由，则 $f$ 奇、$d\equiv2\bmod4$，极大序是 $\mathbb Z[\sqrt d]$。因此 $c$ 整，$b=B/e$ 约分且 $e>0,\ e\mid f$。令 $w=c+Ab=W/e$。按 $\epsilon_A(c+b\sqrt E)^3=\beta$ 比较两个系数并取范数，得到 (31.2) 的三次式、(31.3) 的 $l$ 及
$$
 x=-(W/e)^2+2ABW/e^2+2(B/e)^2,\qquad
 xW^2=2Be-(W^2+2B^2)^2/e^2 .
$$
末式强制 $a$ 整。由 $2$ 非有理立方可知 $W\ne0$；同时换 $W,A,l$ 的符号保留 $T,x$，可取 $W>0$。迹公式给 $T=2(AW+2B)/e$，等于 (31.3)。

**充分性。** 若 $e$ 偶，则 $W$ 偶、$B$ 奇，三次式左边模 4 等于 2，矛盾。故 $e$ 奇，三次式再给 $B,W$ 都奇。$W,B,e$ 两两互素，因为任意共同素因子借整除条件或三次式也除第三个数。由
$$
 (2B^3+3BW^2)^2+2W^6=(2B^2+W^2)^2(B^2+2W^2)
$$
和 (31.2) 得 $e^2\mid E$。模 $e$ 计算 $ABW^3\equiv-3B^2W^2-2B^4\equiv W^4$，故 $c=(W-AB)/e$ 整。于是 $c+(B/e)\sqrt E$ 为代数整数。按三次式比较系数，其立方乘 $\epsilon_A$ 恰为 $l+\sqrt E$。其有理部分 $l$ 是有理代数整数，故为整数。取范数及迹即得 (31.3) 的整数性和 $u_*v_*=x^3-2$。恢复正和后 $z=-u,\ y=\pm2q$ 满足原方程。反向从负 $A$ 到正 $A$ 可用 $W,A,l$ 同时换号，(31.1) 不变。

**另一组整除限制。** 以下用带符号因子，省略星号。由 (31.2)–(31.3) 有
$$
 uW^3=4B^3-a^3,\qquad xa=uW+2B,\qquad T+x^2=va/W.
$$
将 $T=vt-x^2$ 代回并除以 $v^2$ 得
$$
 vt^3-3x^2t^2+3xut-(u^2+2)=0,\qquad t=a/W.
$$
因为 $W$ 奇且与 $B,e$ 互素，$a$ 与 $W$ 互素，故 $W\mid v,\ a\mid u^2+2$。这两项不能独立代替 (31.2)。

**实际命中。** $W=1,\ B=-1,\ e=3$ 得 $a=1,\ A=32,\ l=37,\ x=-7,\ T=20$，恢复 $(-7,8,5)$ 及其对合与变号。这同旧无序样本中的一行一致。$e=1$ 才回到 [X.19](Other_Real_Class.md) 的原序构造，不能把该处对 $x$ 的符号限制未经证明带到 $e>1$。
