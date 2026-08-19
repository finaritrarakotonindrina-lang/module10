from typing import Any


def artifact_sorter(artifacts: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return sorted(artifacts, key=lambda relic: relic['power'], reverse=True)


def power_filter(mages: list[dict[str, Any]],
                 min_power: int) -> list[dict[str, Any]]:
    return list(filter(lambda mage: mage['power'] >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda incantation: f"* {incantation} *", spells))


def mage_stats(mages: list[dict[str, Any]]) -> dict[str, Any]:
    peak = max(mages, key=lambda mage: mage['power'])['power']
    trough = min(mages, key=lambda mage: mage['power'])['power']
    average = round(sum(map(
        lambda mage: mage['power'], mages)) / len(mages), 2)
    return {"max_power": peak, "min_power": trough, "avg_power": average}


if __name__ == "__main__":
    relics = [
        {'name': 'Frost Diadem', 'power': 104, 'type': 'artifact'},
        {'name': 'Ember Chalice', 'power': 76, 'type': 'relic'},
    ]
    guild_mages = [
        {'name': 'Wren', 'power': 88, 'element': 'air'},
        {'name': 'Orin', 'power': 42, 'element': 'earth'},
    ]
    incantations = ['frostbolt', 'mend', 'ward']

    print("Testing artifact sorter...")
    ranked = artifact_sorter(relics)
    print(f"{ranked[0]['name']} ({ranked[0]['power']} power) comes before "
          f"{ranked[1]['name']} ({ranked[1]['power']} power)")

    print("Testing spell transformer...")
    print(" ".join(spell_transformer(incantations)))

    print(power_filter(guild_mages, 50))
    print(mage_stats(guild_mages))
