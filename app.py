
import streamlit as st
import json
from datetime import date, datetime, time
from agent import get_menu, calculate_item_total
from database import (
    save_order,
    find_available_table,
    save_reservation,
    save_complaint
)

# =====================================
# LOAD RESTAURANT KNOWLEDGE BASE
# =====================================
with open("knowledge_base.json", "r", encoding="utf-8") as file:
    data = json.load(file)

st.set_page_config(page_title="Spice Garden Restaurant", page_icon="🍽️")

st.title("🍽️ Spice Garden Restaurant")
st.write("Welcome! How can I help you today?")

# =====================================
# RESTAURANT MENU
# =====================================
tab1, tab2, tab3, tab4 = st.tabs(
    ["Menu", "Place Order", "Reservation", "Complaint"]
)

with tab1:
    st.subheader("Our Menu")
    for item in get_menu():
        st.write(f"**{item['name']}** — Rs. {item['price']}")

    st.write("**Opening hours:** 12:00 PM – 11:00 PM")
    st.write("**Delivery time:** 40–60 minutes")

# =====================================
# FOOD ORDERING
# =====================================
with tab2:
    st.subheader("Place Your Food Order")

    with st.form("order_form"):
        name = st.text_input("Customer Name")
        email = st.text_input("Email")
        address = st.text_input("Delivery Address")

        areas = [a["name"] for a in data["delivery"]["areas"]]
        area = st.selectbox("Delivery Area", areas)

        menu_names = [item["name"] for item in get_menu()]
        food = st.selectbox("Select Food", menu_names)
        quantity = st.number_input("Quantity", min_value=1, max_value=50, value=1)

        confirm = st.checkbox("I confirm this order")

        submit_order = st.form_submit_button("Submit Order")

        if submit_order:
            if not name.strip() or not address.strip() or "@" not in email:
                st.error("Please enter your name, valid email and address.")

            elif not confirm:
                st.warning("Please confirm your order first.")

            else:
                subtotal = calculate_item_total(food, quantity)
                delivery_fee = next(
                    a["fee"] for a in data["delivery"]["areas"]
                    if a["name"] == area
                )

                if subtotal < data["delivery"]["minimum_order"]:
                    st.error("Minimum delivery order is Rs. 500.")

                else:
                    total = subtotal + delivery_fee

                    order_id = save_order(
                        name, email, address,
                        f"{quantity} x {food}", total
                    )

                    st.success(f"Order confirmed! Order ID: {order_id}")
                    st.write(f"Food total: Rs. {subtotal}")
                    st.write(f"Delivery fee: Rs. {delivery_fee}")
                    st.write(f"**Grand Total: Rs. {total}**")

# =====================================
# TABLE RESERVATIONS
# =====================================
with tab3:
    st.subheader("Book a Table")

    with st.form("reservation_form"):
        r_name = st.text_input("Customer Name", key="r_name")
        r_email = st.text_input("Email", key="r_email")
        booking_date = st.date_input(
            "Reservation Date", min_value=date.today()
        )
        booking_time = st.time_input(
            "Reservation Time", value=time(19, 0)
        )
        party_size = st.number_input(
            "Number of Guests", min_value=1, max_value=8, value=2
        )

        confirm_booking = st.checkbox("Confirm my reservation")
        submit_booking = st.form_submit_button("Book Table")

        if submit_booking:
            if not r_name.strip() or "@" not in r_email:
                st.error("Please enter your name and a valid email.")

            elif not confirm_booking:
                st.warning("Please confirm your reservation.")

            else:
                booking_datetime = datetime.combine(
                    booking_date, booking_time
                )

                if booking_datetime < datetime.now():
                    st.error("Past reservation times are not allowed.")

                elif booking_time < time(12, 0) or booking_time > time(21, 30):
                    st.error("Reservations must start between 12:00 PM and 9:30 PM.")

                else:
                    table = find_available_table(
                        booking_date.isoformat(),
                        booking_time.strftime("%H:%M"),
                        party_size
                    )

                    if table:
                        reservation_id = save_reservation(
                            r_name,
                            r_email,
                            booking_date.isoformat(),
                            booking_time.strftime("%H:%M"),
                            party_size,
                            table
                        )

                        st.success(
                            f"Reservation confirmed! ID: {reservation_id}"
                        )
                        st.write(f"Your table number is {table}.")

                    else:
                        st.error(
                            "No suitable table is available. "
                            "Please choose another time."
                        )

# =====================================
# CUSTOMER COMPLAINTS
# =====================================
with tab4:
    st.subheader("Submit a Complaint")

    with st.form("complaint_form"):
        order_id = st.text_input("Your Order ID")
        description = st.text_area("Describe your complaint")

        submit_complaint = st.form_submit_button("Submit Complaint")

        if submit_complaint:
            if not order_id.strip() or not description.strip():
                st.error("Please provide your Order ID and complaint.")

            else:
                result = save_complaint(order_id, description)

                if result == "Order not found!" or result == "Invalid Order ID!":
                    st.error(result)
                else:
                    st.success(f"Complaint recorded! ID: {result}")
