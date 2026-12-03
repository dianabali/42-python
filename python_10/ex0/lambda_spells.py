def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    """Sort artifacts by power (strongest / descending)"""
    sorted_artifacts = sorted(
        artifacts, key=lambda artifact: artifact['power'],
        reverse=True  # change the order
    )
    return sorted_artifacts


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    """Filter mages with power >= min_power"""
    strong_mages = filter(lambda mage: mage['power'] >= min_power, mages)
    return list(strong_mages)


def spell_transformer(spells: list[str]) -> list[str]:
    """Add * ... * """
    changed = map(lambda spell: '* ' + spell + ' *', spells)
    return list(changed)


def mage_stats(mages: list[dict]) -> list[dict]:
    # TODO: if no mages

    most = max(mages, key=lambda mage: mage['power'])
    least = min(mages, key=lambda mage: mage['power'])

    all_powers = list(map(lambda mage: mage['power'], mages))
    average = round(sum(all_powers) / len(mages), 2)

    return {
        'max_power': most['power'],
        'min_power': least['power'],
        'average_power': average,
    }


def load_dummy_data() -> tuple[list[dict], list[dict], list[str]]:
    """Get test data from data_generator.py / backup"""
    try:
        from data_generator import FuncMageDataGenerator
        artifacts = FuncMageDataGenerator.generate_artifacts(4)
        mages = FuncMageDataGenerator.generate_mages(5)
        spells = FuncMageDataGenerator.generate_spells(4)
        print("=== Using data from data_generator.py")
    except ImportError:
        print("=== data_generator.py not found. Using backup data: ===")
        artifacts = [
            {'name': 'Crystal Orb', 'power': 85, 'type': 'focus'},
            {'name': 'Fire Staff', 'power': 92, 'type': 'weapon'},
            {'name': 'Wind Cloak', 'power': 60, 'type': 'armor'},
        ]
        mages = [
            {'name': 'Ayla', 'power': 70, 'element': 'fire'},
            {'name': 'Borin', 'power': 95, 'element': 'earth'},
            {'name': 'Cira', 'power': 42, 'element': 'water'},
        ]
        spells = ['fireball', 'heal', 'shield']
    
    return artifacts, mages, spells


def main() -> None:
    artifacts, mages, spells = load_dummy_data()

    print()
    print("=== Testing artifact sorter... ===")
    result = artifact_sorter(artifacts)
    first = result[0]
    second = result[1]
    print(f"{first['name']} ({first['power']} power) comes before "
          f"{second['name']} ({second['power']} power)")

    print()
    print("=== Testing power filter... ===")
    for mage in power_filter(mages, 75):
        print(f"{mage['name']} has {mage['power']} power")

    print()
    print("=== Testing spell transformer... ===")
    print(' '.join(spell_transformer(spells)))

    print()
    print("=== Testing mage stats... ===")
    print(mage_stats(mages))


if __name__ == '__main__':
    main()
