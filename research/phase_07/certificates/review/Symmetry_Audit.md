# 本阶段 对称变形的符号和适用范围

设 $A^*\omega=-\omega$，$f\circ\iota=A\circ f$，源向量场 $V$ 满足 $d\iota(V)=\lambda V\circ\iota$。令 $J\delta(T)=dA_{f(\iota(T))}\delta(\iota(T))$。若 $J\delta=-\delta$，对 $h=\omega(df(V),\delta)$ 有 $h\circ\iota=\lambda^{-1}h$。反辛和反变各提供一个负号，彼此消去。若 $J\delta=\delta$，则 $h\circ\iota=-\lambda^{-1}h$。

- Laurent 源取 $V=T\partial_T$。$\iota(T)=c/T$ 时 $\lambda=-1$，反变的 $h$ 若为常数，就在特征不为 2 时等于零。$\iota(T)=-T$ 时 $\lambda=1$，常值 $h$ 不因符号而消失。抽象例子为 $A(x,y)=(x,-y)$、$f(T)=(0,T)$、$\delta(T)=(1/T,0)$、$\omega=dx\wedge dy$，给反变 $\delta$ 及 $h=-1$。
- 本曲面的 $a=b>0$ 类型若取 Laurent $\iota(T)=-T$，则两种指定对合都没有固定模型。$y$ 变号要求 $x$ 偶、$y$ 奇，故 $a,b$ 奇偶不同。Vieta 要求 $x,y$ 偶、$w=2z+y^2$ 奇，但当 $a=b$ 时从 $x^3+w^2/4-y^4/4=2$ 比较最高极点，$w$ 必有偶极阶 $2b$ 抵消 $y^4$。若 $a=b=c=b>0$，$w,z'$ 的极阶均为 $2b$。
- 多项式源取 $V=\partial_T,\ \iota(T)=-T$，有 $\lambda=-1$。在 $a=2m,\ b\le m+1,\ c=3m$ 中，若 $2b<3m$，则 $\deg w=3m$，用 $dx\wedge dy/w$ 得 $\deg h\le 2m+b-1-3m\le0$。$2b>3m$ 时 $y^2z$ 的最高项不能抵消。$2b=3m$ 的唯一正整数边界为 $m=2,b=3$；即使 $w$ 首项相消，改用 $dz\wedge dx/(2yz)$ 则 $\deg h\le a-b-1=0$。所以反变的 $h$ 为零。

若 $f$ 泛可分，$h=0$ 先给出 $\delta=a\,df(V)$，其中 $a$ 是源上的有理函数。缺少泛可分性时，特征 $p\ne2,3$ 也不能排除 $df\equiv0$。当三个导数没有共同零点时，$a$ 在源开集上正则。若还需推出 $aV$ 是保持次数的无穷小自同构，多项式源需至少有一处最高次数不被剩余特征整除以得 $\deg a\le1$；Laurent 源每端各须有一个满极阶的导数以得 $a$ 常数。否则导数阶数下降可使较高次的源向量场仍然保住坐标次数。

反变条件为 $a\circ\iota=-a/\lambda$。在 $\lambda=-1$ 的两种情形，$a$ 不变。若因共同导数零点而允许 $a$ 有极点，非固定点按 $\iota$ 成对，固定点用局部反射的奇坐标时，$a$ 的极点阶必须为偶数。这个条件只约束有理系数 $a$，不足以单凭奇偶性消除所有分支方向。需要结合实际公共零点阶数、首项和所选正规化的线性约束。
