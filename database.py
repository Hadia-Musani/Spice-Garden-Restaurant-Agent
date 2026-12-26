
import csv
import os
import uuid
from datetime import datetime

# =====================================
# FUNCTION 1: SAVE CUSTOMER FOOD ORDER
# =====================================
def save_order(name, email, address, items, total):

    order_id = "ORD-" + uuid.uuid4().hex[:6].upper()

    file_exists = os.path.exists("orders.csv")

    with open("orders.csv", "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "order_id", "name", "email",
                "address", "items", "total",
                "status", "created_at"
            ])

        writer.writerow([
            order_id, name, email, address,
            items, total, "Confirmed",
            datetime.now().isoformat()
        ])

    return order_id

# =====================================
# FUNCTION 2: SAVE TABLE RESERVATION
# =====================================
def save_reservation(name, email, date, start_time, party_size, table_no):

    reservation_id = "RES-" + uuid.uuid4().hex[:6].upper()

    file_exists = os.path.exists("reservations.csv")

    with open("reservations.csv", "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "reservation_id", "name", "email",
                "date", "start_time", "party_size",
                "table_no", "status"
            ])

        writer.writerow([
            reservation_id, name, email,
            date, start_time, party_size,
            table_no, "Confirmed"
        ])

    return reservation_id

# =====================================
# FUNCTION 3: CHECK TABLE AVAILABILITY
# =====================================
def find_available_table(date, start_time, party_size):

    import json
    from datetime import timedelta

    with open("knowledge_base.json", "r") as file:
        data = json.load(file)

    requested_start = datetime.strptime(
        date + " " + start_time, "%Y-%m-%d %H:%M"
    )
    requested_end = requested_start + timedelta(minutes=90)

    if requested_start.time() < datetime.strptime("12:00", "%H:%M").time():
        return None

    if requested_end.time() > datetime.strptime("23:00", "%H:%M").time():
        return None

    tables = sorted(
        [t for t in data["tables"] if t["seats"] >= party_size],
        key=lambda t: t["seats"]
    )

    for table in tables:
        available = True

        if os.path.exists("reservations.csv"):
            with open("reservations.csv", "r") as file:
                for reservation in csv.DictReader(file):

                    if (reservation["date"] == date
                        and reservation["table_no"] == table["table_no"]
                        and reservation["status"] == "Confirmed"):

                        existing_start = datetime.strptime(
                            date + " " + reservation["start_time"],
                            "%Y-%m-%d %H:%M"
                        )
                        existing_end = existing_start + timedelta(minutes=90)

                        if requested_start < existing_end and existing_start < requested_end:
                            available = False
                            break

        if available:
            return table["table_no"]

    return None



# =====================================
# FUNCTION 4: SAVE CUSTOMER COMPLAINT
# =====================================

def save_complaint(order_id, description):

    complaint_id = "CMP-" + uuid.uuid4().hex[:6].upper()

    if not os.path.exists("orders.csv"):
        return "Order not found!"

    # Verify Order ID
    with open("orders.csv", "r", newline="") as file:
        orders = csv.DictReader(file)

        valid_ids = [
            row["order_id"].strip()
            for row in orders
        ]

    if order_id.strip() not in valid_ids:
        return "Invalid Order ID!"

    # Save complaint
    file_exists = os.path.exists("complaints.csv")

    with open("complaints.csv", "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "complaint_id", "order_id",
                "description", "status", "created_at"
            ])

        writer.writerow([
            complaint_id, order_id,
            description, "Pending",
            datetime.now().isoformat()
        ])

    return complaint_id
