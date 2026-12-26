import json

# Load restaurant knowledge base
with open("knowledge_base.json", "r", encoding="utf-8") as file:
    restaurant_data = json.load(file)


# Function to search restaurant menu
def get_menu() -> list:
    return restaurant_data["menu"]


# Function to find a food item
def find_food_item(item_name: str) -> list:
    matches = []

    for item in restaurant_data["menu"]:
        if item_name.lower() in item["name"].lower():
            matches.append(item)

    return matches

# Function to calculate the total price of an item
def calculate_item_total(item_name: str, quantity: int) -> int:
    food_items = find_food_item(item_name)

    for item in food_items:
        if item["name"].lower() == item_name.lower():
            return item["price"] * quantity

    return 0
