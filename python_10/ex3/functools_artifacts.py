import functools
import operator
import random
from collections.abc import Callable
from typing import Any


def spell_reducer(spells: list[int], operation: str) -> int:
    """Combine all spell powers"""
    operations = {
        'add': operator.add,
        'multiply': operation.mul,
        'max': max,
        'min': min,
    }

    if operation not in operations:
        raise ValueError(f"Unknown operation: {operation}")
    if len(spells) == 0:
        return 0
    return functools.reduce(operations[operation], spells)