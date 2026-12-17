#!/usr/bin/python3
from collections.abc import Callable
from typing import Any

Spell = Callable[[str, int], str]
Condition = Callable[[str, int], bool]


def fireball(target: str, power: int) -> str:
    return f"Fireball does {power} dmg in an area of 5m around {target}"


def heal(target: str, power: int) -> str:
    return f"Heal restores {target} for {power} HP"


def magic_missile(target: str, power: int) -> str:
    return f"Magic missile deals {power} dmg to {target}"


def is_reachable(target: str, power: int) -> bool:
    if len(target) < power:
        return True
    else:
        return False


def spell_combiner(
    spell1: Spell, spell2: Spell
) -> Callable[[str, int], tuple[str, str]]:
    def combined_function(target: str, power: int) -> tuple[str, str]:
        res1 = spell1(target, power)
        res2 = spell2(target, power)
        return (res1, res2)

    return combined_function


def power_amplifier(base_spell: Spell, multiplier: int) -> Spell:
    def amplified_function(target: str, power: int) -> str:
        power *= multiplier
        return base_spell(target, power)

    return amplified_function


def conditional_caster(condition: Condition, spell: Spell) -> Spell:
    def cast_if(target: str, power: int) -> str:
        if condition(target, power) is True:
            return spell(target, power)
        else:
            return "Spell fizzled"

    return cast_if


def spell_sequence(
    spells: list[Callable[[str, int], Any]],
) -> Callable[[str, int], list[Any]]:
    def casting_from_list(target: str, power: int) -> list[Any]:
        res_list: list[str] = []
        for spell in spells:
            res_list.append(spell(target, power))
        return res_list

    return casting_from_list


if __name__ == "__main__":
    spl1 = fireball
    spl2 = magic_missile
    spl3 = heal
    print(f"\nTesting spell combiner for {spl1.__name__} and {spl2.__name__}")
    combiner = spell_combiner(spl1, spl2)
    res1 = combiner("enemy", 5)
    print(f"  Tuple with both result: {res1}")
    pw = 7
    mult = 3

    print(f"\nTesting power amplifier for {spl3.__name__}")
    print(f"  Multiplier = {3} || Base_power = {pw}")
    amplifier = power_amplifier(spl3, mult)
    res2 = amplifier("Dragon", pw)
    print(f"  Amplified spell should have a power of {pw * mult}")
    print(f"  Result : {res2}")

    print(f"\nTesting conditionnal casting for {spl2.__name__}")
    print("  condition is True if len(target) < power")
    conditional = conditional_caster(is_reachable, spl2)
    print("  testing when condition is True")
    print(f"    {conditional("elf", pw)}")
    print("  testing when condition is False")
    print(f"    {conditional("small fire dragon", pw)}")

    spells = [spl1, spl2, spl3, combiner, amplifier, conditional]
    print("\nTesting spell sequence on a poor little orc")
    all_cast = spell_sequence(spells)
    res4 = all_cast("poor little orc", pw)
    out: str = ""
    for res in res4:
        out += str(res)
        out += "\n  "
    print(f"  {out[0:-2]}")
