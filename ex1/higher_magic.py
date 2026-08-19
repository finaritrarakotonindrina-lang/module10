from collections.abc import Callable


def spell_combiner(
    spell1: Callable[[str, int], str],
    spell2: Callable[[str, int], str],
) -> Callable[[str, int], tuple[str, str]]:
    def cast_both(target: str, power: int) -> tuple[str, str]:
        return (spell1(target, power), spell2(target, power))
    return cast_both


def power_amplifier(
    base_spell: Callable[[str, int], str],
    multiplier: int,
) -> Callable[[str, int], str]:
    def cast_amplified(target: str, power: int) -> str:
        return base_spell(target, power * multiplier)
    return cast_amplified


def conditional_caster(
    condition: Callable[[str, int], bool],
    spell: Callable[[str, int], str],
) -> Callable[[str, int], str]:
    def cast_if_ready(target: str, power: int) -> str:
        if condition(target, power):
            return spell(target, power)
        return "Spell fizzled"
    return cast_if_ready


def spell_sequence(
    spells: list[Callable[[str, int], str]],
) -> Callable[[str, int], list[str]]:
    def cast_sequence(target: str, power: int) -> list[str]:
        return [spell(target, power) for spell in spells]
    return cast_sequence


if __name__ == "__main__":
    def frostbolt(target: str, power: int) -> str:
        return f"Frostbolt hits {target} with {power} damage"

    def mend(target: str, power: int) -> str:
        return f"Mend restores {target} for {power} HP"

    def is_charged(target: str, power: int) -> bool:
        return power > 50

    print("Testing spell combiner...")
    combined = spell_combiner(frostbolt, mend)
    print(f"Combined spell result: {combined('Golem', 40)}")

    print("Testing power amplifier...")
    base_power = 10
    amplified = power_amplifier(frostbolt, 3)
    amplified("Golem", base_power)
    print(f"Original: {base_power}, Amplified: {base_power * 3}")

    gated = conditional_caster(is_charged, frostbolt)
    print(gated("Golem", 60))
    print(gated("Golem", 30))

    sequence = spell_sequence([frostbolt, mend])
    print(sequence("Golem", 50))
