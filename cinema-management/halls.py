def add_hall(halls):
    name = input("Введите название зала: ")
    if name == "":
        print("Ошибка: название не может быть пустым!")
        return
    rows = int(input("Введите количество рядов: "))
    seats = int(input("Введите количество мест в каждом ряду: "))
    if rows <= 0 or seats <= 0:
        print("Ошибка: ряды и места должны быть больше 0!")
        return
    hall = {"name": name, "rows": rows, "seats": seats}
    halls.append(hall)
    print(f"Зал '{name}' добавлен!")

def show_halls(halls):
    if len(halls) == 0:
        print("Залов пока нет")
        return
    print("Список залов:")
    for i, hall in enumerate(halls, 1):
        capacity = hall["rows"] * hall["seats"]
        print(f"{i}. {hall['name']} - рядов: {hall['rows']}, мест в ряду: {hall['seats']}, вместимость: {capacity}")

halls = []
add_hall(halls)
show_halls(halls)
