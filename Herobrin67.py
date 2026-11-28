import random

LOCATIONS = [
   "ЛОГОВО Железокованого "
   "Замок Скульптора "
   "Заёмок НП"
]

CLASSES = {
    "Икс Данил": {"hp": 120, "attack":25, "item": "Огромный Меч Гатса"},
    "Клайп":{"hp": 250, "attack(паркур)":9.5, "item": "Копьё песочной бури"},
    "Бишка":{"hp": 300, "attack":60, "item": "Алмазный меч"}
}

def create_hero(name, hero_class):
    if hero_class not in CLASSES:
        hero_class = "Икс Данил"
    base = CLASSES[hero_class]
    return {
        "name": name,
        "class": hero_class,
        "hp": base["hp"],
        "attack": base["attack"],
        "inventory": [base["item"],"64 Стейка", "Броня Гатса"],
        "start_location": random.choice(LOCATIONS)
    }

def show_stats(hero):
    print(f"\n---{hero['name']} ({hero['class']})---")
    print(f"HP: {hero['hp']} | Атака: {hero['attack']}")
    print("Инвернтарь:", ",".join(hero["inventory"]) )
    print("Стравтовая Локация", hero["start_location"])