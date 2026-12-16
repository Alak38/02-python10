#!/usr/bin/python3
from collections.abc import Callable

def mage_counter() -> Callable:
    count = 0
    def counter() -> int:
        nonlocal count
        count += 1
        return count
    return counter


def spell_accumulator(initial_power: int) -> Callable:
    power = initial_power
    def accumulator(to_add: int) -> int:
        nonlocal power
        power += to_add
        return power
    return accumulator


def enchantment_factory(enchantment_type: str) -> Callable:
    def enchantment(item_name: str) -> str:
        nonlocal enchantment_type
        return enchantment_type + " " + item_name
    return enchantment


def memory_vault() -> dict[str, Callable]:
    pass


if __name__ == "__main__":
    print("Testing mage counter..")
    ctr1 = mage_counter()
    ctr2 = mage_counter()
    print(f"  counter 1 = {ctr1()}")
    print(f"  counter 2 = {ctr2()}")
    print(f"  counter 1 = {ctr1()}")
    print(f"  counter 2 = {ctr2()}")
    print(f"  counter 1 = {ctr1()}")
    print(f"  counter 2 = {ctr2()}")

    print("\nTesting spell accumulator...")
    base = 100
    add1 = 20
    add2 = 30
    accumulator = spell_accumulator(base)
    print(f"  Base {base}, add {add1}: {accumulator(add1)}")
    print(f"  Base {base}, add {add2}: {accumulator(add2)}")

    print("\nTesting enchantment factory...")
    firefactory = enchantment_factory("Flaming")
    icefactory = enchantment_factory("Frozen")
    print(f"  sword -> {firefactory("sword")}")
    print(f"  shield -> {icefactory("shield")}")

    print("\nTesting memory vault...")