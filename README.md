# 🔎 AI Research Assistant using LangChain & Gemini

An AI-powered research assistant built using **Python, LangChain, Google Gemini, Wikipedia, and web search**. The application accepts a research query and uses an AI agent with external tools to gather and organize relevant information.

## 📌 Project Overview

The user enters a research question, and the LangChain agent determines which tools are required to answer it.

```text
User Query
    ↓
LangChain Agent
    ↓
Google Gemini
    ↓
┌──────────────┬──────────────┐
│ Web Search   │  Wikipedia   │
└──────────────┴──────────────┘
    ↓
Research Response
```

## ✨ Features

* 🤖 AI-powered research using Google Gemini
* 🔎 Web search integration
* 📚 Wikipedia integration
* 🛠️ LangChain AI agent and tool calling
* 📄 Structured output using Pydantic
* 💾 Save research results to a text file
* 🌐 External API integration

## 🧰 Technologies Used

* **Python**
* **LangChain**
* **Google Gemini**
* **Wikipedia**
* **DuckDuckGo Search**
* **Pydantic**
* **python-dotenv**

## 📂 Project Structure

```text
A-project-of-using-api/
│
├── main.py
├── tools.py
├── requirements.txt
├── .gitignore
└── README.md
```

### `main.py`

Contains the main application logic, Gemini model configuration, LangChain agent, user input, and structured research response.

### `tools.py`

Contains the external tools used by the research agent, including web search, Wikipedia, and the file-saving tool.

### `requirements.txt`

Contains the Python packages required to run the project.

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/vikasbb06/A-project-of-using-api.git
cd A-project-of-using-api
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API Key

Create a `.env` file and add your Google API key:

```text
GOOGLE_API_KEY=your_api_key_here
```

## ▶️ Run the Project

```bash
python main.py
```

Example query:

```text
What are the applications of Artificial Intelligence in agriculture?
```

The agent processes the query, uses the required tools, and generates a structured research response.

## 🎯 Objectives

* Learn LLM and API integration.
* Understand LangChain agents and tool calling.
* Integrate external research sources.
* Generate structured AI responses.
* Build a practical AI-powered research application.

## 🚀 Future Improvements

* Add a graphical/web interface.
* Add PDF and document research.
* Add automatic citation generation.
* Store research history in a database.
* Add conversation history.
* Deploy the application to the cloud.
