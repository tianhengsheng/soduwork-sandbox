# soduwork-sandbox

## 计算器使用与测试说明

`calc.py` 提供六个运算函数：`add(a, b)`、`sub(a, b)`、`mul(a, b)`、`div(a, b)`、`power(a, b)`、`avg(nums)`。

- 所有函数校验入参类型：仅接受 `int`/`float`，且排除 `bool`（因为 `isinstance(True, int)` 为 `True`），非法类型抛出 `TypeError`。
- `div` 在除数为 0 时抛出 `ValueError`。
- `power(a, b)` 返回 `a ** b`。
- `avg(nums)` 返回列表/元组 `nums` 中数字的平均值；`nums` 为空时抛出 `ValueError("列表不能为空")`，元素或容器类型非法时抛出 `TypeError`。

使用示例：

```python
import calc

calc.add(2, 3)     # 5
calc.sub(5, 3)     # 2
calc.mul(3, 4)     # 12
calc.div(6, 3)     # 2.0
calc.div(1, 0)     # 抛出 ValueError
calc.power(2, 3)   # 8
calc.avg([1, 2, 3, 4])  # 2.5
calc.avg([])       # 抛出 ValueError("列表不能为空")
calc.add(True, 1)  # 抛出 TypeError（bool 不被接受）
calc.add("1", 1)   # 抛出 TypeError（字符串不被接受）
```

运行单元测试（需 Python 3，使用标准库 unittest）：

```bash
python3 -m unittest test_calc.py
```
