# B23 独立复审 X.67、X.68

**签署意见。** 两篇均通过。X.67 的素数幂估计对所有整数 $h$ 一致，分母平均 (71) 限定 $1\le |h|\le X^{C_0}$。X.68 的 $0\le\tau<1-1/\sqrt2$ 可以取到 $\tau=0$。附录另给一个无条件的弧集扩张，分母上界可达 $B^{4-\delta}$ 且相对测度趋于一，但仍省去一类需要额外抵消的分母。没有证明全部 $Q=B^{3+c}$ 主弧的同一渐近。

## 一、原始和及素数幂

以 $e_q(v)=e(v/q)$ 书写，互素 $b,c$ 时 $e_{bc}(v)=e_b(\bar c v)e_c(\bar b v)$。分子跑遍单位群允许吸收两边的单位因子，加到 $y$ 上的频率则必须保留，故
$$
 G(bc,h)=G(b,h\bar c)G(c,h\bar b).
$$
归一化 $q^{-2}$ 相乘吻合。若 $q$ 奇，$4(F-2)=4x^3+(2z+y^2)^2-y^4-8$。对每个 $y$，$z\mapsto k=2z+y^2$ 双射，分子替换为 $4a$ 后得到主稿的三因子展开。

### 1. $p>3,\ \nu\ge2$

普通完全和 $C_j$ 只依赖 $a\bmod p$，因主单位有 $j$ 次根。固定 $x\bmod p^{\nu-1}$，单位类的最高位相位斜率为 $ajx^{j-1}\not\equiv0\bmod p$，故全部消失。非单位代入 $x=pv$ 给递推 $p^{j-1}C_j(a;p^{\nu-j})$，若 $2\le\nu<j$ 则为 $p^{\nu-1}$。结合素数层 Gauss 和，逐余数得到
$$
 |C_2|=p^{\nu/2},\qquad
 |C_3|\le
 \begin{cases}
 p^{2d},&\nu=3d,\\
 2p^{2d+1/2},&\nu=3d+1,\\
 p^{2d+1},&\nu=3d+2 .
 \end{cases}
$$
故乘积至多 $2q^{7/6}$。

固定 $a_0\in\mathbb F_p^\times$，对 $a=a_0+pu$ 的 $p^{\nu-1}$ 个高位值求和，强制 $T(y)=y^4+8\equiv0\bmod p^{\nu-1}$。候选根类至多四个，且 $4y^3$ 单位。每个类中写 $y=y_0+vp^{\nu-1}$，模 $q$ 的二次以上误差均消失。对 $v\bmod p$ 求和强制 $h=a_0 T'(y_0)\bmod p$。每根最多保留一个 $a_0$，两层求和的总代价至多 $4p^\nu$。因而 $|G(q,h)|\le8q^{1/6}$，并且若 $p\mid h$ 则该层实际为零。

### 2. $p=3$

对单位 $a$，只需 $a\bmod9$ 即可确定 $C_3$，因 $((1+3t)^3-1)/9=t+3t^2+3t^3$ 的导数模 3 为 1。若 $\nu\ge3$，平移 $x\mapsto x+3^{\nu-2}$ 时立方差的二次、三次项的 3 进阶至少是 $2\nu-3,3\nu-6$，均不小于 $\nu$。线性项给乘子 $e_3(4ax^2)=e_3(4a)$ 对所有单位 $x$ 同一且非平凡。因此单位和为零，非单位仍给 $9 C_3(4a;3^{\nu-3})$，初始有限层可吸收到绝对常数。固定 $a\bmod9$ 的高位和给 $3^{\nu-2}\mid T(y)$。根在 3 处简单，模 $3^\nu$ 每根只增至九个候选，故该步总代价 $O(q)$，足得 (70)。

### 3. $p=2$

对 $\nu\ge5$，奇 $y$ 时 $z\mapsto z+2^{\nu-1}$ 反号。偶 $y$ 时在整数环内完成平方，
$z^2+y^2z=(z+y^2/2)^2-y^4/4$。
$C_3$ 对所有奇单位一致，$C_2$ 只依赖模 8 类。对 $a\bmod8$ 的高位和要求 $2^{\nu-3}\mid 2+y^4/4$。后者为 2 模 4，故全消失。有限余层用绝对常数即可。以上三支没有对 $h$ 的大小、正负或互素性作限制。

