# 原整点和任意精度系数同余仍可同时误判

沿用 [XIII.57](Trace_Mod9.md) 与 [XIII.56](Remaining_Contact.md)。对每个整数 $h\ge1$，有一组不同的有理及实二次系数，满足 X.35 (39) 的线性关系、全部已列的 XIII.57 条件与确切范数关系，在给定参数处给出原方程整数点，同时使 (38) 的全部系数在二阶环内模 $3^h$ 成立。但 (38) 不是恒等式。这是局部同余方法的限制。

## 构造

取
$$
 A=3^h\sqrt3,\quad C=-A,\quad t=A^2,\quad e=-t,\quad M=1/4,\quad B=0,\quad
 p=\bar p=4/(1-t),\quad Q=\bar Q=4/(2+t).
$$
直接满足 (39)，且 $ij-9M^2$ 是 3 进单位。令
$$
 l=Q-1-p/4=\frac{t(t-4)}{(2+t)(1-t)},\qquad
 F=e^2-l^2/4,\quad D=2e^3,\qquad r=1/(2A^3).
$$
有 $r\bar r=M/e^3,\ \bar r/r=-1$。取 $S=e^{3/2}\bar r$，则 $S^2=-1/4$。以 U、V 表示 X.35 的缩放变量，有
$$
 U=pS^3+QS+M/S=lS,\qquad V=U(M/S)=-U.
$$
所以
$$
 y=(U+V)/e^{3/2}=0,\quad x=(UV+F)/e^2=1,\qquad
 K=(A U^2+C V^2+D)/e^3=2,\qquad z=1.
$$
即使 $e<0$ 也只需在代数闭包中选平方根，恢复的原坐标均为有理整数。$D\ne0$，$D^2+4F^3-8e^6=4(F^3-e^6)\ne0$，因 $l\ne0$。此外 $-e(A-C)^2=4t^2$ 为平方。

## 同余与非恒等性

在 $\mathcal R=\mathbb Z_3[A]$ 中模 $3^h$，有 $t,D,F,e\equiv0,\ p\equiv4,\ Q\equiv2$。不能把 A 本身也约成零，但
$$
       (A(U^2-V^2)+D)^2\equiv0
$$
确因 $A^2=t$ 而成立。令 $W=S+1/(4S)$，则
$$
        U\equiv4SW^2,\quad V\equiv W^2/S,\quad
        U+V\equiv4W^3,\quad UV\equiv4W^4.
$$
因此 $4(UV+F)^3-(U+V)^4\equiv0$，(38) 的每个系数模 $3^h$ 成立。

在特征零，变换 $S\mapsto M/S$ 交换 U、V。两次 (38) 的残差相减，给出
$$
                     4AD(U^2-V^2)\ne0
$$
因为 U 的最高次数为三，V 的最高次数为一。因此恒等式不成立。这个反例允许系数随精度改变，实质上逼近 $e=0$ 的退化输入。它不否定对固定系数作精确检验，或对非退化系数给统一赋值界的可能性。
