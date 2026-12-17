# 固定既约分子的全部短频与局部正性

## 1. 结论及归一化

取 $F=x^3+y^2z+z^2$，$e(v)=\exp(2\pi i v)$，$e_q(v)=e(v/q)$。定义
$$
 \mathcal C_q(a,h)=q^{-3}\!\sum_{x,y,z\bmod q}
       e_q\!\left(a(F(x,y,z)-2)+hy\right),\qquad
 C_q(a)=\mathcal C_q(a,0),\qquad (a,q)=1.
$$
与 [X.67](../../phase_10_continuation/proofs/First_Harmonic.md) 比较，$\sum_a^*\mathcal C_q(a,h)=G(q,h)/q$。本页从头到尾允许分子 a 固定。对所有 $q\ge1,\ h\in\mathbb Z$，任意 $\eta>0$，
$$
       |\mathcal C_q(a,h)|\ll_\eta
            q^{-4/3+\eta}(q,h)^{1/3}.                               \tag{F1}
$$
在零频另有更好的逐素幂界
$$
            |C_{p^\nu}(a)|\le C\,p^{-13\nu/12}                      \tag{F2}
$$
其中 C 为绝对常数，包括 2、3 两处。

令 $Y=T^3,\ \widehat g(\xi)=\int g(v)e(-\xi v)\,dv$，$g\in C_c^\infty(\mathbb R)$ 固定。定义
$$
 E_q(a)=\sum_{h\ne0}\mathcal C_q(a,h)\widehat g(hY/q).
$$
则一致地有
$$
 |E_q(a)|\ll_{\eta,g}T^{-3}q^{-1/3+\eta},\qquad
 |E_q(a)|\ll_{\eta,g,A}T^{-3}q^{-1/3+\eta}
                      \min(1,(q/T^3)^A)\quad(A>0).                  \tag{F3}
$$
特别地 $q\le T^4$ 时
$$
 |E_q(a)|\ll_{c,g,\sigma}T^{-c}q^{-1-\sigma}
       \quad\left(0<\sigma<1/12,\quad 0<c<1/3-4\sigma\right).
                                                                       \tag{F4}
$$
可取 $\sigma=1/30,\ c=1/6$。若 g 实则 $E_q(-a)=\overline{E_q(a)}$，对称性来自对 h 换号。若 $\int g=1$，则总系数为 $C_q(a)+E_q(a)$，一般为 $\widehat g(0)C_q(a)+E_q(a)$。

实支集上若 $(X,V,Z)\mapsto(X,V,F(X,V,Z))$ 为一一光滑坐标且 $F_Z>0$，可取
$W=f(F)g(V)r(X)F_Z$。这里应使三函数直积支集的整个逆像分支都在该坐标片内。此时
$\int W e(tF-\xi V)\,dX\,dV\,dZ=(\int r)\widehat f(-t)\widehat g(\xi)$。
当 $\int r=\int g=1$ 时正好得到以上系数，且与弧内参数 t 分离。若 $F_Z<0$，体积权用 $|F_Z|$。仅对直积再作一刀不分离的截断，一般会破坏该等式。

## 2. 四次加线性项的单位壳

先证对单位 b、任意整数 d、$k\ge1$，
$$
 \left|p^{-k}\sum_{u\bmod p^k}^{*}e_{p^k}(bu^4+du)\right|
                 \ll p^{-k/2}.                                     \tag{F5}
