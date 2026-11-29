# Day 5 – Building an AI Agent with LangChain

## 📌 Overview

Day 5 focuses on building an AI agent using LangChain and Groq. The agent is designed for a bakery called **Sweet Crumbs Bakery** and can answer customer questions, check menu prices, check item availability, log orders, and remember conversations.

This day helped me understand how LLMs work with tools, vector databases, memory, and external services to build a practical AI application.

## 🎯 Objectives

- Connect an LLM using Groq.
- Create custom tools for the AI agent.
- Understand tool calling.
- Build a FAQ knowledge base using ChromaDB.
- Implement Retrieval-Augmented Generation (RAG).
- Create a LangChain agent.
- Implement conversation memory using Thread IDs.
- Log customer orders into Google Sheets.
- Test and evaluate the agent.

## 🛠️ Technologies Used

- Python
- LangChain
- Groq
- ChromaDB
- Google Colab
- Google Sheets
- RAG (Retrieval-Augmented Generation)

## 📚 Tasks Completed

### 1. Groq LLM Setup
- Connected to the Groq LLM.
- Configured the model to generate responses.

### 2. Custom Tools
Created custom tools for the bakery agent:

- `get_price` – Retrieves the price of bakery items.
- `is_open` – Checks whether the bakery is open.
- `log_order` – Records customer orders.

### 3. FAQ Knowledge Base
- Created an FAQ dataset for Sweet Crumbs Bakery.
- Stored FAQ information using ChromaDB.
- Created a vector collection named `sweet_crumbs_faq`.
- Retrieved relevant information using similarity search.

### 4. RAG (Retrieval-Augmented Generation)
- Connected the FAQ knowledge base with the LLM.
- Retrieved relevant information from the database.
- Used retrieved information to answer customer questions.

### 5. LangChain Agent
- Built an AI agent using LangChain.
- Connected the agent with custom tools.
- Allowed the agent to decide when to use tools.

### 6. Conversation Memory
- Implemented conversation memory using Thread IDs.
- Maintained context across multiple messages.
- Tested conversations with different thread IDs.

### 7. Google Sheets Integration
- Connected the agent with Google Sheets.
- Logged customer order information.

### 8. Testing and Evaluation
- Tested different customer queries.
- Checked tool calling.
- Tested FAQ retrieval.
- Checked conversation memory.
- Evaluated the agent's responses.

## 🔄 Workflow

Customer Query → LangChain Agent → LLM

The agent decides whether to:

- Use a tool to check prices.
- Check bakery opening hours.
- Log an order.
- Retrieve answers from the FAQ knowledge base using RAG.

Finally, the agent generates a response for the customer.

## 💡 What I Learned

- How to connect an LLM using Groq.
- How to create and use custom tools.
- How tool calling works in an AI agent.
- How ChromaDB stores and retrieves information.
- How RAG helps an AI agent answer questions using a knowledge base.
- How to build an agent using LangChain.
- How Thread IDs help maintain conversation context.
- How to connect an AI workflow with Google Sheets.
- How to test an AI agent.

## 🚀 Project

**Sweet Crumbs Bakery AI Agent**

A simple AI-powered bakery assistant that can answer FAQs, check prices, check availability, and record customer orders.

---

## 📅 Day 5 Completed

I successfully built and tested a basic AI agent using LangChain, Groq, custom tools, ChromaDB, RAG, conversation memory, and Google Sheets integration.
