import random
from collections.abc import Callable


def mage_counter() -> Callable:
    """Counts how many times it is called"""
    count = 0
    def counter() -> int:
        nonlocal count
        count += 1
        return count
    
    return counter


def spell_accumulator(initial_power: int) -> Callable:
    """Adds power to a running total"""
    total = initial_power

    def accumulate(amount: int) -> int:
        nonlocal total
        total += amount
        return total

    return accumulate


def enchantment_factory(enchantment_type: str) -> Callable:
    """Enchants item names"""
    def enchant(item_name: str) -> str:
        return f"{enchantment_type} {item_name}"

    return enchant


def memory_vault() -> dict[str, Callable]:
    """Return a dict with store and recall functs"""
    memory: dict = {}

    def store(key: str, value: object) -> None:
        memory[key] = value

    def recall(key: str) -> object:
        return memory.get(key, "Memory not found")

    return {'store': store, 'recall': recall}


def load_dummy_data() -> tuple[list[int], list[str], list[str]]:
    """Get test data from data_generator.py / backup"""
    try:
        from data_generator import FuncMageDataGenerator
        powers = FuncMageDataGenerator.generate_spell_powers(3)
        enchantments = random.sample(FuncMageDataGenerator.ENCHANTMENT_TYPES, 2)
        items = FuncMageDataGenerator.generate_enchantment_items(2)
        print("=== Using data from data_generator.py ===")
    except ImportError:
        print("=== data_generator.py not found. Using backup data ===")
        powers = [100, 50, 67]
        enchantments = ["Invisibility", "Firebolt"]
        items = ["Cloak", "Broomstick"]
    return powers, enchantments, items


def main() -> None:
    print("Master the Ancient Arts of Functional Programming")
    powers, enchantments, items = load_dummy_data()

    print()
    print("=== Testing mage counter... ===")
    counter_a = mage_counter()
    counter_b = mage_counter()
    print(f"counter_a call 1: {counter_a()}")
    print(f"counter_a call 2: {counter_a()}")
    print(f"counter_b call 1: {counter_b()}")

    print()
    print("=== Testing spell acumulator... ===")
    base = powers[0]
    for amount in powers[1:]:
        accumulator = spell_accumulator(base)
        print(f"Base {base}, add {amount}: {accumulator(amount)}")

    print()
    print("=== Testing enchantment factory... ===")
    for enchantment, item in zip(enchantments, items):
        enchant = enchantment_factory(enchantment)
        print(enchant(item))

    print()
    print("=== Testing memory vault... ===")
    vault = memory_vault()
    vault['store']('secret', 42)
    print("Store 'secret' = 42")
    print(f"Recall 'secret': {vault['recall']('secret')}")
    print(f"Recall 'unknown': {vault['recall']('unknown')}")


if __name__ == "__main__":
    main()