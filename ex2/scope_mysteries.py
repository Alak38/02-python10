#!/usr/bin/python3
from collections.abc import Callable
from typing import Any


def mage_counter() -> Callable[[], int]:
    count = 0

    def counter() -> int:
        nonlocal count
        count += 1
        return count
    return counter


def spell_accumulator(initial_power: int) -> Callable[[int], int]:
    power = initial_power

    def accumulator(to_add: int) -> int:
        nonlocal power
        power += to_add
        return power
    return accumulator


def enchantment_factory(enchantment_type: str) -> Callable[[str], str]:

    def enchantment(item_name: str) -> str:
        return enchantment_type + " " + item_name
    return enchantment


def memory_vault() -> dict[str, Callable[..., Any]]:
    vault: dict[str, str] = {}

    def store(key: str, value: str) -> None:
        vault.update({key: value})

    def recall(key: str) -> str:
        return vault.get(key, "Memory not found")
    return {"store": store, "recall": recall}


if __name__ == "__main__":
    print("Testing mage counter..")
    ctr1 = mage_counter()
    ctr2 = mage_counter()
    print(f"  counter A = {ctr1()}")
    print(f"  counter B = {ctr2()}")
    print(f"  counter A = {ctr1()}")
    print(f"  counter B = {ctr2()}")
    print(f"  counter A = {ctr1()}")
    print(f"  counter B = {ctr2()}")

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
    vault = memory_vault()
    print("Store 'secret' = 42")
    vault["store"]('secret', 42)
    print(f"Recall 'secret' : {vault['recall']('secret')}")
    print(f"Recall 'unknown' : {vault['recall']('unknown')}")
