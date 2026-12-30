# soduwork-sandbox

## 计算器使用与测试说明

`calc.py` 提供四个基础运算函数：`add(a, b)`、`sub(a, b)`、`mul(a, b)`、`div(a, b)`。其中 `div` 在除数为 0 时抛出 `ValueError`。

使用示例：

```python
import calc

calc.add(2, 3)   # 5
calc.sub(5, 3)   # 2
calc.mul(3, 4)   # 12
calc.div(6, 3)   # 2.0
calc.div(1, 0)   # 抛出 ValueError
```

运行单元测试（需 Python 3，使用标准库 unittest）：

```bash
python3 -m unittest test_calc.py
```