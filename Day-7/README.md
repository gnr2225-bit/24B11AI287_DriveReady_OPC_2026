# Sweet Crumbs Home Bakery – Day 7

## Project Overview
Sweet Crumbs Home Bakery is an AI-powered bakery order management workflow developed using Python and LangGraph.

The system collects customer order details, calculates the total price, and requests owner approval before saving the order.

## Features
- AI-powered customer order processing
- Menu and price management
- Automatic order total calculation
- Human-in-the-loop owner approval
- Order approval and rejection
- Saving approved orders in a CSV file
- Workflow management using LangGraph

## Technologies Used
- Python
- LangGraph
- LangChain
- Groq LLM
- Pydantic
- CSV
- Python-dotenv

## Project Structure
```text
Day-7/
│
├── app.py
├── graph.py
├── tools.py
├── requirements.txt
├── .gitignore
│
├── data/
│   └── orders.csv
│
└── tests/
```

## Installation

1. Clone or download the repository.
2. Open the Day-7 folder in VS Code.
3. Create a virtual environment:

```bash
python -m venv .venv
```

4. Activate the environment on Windows:

```bash
.venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Create a `.env` file and add your own Groq API key:

```text
GROQ_API_KEY=your_api_key_here
```

## Run the Project

```bash
python app.py
```

## Workflow
1. Customer provides order details.
2. The system processes the order.
3. The total amount is calculated.
4. The owner receives an approval request.
5. If approved, the order is saved.
6. If rejected, the order is declined.

## Conclusion
The Sweet Crumbs Home Bakery workflow demonstrates how LangGraph can manage AI-powered tasks with human approval. It provides an organized and efficient approach to bakery order processing.

---
**Project:** Day-7 Tutorial  
**Domain:** AI and Workflow Automation
