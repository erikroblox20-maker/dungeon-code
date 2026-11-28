from character import create_hero
hero_stats = {
    "hp": 180,
    "attack": 30,
    "defense": 8,
    "level": 1
}
hero = create_hero("Torgim", hero_stats)
print("Dungeon Code")
print("Героя створено!")
print("Ім'я:", hero["name"])
print("Здоров'я:", hero["hp"])
print("Атака:", hero["attack"])
print("Захист:", hero["defense"])
print("Рівень:", hero["level"])