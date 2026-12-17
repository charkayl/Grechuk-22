# 四次幂模数的小代表

## 1. 命题

设 $f\in\mathbb Z[X]$ 在有理数域不可约，次数 $n=3$ 或 $4$，系数绝对值 $\le B,\ B\ge2$。记
$$
 \mathcal R_f(P,B)=\{(p,a):P<p\le2P,\ p\text{ 素数},\
      |a|\le BP^2,\quad p^4\mid f(a)\}.
$$
则存在绝对常数 C，对每个 $\varepsilon>0$，
$$
 \boxed{\quad
       \#\mathcal R_f(P,B)\ll_\varepsilon
        B^C P^{1-\tau_n+\varepsilon},\qquad
        \tau_3=1/36,\qquad \tau_4=1/80 .\quad}                       \tag{A1}
$$
以下 $\ll_B$ 和 $O_B$ 特指允许乘以 B 的某个**绝对固定次幂**，$\asymp_B$ 的上下界同理。所有次数只由给出的两个维数和辅助式固定次数决定。可以假设 P 大于 B 的充分高次幂，否则直接按 p、a 的全区间计数并增加 C。命题允许 f 非首一，且不要求其分裂域满足额外条件。可约而无二次不可约因子的应用见末节。

证明为固定次数的近似行列式法。重要的是将所有共轭嵌入的扰动统一用同一有界标量 $a/N^{2n}$ 和固定的小参数 $N^{-2n}$ 表示，并先剔除系数中必有的恒等关系。构造 $\xi$ 时使用指数 p 的核格，因而没有依赖变化数域的基本单位大小。

## 2. 数域分解且所有常数均为多项式

记 f 的首系数为 b，取一根 $\theta$，置 $\omega=b\theta$。则 $\omega$ 的首一整最小多项式为
$$
                 g(X)=b^{n-1} f(X/b).
$$
它的系数与判别式 $\Delta\ne0$ 为 $O_B(1)$，各根 $\omega_i$ 亦然。取 $K=\mathbb Q(\omega)$。由根界和非零整判别式，各根的两两距离有 $B^{-O(1)}$ 下界。故从幂基 $1,\omega,\ldots,\omega^{n-1}$ 坐标到全体嵌入坐标的矩阵及其逆的元素都是 $O_B(1)$。以下 P 足够大，特别 $p\nmid b\Delta$。

由 $g(ba)=b^{n-1}f(a)$ 被 $p^4$ 整除，模 p 有 $\omega\mapsto ba$ 的次数一素理想 $\mathfrak p$。因为 $p\nmid\Delta$，p 在幂基阶中已为极大，且 $ba-\omega$ 在 p 上方只在该素理想处消失。故
$$
                         \mathfrak p^4\mid(ba-\omega).
$$
这是幂基判别式的通常用途。也可在 $\mathbb Z_p[X]/g$ 中将模 p 的不同因子分别提升，$ba-\omega$ 在唯一一次因子外均可逆，其范数被 $p^4$ 整除。

置 $N=P^{1/n}$。映射 $\mathbb Z^n\to\mathbb F_p$ 将整数向量 $\mathbf r$ 送至 $\sum r_j(ba)^j$，其中 $0\le j<n$。由鸽巢，在核中有非零 $\mathbf r$，$|r_j|\ll N$。具体取边长 $\lceil p^{1/n}\rceil+1$ 的整盒中同像的两点相减。设 $\xi=\sum r_j\omega^j$。因为 $\xi\in\mathfrak p$ 且非零，有
$$
 \xi_i:=\sigma_i(\xi),\qquad |\xi_i|\asymp_B N,\qquad
                 |\operatorname N_{K/\mathbb Q}\xi|=pD,\quad
                 1\le D\ll_B1.                                   \tag{A2}
$$
下界由范数至少 p、其他 $n-1$ 个嵌入的上界得到。可分出 $O_B(1)$ 种 D。

写 $(\xi)=\mathfrak p\,\mathfrak a$，$N\mathfrak a=D$。因 $D$ 杀掉加法群 $\mathcal O_K/\mathfrak a$，故 $D^4(ba-\omega)/\xi^4$ 属于 $\mathcal O_K$。再乘 $|\Delta|$ 确保落在 $\mathbb Z[\omega]$，后者可由幂基的迹配对矩阵求逆得出。于是对固定整数 $c=|\Delta|D^4$，
$$
        \eta=\sum_{i=0}^{n-1} y_i\omega^i
         = c\,\frac{ba-\omega}{\xi^4},\qquad
        \mathbf y\in\mathbb Z^n,\qquad
        |\sigma_i(\eta)|\ll_B N^{2n-4}.                         \tag{A3}
