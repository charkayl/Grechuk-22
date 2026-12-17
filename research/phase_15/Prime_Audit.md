# 素数根位置判据的反查与素幂版本的两侧界

## 一、原判据逐段检查

沿用 [素数根位置](Prime_Root_Balance.md) 的全部变量和区间。特别 $M$ 是 $(z_0/2,z_0]$ 内素数的积，$r=\omega(M)$，$z_0=10^{-6}\log X$，$\eta=e^{-r/100},\ W=M\eta,\ H=Y\eta,\ B=e^{r/200}$。每个 $P$ 的区间 $I_P$ 是在 $[\sqrt{s}-3W,\sqrt{s}+3W]$ 内任取、含一个端点的长 $W$ 区间。样本为原文指定的 $\mathcal S$，不以 $s$ 是否为平方筛选。这里的复核以 [XIV 同余输入 §2 (5)](../phase_14/Divisor_Square_Arcs.md) 为历史前提，未重新证明其底层倒数和估计。

### 1. 端点与局部筛选

将 XIV 同余输入转成未加权样本时要注意光滑支集。该引理对 $t=n/X$ 要求全轴光滑且支于 $[1,2]$，不能直接在这项条件下用覆盖端点的外包络。补法是只取一个内截断。记 $A=U^{1/3},\ \epsilon_0=A^{-.00005}$，在 $[1+\epsilon_0,2-\epsilon_0]$ 上取值 1，在区间外为 0，导数为 $O_k(\epsilon_0^{-k})$。未覆盖的两个边带只有 $O(1+X\epsilon_0)$ 个 $n$，每个 $n$ 的因子数为 $O(X^{10^{-6}})$。故对 $|F|\le1$ 的绝对误差为
$$
 O\big(XA^{-.001}+(1+X\epsilon_0)X^{10^{-6}}\big)
 =O(X^{1-10^{-5}}).
$$
用 $F=1$ 得总数 $\asymp X$，再除总数即为期望误差。无需改变 $U,X$ 或令 $\lambda$ 漂移。

对 $p>3$，固定 $s_0$ 后 $u^2+s_0u=n^3+2$。当 $s_0^2+8=0\bmod p$ 时特征和为零，否则三次式可分，得到 $p+O(\sqrt p)$ 个局部三元组。故条件于非零平方后对两个根等概率取值，根分布的总变差误差是 $O(p^{-1/2})$。模 $m_0$ 条件的概率 $X^{-o(1)}$ 大于历史期望误差。CRT 独立性先在模型中用，转回实盒时只需整个筛选事件的一次测试。

原文 Fourier 乘积中 $k\le e^{.04 r}$ 只可能含 $o(r)$ 个 $M$ 的素因子，其他因子条件均值最终小于 $.75$。因此期望的模 $\le e^{-.25r}$。Erdős–Turán、Markov 和并集后的指数为 $-.04+.032+.005=-.003$。标准区间差异度界本身对一切端点成立。取 $l=1$ 得相对误差 $O(e^{-.022r})$，再取 $p\le B,\ p\nmid M$ 后 $O(e^{-.017r})$ 足够原文 (5)。这不涉及将与 $P$ 相关的实中心当成独立随机数。

### 2. 特征均值

$V=X^{.00001}$ 的两探针乘积和 $m_0p,\ p\le B$ 都小于 $U^{.00022/3}$。在 $p\equiv2\bmod3$ 上 $u,v$ 自由，$n$ 唯一，故探针异素项的局部平均为零。排除 $p\mid k$ 和真样本 $s=kb^2$ 中 $p\mid b$ 各至多 $O(1)$ 个。二阶矩给每个固定 $k$ 至多
$$
 O\big(X(\log V/V+X^{-.00001})\big)\ll X^{1-.000001}
$$
条记录。此处先在全盒上计数，允许再限制到 $\mathcal S$。

