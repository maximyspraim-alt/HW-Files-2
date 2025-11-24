def parse_ingredient_line(line: str) -> dict:
    parts = [part.strip() for part in line.split('|')]
    if len(parts) != 3:
        raise ValueError(f"Некорректный формат строки ингредиента: {line}")
    return {
        'ingredient_name': parts[0],
        'quantity': int(parts[1]),
        'measure': parts[2]
    }


def load_recipes_from_file(file_path: str) -> dict:
    recipes = {}
    with open(file_path, encoding='utf-8') as f:
        lines = [line.strip() for line in f if line.strip()]

    i = 0
    while i < len(lines):
        dish_name = lines[i]
        i += 1
        if not dish_name:
            continue
        try:
            num_ingredients = int(lines[i])
        except (ValueError, IndexError) as e:
            raise ValueError(f"Ожидалось число ингредиентов после названия блюда '{dish_name}'") from e
        i += 1

        ingredients = []
        for _ in range(num_ingredients):
            if i >= len(lines):
                raise ValueError(f"Недостаточно строк для ингредиентов в блюде '{dish_name}'")
            ingredient = parse_ingredient_line(lines[i])
            ingredients.append(ingredient)
            i += 1

        recipes[dish_name] = ingredients

    return recipes

def get_shop_list_by_dishes(cook_book: dict, dishes: list, person_count: int) -> dict:
    if person_count <= 0:
        raise ValueError("Количество персон должно быть положительным числом.")

    shop_list = {}

    for dish in dishes:
        if dish not in cook_book:
            raise ValueError(f"Блюдо '{dish}' отсутствует в кулинарной книге.")

        for ingredient in cook_book[dish]:
            name = ingredient["ingredient_name"]
            quantity = ingredient["quantity"] * person_count
            measure = ingredient["measure"]

            if name in shop_list:
                # Если ингредиент уже есть — добавляем количество
                shop_list[name]["quantity"] += quantity
            else:
                # Иначе создаём новую запись
                shop_list[name] = {"measure": measure, "quantity": quantity}

    return shop_list

cookbook = load_recipes_from_file("recipes.txt")

shop_list = get_shop_list_by_dishes(cookbook, ["Омлет", "Утка по-пекински"], 2)

print(shop_list)