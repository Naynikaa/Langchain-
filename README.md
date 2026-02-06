# LangChain GenAI Assignment

This repository contains two LangChain-based Generative AI applications developed as part of a GenAI Internship Assignment.  
Both tasks are included and documented within this single README file.

## Task 1: Multi-Agent System

Task 1 implements a multi-agent AI system where multiple specialized agents collaborate to complete a task efficiently.

### Agents
- Planner Agent– Plans and decomposes the task
- Research Agent – Collects and analyzes information
- Writer Agent – Generates the required content
- Reviewer Agent – Reviews and improves the final output

### How to Run Task 1
```bash
cd task1_multi_agent_langchain
pip install -r requirements.txt
python main.py

## Task 2: Conversational Knowledge Bot

This task focuses on building a conversational AI chatbot using LangChain that can answer user queries based on the content of a PDF document while maintaining conversation context.

### Description

The Conversational Knowledge Bot is designed to:
- Load and process a PDF document
- Convert document content into vector embeddings
- Store embeddings using a FAISS vector store
- Answer user questions using semantic search
- Maintain conversational memory for context-aware responses

This task demonstrates how LangChain can be used to build intelligent, document-aware chatbots.

### Features

- Question answering from PDF documents  
- Semantic similarity search using FAISS  
- Conversational memory for context retention  
- Continuous and interactive chat experience  

---

### How to Run Task 2

```bash
cd task2_conversational_bot
pip install -r requirements.txt
python chatbot.py
## Technologies Used

- Python – Core programming language used for building the applications  
- LangChain – Framework for developing LLM-powered applications  
- OpenAI API – Used for language model inference and embeddings  
- FAISS Vector Store – Enables fast and efficient semantic search over document embeddings  
- Conversational Memory – Maintains context across user interactions  
- PDF Document Processing – Extracts and processes text from PDF files for knowledge retrieval
