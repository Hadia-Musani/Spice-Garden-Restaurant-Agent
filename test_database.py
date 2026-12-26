
from database import (
    save_order,
    find_available_table,
    save_reservation,
    save_complaint
)

# TEST 1: Save a food order
order_id = save_order(
    "Ali",
    "ali@gmail.com",
    "Gulshan-e-Iqbal",
    "3 Chicken Biryani",
    1350
)
print("Order ID:", order_id)

# TEST 2: Check table availability
table = find_available_table("2026-12-27", "19:00", 4)
print("Available Table:", table)

# TEST 3: Save reservation
if table:
    reservation_id = save_reservation(
        "Ali",
        "ali@gmail.com",
        "2026-12-27",
        "19:00",
        4,
        table
    )
    print("Reservation ID:", reservation_id)

# TEST 4: Save complaint
complaint_id = save_complaint(
    order_id,
    "Food arrived cold"
)
print("Complaint ID:", complaint_id)
