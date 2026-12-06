from booking import make_booking
from register import add_booking, format_bookings


def main():
    print("Журнал бронювань")
    entries = []
    while True:
        choice = input("1 — додати, 2 — список, 0 — вихід: ").strip()
        if choice == "0":
            break
        if choice == "1":
            room = input("Аудиторія: ")
            slot = input("Час (ГГ:ХХ): ")
            name = input("Ім’я: ")
            try:
                add_booking(entries, make_booking(room, slot, name))
                print("Бронювання додано.")
            except ValueError as error:
                print(error)
        elif choice == "2":
            if not entries:
                print("Бронювань поки немає.")
            for line in format_bookings(entries):
                print(line)
        else:
            print("Оберіть 0, 1 або 2.")


if __name__ == "__main__":
    main()
