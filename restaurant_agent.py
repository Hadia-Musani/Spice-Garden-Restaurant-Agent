
from dotenv import load_dotenv
from pydantic_ai import Agent
from agent import get_menu, find_food_item, calculate_item_total

load_dotenv()

restaurant_agent = Agent(
    "openai:gpt-4o-mini",
    instructions="""
    You are a helpful restaurant assistant.
    Answer using restaurant menu information.
    Never invent prices or food items.
    Help customers with menu questions and orders.
    Be polite and concise.
    """
)

restaurant_agent.tool_plain(get_menu)
restaurant_agent.tool_plain(find_food_item)
restaurant_agent.tool_plain(calculate_item_total)
