from functools import reduce

menu = {
    "coffee": 120,
    "tea": 80,
    "sandwich": 200,
    "cake": 150,
    "juice": 100
}

order = {}

def all_menu_by_name(menu):
    print("Ваш заказ по алфавиту: ")
    for dish, price in sorted(menu.items(), key=lambda x: x[0]):
        print(f"{dish} - {price}")
    return menu

def all_menu_by_price(menu):
    print("Ваш заказ по цене: ")
    for dish, price in sorted(menu.items(), key=lambda x: x[1]):
        print(f"{dish} - {price}")
    return menu

def average_price(menu):
    if not menu:
        print("Меню пустое")
    else:
        avg = sum(map(lambda x: x[1], menu.items())) / len(menu)
        print(f"Средняя цена {avg}")
    return menu

def add_dish(menu):
    dish_input = input("Введите название блюда: ")
    price_input = int(input("Введите цену блюда: "))
    menu.update({dish_input: price_input})
    print(f"Блюдо {dish_input} добавлено/обновлено")
    return menu

def delete_dish(menu):
    dish = input("Введите блюдо, которое хотите удалить: ")
    print(f"{dish} удален, цена была {menu.pop(dish)} руб") if dish in menu else print("Такого блюда нет")
    return menu

def cheaper_than(menu):
    max_price = int(input("Введите максимальную цену: "))
    cheap = list(filter(lambda x: x[1] < max_price, menu.items()))
    if cheap:
        print(f"Блюда дешевле {max_price} руб: ")
        for dish, price in cheap:
            print(f"{dish} - {price}")
    else:
        print(f"Нет блюд дешевле {max_price}")
    return menu

def cheap_and_rich_dish(menu):
    cheap = min(menu.items(), key=lambda x: x[1])
    rich = max(menu.items(), key=lambda x: x[1])
    print(f"Самое дешевое блюдо: {cheap[0]} - {cheap[1]}")
    print(f"Самое дорогое блюдо: {rich[0]} - {rich[1]}")
    return menu

def only_drinks(menu):
    drinks = list(filter(lambda x: x[0] in ["coffee", "tea", "juice"], menu.items()))
    sorted_drinks = sorted(drinks, key=lambda x: x[1])
    print(f"Напитки по цене: ")
    if sorted_drinks:
        for dish, price in sorted_drinks:
            print(f"{dish} - {price}")
    else:
        print("Таких напитков нет")
    return menu

def make_order(menu):
    global order
    order_input = input("Введите блюда через запятую: ")
    dishes = list(map(lambda x: x.strip() , order_input.split(",")))
    valid_dishes = list(filter(lambda x: x in menu, dishes))
    order = dict(map(lambda x: (x, menu[x]), valid_dishes))
    print("Ваш заказ", order if order else "Пустой")
    return menu

def total_order(menu):
    if not order:
        print("Заказ пустой")
        return 0
    else:
        total = reduce(lambda x, y: x + y, order.values(), 0)
        print(f"Сумма вашего заказа: {total} руб.")
    return menu

def show_order(menu):
    if not order:
        print("Заказ пустой")
        return
    else:
        print("Ваш заказ: ")
        for i,(dish,price) in enumerate(order.items(), start=1):
            print(f"{dish} - {price}")
        total_order(menu)
    return menu

def main():
    actions = {
        "1": all_menu_by_name,
        "2": all_menu_by_price,
        "3": average_price,
        "4": add_dish,
        "5": delete_dish,
        "6": cheaper_than,
        "7": cheap_and_rich_dish,
        "8": only_drinks,
        "9": make_order,
        "10": total_order,
        "11": show_order,
        "0": exit
    }

    global menu
    while True:
        print("Меню: ")
        print("1. Все меню по алфавиту")
        print("2. Все меню по цене")
        print("3. Средняя цена")
        print("4. Добавить блюдо")
        print("5. Удалить блюдо")
        print("6. Показать все блюда дешевле определенной суммы")
        print("7. Найти самое дорогое и самое дешевое блюдо")
        print("8. Только напитки")
        print("9. Создать заказ")
        print("10. Общая стоимость заказа")
        print("11. Показать заказ")
        print("0. Выход")

        choice = input("Выберите действие: ")
        action = actions.get(choice)
        if action:
            menu = action(menu)
        else:
            print("Неверный выбор")

main()