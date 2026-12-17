import functools
import time
from collections.abc import Callable
from typing import Any


def spell_timer(func: Callable) -> Callable:
    """Time the decorator needed to execute"""
    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        print(f"Casting {func.__name__}...")
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"Spell completed in {elapsed:.3f} seconds")
        return result
    return wrapper


def power_validator(min_power: int) -> Callable:
    """Cast spell based on power"""
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            power = kwargs['power'] if 'power' in kwargs else args[-1]
            if power >= min_power:
                return func(*args, **kwargs)
            return "Insufficient power for this spell"
        return wrapper
    return decorator


def retry_spell(max_attempts: int) -> Callable:
    """Retry spell if it fails"""
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    if attempt < max_attempts:
                        print("Spell failed, retrying..."
                                f"(attempts {attempt}/{max_attempts})")
            return f"Spell casting failed after {max_attempts} attempts"
        return wrapper
    return decorator


class MageGuild:
    """Checks names, casts spells"""
    @staticmethod
    def validate_mage_name(name: str) -> bool:
        """More than 3 chars, only spaces / letters"""
        if len(name) < 3:
            return False
        return all(char.isalpha() or char == ' ' for char in name)

    @power_validator(10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        return f"Successfully cast {spell_name} with {power} power"

# Spells
@spell_timer
def fireball() -> str:
    time.sleep(0.1)
    return "Fireball cast!"


@power_validator(30)
def meteor(spell_name: str, power: int) -> str:
    return f"{spell_name} cast with {power} power"


@retry_spell(3)
def cursed_spell() -> str:
    raise RuntimeError("The spell backfired")


def build_flaky_spell() -> Callable:
    """Fails twice, works on 3rd"""
    calls: list[int] = []

    @retry_spell(3)
    def flaky_spell() -> str:
        calls.append(1)
        if len(calls) < 3:
            raise RuntimeError("Not yet...")
        return "Yayyyy spelled!"
    return flaky_spell


def load_dummy_data() -> tuple[str, str]:
    """Get test data from data_generator.py / backup"""
    try:
        from data_generator import FuncMageDataGenerator
        mage_name = FuncMageDataGenerator.generate_mages(1)[0]['name']
        spell_name = FuncMageDataGenerator.generate_spells(1)[0]
        print("=== Using data from data_generator.py ===")
    except ImportError:
        print("=== data_generator.py not found. Using backup data ===")
        mage_name = "Gargamel"
        spell_name = "smurf catching"
    return mage_name, spell_name


def main() -> None:
    mage_name, spell_name = load_dummy_data()

    print()
    print("=== Testing spell timer... ===")
    print(f"Result: {fireball()}")
    print(f"Name kept by wraps: {fireball.__name__}")

    print()
    print("=== Testing power validator... ===")
    print(meteor(spell_name, 50))
    print(meteor(spell_name, 5))

    print()
    print("=== Testing retying spell... ===")
    print(cursed_spell())
    print(build_flaky_spell()())

    print()
    print("=== Testing MageGuild ===")
    guild = MageGuild()
    print(MageGuild.validate_mage_name(mage_name))
    print(guild.validate_mage_name("X1"))
    print(guild.cast_spell(spell_name, 15))
    print(guild.cast_spell(spell_name, 5))


if __name__ == '__main__':
    main()
