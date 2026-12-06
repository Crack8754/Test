def add_booking(entries, booking):
    entries.append(booking)


def format_bookings(entries):
    return [f"{item['room']} | {item['slot']} | {item['name']}" for item in entries]
