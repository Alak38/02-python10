#!/usr/bin/python3
import functools
import time
from typing import Any, ParamSpec
from collections.abc import Callable

P = ParamSpec("P")
spell = Callable[..., str]
deco = Callable[[spell], spell]


def spell_timer(func: spell) -> spell:
    start = time.perf_counter_ns()

    @functools.wraps(func)
    def decorated(*args: Any, **kwargs: Any) -> str:
        print(f"Casting {func.__name__}...")
        ret = func(*args, **kwargs)
        end = time.perf_counter_ns()
        print(f"Spell completed in {(end - start) / 10e8:.3f} seconds")
        return ret

    return decorated


@spell_timer
def sleeping_beauty(sec: int) -> str:
    time.sleep(sec)
    return "i've slept well... going back to it!"


def power_validator(
        min_power: int
        ) -> Callable[[Callable[P, str]], Callable[P, str]]:
    '''This decorator factory creates decorators for spells. The last argument
     of the spell must be an int (power). This int is compared to "min_power",
     the int given to the decorator as argument.'''
    def decorator(func: Callable[P, str]) -> Callable[P, str]:

        @functools.wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> str:
            if isinstance(args[-1], int):
                power = args[-1]
            else:
                raise TypeError("The last parameter of the function decorated"
                                " by power_validator must be power (an int)")
            if power > min_power:
                return func(*args, **kwargs)
            else:
                return "Insufficient power for this spell"

        return wrapper

    return decorator


@power_validator(50)
def factory_test(target: str, pwr: int) -> str:
    return f"Fire spell casted on {target}!"


def retry_spell(max_attempts: int) -> deco:

    def decorator(func: Callable[[], str]) -> Callable[[], str]:

        @functools.wraps(func)
        def wrapper() -> str:
            n_att = 1
            while True:
                try:
                    return func()
                except Exception:
                    if n_att < max_attempts:
                        print("Spell failed, retrying..."
                              f"(attempt {n_att}/{max_attempts})")
                        n_att += 1
                    else:
                        break
            return f"Spell casting failed after {max_attempts} attempts"

        return wrapper

    return decorator


def count_holder(nb_fail: int) -> Callable[[], str]:
    count = 0

    @retry_spell(3)
    def spell_tester() -> str:
        nonlocal count
        count += 1
        if count > nb_fail:
            return "Ice Beam spelled !"
        else:
            raise Exception

    return spell_tester


class MageGuild:
    @staticmethod
    def validate_mage_name(name: str) -> bool:
        if len(name) < 3:
            return False
        for letter in name:
            if letter.isalpha() is False and letter.isspace() is False:
                return False
        return True

    @power_validator(10)
    def cast_spell(self, spell_name: str, pwr: int) -> str:
        return f"Successfully cast {spell_name} with {pwr} power"


if __name__ == "__main__":
    print("Testing spell timer...")
    print(f"  Return = {sleeping_beauty(1)}")

    print("\nTesting power validator...")
    print("  Creating a decorator with min_power = 50")
    pwr = 35
    print(f"  with power = {pwr} : {factory_test("enemy", pwr)}")
    pwr = 55
    print(f"  with power = {pwr} : {factory_test("dragon", pwr)}")

    print("\nTesting retrying spell...")
    print("== Testing with one fail then success...")
    one_fail = count_holder(1)
    print(f"  {one_fail()}")
    print("\n== Testing with three fails...")
    three_fails = count_holder(3)
    print(f"  {three_fails()}")

    print("\nTesting MageGuild...")
    guild = MageGuild()
    name = "Rincevent le preux"
    print(f"  Validating {name}: {guild.validate_mage_name(name)}")
    name = "Rincevent le R0xx0r!"
    print(f"  Validating {name}: {guild.validate_mage_name(name)}")
    name = "Ri"
    print(f"  Validating {name}: {guild.validate_mage_name(name)}")
    spell_name = "Lightning"
    pwr = 15
    print("  Creating a decorator with min_power = 10")
    print(
        f"  trying to cast {spell_name} with {pwr} power: \n"
        f"    {guild.cast_spell(spell_name, pwr)}"
    )
    pwr = 5
    print(
        f"  trying to cast a spell with low power : \n"
        f"    {guild.cast_spell(spell_name, pwr)}"
    )