$$
由于 $|a|\le B N^{2n}$，最后的大小上界成立。整个证明不要求 a 有下界。因此 $\|\mathbf y\|_\infty\ll_B N^{2n-4}$。固定 D 和一个 $\mathbf r$ 后，p 由范数唯一确定。每个 p 至多 n 个 a，因为 f 的模 p 根简单，各自唯一提升且区间总跨度小于 $p^4$。只需计可能的 $\mathbf r$，常数代价足够。

## 3. 投影盒和已知关系的剔除

任取 $\mathbf r$ 绝对值最大的一个坐标为分母 $r_0$，重排其余坐标，记 $x_j=r_j/r_0,\ 1\le j<n$。重排时仍按原幂基给乘法，即只改变坐标顺序。由 (A2) 有 $|r_0|\asymp_B N$。写
$$
          \xi_i=r_0 Z_i(\mathbf x),
$$
其中 $Z_i$ 是固定仿射线性式，$|Z_i(\mathbf x)|\asymp_B1$，各系数为 $O_B(1)$。将 $[-1,1]^{n-1}$ 分成边长 $\asymp N^{-\lambda}$ 的盒，参数取
$$
 \begin{array}{c|ccccc}
 n& d & \lambda &\gamma &M & d+2n-4\\\hline
 3&2&4/3&1/12&18&4\\
 4&8&5/4&1/20&590&12
 \end{array}                                                       \tag{A4}
$$
其中 d 为辅助式在 $\mathbf r$ 上的次数。含点盒连同固定倍数邻域中，所有 $|Z_i|$ 仍离零至少 $B^{-O(1)}$，只需 P 大于 B 的充分高次幂。按盒处理，后文不会把每盒的上界简单乘上全部盒数。

令 V 为双次数 $(d,1)$ 的有理多项式空间，变量为 $\mathbf r,\mathbf y$，分别齐次。考察把 (A3) 形式代入的线性映射
$$
      L(\mathbf r,\mathbf y)\ \longmapsto\
      L\!\left(\mathbf r,\ \operatorname{coord}_{\omega}
                \!\left(c\frac{bA-\omega}{\xi^4}\right)\right)
                  \in\mathbb Q(\mathbf r)[A],
$$
其中 A 是形式变量，右侧次数至多一。核的维数恰为
$$
                  (n-2){d-4+n-1\choose n-1},
$$
约定 $d<4$ 时为 0。确实，扩到分裂域，在源的两组坐标分别作可逆线性变换 $z_i=\sigma_i(\xi),\,w_i=\sigma_i(\eta)$，L 表为 $\sum_i L_i(\mathbf z)w_i$。入核等价于
$$
 \sum_i L_i(\mathbf z)\prod_{j\ne i}z_j^4=0,\qquad
 \sum_i \omega_i L_i(\mathbf z)\prod_{j\ne i}z_j^4=0.
$$
第一式在模 $z_i^4$ 下迫 $z_i^4\mid L_i$。除去这一因子后，余下恰为两条独立常系数线性约束，因 $\omega_i$ 两两不同。该秩在扩域前后相同。由此像维数为
$$
           M=n{d+n-1\choose n-1}-(n-2){d-4+n-1\choose n-1}
$$
即 (A4) 中的 18 或 590。选取像线性无关的 M 个原始单项式。它们的任何非平凡线性关系都不属于事先已有的核。

## 4. 行列式消失

同盒任取 M 组解，每行为上面 M 个单项式在该解的取值。行列式为整数，每个矩阵元 $O_B(N^{d+2n-4})$。将各行除以
$$
                         r_0^{d-4}\,c N^{2n} ,
$$
其绝对值亦为 $O_B(N^{d+2n-4})$。由 (A3)，规范化行向量恰为
$$
              (a/N^{2n})\mathbf F(\mathbf x)+N^{-2n}\mathbf G(\mathbf x),       \tag{A5}
