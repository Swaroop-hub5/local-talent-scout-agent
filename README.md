# 🕵️‍♀️ Local Talent Scout AI Agent

> **A privacy-first RAG agent that autonomously discovers influencers and drafts outreach emails using Llama 3.2.**

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Docker](https://img.shields.io/badge/Docker-Compose-2496ED)
![LangGraph](https://img.shields.io/badge/LangGraph-Agentic-orange)
![Llama 3.2](https://img.shields.io/badge/Model-Llama_3.2-purple)

## 📖 Overview
This project is a local AI agent designed to help marketing teams scout talent without relying on expensive SaaS platforms or exposing data to external APIs. 

It uses a **Retrieval-Augmented Generation (RAG)** architecture to search a local vector database of 10,000 synthetic influencers. The agent is built on **LangGraph**, allowing it to reason, select tools, and perform multi-step workflows (e.g., "Find a gamer, then write them an email").

## 🏗️ Architecture
```mermaid
graph TD
    User["User (Browser)"] -->|Chat Interface| UI["Streamlit App"]
    UI -->|Invokes| Agent["LangGraph Agent"]
    
    subgraph "The Brain (Local Docker)"
        Agent -->|Reasoning| LLM["Ollama (Llama 3.2)"]
    end
    
    subgraph "Tools & Memory"
        Agent -->|Vector Search| DB[("Postgres + pgvector")]
        Agent -->|Action| Email["Email Drafter Tool"]
    end
    
    DB -->|Returns Profiles| Agent
    Email -->|Returns Draft| Agent
    Agent -->|Final Response| UI