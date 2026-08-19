import functools
import time
from collections.abc import Callable
from typing import Any, TypeVar, cast

F = TypeVar('F', bound=Callable[..., Any])


def spell_timer(func: F) -> F:
    @functools.wraps(func)
    def timed(*args: Any, **kwargs: Any) -> Any:
        print(f"Casting {func.__name__}...")
        started = time.time()
        outcome = func(*args, **kwargs)
        duration = time.time() - started
        print(f"Spell completed in {duration:.3f} seconds")
        return outcome
    return cast(F, timed)


def power_validator(min_power: int) -> Callable[[F], F]:
    def decorator(func: F) -> F:
        @functools.wraps(func)
        def guarded(*args: Any, **kwargs: Any) -> Any:
            supplied_power: int | None = None
            if "power" in kwargs and isinstance(kwargs["power"], int):
                supplied_power = kwargs["power"]
            else:
                for value in args:
                    if isinstance(value, int):
                        supplied_power = value
                        break

            if supplied_power is not None and supplied_power >= min_power:
                return func(*args, **kwargs)
            return "Insufficient power for this spell"
        return cast(F, guarded)
    return decorator


def retry_spell(max_attempts: int) -> Callable[[F], F]:
    def decorator(func: F) -> F:
        @functools.wraps(func)
        def resilient(*args: Any, **kwargs: Any) -> Any:
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    if attempt < max_attempts:
                        print(
                            f"Spell failed, retrying... (attempt {attempt}/"
                            f"{max_attempts})"
                        )
            return f"Spell casting failed after {max_attempts} attempts"
        return cast(F, resilient)
    return decorator


class MageGuild:

    @staticmethod
    def validate_mage_name(name: str) -> bool:
        if len(name) < 3:
            return False
        return all(letter.isalpha() or letter.isspace() for letter in name)

    @power_validator(min_power=10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        return f"Successfully cast {spell_name} with {power} power"


if __name__ == "__main__":
    @spell_timer
    def frostbolt() -> str:
        time.sleep(0.01)
        return "Frostbolt cast!"

    print("Testing spell timer...")
    print(f"Result: {frostbolt()}")

    @retry_spell(max_attempts=3)
    def chaotic_spell() -> str:
        raise ValueError("Boom!")

    print("Testing retrying spell...")
    print(chaotic_spell())

    print("Testing MageGuild...")
    print(MageGuild.validate_mage_name("Gandalf"))
    print(MageGuild.validate_mage_name("A1"))

    guild = MageGuild()
    print(guild.cast_spell("Lightning", 15))
    print(guild.cast_spell("Lightning", 5))
