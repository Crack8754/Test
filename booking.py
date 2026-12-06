def make_booking(room, slot, name):
    room, slot, name = room.strip(), slot.strip(), name.strip()
    if not all((room, slot, name)):
        raise ValueError("Усі поля обов’язкові.")
    return {"room": room, "slot": slot, "name": name}
