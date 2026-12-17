# 辅助行列式与精确平方的二次因子分支

研究 $x=-n,\ z=u,\ v=u+y^2,\ uv=n^3+2$。本页给出可以在两方向上使用的整变换，对特定分支给出精确产生公式、算术必要条件及若干无限递推障碍。现有结果含真实整数种子，没有无穷多点的结论。

## 1. 一个自由整数和辅助行列式

设 $n,u,v$ 为任一整数因子对，$uv=n^3+2$。取自由整数 $m$，记
$$
 r=n^2-mu,\qquad s=v-mn,\qquad
 t=(r^2+2n)/u,\qquad d=mt-s^2 .
$$
因 $r^2+2n\equiv n(n^3+2)\bmod u$，这些量全是整数。恒有
$$
 nr+2=su,\qquad ns-mr=t,\qquad nt-rs=2m,\qquad
 -u^2d=r^3-2n^3+6nr+4.
$$
最后一项是 $N(r-n\theta+\theta^2)$，其中 $\theta=\sqrt[3]2$。故 $d\ne0$，因 $\theta^2$ 的系数为 1。若已有
$\alpha\beta=n+\theta,\ N\alpha=u,\ N\beta=v$，记 $\xi^\#=N(\xi)/\xi$。则
$$
  r-n\theta+\theta^2=(n+\theta)^\#-mu
   =\alpha^\#(\beta^\#-m\alpha),\qquad
  d=-N(\beta^\#-m\alpha),\qquad
  (\beta^\#-m\alpha)\beta=s-m\theta.
$$
上述三个整数 $m,s,t$ 通过以下公式恢复整点候选，
$$
 \begin{aligned}
 n&=(2m^2-st)/d,&
 r&=(2ms-t^2)/d,\\
 v&=(2m^3-s^3)/d,&
 u&=(4m^3-4s^3-6ds+t^3)/d^2 .
 \end{aligned}                                                    \tag{1}
$$
事实上前两式解线性方程得到，第三式来自 $v=mn+s$。第四式用 $mu=n^2-r$ 或 $tu=r^2+2n$ 化简即可。若 $m=t=0$ 则 $n=r=0$，从 $su=2$ 也得同式。反之，对任意整数 $m,s,t$ 满足 $d=mt-s^2\ne0$，(1) 给出的有理量总满足 $uv=n^3+2$。一行验证为
$$
 (t+s\theta+m\theta^2)(s-m\theta)=-d(n+\theta),
 \quad N(t+s\theta+m\theta^2)=d^2u,\quad N(s-m\theta)=-dv.
$$
因此只要 (1) 给出整数 $n,u,v$，真实平方条件等价于
$$
 (dy)^2=(2d-4)m^3+(4-d)s^3+6ds-t^3 .                              \tag{2}
$$
右端本身是整数平方即可，因为它已经是 $d^2$ 乘整数。此等价保留全部素位。

自由整数 m 的改变无须重复作三次数域分解。若把 m 增加 k，则
$$
 (r,s,t,d)\mapsto
 (r-ku,\ s-kn,\ t-2kr+k^2u,\ d+3kt-3k^2r+k^3u).
$$
当 $n>0$ 时，最后一项作为 k 的多项式在实数上严格单调，导数为 $3((r-ku)^2+2n)/u$。故每个指定 d 至多产生一个 m。对于 $u>0,n>0$，$v>u$ 的正平方分支，若 $d=2$ 且 $n\asymp X,\ u\asymp X^{1+\delta}$，$0<\delta<1/2$，则
$$
 |r-\theta n|\ll X^{2\delta}+1.
$$
事实上 $r^3+6nr=2n^3-2u^2-4$，先得 $r\asymp X$ 再用立方差。故在原短区间计数中这一 d 分支是极薄的约束，不能把全体三元组的量级替代它的量级。

## 2. 消去最高次项后的双向整数公式

式 (2) 在 $d=2$ 时消掉 m 的三次项。由于 v 为整数，s 必为偶数。再由 u 为整数可知 t 也是偶数。写 $s=2a,\ t=2b$，则
$$
 mb=2a^2+1,\qquad
 y^2=2(2a^3+3a-b^3).
$$
所以 y 偶，$y=2c$，且 $m,b,a$ 均为奇数。得到精确问题
$$
 \boxed{\qquad b\mid 2a^2+1,\qquad 2c^2+b^3=2a^3+3a.\qquad}        \tag{3}
$$
反向无需再做任何整除。给定 (3)，置 $m=(2a^2+1)/b$，直接有
$$
 \begin{aligned}
   x&=2ab-m^2,\qquad y=2c,\qquad z=m^3-4a^3-4c^2,\\
   \alpha&=m+b\theta+a\theta^2,\qquad \beta=m-a\theta^2,\\
   \alpha\beta&=m^2-2ab+(mb-2a^2)\theta=-x+\theta,\\
   N\beta&=m^3-4a^3,\qquad N\alpha=m^3-8a^3-6a+2b^3=z .
 \end{aligned}
$$
于是 $z(z+y^2)=2-x^3$，且使用此 m 的行列式确为 2。例 $a=1,\ b=-3,\ c=4,\ m=-1$ 给 $x=-7,\ y=8,\ z=-69$。反向换根 $z\mapsto-z-y^2$ 得 $z=5$，但换根后不保证仍保持 $d=2$。

额外的平方素因子约束来自恒等式
$$
 (2a^3+3a)^2+2=(a^2+2)(2a^2+1)^2 .
$$
代入 (3)，因 b 为奇数，得
$$
                b^2\mid 2c^4+1,\qquad b\mid c^2-a.
$$
后一式还来自 $2(c^2-a)=b(am-b^2)$。这说明若尝试先给出 $c$ 再造 $b$，需要一个真正的平方因子。

## 3. 含大尺度的上界及薄区的真实方向

在 $n,u>0,\ n\asymp X,\ u\asymp X^{1+\delta},\ 0<\delta<1/2$ 上，$d=2$ 要求
$m\asymp X^{1-\delta}$、$a=s/2\asymp X^{1-\delta}$、$b=t/2\asymp X^{1-\delta}$。这是由 §1 的 r 界及 $s=(nr+2)/u,\ t=(r^2+2n)/u$ 直接代入。因此这条分支总样本数已经至多
$O_\epsilon(X^{1-\delta+\epsilon})$，因为每个 a 可选的有符号 b 仅有 $O_\epsilon(X^\epsilon)$ 个。

还有一个更强的算术削减。由
$$
        n=m^2-2ab,\qquad mb=2a^2+1
$$
消去 b 得
$$
       m^3-4a^3=mn+2a .
$$
记 $A=X^{1-\delta}$，此处
$$
 \left|\frac m a-\sqrt[3]4\right|
      \ll X^{-1+2\delta},\qquad
 m\mid2a^2+1,\quad a,m\asymp A .
$$
这些都是分支自身强制的条件，特别是中心为不可约三次无理数。主文 [移动方向](../Moving_Direction.md) 处理的是 $x/y$ 近小高度有理数，不能直接代入此处。


## 4. 该分支的初等稀疏性和局部限制

对 (3)，因 $a,b,m$ 均奇，$\gcd(a,b)=1$。模 $k=2a^2+3$ 有 $2c^2\equiv-b^3$，且 $(b,k)=1,\ k\equiv5\bmod8$。故 Jacobi 符号
$$
 1=\left(\frac{-2b}k\right)
   =-\left(\frac{k}{|b|}\right)
   =-\left(\frac2{|b|}\right).
$$
所有 $|mb|$ 的素因子 p 满足 $(-2/p)=1$，所以都为 $1,3\bmod8$。因此
$$
             |b|\equiv3\bmod8,\qquad |m|\equiv1\bmod8.
$$
这也排除了 $b=\pm1$。

进一步在 §3 的范围内，**即使不判平方**，实际 $d=2$ 候选也仅有
$$
                            O(X^\delta) .                         \tag{4}
$$
这里 $a,b,m>0$。用行列式关系写出对称矩阵
$$
    M=\begin{pmatrix}m&2a\\2a&2b\end{pmatrix},\qquad \det M=2 .
$$
它是正定整矩阵，且等价于 $\operatorname{diag}(1,2)$。为自足，取最小正二次型值的本原向量作为第一基向量，补成整数格基，第二向量加第一向量的整数倍，把非对角元约到首对角元一半以内。若首对角元为 l，行列式至少 $3l^2/4$，故 $l=1$，非对角元必零。因此可写成
$$
 m=p^2+2q^2,\qquad 2a=pR+2qS,\qquad 2b=R^2+2S^2,\qquad pS-qR=\pm1 .
$$
重要的是该式中的非对角元为 $2a$。设 $\lambda=2a/m$，则
$$
 |R-\lambda p|=2|q|/m,\qquad |S-\lambda q|=|p|/m.
$$
又由 §3，$|\lambda-\theta|\ll X^{-1+2\delta}$。若 $|p|\ge|q|$，则既约分数 $R/p$ 分母绝对值 $\asymp\sqrt A$，与 $\theta$ 相差
$O(X^{-1+2\delta}+1/A)$。反之使用 $S/q$。这些既约分数两两间隔 $\gg1/A$，故仅有 $O(1+X^\delta)$ 个。给定第一种分数及符号，$(p,R)$ 确定，第二对 $(q,S)$ 由行列式 $\pm1$ 唯一到加上 $(p,R)$ 的整数倍，因 $|q|\le|p|$ 只剩常数次选择。另一种分数同理。最后每个矩阵由 (1) 至多给一组，证得 (4)。

## 5. 所有小行列式的统一上界

设 $0\le\delta<1/2,\ n\asymp X,\ u\asymp X^{1+\delta}$ 都正，取
$1\le D\le X^{1-2\delta}$。不要求 $v-u$ 为平方。则所有有标记的整数因子对统一满足
$$
 \#\{(n,u,v,m): uv=n^3+2,\ 0<|d|\le D\}
       \ll_\epsilon D^2 X^{\delta+\epsilon}.                       \tag{5}
$$
计数中 $n,u$ 受本段首行的范围限制。固定 $\delta>0$ 时这给出了对任意固定小行列式集合的很短清单。证明只在下面的分母下界使用 [Roth 定理](https://www.math.uh.edu/~minru/fields/roth.pdf#page=1)，由此常数未有效化。

记 $A=X^{1-\delta},\ L=D X^{-1+2\delta}$。由 §1 的末项等式可知
$|r|\ll X$，因 $r^3+6nr$ 的两项同号，且 $|d|u^2\ll X^3$。故 $m=(n^2-r)/u\asymp A$。由 $2m^3-s^3=dv$，
$$
               \lambda=s/m,\qquad |\lambda-\theta|\ll L .
$$
这里不用 s 为正，因 $\lambda^2+\theta\lambda+\theta^2$ 在实轴有统一正下界。要数的整数矩阵对应二次型
$$
 \mathcal Q(x,y)=m(x+\lambda y)^2+(d/m)y^2 .
$$
设 $H=A^{1/2}D^{-1/4}$。由 Dirichlet 逼近，取 $(p,q)=1,\ 1\le q\le H$ 使
$$
    |p+\lambda q|\ll H^{-1},\qquad
    |\theta+p/q|\ll L+(Hq)^{-1}.
$$
总有 $H^{-2}\le L$。Roth 对固定三次无理数 $\theta$ 给出
$\left|\theta+p/q\right|\gg_\eta q^{-2-\eta}$，故
$$
                    q^{-1}\ll_\eta X^\eta\sqrt L                 \tag{6}
$$
对任意 $\eta>0$ 成立。若右侧由 L 项主导，直接比较。若由 $1/(Hq)$ 主导，则 $q^{1+\eta}\gg H$，同样得到 (6)。按 $q\asymp Q,\ Q\le H$ 分组，间距给出本原 $(p,q)$ 的选择数至多
$$
                O(1+LQ^2+Q/H)=O(1+LQ^2).
$$

对每个 $(p,q)$ 固定一组补基 $(P,R)$，使 $pR-qP=1$。在新基下记二次型矩阵为
$\left(\begin{smallmatrix}z&l\\l&c\end{smallmatrix}\right)$，其中
$$
 |z|=|\mathcal Q(p,q)|\ll\sqrt D,\qquad
 zc-l^2=d,\qquad m=z R^2-2l R q+c q^2 .
$$
只须上界所有可能的新矩阵个数，因由 (1) 可唯一反解原三元组。

若 $z\ne0$，利用
$$
       (zR-lq)^2=zm-dq^2\ll \sqrt D A
$$
有 $O(A^{1/2}D^{1/4}/Q)$ 种 l，该上界大于等于常数量级。固定 $z,l$，由 $0<|zc-l^2|\le D$ 可选 c 至多 $O(D/|z|)$。因此本组贡献
$$
 \ll (1+LQ^2)\frac{A^{1/2}D^{1/4}}Q D\log(2D).
$$
用 (6) 和 $Q\le H$，两项中的因子分别满足
$$
 A^{1/2}D^{1/4}/Q\ll_\eta X^\eta D^{3/4} X^{\delta/2},\qquad
 L Q A^{1/2}D^{1/4}\le LA=D X^\delta.
$$
若 $z=0$，则 $d=-l^2$，有 $O(\sqrt D)$ 种 l。此时用 m 的范围控制 c，得 $O(1+A/Q^2)=O(A/Q^2)$ 种，计本组
$$
 \ll (1+LQ^2)\sqrt D\, A/Q^2
       \ll_\eta X^{2\eta} D^{3/2} X^\delta .
$$
这一步覆盖负平方行列式的退化，不需要宣称相应的二次根互相分离。合并对数个 Q 段，取 $\eta$ 足够小即得 (5)。

## 6. 构造边界

对 (3) 固定 $b\ne0$，所得 $2c^2=2a^3+3a-b^3$ 的三次式无重根。固定 $m\ne0$，得到
$$
 2m^3c^2=P(a):=m^3 a(2a^2+3)-(2a^2+1)^3 .
$$
其导数是 $3(2a^2+1)(m^3-4a(2a^2+1))$，若有重根则 $4a^4+8a^2-1=0$ 且 $m^6=160a^2-16$，与 m 有理冲突。故前一情形是亏格一曲线，后一情形为亏格二曲线。各自由 Siegel 整点定理只给有限多解，固定任一参数后单线迭代无法推出无限性。

这一分支改变了平方方程的形状，并给出从 (3) 到原式的逐点精确构造。计数 (4)–(5) 是进入此类构造之前的上界，没有给任何新点的存在下界。若要求正面产生大量点，需要利用大行列式或额外的平方偏差。


## 7. 整数验算

[复现脚本](verify_determinant.py) 以纯整数运算核查了 8052 组行列式、反解、移位和差值公式。对 $|a|\le3500$ 遍历 $2a^2+1$ 的所有带符号除数共 119118 对，逐一复核 (3) 对应的因子对，再作完全平方判别。仅得到 §2 所列一组 $(a,b,m,x,|y|,z)=(1,-3,-1,-7,8,-69)$。计算只用该参数截断，不能当成原曲面上相同高度的穷尽。
