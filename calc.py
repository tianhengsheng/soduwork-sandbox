"""极简计算器模块：提供 add、sub、mul、div、power、avg 六个运算函数。

所有函数均校验入参类型：仅接受 int/float，且排除 bool
（因为 isinstance(True, int) 为 True），非法类型抛出 TypeError。

异常语义（按校验顺序）：
- 任何参数不是 int/float 或是 bool → TypeError；
- div 除数为 0 → ValueError("除数不能为 0")（在类型校验通过后才校验）；
- avg 的 nums 不是 list/tuple → TypeError；
- avg 的 nums 为空 → ValueError("列表不能为空")；
- avg 的元素含 bool/字符串等非 int/float → TypeError。
"""

__all__ = ["add", "sub", "mul", "div", "power", "avg"]


def _check_number(value, name):
    """校验 value 是 int/float 且不是 bool，否则抛出 TypeError。

    特别排除 bool：Python 中 isinstance(True, int) 为 True，
    若不显式排除会把 True/False 静默当作 1/0 参与运算。
    """
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} 必须是 int 或 float，不能是 {type(value).__name__}")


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
    """返回 a ** b（a 的 b 次幂）。"""
    _check_number(a, "a")
    _check_number(b, "b")
    return a ** b


def avg(nums):
    """返回 nums 中数字的平均值。

    nums 必须是非空的 list/tuple 且元素均为 int/float（排除 bool）；
    空列表抛出 ValueError("列表不能为空")，元素或容器类型非法抛出 TypeError。
    """
    if not isinstance(nums, (list, tuple)):
        raise TypeError(f"nums 必须是 list 或 tuple，不能是 {type(nums).__name__}")
    if not nums:
        raise ValueError("列表不能为空")
    for i, value in enumerate(nums):
        _check_number(value, f"nums[{i}]")
    return sum(nums) / len(nums)
