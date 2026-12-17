# 复算与恢复

使用未优化的 Python 3.12，从本阶段目录运行。第一组只读检查不依赖其他阶段。

~~~powershell
python -B scripts/verify.py
python -B scripts/blind_check.py
python -B scripts/crosscheck.py
~~~

第一条核验两份预测登记、最终见证表的 SHA-256、全部三元组、200 个闭盒的计数和状态标签。第二、三条独立核对提升与模 13 枚举，第三条另含浮点 Gauss 相位测试。全库散列从仓库根目录运行 python -B verification/verify.py hashes 核对。

公开版以 [blocks.jsonl](blocks.jsonl) 和 [bigblocks.jsonl](bigblocks.jsonl) 收录两轮按左端点升序排列的分块。每行依次为左端、右端（不含）、源码摘要、四项计数、见证行、附加字段。首轮最后一项已用 null 代替耗时，第二轮为桶计数。原档分组摘要见[分桶复核](Audit_Large.md)。若另有原格式分块目录，脚本优先读取该目录，不与公开版数据混用。

需在同级保留 [phase_13](../phase_13/README.md)。下列头两项只读，后两项会重建表格，须在临时副本中运行。

~~~powershell
python -B audit_large.py --list-new
python -B audit_witness.py
python -B scripts/stats.py
python -B scripts/final_stats.py
~~~

使用 --cache 时需要自行重建相应缓存。可选的 python -B audit_model.py 另需 SciPy，仅复算模型。全库验证脚本会在临时目录比对统计结果，见[英文说明](../../verification/README.md#phase-xiv)。

## 重建筛选器

仅在独立副本中从空的 blocks、bigblocks 和 .build 目录开始。下列可选重扫开销较大，核对已知点无需执行。使用 Windows x86-64、Python 3.12 和 Zig 0.14.1，将 zig 加入 PATH。

~~~powershell
New-Item -ItemType Directory -Force .build,checks | Out-Null
$env:ZIG_GLOBAL_CACHE_DIR="$PWD\.build\cache"
$env:ZIG_LOCAL_CACHE_DIR="$PWD\.build\local"
zig cc -O3 -march=native -shared scripts/smooth.c -o .build/smooth.dll
zig cc -O3 -march=native -shared scripts/bucket.c -o .build/bucket.dll
python -B scripts/sweep.py
python -B audit_witness.py --cache
python -B scripts/big.py
python -B scripts/stats.py
python -B scripts/final_stats.py
python -B audit_large.py --cache
~~~

DLL 用 128 位中间积，Python 驱动使用 Windows 的低优先级线程池。大素数缓存约 780 MB，使用时还会有内存副本。仅按脚本规定的参数调用。本次实际每组至多 128 块、每块至多 524288 行，C 中 group 的自身上限更宽，不能用更长区间配同样缓冲区。复核后在 big.py 的调用前补了这一断言，未改变 C 核、已运行的分组或结果。请比较数学结果。
