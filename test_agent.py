
from restaurant_agent import restaurant_agent

response = restaurant_agent.run_sync(
    "Show me the complete restaurant menu with prices."
)

print(response.output)
