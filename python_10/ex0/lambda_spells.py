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
    most = max(mages, key=lambda mage: mage['power'])
    least = min(mages, key=lambda mage: mage['power'])

    all_powers = list(map(lambda mage: mage['power'], mages))
    average = round(sum(all_powers) / len(mages), 2)

    return {
        'max_power': most['power'],
        'min_power': least['power'],
        'average_power': average,
    }
