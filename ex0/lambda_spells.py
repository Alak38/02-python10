#!/usr/bin/python3


def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    return sorted(artifacts, key=lambda x: x["power"], reverse=True)


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    return list(filter(lambda x: (x["power"] > min_power), mages))


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda x: f"* {x} *", spells))


def mage_stats(mages: list[dict]) -> dict:
    max_find = lambda magicians: int((max(mag["power"] for mag in magicians)))
    max_power = max_find(mages)
    min_find = lambda magicians: int((min(mag["power"] for mag in magicians)))
    min_power = min_find(mages)
    average_find = lambda magicians: float((sum(mag["power"] for mag in magicians))/ len(magicians))
    average = round(average_find(mages), 2)

    return_dict = {
        "max_power":max_power,
        "min_power":min_power,
        "avg_power":average
    }
    return return_dict


if __name__=="__main__":
    artifacts = [{'name': 'Shadow Blade', 'power': 92, 'type': 'weapon'}, {'name': 'Ice Wand', 'power': 101, 'type': 'accessory'}, {'name': 'Water Chalice', 'power': 68, 'type': 'focus'}, {'name': 'Lightning Rod', 'power': 88, 'type': 'accessory'}]
    print("\n== Sorting artifacts ==\n")
    print("List of 'name -> power' before sorting")
    for artif in artifacts:
        print(f"{artif['name']} -> {artif['power']}")
    artifact_sorter(artifacts)
    print("\nList of 'name -> power' before sorting")
    for artif in artifacts:
        print(f"{artif['name']} -> {artif['power']}")
    mages = [{'name': 'Rowan', 'power': 66, 'element': 'water'}, {'name': 'River', 'power': 99, 'element': 'wind'}, {'name': 'Casey', 'power': 96, 'element': 'fire'}, {'name': 'Kai', 'power': 77, 'element': 'light'}, {'name': 'Zara', 'power': 78, 'element': 'ice'}]
    print("\n== Filtering mages ==\n")
    min_power = 78
    print(f"List of 'name -> power' before filtering with min_power = {min_power}")
    for mage in mages:
        print(f"{mage['name']} -> {mage['power']}")
    mages_filtered = power_filter(mages, min_power)
    print("\nList of 'name -> power' after filtering")
    for mage in mages_filtered:
            print(f"{mage['name']} -> {mage['power']}")
    spells = ['shield', 'tsunami', 'heal', 'meteor']
    print("\n== Transforming spells ==\n")
    print("List of spells before transformation")
    print(spells)
    spells = spell_transformer(spells)
    print("\nList of spells after transformation")
    print(spells)
    print("\n== Calculating mages stats ==")
    stats = mage_stats(mages)
    out: str ="  "
    for dic in stats:
        out += dic+" "+str(stats[dic])+", " 
    print (out[0:-2])
