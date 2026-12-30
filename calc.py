"""极简计算器模块：提供 add、sub、mul、div 四个基础运算函数。"""


def add(a, b):
    """返回 a + b。"""
    return a + b


def sub(a, b):
    """返回 a - b。"""
    return a - b


def mul(a, b):
    """返回 a * b。"""
    return a * b


def div(a, b):
    """返回 a / b；除数 b 为 0 时抛出 ValueError。"""
    if b == 0:
        raise ValueError("除数不能为 0")
    return a / b
