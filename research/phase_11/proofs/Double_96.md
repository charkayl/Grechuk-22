# XI.4　完成第十阶段暂停的 n=21 审查

**B 级。** 单端排除为特征零与三进手证。计数应用为 Conditional，保留 [X.130](../../phase_10_continuation/proofs/Double_Curves.md) 的整数 abc、四项 HA（有例外）、Siegel、前驱图与高倍有限性输入。普通整点集未受此项计数上界覆盖。

精确结论为 X.130 定义的四纤维非平凡倍点回整的不同输入输出点对，以 $|x_{\rm out}|\le B,\ B\ge2$ 截断，总数 $O(B^{1/96})$。没有统一计算隐常数。

完整局部证明由 [X.138](../../phase_10_continuation/proofs/Local_Log_Derivatives.md)、[X.139](../../phase_10_continuation/proofs/Local_Disc_Budget.md)、[原续稿](../proofs/Local_Disc_Extract.md) §1、§2 (c) 后两式、§9 和 [独立逐式证明](../agent_geo/n21.md) 组成。只在本期采纳这些部分，未将 §3–8 转为已证。

复核要点如下。单端 $eJ^2=4X^3+8+cL^4,\ J\mid X^2,\ \deg L=n=21$ 强制 $w=20,\deg F=4,\deg G=0$。X.139 的亏缺闭盘满足 $3f<W$。续稿 §1 给 $9\mid N,\ N\le W\le20$，故 $N=9,18$，且 C 不为零，否则 $W\ge8N/3$。严格导数比较时，将 $x=\bar X$ 各根上 $k=2i$ 的 i 累加得整数 s。局部对数导数给 $k<2i\Rightarrow k\le2i/3$，$k=2i\Rightarrow d\ge2i,h=0$。于是 $3\mid s$，而 $W-f-N/3\le s\le(5N/3-W+f)/2$ 迫使分别为 4、8，矛盾。

等范数时 $R=3^{-1/2}$，j 为立方。稳定盘若 $W=N$ 可消去半径，若 N 奇则用外部因子 N 与 W 次幂之比消去半径。两者均给赋值为奇数一半、每个共轭比剩余为 1 的代数数 u。令 $d=[\mathbb Q_3(u):\mathbb Q_3]$，取 $r=3^{v_3(d)}$，则 $\binom dr$ 为单位，r 次初等对称函数赋值为非整数，矛盾。$N=18$ 只能稳定且 $W=18$。$N=9$ 不能稳定，故由共轭盘互不交得 $W=9,\ f\le2$。两立方约化给 $6\le M\le5$，亦矛盾。没有把代数闭包上的盘误认为自动在基域上稳定。

结合 [X.131](../../phase_10_continuation/proofs/Double_Expansion.md) 及 $3\mid n,\ 4\mid w,\ 5n/6+1/2\le w\le n-1$，n=24 无候选，27 仅 w=24，故输出极阶 $16n/3-2w=96$。$n\ge30$ 时至少 102。单端取有界分母有理参数，双端固定单位陪集贡献 $O(\log B)$。对 X.130 的固定有限条曲线求和即得。另见 [第二次审查](../agent_lit/recheck.md)。
