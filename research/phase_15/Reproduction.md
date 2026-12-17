# 第十五阶段复算

在仓库根目录运行完整的第十五阶段校验，命令和依赖见[复现指南](../../verification/README.md#phase-xv)。使用 Python 标准库即可单独运行下列十项。请从本阶段目录启动，启用断言，逐行对照 checks 中对应的 *.expected.txt 数学输出。check_identities 对应 identities。输出相等仅验证指定计算。

~~~powershell
python -B scripts/check_identities.py
python -B scripts/prime_phases.py
python -B scripts/tubes.py
python -B scripts/homogeneous.py
python -B scripts/moving.py
python -B scripts/secant_seed.py
python -B scripts/secant_sharp.py
python -B scripts/secant.py
python -B scripts/secant_free.py
python -B scripts/final_crosscheck.py
~~~

- checks/witnesses.csv 与 [XIV 表](../phase_14/checks/final/witnesses.csv) 字节一致，SHA256 为 cbf7afdeda34efa248bb06aabf6ec5ffc67c3761748f21d443462bb0df1c20f3。check_identities 先核哈希。由表独立重建 2198 个三元组及 1099 个带号二元组。见证表只能证明所列下界。38 和 100 的穷尽性依赖 XIV 所继承的原覆盖证明。
- check_identities 包含正核 43 段有理数证书、齐次可达常数的小盒检验、局部根数和缩放恒等式的抽查。高斯数值截断仅为符号抽查。原齐次稿的有理运算还见 homogeneous，真实因子管式恒等式见 tubes 与 secant_sharp。
- moving 独立检查已知点对、三个指定种子、范数变换和短管有理余式。secant_seed 另验特殊种子，secant 与 secant_free 完整复跑需要较长时间。各自条件见 [割线图](Integral_Secant_Graph.md) 和 [反审](Independent_Audit.md)。
- 运行 `python -B scripts/final_crosscheck.py` 与 [末轮数学输出](checks/final_crosscheck.expected.txt) 比较。包含 36 组素平方全周期平均、模 25 与 529 的完整因子同余分布、663 组数域验算、两种 Pell 符号和切向小盒。因子同余分布用全部模类三元组，不能当作真实截断因子样本的分布。