$$
在 $k=1,\ p>3$，完整和的界为 $3\sqrt p$，例如由 [Haessig–Rojas-León 第 3 页](https://arxiv.org/pdf/1008.0408#page=3) 所述四次 Airy 层秩 3、点态纯权 1 得到，删 0 只增加 1。$k=1,\ p=2,3$ 平凡界足够。

设 $k\ge2$，写 $P(u)=bu^4+du,\ r=\lfloor k/2\rfloor$。按 $u\bmod p^{k-r}$ 分块，将高 r 位求和，低位必须满足
$$
                 P'(u)=4bu^3+d\equiv0\bmod p^r.                   \tag{F6}
$$
当 $p>3$，(F6) 在单位剩余类上至多有三个模 $p^r$ 的根，因为 $P''(u)=12bu^2$ 为单位。若 $k=2r$，直接得 (F5)。若 $k=2r+1$，在任一这样的根 $u_0\bmod p^r$ 上，将低位写成 $u_0+p^r v,\ v\bmod p$。模 $p^{2r+1}$ 有
$$
 P(u_0+p^rv)\equiv P(u_0)+p^{2r}
        \left((P'(u_0)/p^r)v+6bu_0^2v^2\right).
$$
其中 $3r\ge2r+1$ 已覆盖 $r=1$。二次系数为单位，v 和的模为 $\sqrt p$，补回高 r 位的 $p^r$，每根给 $p^{k/2}$ 的未归一化上界。

对 $p=2,3$，只需证明 (F6) 的单位根数在所有 r 一致有界。若 $p=2,\ r\le2$ 用平凡界。若 $r>2$，除非 $4\mid d$ 否则无根；除 4 后在模 $2^{r-2}$ 上单位群的立方为自同构，故最多一个根，回到模 $2^r$ 至多四个。若 $p=3$，4b 为单位，模 $3^r$ 单位群的立方核至多三元。也可直接看 $u^3\equiv1\bmod3^r$ 强制 $u\equiv1\bmod3$，且 $v_3(u^2+u+1)=1$，故 $u\equiv1\bmod3^{r-1}$（$r\ge2$）。于是两处由高 r 位正交直接得归一化上界 $4p^{-r}$，奇数 k 损失的 $\sqrt p\le\sqrt3$ 吸入绝对常数。这里没有假定小素数处二阶导数可逆。

## 3. 四次和的退化层

任意素数 p、$\nu\ge1$、单位 b，记 $H=\min(v_p(h),\nu)$，规定 $v_p(0)=+\infty$。断言
$$
 \left|p^{-\nu}\sum_{y\bmod p^\nu}e_{p^\nu}(b y^4+hy)\right|
       \ll p^{-\nu/2+\min(H/3,\nu/4)}.                              \tag{F7}
$$
令 $t_0=\lceil\nu/4\rceil$。对 $p^{t_0}\mid y$，四次项消失，贡献恰为
$p^{-t_0}\mathbf1_{H\ge\nu-t_0}$。非零时由 $t_0\ge\nu/4$ 得
$-t_0\le-\nu/2+(\nu-t_0)/3$，同时 $-t_0\le-\nu/4$，合于 (F7)。

余者按 $v_p(y)=t<t_0$ 分壳。写 $y=p^t u$，u 为单位。若 $H<3t$，提出 $p^{H+t}$ 后剩余模数为 $p^{\nu-H-t}$，指数至少 2，线性项系数为单位，四次项系数被 p 整除。沿最高位平移相消，此壳贡献零，连 2、3 两处也成立。若 $H\ge3t$，提出 $p^{4t}$，剩余指数 $k=\nu-4t\ge1$。壳贡献为
$$
 p^{-t}p^{-k}\sum_{u\bmod p^k}^{*}
           e_{p^k}(bu^4+(h/p^{3t})u).
$$
由 (F5) 其模至多 $C p^{-\nu/2+t}$。在 $0\le t<\nu/4,\ t\le H/3$ 上这是几何级数，合计至多 $2C p^{-\nu/2+\min(H/3,\nu/4)}$，没有 $\nu$ 的额外损失。证毕。

## 4. 其余单项式和与配方

对 $j=2,3$ 及单位 b，一致地有
$$
 \left|p^{-\nu}\sum_{x\bmod p^\nu}e_{p^\nu}(b x^j)\right|
           \ll p^{-\nu/j}.                                        \tag{F8}
$$
若 $p\nmid j$，当 $\nu\ge2$ 时单位部分沿最高位平移为零。其余部分在 $\nu\le j$ 时给 $1/p$，在 $\nu>j$ 时给 $p^{-1}$ 乘 $\nu-j$ 层的归一化和。素数层用非平凡 j 次幂特征的 Gauss 和，界为 $(j-1)p^{-1/2}$。若 $p\mid j$，只有两对小素数。对 $\nu>2v_p(j)+1$ 将单位 x 平移 $p^{\nu-1-v_p(j)}$，一阶项给非平凡 p 次单位根，二阶以上都被 $p^\nu$ 整除。按 x 模 p 分类即相消。非单位部分仍可递推，有限首层吸收进常数。由此包括 $p=3,j=3$ 的非驯情形。

若 p 奇，令 $u=a/4\bmod p^\nu,\ w=2z+y^2$，则局部和除常数 $e_{p^\nu}(-8u)$ 外正是三项归一化和的乘积，分别对应
$4ux^3,\ uw^2,\ -uy^4+hy$。由 (F7)、(F8)，
$$
 |\mathcal C_{p^\nu}(a,h)|
      \ll p^{-4\nu/3+\min(H/3,\nu/4)}.                              \tag{F9}
$$

当 $p=2$，将原平均提升为模 $M=2^{\nu+2}$ 的平均，指数分子改为
$a(4x^3+w^2-y^4-8)+4hy$。给定 y，原 z 的均匀平均对应 $w\equiv y\bmod2$ 的均匀平均，故改成全 w 平均时乘 $1+(-1)^{w+y}$。展开为 $\epsilon=0,1$ 两项，各为三个归一化和的乘积：

- $4a x^3$ 一项的模数约成 $2^\nu$，界 $O(2^{-\nu/3})$。
- $aw^2+\epsilon\,2^{\nu+1}w$ 一项可在模 M 上平移配方，因为 $2a b\equiv\epsilon 2^{\nu+1}\bmod M$ 有解。由 (F8) 界 $O(2^{-(\nu+2)/2})$。
- $-a y^4+h_\epsilon y$ 一项取 $h_\epsilon=4h+\epsilon\,2^{\nu+1}$。有
$$
 \min(v_2(h_\epsilon),\nu+2)\le H+3.
$$
因为 $H<\nu-1$ 时左端为 $H+2$，而 $H\ge\nu-1$ 时右端已不小于 $\nu+2$。故 (F7) 给界 $O(2^{-\nu/2+\min(H/3,\nu/4)})$。

相乘后亦得 (F9)，没有遗漏奇偶耦合项。当 $h=0$ 时 (F9) 的指数恰为 $-13\nu/12$，故 (F2) 成立。由 CRT，分解到每个素数幂时 a、h 各乘该处同一个单位，H 不变。因此实际上有
$$
 |\mathcal C_q(a,h)|\le C_1^{\omega(q)} q^{-4/3}
       \prod_{p^\nu\parallel q}p^{\min(v_p(h)/3,\nu/4)} .            \tag{F10}
$$
用 $C_1^{\omega(q)}\ll_\eta q^\eta$ 即得 (F1)。

## 5. 合并全部非零短频

固定 $B>1$。正、负两侧频率由同一上界处理。对 $A\ge0$，
$$
 \begin{aligned}
 \sum_{h\ne0}(q,h)^{1/3}|\widehat g(hY/q)|
 &\ll_{g,A,B}\min(1,(q/Y)^A)
         \sum_{d\mid q}d^{1/3}\sum_{k\ge1}(1+kdY/q)^{-B}\\
 &\ll_{g,A,B}\min(1,(q/Y)^A)\frac qY\sum_{d\mid q}d^{-2/3}.
 \end{aligned}
$$
第一行由 Schwartz 衰减取 $A+B$ 阶并使用 $(q,h)^{1/3}\le\sum_{d\mid(q,h)}d^{1/3}$。第二行由单调积分比较，适用于 $q/Y$ 任意大小。由除数函数界和 (F1) 即得 (F3)，其中两处小指数总和重记为 $\eta$。最后
$$
 q^{1+\sigma}|E_q(a)|\ll T^{-3}q^{2/3+\sigma+\eta}
           \le T^{-1/3+4\sigma+4\eta}.
$$
选足够小的 $\eta>0$ 得 (F4)。

## 6. 局部基准的正性和可和性

记
$$
 D_{p^\nu}(n)=p^{-2\nu}\#\{\boldsymbol v\bmod p^\nu:
                     F(\boldsymbol v)\equiv 2+n\bmod p^\nu\}.
$$
由加性正交性，
$$
 D_{p^\nu}(n)=1+\sum_{j=1}^\nu\sum_{a\bmod p^j}^{*}
                      C_{p^j}(a)e_{p^j}(-na).
$$
(F2) 给出
$\sum_{j\ge1}\sum_a^* |C_{p^j}(a)|\ll p^{-1/12}$，一致于 p。故各 p 处极限在 n 上一致收敛，而且对所有大素数 $D_{p^\nu}(n)=1+O(p^{-1/12})$。这条粗界不足以直接作全素数乘积的绝对估计。[Walsh §2](Walsh.md) 的局部增量界通过先求单位和获得更强的 $O(p^{-\lceil j/12\rceil})$，适用于其正插值。

正下界也对所有 $p,\nu,n$ 一致。若 p 为 2、3 或 $p\equiv2\bmod3$，模 p 取 $y=1,z=0,x^3=2+n$，此时 $F_z=1$。特别对 2、3 已有 $D_{p^\nu}(n)\ge p^{-2}$。当 $p>3,\ p\equiv2\bmod3$ 时，立方置换给 $p^2$ 个模 p 解，至多一个奇点。对 $p>3,\ p\equiv1\bmod3$，模 p 使用 (W3) 首层的显式常数 $6/p$，故平滑点数至少 $p^2-6p-1$。这里模 p 奇点只能为原点，由 $3x^2=2yz=2z+y^2=0$ 看出。每个平滑点逐层恰有 $p^2$ 个提升。因此
$$
              \inf_{p,\nu,n} D_{p^\nu}(n)\ge
              \min(1/4,1/9,1-6/7-1/49)=1/9 .
$$
一致的上界由 (F2) 的几何级数得到。以上估计允许每个分子单独变化，但 (F4) 是系数逐项界。它不能单独推出低成本正插值的存在，也没有把逐项小量在全部分母和分子上绝对累加成 $o(1)$。
