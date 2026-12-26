# Spice Garden Restaurant Agent

## 1. Project Overview
Spice Garden Restaurant Agent is a Python-based restaurant assistant designed to help customers explore the menu, place food orders, reserve tables and submit complaints through a simple chat interface.

## 2. Technologies Used
- Python 3.11
- Pydantic – Data validation
- PydanticAI – AI agent framework
- OpenAI API – Language model integration
- Streamlit – User interface
- JSON – Restaurant knowledge base
- CSV – Data storage

## 3. Main Features

**Menu Management**
- Displays restaurant menu and prices.
- Retrieves food information from the JSON knowledge base.

**Food Ordering**
- Collects customer information and food selection.
- Calculates food and delivery charges.
- Requires customer confirmation.
- Generates a unique Order ID.
- Saves orders in orders.csv.

**Table Reservations**
- Checks table capacity.
- Prevents overlapping reservations.
- Applies the 90-minute reservation duration.
- Assigns the smallest suitable available table.
- Generates a unique Reservation ID.

**Complaint Management**
- Verifies customer Order IDs.
- Records valid complaints.
- Generates a unique Complaint ID.
- Saves complaints in complaints.csv.

## 4. Project Files

- `agent.py` – Restaurant menu and calculation functions.
- `models.py` – Pydantic data validation models.
- `restaurant_agent.py` – PydanticAI agent configuration and tool registration.
- `database.py` – Order, reservation and complaint management.
- `app.py` – Streamlit application.
- `main.py` – Basic Python testing.
- `test_agent.py` – AI agent testing.
- `test_database.py` – Database function testing.
- `knowledge_base.json` – Restaurant information and menu.
- `.env` – API key configuration.
- `orders.csv` – Customer orders.
- `reservations.csv` – Table reservations.
- `complaints.csv` – Customer complaints.

## 5. Installation

Install the required packages:

```bash
pip install streamlit pydantic-ai "pydantic[email]" python-dotenv
```

## 6. Running the Application

Open the terminal in the project directory and run:

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal.

## 7. Testing

The following functionalities have been tested:
- Menu display.
- Food order creation and price calculation.
- Order ID generation.
- Table availability and overlapping reservation prevention.
- Reservation ID generation.
- Complaint validation and recording.
- CSV data storage.

## 8. Note on AI Integration

The PydanticAI agent and OpenAI API configuration have been prepared. Live model testing was blocked because the available OpenAI API account had exhausted its credits. The current Streamlit application uses Python-based workflows for its tested functionality.

## 9. Conclusion

The project demonstrates the use of Python, structured data validation, tool-based application functions, file-based storage and an interactive Streamlit interface to automate essential restaurant operations.