平方自由核 $1\le k\le9Y^2$ 的正基本判别式各异，不同两行的乘积特征非主，周期 $\ll X^4$。非对角行和 $\ll X^6=o(N)$ 对 $N\ge X^7$ 足够。取原文倍区间 $P_1$ 和 $\ell=\lceil7\log X/\log P_1\rceil$。多项式升幂后每个系数只涉及同一多重集的 $\le\ell!$ 种排列，故高矩和为
$$
 \ll (2P_1)^\ell\,\ell!\,(C\log^2 X/P_1)^\ell=X^{o(1)}
$$
一致成立，因为 $\ell=O(\log\log X)$。乘 $(\log X)^{6\ell}$ 及倍段数仍为 $X^{o(1)}$。异常核总贡献被前段的幂节省吸收。把 $k$ 换为 $s$ 的误差 $\le(\log b)/B=o(1)$，从而原文 (2) 成立。截点可在 $[H/\sqrt{\log X},H]$ 任意预先指定，常数不随之变。若取上确界，也可先用相邻比 $1+\log^{-5}X$ 的网格，端段平凡估计 $O(\log^{-4}X)$，网格数仅为对数幂。

### 3. 对数预算

$p_0<p\le z_0/2$ 的额外一个根贡献 $\log z_0+O(1)=\log\log X+O(1)$。删去 $M$ 的整个素数段只影响 $O(1)$。在 $z_0<p\le B$，筛选函数仅依赖模 $m_0$，用 $m_0p$ 的历史分布给根数均值 $1+O(p^{-1/2})+O(X^{-10^{-5}+o(1)})$。乘 $(\log p)/p$ 的误差和有界，$R_P$ 的相对偏差乘 $\log B$ 也趋零。因此 (8) 确为 $\log B+\log\log X+O(1)$。

对每个被计的 $y$，$j=(s-y^2)/M$ 是整数且 $|j|\le20H$。$j\ne0$ 的不同素因子对数和至多 $\log H+O(1)$，$j=0$ 则至多 $2D$。比较两端给
$$
 E(I)+\tfrac12\log\log X\le 2DZ(I)/R+O(1).
$$
符号和归一化均正确。偏移区间根本不含 $\sqrt{s}$；中心区间中它是唯一可能的正整根。若中心单侧条件成立，可取无界子列留出固定正常数的 $\log\log X$ 余量，得到 $Z\gg R\log\log X/D=X^{\lambda/2+o(1)}$。不同因子对给不同的 $n,y$，故足够无限性。删除 $O(X^{1-\sigma})$ 条并轻微改权只给小素数项、根数项 $o(1)$ 扰动，大素数实际命中项没有作这样的近似。XIV 的近平方删除通过其相应幂节省满足条件。按以上端点补法，原文的 (1)–(8) 推导成立。

## 二、对非零误差同时给出下界

原判据对 $j\ne0$ 用了 $\log|j|$ 上界。这里改成测量素幂，并估计还未测到的对数。不会假定靠近 $y=\sqrt{s}$ 处的根位置均匀。

令 $L=\log\log X$，$0\le b\le L/2$，$D_b=H e^{-b}$。定义
$$
 \begin{aligned}
 \mathcal E_b(I)={}&
 \frac1R\sum_{P\in\mathcal S}\sum_{y\in\mathcal Y_P}
 \sum_{\substack{B<p^\nu\le D_b,\ p\nmid M\\ \nu\ge1,\ y^2\equiv s\bmod p^\nu}}\log p\\
 &-\frac1R\sum_{P\in\mathcal S} R_P
 \sum_{B<p\le D_b}\frac{\log p}{p}\,r_p(s),\qquad
 \Psi_M(D_b)=\sum_{\substack{p^\nu\le D_b,\ p\nmid M\\\nu\ge1}}\log p .
 \end{aligned}
$$
第一行的下限是 $p^\nu>B$，所以允许底数 $p\le B$。基准仍只用原来的素数根数。对 $\nu\ge2$ 的基准若另行加入，影响有界，见下文。