$$
其中 $\mathbf F,\mathbf G$ 为固定向量函数，项由 $\mathbf x$ 单项式与 $Z_i(\mathbf x)^{-4}$ 的有界线性组合组成。其任一固定阶导数均 $O_B(1)$。关键是两组系数分别共享同一个 $a/N^{2n}$ 和同一个 $N^{-2n}$，前者为 $O_B(1)$。普通 Taylor 项的整行因此只多一个有界标量。

对 (A5) 在盒中心 Taylor 展开。每阶 j 有 ${j+n-2\choose n-2}$ 个多重指标，各产生一条大小权 $N^{-\lambda j}$ 的固定系数向量，及一条大小权 $N^{-(2n+\lambda j)}$ 的固定系数向量。行列式多线性展开中重复使用同一向量的项均为零。因此规范化行列式为 $O_B(N^{-W_M})$，其中 $W_M$ 是下列带重权的 M 个最小数之和
$$
     \lambda j,\quad 2n+\lambda j,\qquad
       \text{各重 }{j+n-2\choose n-2},\quad j=0,1,\ldots .
$$
余项可在大于第 M 个最小权的任一固定阶截断，因为余项行即使全被视作彼此独立，也不能降低此和。

当 $n=3$ 时，取普通部分 $j=0,\ldots,4$ 的 15 项、次部分的一个 6、再取普通 $j=5$ 的两项，得 $W_M=50(4/3)+6=72+2/3>18\cdot4$。当 $n=4$ 时，取普通 $j=0,\ldots,12$ 的 455 项、次部分 $j=0,\ldots,6$ 的 84 项、普通 $j=13$ 的 51 项，共 590。确切地
$$
 4 W_M=
 \sum_{j=0}^{12}5j{j+2\choose2}
 +\sum_{j=0}^6(32+5j){j+2\choose2}
 +51\cdot65
 =28368,\qquad W_M=7092>590\cdot12=7080.
$$
因此原行列式为 $O_B(N^{-(W_M-M(d+2n-4))})$，小于 1，只能为零。所有解在同一盒内都满足一个新的非零双齐次关系 L，系数为 $O_B(N^{O(1)})$。可取最大秩子式构造该关系，即使该盒不足 M 个点仍成立。按第 3 节所选单项式，代入 (A3) 后所得关系不恒等。

## 5. 由新关系得到一个真整除条件

设 $T(\mathbf r)=\operatorname N_{K/\mathbb Q}\xi$，次数 n。将 L 代回 (A3) 并乘 $T(\mathbf r)^4$ 清分母，得到
$$
                         A(\mathbf r)a=B_1(\mathbf r)
$$
其中 A 和 $B_1$ 是次数 $d+4(n-1)$ 的整齐次式，不同时恒零。它们的系数 $O_B(N^{O(1)})$，由幂基乘法和伴随矩阵可直接看出。若 A 恒零，全部 $\mathbf r$ 落在非零式 $B_1=0$。若 A 非零，先另记例外集 $A=0$。对其余 $\mathbf r$，将 $a=B_1/A$ 代回 (A3)，得到 $\mathbf y$ 的各个坐标为有理函数，其分母次数比分子次数高 4。至少一个坐标不恒为零。否则在函数域中将有标量 $b B_1/A$ 等于非常数域基元 $\omega$，由幂基展开即知不可能。

固定一个非零坐标并消去多项式公因子，写成 $U(\mathbf r)/V(\mathbf r)$，其中 $U,V$ 为互素整齐次多项式，$\deg V=\deg U+4$，系数均为 $O_B(N^{O(1)})$。可先将整系数的公共因子约去，再用 Gauss 引理。固定次数和维数下因子高度仍为多项式，例如用 Kronecker 代换把各变量送到同一变量的不同高次幂，指数用大于各变量次数的固定进位。系数不被合并，整因子的系数由一元根界及首系数即得。由于约分前分母整除 $A T^4$ 的某常数倍，例外外且 $T\ne0$ 时 V 不为零。故
$$
               V(\mathbf r)\mid U(\mathbf r),\qquad V(\mathbf r)\ne0 .
                                                                    \tag{A6}
$$
这里利用 $\eta$ 为幂基上的整数向量。即使 $B_1/A$ 是常数，(A6) 仍然提供一个分母次数至少 4 的条件。

## 6. 厚盒中的平移计数

