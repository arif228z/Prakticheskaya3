
seats = [
    [0, 0, 1, 0, 0, 0],
    [0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 1, 0],
    [0, 0, 0, 0, 0, 0]
]

while True:
    command = input("Команда: ").strip().lower()

    if command == "exit":
        print("Программа завершена")
        break

    elif command == "show":
        for i, row in enumerate(seats):
            print(f"Ряд {i + 1}: {' '.join(map(str, row))}")

    elif command == "book" or command == "cancel":
        row = int(input("Номер ряда: "))
        place = int(input("Номер места: "))


        if row < 1 or row > 4 or place < 1 or place > 6:
            print("Ошибка: несуществующий ряд или место")
            continue


        row -= 1
        place -= 1

        if command == "book":
            if seats[row][place] == 1:
                print("Ошибка: выбранное место уже занято")
            else:
                seats[row][place] = 1
                print("Место успешно забронировано")

        elif command == "cancel":
            if seats[row][place] == 0:
                print("Ошибка: выбранное место свободно")
            else:
                seats[row][place] = 0
                print("Бронирование успешно отменено")

    elif command == "stats":
        total = 0
        occupied = 0

        for row in seats:
            total += len(row)
            occupied += sum(row)

        free = total - occupied

        print(f"Всего мест: {total}")
        print(f"Свободных мест: {free}")
        print(f"Занятых мест: {occupied}")

    else:
        print("Ошибка: неизвестная команда")
