import functools
import operator
import random
from collections.abc import Callable
from typing import Any


def spell_reducer(spells: list[int], operation: str) -> int:
    """Combine all spell powers"""
    operations = {
        'add': operator.add,
        'multiply': operator.mul,
        'max': max,
        'min': min,
    }

    if operation not in operations:
        raise ValueError(f"Unknown operation: {operation}")
    if len(spells) == 0:
        return 0
    return functools.reduce(operations[operation], spells)


def partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]:
    """Return 3 enchantments with power=50"""
    return {
        'fire': functools.partial(base_enchantment, 50, 'fire'),
        'ice': functools.partial(base_enchantment, 50, 'ice'),
        'lightning': functools.partial(base_enchantment, 50, 'lightning'),
    }


@functools.lru_cache(maxsize=None)
def memoized_fibonacci(n: int) -> int:
    """Return the fibonacci sequence"""
    if n < 0:
        raise ValueError("n must be 0 or greater")
    if n < 2:
        return n
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> Callable[[Any], str]:
    """Return a function that behaves diff based on input type"""
    @functools.singledispatch
    def cast(spell: Any) -> str:
        # unknown
        return "Unknown spell type"

    @cast.register(int)
    def _cast_damage(spell: int) -> str:
        return f"Damage spell: {spell} damage"

    @cast.register(str)
    def _cast_enchantment(spell: str) -> str:
        return f"Enchantment: {spell}"

    @cast.register(list)
    def _cast_multi(spell: list) -> str:
        return f"Multi-cast: {len(spell)} spells"

    return cast


def enchantment(power: int, element: str, target: str) -> str:
    """Used to demonstrate partial()"""
    return f"{element.capitalize()} enchantment ({power}) on {target}"

def load_dummy_data() -> tuple[list[int], int, list[str], str, list[str]]:
    """Get test data from data_generator.py / backup"""
    try:
        from data_generator import FuncMageDataGenerator
        powers = FuncMageDataGenerator.generate_spell_powers(4)
        fib_n = random.randint(8, 20)
        spell_names = FuncMageDataGenerator.generate_spells(3)
        single_spell = FuncMageDataGenerator.generate_spells(1)[0]
        targets = FuncMageDataGenerator.generate_enchantment_items(3)
        print("=== Using data from data_generator.py ===")
    except ImportError:
        print("=== data_generator.py not found. Using backup data ===")
        powers = [10, 20, 30, 40]
        fib_n = 15
        spell_names = ['fireball', 'heal', 'shield']
        single_spell = 'fireball'
        targets = ['Sword', 'Shield', 'Staff']
    return powers, fib_n, spell_names, single_spell, targets


def main() -> None:
    powers, fib_n, spell_names, single_spell, targets = load_dummy_data()

    print()
    print("=== Testing spell reducer... ===")
    print(f"Powers: {powers}")
    print(f"Sum: {spell_reducer(powers, 'add')}")
    print(f"Product: {spell_reducer(powers, 'multiply')}")
    print(f"Max: {spell_reducer(powers, 'max')}")
    print(f"Min: {spell_reducer(powers, 'min')}")
    print(f"Empty list: {spell_reducer([], 'add')}")
    try:
        spell_reducer(powers, 'explode')
    except ValueError as error:
        print(f"Caught error: {error}")

    print()
    print("=== Testing partial enchanter... ===")
    enchantments = partial_enchanter(enchantment)
    for (name, enchant), target in zip(enchantments.items(), targets):
        print(f"{name}: {enchant(target)}")

    print()
    print(f"=== Testing memoized fibonacci... ===")
    for n in (0, 1, 10, fib_n):
        print(f"Fib({n}): {memoized_fibonacci(n)}")
    print(f"Cache info: {memoized_fibonacci.cache_info()}")

    print()
    print("=== Testing spell dispatcher... ===")
    cast = spell_dispatcher()
    print(cast(powers[0]))
    print(cast(single_spell))
    print(cast(spell_names))
    print(cast(3.14))


if __name__ == "__main__":
    main()
