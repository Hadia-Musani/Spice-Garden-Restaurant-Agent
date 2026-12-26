
from models import OrderRequest

order = OrderRequest(
    name="Ali",
    email="ali@gmail.com",
    address="Gulshan-e-Iqbal",
    items=[
        {"item_name": "Chicken Biryani", "quantity": 3}
    ]
)

print(order)
print("Order information is valid!")