**定理。** 对原来同一个 $\mathcal S$，所有允许的中心、偏移及其他半开区间同时有
$$
 \mathcal E_b(I)=
 \Psi_M(D_b)\frac{Z(I)}R-L+b-\mathcal R_b(I)+O(1),\qquad
 0\le \mathcal R_b(I)\ll (1+b)^2,                              \tag{A}
$$
其中 $\mathcal R_b(I)$ 可取为非零整数 $j$ 在 $p\nmid M,\ p^\nu>D_b$ 上漏掉的平均对数
$$
 \mathcal R_b(I)=
 \frac1R\sum_{P\in\mathcal S}\sum_{\substack{y\in\mathcal Y_P\\j\ne0}}
 \sum_{\substack{p^\nu\mid j,\ p^\nu>D_b,\ p\nmid M\\\nu\ge1}}\log p .
$$
原先的 $D$ 对应 $b=L/2$。此时 (A) 是非对称误差界，右侧扣除的非负项可能比 $L$ 更大。若改取 $b=L^{1/3}$，仍有 $D_b=o(H)$，且
$$
              \mathcal E_b(I)=\Psi_M(D_b)Z(I)/R-L+o(L).         \tag{B}
$$
尤其中间不含真根、或全部真根已删除的样本，误差的首项**恰为** $-\log\log X$。对比中心与偏移窗口，主项之差只来自 $Z$。这是对该素幂测量灵敏度的核验，尚未独立估计中心窗口的符号。以下分步证明。

### 1. 不修改原样本的辅助均匀性

除原来要求的 $l$ 外，对所有 $l\le B,\ (l,M)=1$ 作同样的差异度测试。再对每个 $p\mid M$，对模 $M/p$ 的平方根集合分别乘 $p^2,p^3$ 的逆元，作阈值相同的测试。这里乘法是在模 $M/p$ 上，最多只少一个余弦因子；原来的证明逐项适用。由 Markov 与并集，第一轮保留样本中不通过的比例为 $O(e^{-.003r})$，这里 $B+2r+1=O(e^{.005r})$。整个事件仍只依赖模 $m_0$。历史输入转回实际盒后，$\mathcal S$ 中的失败比例亦为 $O(e^{-.003r})$。记通过者为 $\mathcal S'$。以下估计非零 $j$ 的对数时丢弃这些失败者至多引入 $O(e^{-.003r}\log H)=o(1)$ 误差。所有真根仍保留在 (A) 的第一项中。

