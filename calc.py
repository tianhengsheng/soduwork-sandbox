"""极简计算器模块：提供 add、sub、mul、div、power、avg 六个运算函数。

数字类型约定：仅接受 int / float，且显式排除 bool（isinstance(True, int)
为 True 的陷阱在此规避）；非法类型一律抛出 TypeError。
"""


def _check_number(x, name):
    """校验 x 是 int/float 且不是 bool，否则抛出 TypeError。"""
    if isinstance(x, bool) or not isinstance(x, (int, float)):
        raise TypeError(f"{name} 必须是 int 或 float，不能是 {type(x).__name__}")


def add(a, b):
    """返回 a + b。"""
    _check_number(a, "a")
    _check_number(b, "b")
    return a + b


def sub(a, b):
    """返回 a - b。"""
    _check_number(a, "a")
    _check_number(b, "b")
    return a - b


def mul(a, b):
    """返回 a * b。"""
    _check_number(a, "a")
    _check_number(b, "b")
    return a * b


def div(a, b):
    """返回 a / b；除数 b 为 0 时抛出 ValueError。"""
    _check_number(a, "a")
    _check_number(b, "b")
    if b == 0:
        raise ValueError("除数不能为 0")
    return a / b


def power(a, b):
    """返回 a ** b。"""
    _check_number(a, "a")
    _check_number(b, "b")
    return a ** b


def avg(nums):
    """返回序列 nums 的算术平均值；空序列抛出 ValueError("列表不能为空")。"""
    if isinstance(nums, (str, bytes)) or not isinstance(nums, (list, tuple)):
        raise TypeError(f"nums 必须是 list 或 tuple，不能是 {type(nums).__name__}")
    if not nums:
        raise ValueError("列表不能为空")
    total = 0
    for i, x in enumerate(nums):
        _check_number(x, f"nums[{i}]")
        total += x
    return total / len(nums)
