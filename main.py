from Herobrin67 import CLASSES, create_hero, show_stats


def main():
    print("=== PYTHONPROLAB STUDIO: DUNGEON CODE ===")
    name = input("Введите имя героя: ").strip() or "Безіменний"
    print("Доступные класи:", ", ".join(CLASSES))
    hero_class = input("Выберете клас: ").strip().capitalize()

    if hero_class not in CLASSES:
        print("Такого класса нет, автоматически выбрать класс Икс Данил.")

    player = create_hero(name, hero_class)
    show_stats(player)


if __name__ == "__main__":
    main()