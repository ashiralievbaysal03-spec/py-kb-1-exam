def add_booking(bookings, sessions, halls):
    if not sessions:
        print("No sessions!")
        return

    for s in sessions:
        print(s)

    sid = input("Session ID: ")

    for s in sessions:
        if str(s["id"]) == sid:
            session = s
            break
    else:
        print("Session not found!")
        return

    name = input("Customer name: ")
    if not name:
        print("Name is empty!")
        return

    for h in halls:
        if h["id"] == session["hall_id"]:
            hall = h
            break
    else:
        print("Hall not found!")
        return

    row = input("Row: ")
    seat = input("Seat: ")

    if not row.isdigit() or not seat.isdigit():
        print("Wrong row or seat!")
        return

    row, seat = int(row), int(seat)

    if row < 1 or row > hall["rows"] or seat < 1 or seat > hall["seats"]:
        print("Seat does not exist!")
        return

    for b in bookings:
        if b["session_id"] == session["id"] and b["row"] == row and b["seat"] == seat:
            print("Seat already booked!")
            return

    bookings.append({
        "id": len(bookings) + 1,
        "session_id": session["id"],
        "customer_name": name,
        "row": row,
        "seat": seat
    })
    print("Booking added!")


def show_bookings(bookings, sessions):
    for b in bookings:
        print(b)

    if not bookings:
        print("No bookings!")


def cancel_booking(bookings):
    bid = input("Booking ID: ")

    for b in bookings:
        if str(b["id"]) == bid:
            bookings.remove(b)
            print("Booking cancelled!")
            return

    print("Booking not found!")