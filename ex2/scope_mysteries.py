from collections.abc import Callable
from typing import Any


def mage_counter() -> Callable[[], int]:
    tally = 0

    def tick() -> int:
        nonlocal tally
        tally += 1
        return tally

    return tick


def spell_accumulator(initial_power: int) -> Callable[[int], int]:
    reserve = initial_power

    def add_power(power: int) -> int:
        nonlocal reserve
        reserve += power
        return reserve

    return add_power


def enchantment_factory(enchantment_type: str) -> Callable[[str], str]:
    def apply(item_name: str) -> str:
        return f"{enchantment_type} {item_name}"
    return apply


def memory_vault() -> dict[str, Callable[..., Any]]:
    archive: dict[str, Any] = {}

    def store(key: str, value: Any) -> None:
        archive[key] = value

    def recall(key: str) -> Any:
        return archive.get(key, "Memory not found")

    return {"store": store, "recall": recall}


if __name__ == "__main__":
    print("Testing mage counter...")
    counter_a = mage_counter()
    counter_b = mage_counter()
    print(f"counter_a call 1: {counter_a()}")
    print(f"counter_a call 2: {counter_a()}")
    print(f"counter_b call 1: {counter_b()}")

    print("Testing spell accumulator...")
    accumulator = spell_accumulator(100)
    print(f"Base 100, add 20: {accumulator(20)}")
    print(f"Base 100, add 30: {accumulator(30)}")

    print("Testing enchantment factory...")
    flaming = enchantment_factory("Flaming")
    frozen = enchantment_factory("Frozen")
    print(flaming("Sword"))
    print(frozen("Shield"))

    print("Testing memory vault...")
    vault = memory_vault()
    vault["store"]("secret", 42)
    print("Store 'secret' = 42")
    print(f"Recall 'secret': {vault['recall']('secret')}")
    print(f"Recall 'unknown': {vault['recall']('unknown')}")
