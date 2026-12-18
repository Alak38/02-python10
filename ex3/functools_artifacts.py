#!/usr/bin/python3
import functools
from collections.abc import Callable
from typing import Any
enchant = Callable[[int, str, str], str]
part_enchant = Callable[[str], str]

def spell_reducer(spells: list[int], operation: str) -> int:
    if operation == "add":
        return functools.reduce((lambda a, b: a + b), spells)
    elif operation == 'multiply':
        return functools.reduce((lambda a, b: a * b), spells)
    elif operation == 'max':
        return functools.reduce((lambda a, b: a if a > b else b), spells)
    elif operation == "min":
        return functools.reduce((lambda a, b: a if a < b else b), spells)
    else:
        raise ValueError("Operation must be 'add','multiply', 'max' or 'min'")


def enchantement(power: int, element: str, target: str) -> str:
    return f"The {element} spell does {power} dmg to {target}"


def partial_enchanter(base_enchantment: enchant) -> dict[str, part_enchant]:
    fire = functools.partial(enchantement, 50, 'fire')
    ice = functools.partial(enchantement, 50, 'ice')
    thunder = functools.partial(enchantement, 50, 'thunder')
    return {'fire': fire, 'ice': ice, 'thunder': thunder}


@functools.lru_cache()
def memoized_fibonacci(n: int) -> int:
    if n == 0:
        return 0
    if n == 1:
        return 1
    else:
        return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def is_int(to_check: Any) -> bool:
    return (functools.partial(lambda x, y: isinstance(y, x), int))(to_check)


def spell_dispatcher() -> Callable[[Any], str]:

    @functools.singledispatch
    def dmg_spell(dmg: Any) -> str:
        if is_int(dmg) is True:
            return f"Damage spell: {dmg} damages"
        else:
            return "Unknown spell type"

    @dmg_spell.register(str)
    def enchantment(spell: str) -> str:
        return f"Enchantment: {spell}"

    @dmg_spell.register(list)
    def multi_cast(sequence: list[str]) -> str:
        return f"Multi-cast of {len(sequence)} spells"
    return dmg_spell


if __name__ == "__main__":
    spells = [1, 2, 3, 4, 5, 6]
    print("Testing spell reducer...")
    print(f"  list of int : {spells}")
    print(f"  Sum:     {spell_reducer(spells, 'add')}")
    print(f"  Product: {spell_reducer(spells, 'multiply')}")
    print(f"  Minimum: {spell_reducer(spells, 'min')}")
    print(f"  Maximum: {spell_reducer(spells, 'max')}")

    print("\nTesting partial enchanter...")
    print(f"  Base spell : {enchantement(42, 'element', 'target')}")
    print("  Creating 3 partially pre-filled spells")
    spell_d = partial_enchanter(enchantement)
    print(f"    Fire   : {spell_d['fire']('enemy')}")
    print(f"    Ice    : {spell_d['ice']('dragon')}")
    print(f"    Thunder: {spell_d['thunder']('goblins')}")

    print("\nTesting memoized fibonacci...")
    print(f"  Fib(0)  = {memoized_fibonacci(0)}")
    print(f"  Fib(1)  = {memoized_fibonacci(1)}")
    print(f"  Fib(2)  = {memoized_fibonacci(2)}")
    print(f"  Fib(10) = {memoized_fibonacci(10)}")
    print(f"  Fib(15) = {memoized_fibonacci(15)}")
    print(f"  {memoized_fibonacci.cache_info()}")

    print("\nTesting spell dispatcher...")
    print("  Calling the dispatcher with int, str, list and float")
    dispatch = spell_dispatcher()
    print(f"  {dispatch(42)}")
    print(f"  {dispatch("Fireball")}")
    print(f"  {dispatch(['fire', 'ice', 'water'])}")
    print(f"  {dispatch(42.10)}")
