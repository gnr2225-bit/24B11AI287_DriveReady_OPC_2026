# Day 6 – Workflow Design and Implementation

## Overview
Day 6 focuses on understanding AI workflows, workflow planning, state management, conditional routing, and graph-based execution using LangGraph.

The tasks involve designing and implementing a bakery chatbot workflow that classifies customer messages and routes them to the appropriate processing nodes.

## Project Theme
**Sweet Crumbs – Home Bakery Chatbot**

A chatbot designed to handle customer messages related to bakery orders, frequently asked questions, and general conversations.

## Concepts Learned
- Understanding Workflow vs Agent
- Workflow planning and design
- Drawing workflow diagrams
- State management using `TypedDict`
- Message intent classification
- Conditional routing
- Creating nodes and edges using LangGraph
- Graph visualization using Mermaid
- Testing workflow execution using `graph.stream()`

## Tasks Completed

### Task 1: Draw First
Designed a bakery chatbot workflow diagram showing the flow of customer messages from input to classification and appropriate response generation.

### Task 2: Define Your State
Created a `TypedDict` to maintain workflow information:
- `message` – Customer input
- `intent` – Classified message intent
- `reply` – Generated response

### Task 3: Build Your Router
Implemented a message classifier with three intent categories:
- `order` – Bakery order-related messages
- `faq` – Frequently asked questions
- `other` – Greetings and unrelated messages

Created a LangGraph workflow with multiple nodes and conditional edges to route messages based on their intent.

### Task 4: See It
Visualized the workflow graph using Mermaid to understand the connections between nodes and conditional paths.

### Task 5: Test Every Path
Tested all three workflow branches using sample customer messages.

| Intent | Sample Message |
|---|---|
| Order | I want to order 2 plum cakes. |
| FAQ | What is the price of a plum cake? |
| Other | Good morning! |

Used `graph.stream()` to observe workflow execution and verify the output of each branch.

## Tools and Technologies
- Python
- Google Colab
- LangGraph
- Mermaid
- TypedDict

## Learning Outcome
Through Day 6, I learned how to design and implement a graph-based AI workflow, manage workflow state, classify user messages, implement conditional routing, visualize graph structures, and test different execution paths.

## Conclusion
Day 6 provided practical experience in building structured AI workflows using LangGraph. The Sweet Crumbs bakery chatbot demonstrates how customer messages can be classified and automatically routed to appropriate processing paths.