## 二、素数层的扭转平均

由加性正交，$\sum_a^* e_p(a(F-2))=p\,\mathbf1_{F=2}-1$。先固定 $y$，得
$$
 G(p,h)=p^{-1}\sum_y (N_y-p)e_p(hy).
$$
$p>3,\ p\equiv2\bmod3$ 时立方置换给 $N_y=p$，任意频率皆零。$p\equiv1\bmod3$ 时以非平凡三次特征 $\chi$ 和二次特征 $\phi$ 计数，写 $\xi=\phi\chi,\ c=\chi(4^{-1})J(\phi,\chi)$，则
$$
 N_y-p=c\,\xi(T)+\bar c\,\bar\xi(T),\qquad |c|=\sqrt p.
$$
具体地在 $T\ne0$ 时按 $k^2$ 分纤维，常权项消失，用 $k^2/T$ 缩放得该 Jacobi 和。$T=0$ 时 $\sum_k\chi(k^2)=0$ 亦符合。做加性变换后，不应直接把带相位的两项视为逐项共轭，分别估计即可。

已对照 Mixed_Weil.md 与 [Winger 定理 1.1，第 3 页](https://people.math.ethz.ch/~pinkri/Theses/2020-Bachelor-Moritz-Winger.pdf#page=3)。$\xi,\bar\xi$ 均有六阶。$T$ 的四个几何根均简单，$Y^6-T$ 可在任一根处 Eisenstein。若 $h\ne0\bmod p$，$Z^p-Z-hy$ 是 $y$ 的一次式且首系数为单位，绝对不可约。故每个混合和至多 $4\sqrt p$，即 $|G(p,h)|\le8$。$h\equiv0\bmod p$ 时改用 X.64 的 $|a_p|\le6$。

Parseval 给 $\sum_h|G(p,h)|^2=p^{-1}\sum_y|N_y-p|^2$。右侧原始平方和的交叉项至多 $2p^2$，另外两项为 $c^2\sum_y\chi^2(T)$ 及其共轭。后一个三次特征和也可直接按 $y^4$ 的纤维分解，常权项零，其余至多三个 Jacobi 和各至多 $\sqrt p$，因相乘的阶分别整除 4 和等于 3，乘积非平凡。故非零频率的均方至多 $2+O(p^{-1/2})$，均绝对值至多 $\sqrt2+O(p^{-1/2})$。只在平方完成之后对非零频率平均。

## 三、分母分解与 Pollack 定理 A 的量词

$m$ 留下所有 2、3 的幂及其余指数至少二的完整素数幂，$a,b$ 分别留小、大素数的一次幂，互素分解唯一。固定足够大 $C$ 后可取 $M(m)=C^{\omega(m)}m^{1/6}$。在该支撑上对 $s>2/3$，
$$
 \sum_m M(m)m^{-s}<\infty,
$$
因除两个例外素数外每个局部尾从 $p^{-2(s-1/6)}$ 开始。

* 对 $m>X^{1/10}$，以 $1_{mab\le X}\le X/(mab)$ 放宽，$m^{-1}\le X^{-1/60}m^{-5/6}$，另两调和和仅有固定对数损失。
* 对 $a>X^{1/10}$，令 $L_0=\log\log X,\ P=X^{1/L_0^2},\ \sigma=1/\log P$。引入 $a^\sigma/X^{\sigma/10}$ 得 $e^{-L_0^2/10}$ 因子。对 $p\le P$，$p^\sigma-1\ll\sigma\log p$，故 $\sum_{p\le P}(p^\sigma-1)/p\ll1$，Euler 积损失仍为定幂对数。
* 余下固定 $m,a\le X^{1/10}$，设 $Z=X/(ma)\ge X^{4/5}$。先对原互素三元组用 CRT，界去 $m,b$ 两侧，只留 $|G(a,h\overline{mb})|$。之后可放宽 $b$ 与 $m$ 的互素性以及 $b$ 的无平方因子要求。此时只需 $(b,a)=1$ 仍在，因这个逆元是在模 $a$ 下取。

核对 [Pollack，第 1 页定理 A 所述 Shiu 界](https://www.pollack-math.net/brunmultiplicative4.pdf#page=1)。取 $f_P(b)=C^{\omega(b)}\mathbf1_{p\mid b\Rightarrow p>P}$（含 $f_P(1)=1$），非负乘性，$f_P(p^k)\le C^k$。任意 $\eta>0$，用 $p>C^{1/\eta}$ 时 $C\le p^\eta$ 处理所有大素数，有限小素数各付一次 $C$，故 $f_P(b)\ll_{\eta,C} b^\eta$ 一致于 $P$。定理阈值和隐常数只依赖这两组上界及固定参数。取区间参数 $x=y=Z$，模数 $k=a$，$\alpha=\beta=1/4$，则 $a\le X^{1/10}<Z^{3/4}$ 且 $Z^{1/4}<Z$。模 1 取剩余类 0，$\gcd(0,1)=1$。每个单位类的和一致至多
$$
 \ll \frac{Z}{\varphi(a)\log Z}
       \exp\left(C\sum_{P<p\le Z}p^{-1}\right)
 \ll \frac{Z L_0^{2C}}{\varphi(a)\log X}.
$$
因为 $\log Z/\log P\le L_0^2$。此处没有要求 $b$ 本身满足某个固定同余，逐个单位类套用同一常数即可。

对 $p\mid a$，实际频率是
$$
                   h\,\overline{(a/p)mb}\pmod p .
$$
除了 $b$ 外的逆元乘子均固定且可逆。当 $b$ 跑遍模 $a$ 单位类，CRT 将其分成各 $p$ 上独立跑遍单位类的直积。这是对进程上界求和后才引入的完整单位类平均，毋须假设原来 $b$ 等分。若 $p\nmid h$，取上节非零频率平均。若 $p\mid h$，该处固定零频。$p\equiv2\bmod3$ 总为零。因此 $1/a$ 权的总损失至多
$$
 \exp\left(\sqrt2\sum_{\substack{p\le P\\ p\equiv1\bmod3}}\frac1p
              +6\sum_{p\mid h}\frac1p+O(1)\right).
$$
令 $R_h=\log(3|h|)$，素因子中大于 $R_h$ 的倒数之和至多 $\omega(|h|)/R_h=O(1)$，小素因子的和至多 $\log\log R_h+O(1)$（小 $R_h$ 单列）。对 $1\le |h|\le X^{C_0}$，指数化只多付 $(\log\log X)^{O_{C_0}(1)}$。固定模三 Mertens 给另一项至多 $(\log X)^{1/\sqrt2}$ 乘常数。再用 $\sum M(m)/m<\infty$，得到 (71)。$h=0$ 不在这个平均的量词中。对小 $X$ 的有限范围可调常数，所有对数估计按 $X\ge2$ 理解。

## 四、X.68 的非零频率

对 $Q=B^3(\log B)^\tau$，无交条件 $2Q^2<B^{12}$ 对大 $B$ 满足。零频由 X.65、X.66 给 $O(BQ^{-1/6})$ 误差。若 $h_1$ 或 $h_3$ 非零，最大对偶频率同时大于等于 $B^4/q$ 和 $B^3|\mathbf h|_\infty/q$。用 $A+4$ 阶分部积分，将这两下界分别用 $A,4$ 次，所得频率和绝对收敛，相对任意固定次幂的总误差可忽略。

仅余 $(0,h,0)$。支集上 $F_X$ 远离零，换入 $F$ 作第一变量并积分掉 $Z$，得到二元紧支光滑函数，其 Fourier 变换对两频率任意幂衰减。因此 $\int_{\mathbb R}|I(t,(0,\xi,0))|dt\ll_A(1+|\xi|)^{-A}$。先合并同分母所有既约分子的完整和，因各弧实积分完全相同，Poisson 因子 $B/q^3$ 与完全和 $q^2G(q,h)$ 相乘恰为 $B G(q,h)/q$。只有这一步之后才取绝对值并把积分上界放宽到全实轴，得到 (73)。

粗界 $|G(q,h)|\le q^2$ 足以给出 $q\le B^2$ 的总代价 $O_A(B^{5-A})$。对 $|h|>B^2$ 得 $O_A(B^{9-2A}(\log B)^{(2+A)\tau})$，二者可同时压至 $O(B^{-2})$。在其余二进盒内 $1\le |h|\le B^2\le X$，(71) 只需 $C_0=1$，且 $\log X\asymp\log B$。将盒的 $1/q$ 换成 $2/X$，逐频率套用 (71)，再由单调积分界
$$
 \sum_{h\ge1}(1+B^3h/X)^{-A}\le X/((A-1)B^3)
$$
得到每盒误差 $O(B(\log B)^{-\kappa+\epsilon}X/B^3)$。$\sum X\ll Q$，无额外对数损失，(72) 成立。取 $0<\epsilon<\kappa-\tau$ 即为低阶项。

## 附录　分母上界为 $B^{4-\delta}$ 的部分主弧

固定 $0<\delta<1,\ 0\le\tau<\kappa$。令 $Q=B^{4-\delta},\ R=B^3(\log B)^\tau$。从 X.66 定义的全部 $\mathfrak M(Q)$ 中选取以下分母，分子全取，两类弧的半宽均为 $Q/(qB^{12})$。

* $q\le R$ 的全部分母。
* $R<q\le Q$ 且有 $p>3,\ p\equiv2\bmod3,\ p\parallel q$ 的分母。

记选取的并为 $\mathfrak M_*$。则
$$
 \frac{\operatorname{meas}(\mathfrak M(Q)\setminus\mathfrak M_*)}
      {\operatorname{meas}\mathfrak M(Q)}
 \ll (\log B)^{-1/2},
 \qquad
 \int_{\mathfrak M_*}S_B=
 B\mathfrak S\mathfrak J(W)+
 O_{W,\delta,\tau,\epsilon}(B(\log B)^{-\kappa+\tau+\epsilon}).
$$

**积分。** 仍有 $2Q^2<B^{12}$。当 $h_1\ne0$ 或 $h_3\ne0$，上一节的积分界用 $2Q/B^4=2B^{-\delta}$ 压倒固定幂损失，故对全部这些频率仍可忽略。第二类分母中，任意 $h_1=0$ 的完全和已逐既约分子为零。事实上取 $q=pd$，在 $p$ 因子上出现 $\sum_{x\bmod p}e_p(a\bar d x^3)=0$，与 $y,z$ 无关。因此新加的大分母整个主弧积分相对于任意固定负次幂可忽略。

第一类分母的 $h_1=h_3=0,\ h_2\ne0$ 项，(73) 的实积分上界本已放宽至全实轴，惟分母求和上界换成 $R$，故原 (72) 的对数误差仍成立。零频率中每个积分半长 $Q/q\ge Q/R$，这个下界是 $B$ 的正幂除以对数幂。按 Schwartz 衰减可将各积分补足到全实轴，代价任意小幂，粗用 $\sum_{q\le R}|A_q|\ll R^2$ 即够。再由 X.65 将共同积分外的 $\sum_{q\le R}A_q$ 换成 $\mathfrak S$，代价 $O_W(BR^{-1/6})$。固定相位去除代价 $O_W(B^{-11})$，得到所述积分。

**测度。** 令 $f$ 指示没有上述任何 $p\parallel q$ 的分母。这是非负乘性函数，所有值至多一。用 Pollack 定理 A 模 1、整段 $Q$ 及固定模 3 的素数 Mertens 公式，
$$
  \sum_{q\le Q} f(q)
   \ll \frac{Q}{\log Q}
         \exp\left(\sum_{\substack{p\le Q\\p\equiv1\bmod3}}\frac1p+O(1)\right)
   \ll Q/\sqrt{\log Q}.
$$
每个分母贡献的测度至多 $2Q/B^{12}$，全弧测度为
$$
 \frac{2Q}{B^{12}}\sum_{q\le Q}\varphi(q)/q
  =\frac{2Q}{B^{12}}\left(Q/\zeta(2)+O(\log Q)\right),
$$
其中展开 $\varphi(q)/q=\sum_{d\mid q}\mu(d)/d$ 即得。两式相除给相对损失界。

**边界。** 这条扩张只在有一次幂惰性素因子的新增分母上利用完全消失。遗漏分母中包括 $p\equiv1\bmod3$ 的素数分母，不能单凭测度小就断言其积分小。没有抹去原有的 $B^3$ 非零频率障碍，也没有以此给余弧或整点下界。
