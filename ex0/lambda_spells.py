#!/usr/bin/python3
from typing import Any

artifact = dict[str, Any]
magic = dict[str, Any]


def artifact_sorter(artifacts: list[artifact]) -> list[artifact]:
    return sorted(artifacts, key=lambda x: x["power"], reverse=True)


def power_filter(mages: list[magic], min_power: int) -> list[magic]:
    return list(filter(lambda x: (x["power"] > min_power), mages))


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda x: f"* {x} *", spells))


def mage_stats(mages: list[magic]) -> magic:
    max_pow = (lambda ma: int((max(m["power"] for m in ma))))(mages)
    min_pow = (lambda ma: int((min(m["power"] for m in ma))))(mages)
    av_pow = (lambda x: float((sum(m["power"] for m in x)) / len(x)))(mages)
    av_pow = round(av_pow, 2)

    return_dict = {
        "max_power": max_pow,
        "min_power": min_pow,
        "avg_power": av_pow,
    }
    return return_dict


if __name__ == "__main__":
    artifacts = [
        {"name": "Shadow Blade", "power": 92, "type": "weapon"},
        {"name": "Ice Wand", "power": 101, "type": "accessory"},
        {"name": "Water Chalice", "power": 68, "type": "focus"},
        {"name": "Lightning Rod", "power": 88, "type": "accessory"},
    ]
    print("\n== Sorting artifacts ==\n")
    print("List of 'name -> power' before sorting")
    for artif in artifacts:
        print(f"{artif['name']} -> {artif['power']}")
    artifact_sorter(artifacts)
    print("\nList of 'name -> power' before sorting")
    for artif in artifacts:
        print(f"{artif['name']} -> {artif['power']}")
    mages = [
        {"name": "Rowan", "power": 69, "element": "water"},
        {"name": "River", "power": 99, "element": "wind"},
        {"name": "Casey", "power": 96, "element": "fire"},
        {"name": "Kai", "power": 77, "element": "light"},
        {"name": "Zara", "power": 78, "element": "ice"},
    ]
    print("\n== Filtering mages ==\n")
    min_power = 78
    print("List of 'name -> power' before "
          f"filtering with min_power = {min_power}")
    for mage in mages:
        print(f"{mage['name']} -> {mage['power']}")
    mages_filtered = power_filter(mages, min_power)
    print("\nList of 'name -> power' after filtering")
    for mage in mages_filtered:
        print(f"{mage['name']} -> {mage['power']}")
    spells = ["shield", "tsunami", "heal", "meteor"]
    print("\n== Transforming spells ==\n")
    print("List of spells before transformation")
    print(spells)
    spells = spell_transformer(spells)
    print("\nList of spells after transformation")
    print(spells)
    print("\n== Calculating mages stats ==")
    stats = mage_stats(mages)
    out: str = "  "
    for dic in stats:
        out += dic + " " + str(stats[dic]) + ", "
    print(out[0:-2])
