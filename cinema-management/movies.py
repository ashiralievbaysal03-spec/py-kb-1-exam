def add_hall(halls):
    name = input("Введите название зала: ")
    if name == "":
        print("Ошибка: название зала не может быть пустым!")
        return

    try:
        rows = int(input("Введите количество рядов: "))
        seats_per_row = int(input("Введите количество мест в каждом ряду: "))
    except ValueError:
        print("Ошибка: введите число!")
        return

    if rows <= 0 or seats_per_row <= 0:
        print("Ошибка: ряды и места должны быть больше 0!")
        return

    new_id = 1
    if len(halls) > 0:
        new_id = halls[-1]["id"] + 1

    hall = {
        "id": new_id,
        "name": name,
        "rows": rows,
        "seats_per_row": seats_per_row
    }
    halls.append(hall)
    print(f"Зал '{name}' добавлен!")

def show_halls(halls):
    if len(halls) == 0:
        print("Залов пока нет")
        return

    print("Список залов:")
    for hall in halls:
        capacity = hall["rows"] * hall["seats_per_row"]
        print(f"{hall['id']}. {hall['name']} - рядов: {hall['rows']}, мест в ряду: {hall['seats_per_row']}, вместимость: {capacity}")

# Проверка
halls = []
add_hall(halls)
show_halls(halls)
