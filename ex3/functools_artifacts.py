import functools
import operator
from collections.abc import Callable
from typing import Any

OPERATIONS: dict[str, Callable[[int, int], int]] = {
    "add": operator.add,
    "multiply": operator.mul,
    "max": max,
    "min": min,
}


def spell_reducer(spells: list[int], operation: str) -> int:
    if not spells:
        return 0
    if operation not in OPERATIONS:
        raise ValueError("Unsupported operation")
    return functools.reduce(OPERATIONS[operation], spells)


def partial_enchanter(
    base_enchantment: Callable[..., str],
) -> dict[str, Callable[..., str]]:
    return {
        "fire": functools.partial(base_enchantment, 50, "fire"),
        "frost": functools.partial(base_enchantment, 50, "frost"),
        "storm": functools.partial(base_enchantment, 50, "storm"),
    }


@functools.lru_cache(maxsize=None)
def memoized_fibonacci(n: int) -> int:
    if n < 0:
        raise ValueError("n must be non-negative")
    if n in (0, 1):
        return n
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> Callable[[Any], str]:
    @functools.singledispatch
    def dispatch(spell: Any) -> str:
        return "Unknown spell type"

    @dispatch.register(int)
    def _(spell: int) -> str:
        return f"Damage spell: {spell} damage"

    @dispatch.register(str)
    def _(spell: str) -> str:
        return f"Enchantment: {spell}"

    @dispatch.register(list)
    def _(spell: list[Any]) -> str:
        return f"Multi-cast: {len(spell)} spells"

    return dispatch


if __name__ == "__main__":
    print("Testing spell reducer...")
    print(f"Sum: {spell_reducer([15, 25, 35, 25], 'add')}")
    print(f"Product: {spell_reducer([15, 25, 35, 25], 'multiply')}")
    print(f"Max: {spell_reducer([15, 25, 35, 25], 'max')}")

    def base_enchantment(power: int, element: str, target: str) -> str:
        return f"Power {power}, Element {element}, Target {target}"

    enchanters = partial_enchanter(base_enchantment)
    print(enchanters["fire"]("Golem"))

    print("Testing memoized fibonacci...")
    print(f"Fib(0): {memoized_fibonacci(0)}")
    print(f"Fib(1): {memoized_fibonacci(1)}")
    print(f"Fib(10): {memoized_fibonacci(10)}")
    print(f"Fib(15): {memoized_fibonacci(15)}")

    print("Testing spell dispatcher...")
    dispatcher = spell_dispatcher()
    print(dispatcher(42))
    print(dispatcher("fireball"))
    print(dispatcher([1, 2, 3]))
    print(dispatcher(3.14))