盒中心记为 $\mathbf x^0$。取 $\mathbb R^n$ 中的中心对称凸体
$$
 \mathcal K=\{\mathbf t:\ |t_0|\le N,\quad
       |t_i-x_i^0 t_0|\le N^{1-\lambda},\ 1\le i<n\}.
$$
称该盒为厚盒，若 $N^{-\gamma}\mathcal K$ 中有 n 个线性无关整向量 $\mathbf v_1,\ldots,\mathbf v_n$。记它们为矩阵 M' 的列。它们不必组成整个整格的基。令
$$
             J=\lfloor\delta_B N^\gamma\rfloor
$$
其中 $\delta_B>0$ 是 $B^{-O(1)}$ 的充分小固定数。对每个原解 $\mathbf r$ 和 $1\le j_i\le J$，取
$$
                    \mathbf r'=\mathbf r+M'\mathbf j .
$$
因 $|r_0|\gg_B N$，选 $\delta_B$ 小即可使 $|r_0'|\gg_B N$。同时 $\|\mathbf r'\|_\infty\ll_B N$，且 $|r_i'-x_i^0 r_0'|\ll N^{1-\lambda}$，所以 $\mathbf r'$ 的比值只落在 $O_B(1)$ 个邻盒所及的范围。更明确地，对某个固定的 $\mathbf r'$，能选为源盒中心的 $\mathbf x^0$ 至多 $O_B(1)$ 个，因为每一坐标只能在 $r_i'/r_0'$ 两侧 $O_B(N^{-\lambda})$ 距离内。故遍及全部厚盒的目标 $(\text{源盒},\mathbf r')$ 对数为 $O_B(N^n)$。

固定一个这样的目标。作为 $\mathbf j$ 的函数，$\mathbf r=\mathbf r'-M'\mathbf j$ 是可逆仿射变换，故第 5 节的非零多项式仍非零，互素的两多项式仍互素，且高度仍为 $O_B(N^{O(1)})$。在整盒 $[1,J]^n$ 中，任一固定有界次数非零多项式的零点数 $O(J^{n-1})$，逐变量归纳即可，已处理 $B_1=0$ 或 $A=0$ 的例外。

对 (A6)，记变换后两多项式为 $U_1,V_1$。在 $\mathbf j$ 空间中选一个形如
$\mathbf v=(1,v_2,\ldots,v_n)$ 的有界整数方向，使 $V_1$ 的最高齐次部分在其上非零。这是可能的，因为设第一坐标为 1 后该齐次部分仍为非零多项式，在边长大于其次数的整格上不能处处消失。用变换 $\mathbf j=t\mathbf v+(0,\mathbf b)$，$|t|,\|\mathbf b\|_\infty\ll J$。所得 $V_1(t,\mathbf b)$ 作为 t 的多项式有常数非零首系数及正次数。互素性给出关于 t 的非零结式
$$
                   \mathcal R(\mathbf b)
                     =\operatorname{Res}_t(U_1,V_1)\ne0 .
$$
这里的非零指多项式不恒零；可在 $\mathbb Q(\mathbf b)[t]$ 运用 Gauss 引理，再由 Sylvester 行列式清回整系数。即使 $U_1$ 关于 t 为常数也无碍。系数及区间内的值均为 $O_B(N^{O(1)})$。当 $\mathcal R(\mathbf b)=0$ 时，$\mathbf b$ 至多 $O(J^{n-2})$ 种，支付全部 t 也只需 $O(J^{n-1})$。否则由整结式的 Bézout 恒等式和 (A6) 有
$$
                       V_1(t,\mathbf b)\mid\mathcal R(\mathbf b).
$$
非零整数右端有 $O_{B,\varepsilon}(N^\varepsilon)$ 个有符号除数。每个候选值对应至多 $\deg V_1$ 个 t。合计每个目标对至多有 $O_{B,\varepsilon}(J^{n-1}N^\varepsilon)$ 个原像。所有原像均按固定 D 处理，$\mathbf r$ 上的 a 重数已由第 2 节控制。

每个原解产生 $J^n$ 次计数。因此各厚盒的总贡献为
$$
         \ll_{B,\varepsilon} N^n J^{-1}N^\varepsilon
         \ll_{B,\varepsilon} N^{n-\gamma+\varepsilon}.               \tag{A7}
$$
上述平移只为计数重数而设，不要求平移后的向量仍为解。不对每个盒重复支付整个整格的体积，关键是各盒扩张后的投影重叠数有多项式上界。

## 7. 薄盒的短法向量

其余盒称为薄盒。设 $\lambda_1\le\cdots\le\lambda_n$ 是 $\mathcal K$ 对 $\mathbb Z^n$ 的逐次极小，故 $\lambda_n>N^{-\gamma}$。由 [Minkowski 第二定理，定理 2](https://mathweb.ucsd.edu/~jverstra/minkowski.pdf#page=3)，应用于满秩整格和上述中心对称凸体，有
$$
           \lambda_1\cdots\lambda_{n-1}
             \ll N^{-n+(n-1)\lambda+\gamma}.
$$
取线性无关的 $\mathbf v_i\in\lambda_i\mathcal K,\ 1\le i<n$。其有向最大子式向量给非零整数法向量 $\mathbf w$，再除去公因子使其本原。将每个 $\mathbf v_i$ 写成 $v_{i,0}(1,\mathbf x^0)$ 加误差，主部 $O(N\lambda_i)$，误差 $O(N^{1-\lambda}\lambda_i)$。计算外积时，至多可选一个平行主部；再与 $(1,\mathbf x^0)$ 取点积时所有主部消失。因此
$$
 \begin{aligned}
 \|\mathbf w\|_\infty
    &\ll N^{1+(n-2)(1-\lambda)}\lambda_1\cdots\lambda_{n-1}
       \ll N^{\lambda-1+\gamma},\\
 |\mathbf w\cdot(1,\mathbf x^0)|
    &\ll N^{(n-1)(1-\lambda)}\lambda_1\cdots\lambda_{n-1}
       \ll N^{-1+\gamma}.
 \end{aligned}
$$
故每个薄盒解满足某个条件
$$
    0<\|\mathbf w\|_\infty\ll N^{\lambda-1+\gamma},\qquad
    \mathbf w\ \text{本原},\qquad
    |\mathbf w\cdot\mathbf r|\ll N^\gamma .                          \tag{A8}
$$

设 $H=\|\mathbf w\|_\infty$。本题 $\lambda-1+\gamma<1$，故 $H\ll N$。对于每个固定整数 m，把系数绝对值为 H 的坐标留到最后。其余 $n-1$ 个坐标须满足一个模 H 的线性同余，因 $\mathbf w$ 本原，模 H 共有 $H^{n-2}$ 组解。按余类计，$\|\mathbf r\|_\infty\ll N,\ \mathbf w\cdot\mathbf r=m$ 的点数至多
$$
             O\big(H^{n-2}(1+N/H)^{n-1}\big)
                           \ll N^{n-1}/H .
$$
对 (A8) 的 m 以及这些法向量求和，范数恰为 H 的向量数至多 $O(H^{n-1})$。因此全部薄盒合计至多
$$
 N^{n-1+\gamma}\big(N^{\lambda-1+\gamma}\big)^{n-1}
                =N^{(n-1)\lambda+n\gamma}.                         \tag{A9}
$$
没有对重复出现的法向量另乘盒数。(A4) 中参数满足
$(n-1)\lambda+n\gamma=n-\gamma$，所以 (A7)、(A9) 得 $O_{B,\varepsilon}(N^{n-\gamma+\varepsilon})$，即 (A1)。全部关于 B 的损失为有界次数的多项式，除数界可先取 $\varepsilon\le1$ 保持 B 的指数不依赖 $\varepsilon$。

## 8. 使用边界

若目标四次式是一次乘不可约三次，排除分母、首项和两因子结式的素因子，任一模 $p^4$ 根必来自某一个因子的模 $p^4$ 根。一次因子的非零值在 $|a|\le BP^2$ 内小于 $p^4$，故除该因子的整数根本身外可直接排除。若有整数根，则须把这个精确相等的情形单列为主项。三次因子按 (A1) 处理。各因子高度和结式在固定次数下皆为 B 的固定幂，故对 P 大于 B 的充分高次幂时不需另外支付这些坏素数。对两个二次因子的情形本页不作断言。普通非零切向的判别多项式恰好不需该情形，见 [切向应用](QuarticTangents.md)。

这里的幂次来自高度 $|a|\ll_B P^2$ 及整除指数恰为 4 的窗口。若让方向增长到与 P 相当，$B^C$ 不再可吸收，(A1) 不能直接对全部对偶频率应用。
