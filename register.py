def add_booking(entries, booking):
    for item in entries:
        if (item["room"], item["slot"]) == (booking["room"], booking["slot"]):
            raise ValueError("Цю аудиторію на цей час уже заброньовано.")
    entries.append(booking)


def format_bookings(entries):
    return [f"{item['room']} | {item['slot']} | {item['name']}" for item in entries]