在 $\mathcal S'$ 上，对于 $(l,M)=1,\ l\le B$ 和任意模 $l$ 类，
$$
 \frac{\#\{y\in\mathcal Y_P:y\equiv a\bmod l\}}{R_P}
             =l^{-1}(1+O(e^{-.016r})).                        \tag{C}
$$
这是 $y=a+l z$ 的直接区间计数。对于 $p\mid M,\ i=1,2$，条件 $p^i\mid j$ 等价于 $y^2\equiv s\bmod p^{i+1}$。因 $s$ 为单位平方，有两个可提升的根。逐根在长 $W/p^{i+1}$ 的 $z$ 区间上用模 $M/p$ 的测试，圆弧长为 $\eta/p^i$。于是
$$
 \frac{\#\{y\in\mathcal Y_P:p^i\mid j\}}{R_P}
              \ll p^{-i}+e^{-.022r}.
$$
非零 $j$ 在 $p\mid M$ 上损失的平均对数为
$$
 \ll \sum_{p\mid M}\frac{\log p}p+
       (\log H)\sum_{p\mid M}\frac1{p^2}+o(1)=O(1).             \tag{D}
$$
第二项已包括所有高次，因为单个素数在非零 $j$ 上的贡献至多 $\log(20H)$。

### 2. 规模和小素幂

所有 $P\in\mathcal S$ 已有 $l=1$ 对任意区间的差异度估计。因 $y+\sqrt{s}\asymp Y$，$|j|\le H e^{-t}$ 意味着 $y$ 距 $\sqrt{s}$ 至多 $O(W e^{-t})$。每个 $\mathcal Y_P$ 中占比 $\ll e^{-t}+e^{-.022r}$。积分 $0\le t\le\log H$，用非零整数 $|j|\ge1$ 得
$$
 \frac1R\sum_{P,y:\,j\ne0}\log |j|
       =(1-Z/R)\log H+O(1)=\log H+O(1),                         \tag{E}
$$
最后用 $Z/R\ll (2^r\eta)^{-1}$。

对于 $p\nmid M,\ p^\nu\le B$，由 (C) 可用根数除以 $p^\nu$ 计。若 $\nu\ge3$，根数至多 $4p^{\lfloor\nu/2\rfloor}$。这是把共同的 $p$ 幂除去，再用奇素数单位至多二根、2 处至多四根的结果，零剩余类也满足此界。因此对数均值总和有界。对于 $\nu=2$ 只须额外估计 $p^2\mid s$ 时的 $p$ 个根。除有限个 $p\le p_0$ 外，这只可能在 $p>z_0$ 发生，且 $\sum_{p>z_0,\,p^2\mid s}(\log p)/p\le(\log s)/z_0=O(1)$。这些估计也说明将 $p^\nu>B,\ \nu\ge2$ 的根数基准加入定义只改 $O(1)$。

故 $p^\nu\le B,\ p\nmid M$ 的实际平均总贡献为原文 (8) 加 $O(1)$。此处若只在 $\mathcal S'$ 计，非零 $j$ 的误差已受控，真根在小素幂上的总平均至多 $\Psi_M(B)Z/R=o(1)$。加回 $\mathcal S$ 后结论相同。利用
$\log|j|=\sum_{p^\nu\mid j}\log p$ 对 $j\ne0$ 成立，结合 (D)、(E) 和原文 (2)，即得 (A) 的等式。尚需限制 $\mathcal R_b$。

### 3. 大素幂的余因子与筛

若 $j\ne0,\ p^\nu>D_b,\ p^\nu\mid j$，写 $|j|=t p^\nu$，则 $1\le t\le T=20e^b$。当 $p\le B$ 时，每个 $P$ 上这类 $y$ 至多 $O(TB\log H)$ 个，因为每个带号 $j$ 至多对应一个正 $y$。这远小于 $R_P/\log H$，所以只需看 $p>B$。注意
$T\le20\sqrt{\log X}<z_0/2$ 对充分大 $X$ 成立。

取 $a$ 为 $t$ 中所有大于 $p_0$ 的素因子连重数的乘积，允许 $a=1$。于是 $a\le T,\ a\mid j$。对 $p_0<q\le z$ 的素数 $q\nmid aM$，只要 $z\le B$，必有 $q\nmid j$。以下只用此必要条件，并按 $a$ 取并集，无需再计 $t$ 的小素因子部分。

置 $Q=B^{1/10},\ z=Q^{1/10}$，令 $\mathcal P_a$ 为 $p_0<q\le z,\ q\nmid aM$ 的素数集。对平方自由 $l\le Q^2$ 支于 $\mathcal P_a$，在 $\mathcal S'$ 上所有 $(P,y)$ 的均匀分布有
$$
 \mathbb P'(al\mid j)
      =\frac{2^{\omega(a)}}a\,g(l)+O(e^{-.015r}),               \tag{F}
$$
其中 $g$ 乘性，$g(q)=2/q$ 对 $q\le z_0/2$ 成立，$q>z_0$ 时为模 $q$ 均匀期望的根数除以 $q$，即 $g(q)=(1+O(q^{-1/2}))/q$。总有 $0<g(q)\le2/q$。这里 $al<B$，故先用 (C)。由于 $a$ 支在已选非零平方处，模 $a$ 有恰好 $2^{\omega(a)}$ 个根，含高次。剩余因子的根数只须在 $\operatorname{lcm}(m_0,l)=m_0 l_{>z_0}$ 的平方自由模数上平均，用 XIV 输入、$\#\mathcal S'=X^{1-o(1)}$ 及 $R_P$ 的一致估计。无需对 $\mathcal S\setminus\mathcal S'$ 中的每个 $l$ 付出误差。

为核验筛的常数范围，直接给出二次型。下标仅取支于 $\mathcal P_a$ 的平方自由数。令 $h(q)=g(q)/(1-g(q))$ 并乘性延拓，$G=\sum_{d\le Q}h(d)$。选实数 $\lambda_d$ 使
$$
 \sum_{d\le Q,\ l\mid d}\lambda_d g(d)=\mu(l)h(l)/G
       \quad (l\le Q).
$$
Möbius 反演给 $\lambda_1=1,\ |\lambda_d|\le h(d)/g(d)\le d$。又
$$
 \sum_{d,e\le Q}\lambda_d\lambda_e g([d,e])
  =\sum_{l\le Q}\frac1{h(l)}
    \left(\sum_{d\le Q,\,l\mid d}\lambda_d g(d)\right)^2=1/G.
$$
该恒等式使用 $1/g((d,e))=\sum_{l\mid(d,e)}1/h(l)$。若没有 $\mathcal P_a$ 中的素数整除 $j$，则 $(\sum_{d\le Q,d\mid j}\lambda_d)^2=1$。乘 $a\mid j$ 的指示并用 (F)，所需比例至多
$$
 \frac{2^{\omega(a)}}{aG}+O(Q^4e^{-.015r}).
$$
在全部平方自由乘积按 $h(d)$ 归一后，$\log d$ 的均值为
$\sum_{q\in\mathcal P_a}g(q)\log q\le2\log z+O(1)$。
由 Markov，$d\le Q$ 的比例至少一半。于是用素数倒数的 Mertens 估计（亦由原稿对数权估计分部求和）
$$
 G\gg\prod_{q\in\mathcal P_a}(1-g(q))^{-1}
   \gg(\log z_0)(\log z)\prod_{q\mid a}(1-2/q)
   \gg(\log X)\prod_{q\mid a}(1-2/q).
$$
第二步分别在 $q\le z_0/2$ 和 $z_0<q\le z$ 求和，后段附加误差 $\sum O(q^{-3/2})$ 有界。最后用 $\log z\asymp r\asymp \log X/\log\log X$。求和 $a\le T$ 时由 Euler 乘积
$$
 \sum_{\substack{a\le T\\ q\mid a\Rightarrow q>p_0}}
 \frac{2^{\omega(a)}}a\prod_{q\mid a}(1-2/q)^{-1}
 \le\prod_{p_0<q\le T}
 \left(1+\frac{2}{(q-1)(1-2/q)}\right)\ll(1+\log T)^2 .
$$
故存在漏掉的大素幂的非零 $j$ 比例为 $O((1+b)^2/\log X)$。$TQ^4 e^{-.015 r}\log X=o(1)$，每个 $j\ne0$ 的漏项不超过 $\log(20H)$，这就证明了 (A) 的余项上界。

## 三、如何使用及其限制

同样结论允许删去原盒中 $O(X^{1-\sigma})$ 个样本，剩余样本加任意 $1+O(X^{-\sigma})$ 正权，固定 $\sigma>0$。证明在原样本中先完成对全部非零 $j$ 的估计，逐对样本的对数总量 $O(\log X)$，再按原稿方法控制删权扰动。真根的 $\Psi_M(D_b) Z/R$ 必须用删权后实际的量，不能估成小扰动。

(A) 与 (B) 给出的是素幂版的可检验基准。调高截点同时补计高次，才得两侧控制。没有把 (B) 外推到原稿只计素数的 $E(I)$。测量仍可按小于 $H$ 的各模数逐项实行，但 (E)–(F) 没有独立控制中心窗口的大素幂位置。特别不能借 (B) 的等式本身推出 $Z>0$。本页没有给出新真点，第二节的筛论加强是内部推导，待交叉审阅。
