# soduwork-sandbox

## 计算器使用与测试说明

`calc.py` 提供七个运算函数：`add(a, b)`、`sub(a, b)`、`mul(a, b)`、`div(a, b)`、`power(a, b)`、`avg(nums)`、`median(nums)`。

### 数字类型约定

所有函数仅接受 `int` / `float` 类型的数字，**`bool` 不算数字**（Python 中 `isinstance(True, int)` 为 `True`，本模块显式排除该陷阱）。非法类型（`bool`、字符串、`None`、列表等）一律抛出 `TypeError`。`avg` 与 `median` 的入参必须是 `list` 或 `tuple`，其元素逐个按同样规则校验。`median` 不会修改调用方传入的列表顺序。

> 注意（有意的行为变化）：早期版本对 `bool` 等非数字输入会静默计算（如 `add(True, True)` 曾返回 `2`），现在改为抛出 `TypeError`。

### 使用示例

```python
import calc

calc.add(2, 3)        # 5
calc.sub(5, 3)        # 2
calc.mul(3, 4)        # 12
calc.div(6, 3)        # 2.0
calc.power(2, 3)      # 8
calc.power(2, 0)      # 1
calc.power(2, -1)     # 0.5
calc.avg([1, 2, 3])   # 2.0
calc.median([3, 1, 2])    # 2（奇数长度取中间元素）
calc.median([1, 2, 3, 4]) # 2.5（偶数长度取中间两数平均值，返回 float）
```

### 异常约定

- `div(1, 0)`：除数为 0 时抛出 `ValueError`。
- `avg([])`、`median([])`：空列表抛出 `ValueError("列表不能为空")`。
- 非法类型（含 `bool`、字符串、`None` 等）：抛出 `TypeError`。

```python
calc.div(1, 0)          # 抛出 ValueError
calc.avg([])            # 抛出 ValueError("列表不能为空")
calc.median([])         # 抛出 ValueError("列表不能为空")
calc.add(True, 1)       # 抛出 TypeError（bool 不是合法数字）
calc.avg(["1", "2"])    # 抛出 TypeError（元素必须是数字）
calc.avg("123")         # 抛出 TypeError（入参必须是 list/tuple）
calc.median([1, True])  # 抛出 TypeError（bool 元素不是合法数字）
calc.median("123")      # 抛出 TypeError（入参必须是 list/tuple）
```

运行单元测试（需 Python 3，使用标准库 unittest）：

```bash
python3 -m unittest test_calc.py
```
