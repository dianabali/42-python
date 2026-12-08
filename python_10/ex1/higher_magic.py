from collections.abc import Callable


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    """Combines two spells"""
    if not callable(spell1) or not callable(spell2):
        raise TypeError("spell_combiner needs two callable spells")
    
    def combined_spell(target: str, power: int) -> tuple:
        result1 = spell1(target, power)
        result2 = spell2(target, power)
        return (result1, result2)

    return combined_spell


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    """Multiplies spell power"""
    if not callable(base_spell):
        raise TypeError("power_amplifier needs a callable spell")

    def amplified_spell(target: str, power: int) -> str:
        return base_spell(target, power * multiplier)

    return amplified_spell


def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    """Casts spell based on a condition"""
    if not callable(condition) or not callable(spell):
        raise TypeError("conditional_caster needs a callable condition and spell")

    def conditional_spell(target: str, power: int) -> str:
        if condition(target, power):
            return spell(target, power)
        return "Spell failed"

    return conditional_spell


def spell_sequence(spells: list[Callable]) -> Callable:
    """Casts all spells in a sequence"""
    for spell in spells:
        if not callable(spell):
            raise TypeError("spell_sequence needs a list of callables")

    def sequence_spell(target: str, power: int) -> list:
        results = []
        for spell in spells:
            results.append(spell(target, power))
        return results
    
    return sequence_spell


def load_dummy_data() -> tuple[list[str], list[int]]:
    """Get test data from data_generator.py / backup"""
    try:
        from data_generator import FuncMageDataGenerator
        powers = FuncMageDataGenerator.generate_spell_powers(4)
        print("=== Using data from data_generator.py ===")
    except ImportError:
        print("=== data_generator.py not found. Using backup data")
        powers = [10, 25, 50, 15]

    return powers


# Spell functions
def avada_kedavra(target: str, power: int) -> str:
    # dragon
    return f"{target} is avada kedavred / {power} damage"


def stupefy(target: str, power: int) -> str:
    # basilisk
    return f"{target} is stupefied / {power} damage"


def expecto_patronum(target: str, power: int) -> str:
    # dementor
    return f"{target} is expecto patronumified / {power} damage"


def riddikulus(target: str, power: int) -> str:
    # boggart
    return f"{target} is riddikulusified / {power} damage"


def main() -> None:
    print("Master the Ancient Art of Functional Programming")
    powers = load_dummy_data()

    print()
    print("=== Testing spell combiner... ===")
    combined = spell_combiner(avada_kedavra, stupefy)
    water, stun = combined("Dragon", powers[0])
    print(f"Combined spell result: {water}, {stun}")

    print()
    print("=== Testing power amplifier... ===")
    mega_patronum = power_amplifier(expecto_patronum, 3)
    print(f"Before: {expecto_patronum('Dementor', powers[1])}")
    print(f"After: {mega_patronum('Dementor', powers[1])}")

    print()
    print("=== Testing conditional caster... ===")
    careful_riddikulus = conditional_caster(
        lambda t, p: p >= 30, riddikulus
    )
    print(careful_riddikulus("Boggart", 10))
    print(careful_riddikulus("Boggart", 60))

    print()
    print("=== Testing spell sequence... ===")
    howler = spell_sequence([avada_kedavra, stupefy, expecto_patronum, riddikulus])
    for line in howler("Basilisk", powers[2]):
        print(line)

    print()
    print("=== Testing spells stacked together... ===")
    lowkey_big_combo = power_amplifier(spell_combiner(stupefy, avada_kedavra), 2)
    print(lowkey_big_combo("Dragon", powers[3]))


if __name__ == "__main__":
    main()
