# Day 4 – Tools, Structured Output and Google Sheets

## Project Overview

This project builds a bakery assistant for **Sweet Crumbs Home Bakery** using Python, LangChain, Groq, Pydantic and Google Sheets.

The assistant can:
- Check bakery item prices.
- Check bakery opening hours.
- Convert customer messages into structured order records.
- Validate and save orders to Google Sheets.
- Use tools through a LangChain agent and display its execution trace.

## Requirements

- Google Colab
- Groq API key saved in Colab Secrets as `GROQ_API_KEY`
- Google account to create and access Google Sheets

## Installation and Setup

```python
!pip install -q langchain langchain-groq gspread pydantic
```

Configure the Groq API key and initialize the model.

## Tasks Completed

### Task 1 – Create Tools Using @tool

Created two tools:

- `get_price`: Calculates the total price of a bakery item based on quantity.
- `is_open`: Checks the bakery's opening hours for a selected weekday.

Menu:
- Plum cake – Rs 500
- Chocolate cake – Rs 650
- Cupcake – Rs 80

### Task 2 – Structured Output Using Pydantic

Created an `Order` model with the following fields:

- Name
- Item
- Quantity
- Date
- Eggless

Used `llm.with_structured_output(Order)` to convert five customer messages into structured order records.

### Task 3 – Save Orders to Google Sheets

Connected Google Colab to Google Sheets using `gspread`.

Created a spreadsheet named **Sweet Crumbs Orders** with the columns:

`name`, `item`, `qty`, `date`, `eggless`, `total`

Created the `log_order` tool to validate an order, calculate its total and save it as a new row.

### Task 4 – Test Tool Names and Descriptions

Compared a tool with the unclear name `tool1` and description `Does stuff.` against a clearly named tool, `check_bakery_hours`.

Observed how clear tool names and descriptions help an agent identify the correct tool.

### Task 5 – Read the Agent Trace

Created a LangChain agent using the `get_price` and `is_open` tools.

Used `pretty_print()` to display the agent trace and counted the AI model messages and tool calls.

The trace shows the customer question, tool calls, tool results and final response.

## How to Run

1. Open Google Colab and create a new notebook.
2. Add your Groq API key to Colab Secrets as `GROQ_API_KEY`.
3. Run the common setup cell.
4. Run Tasks 1 to 5 in order.
5. Sign in to Google when Colab asks for permission during Task 3.
6. Open the Google Sheet URL printed by the notebook to check saved orders.

## Important Notes

- Keep all task cells in the same notebook because later tasks reuse earlier functions and objects.
- Create the Google Sheet only once.
- Run Google authentication before using the `log_order` tool.
- Actual model responses and tool-call counts may vary between runs.
- Do not share your Groq API key publicly.

## Conclusion

Day 4 demonstrates how to give an AI agent useful Python tools, convert customer messages into validated structured data, and save confirmed orders to Google Sheets. It also demonstrates why clear tool descriptions and readable execution traces are important.
