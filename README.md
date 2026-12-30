# soduwork-sandbox

## 计算器使用与测试说明

`calc.py` 提供六个运算函数：`add(a, b)`、`sub(a, b)`、`mul(a, b)`、`div(a, b)`、`power(a, b)`、`avg(nums)`。

- 所有函数校验入参类型：仅接受 `int`/`float`，且排除 `bool`（因为 `isinstance(True, int)` 为 `True`），非法类型抛出 `TypeError`。
- `div` 在除数为 0 时抛出 `ValueError("除数不能为 0")`；类型校验先于除零校验（`div(1, True)` 抛 `TypeError`）。
- `power(a, b)` 返回 `a ** b`，结果语义与 Python 一致。
- `avg(nums)` 返回列表/元组 `nums` 中数字的平均值；`nums` 必须是非空的 `list`/`tuple`，元素均为 `int`/`float`（排除 `bool`）。空容器抛出 `ValueError("列表不能为空")`，元素或容器类型非法抛出 `TypeError`。

## 异常类型速查

| 场景 | 异常类型 | 示例 |
| --- | --- | --- |
| 参数含 `bool` | `TypeError` | `add(True, 1)`、`div(1, True)`、`power(True, 2)` |
| 参数含字符串等非数值 | `TypeError` | `add("1", 2)`、`mul("ab", 2)`（不得返回 `"abab"`） |
| `avg` 的 `nums` 不是 `list`/`tuple` | `TypeError` | `avg(5)`、`avg("123")` |
| `avg` 的元素含 `bool` 或字符串 | `TypeError` | `avg([1, True])`、`avg(["1", "2"])` |
| `div` 除数为 0 | `ValueError` | `div(1, 0)`，消息 `除数不能为 0` |
| `avg` 传入空列表/元组 | `ValueError` | `avg([])`、`avg(())`，消息 `列表不能为空` |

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
calc.div(1, True)  # 抛出 TypeError（类型校验先于除零校验）
calc.avg(())       # 抛出 ValueError("列表不能为空")（空元组同理）
calc.avg([1, True]) # 抛出 TypeError（元素含 bool）
```

运行单元测试（需 Python 3，使用标准库 unittest）：

```bash
python3 -m unittest test_calc.py
```
