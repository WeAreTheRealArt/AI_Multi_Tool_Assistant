# AI Multi-Tool Assistant

Live Demo : https://aimultitoolassistant-buwlazhywyhwqhua5v5fej.streamlit.app/

An AI-powered assistant built with **LangChain**, **Google Gemini**, **Streamlit**, and **Docker**. The assistant can intelligently decide when to use external tools and provide natural language responses to user queries.

---

## Features

* AI-powered conversations using Google Gemini
* Tool calling with LangChain
* Weather information lookup
* GitHub repository search
* Streamlit web interface
* Dockerized for easy deployment
* Error handling and fallback responses

---

## Tech Stack

* Python
* LangChain
* Google Gemini API
* Streamlit
* Docker
* Requests
* Python Dotenv

---

## Available Tools

### Weather Tool

The assistant can fetch weather information for a city.

Example:

```text
What's the weather in Mumbai?
```

### GitHub Search Tool

The assistant can search GitHub repositories based on a topic.

Example:

```text
Find GitHub repositories about RAG
```

---

## Project Structure

```text
AI_Multi_Tool_Assistant/
│
├── app.py
├── agents.py
├── tools.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
├── README.md
└── .env
```

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd AI_Multi_Tool_Assistant
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Environment Variables

Create a `.env` file:

```env
GOOGLE_API_KEY=your_api_key_here
```

---

## Running Locally

```bash
streamlit run app.py
```

Open:

```text
http://localhost:8501
```

---

## Docker Setup

### Build Docker Image

```bash
docker build -t ai-multi-tool-assistant .
```

### Run Docker Container

```bash
docker run -p 8501:8501 --env-file .env ai-multi-tool-assistant
```

---

## How It Works

1. User enters a query.
2. Gemini decides whether a tool is needed.
3. If a tool is required:

   * LangChain generates a tool call.
   * The selected tool executes.
   * Tool output is returned to Gemini.
4. Gemini generates the final response.
5. The response is displayed in Streamlit.

---

## Example Queries

```text
What's the weather in Delhi?

Find GitHub repositories about machine learning.

Find GitHub repositories about RAG.

Who is Virat Kohli?
```

---

## Future Improvements

* Multiple tool execution
* Memory and conversation history
* News search tool
* Stock market tool
* Deployment to cloud platforms
* Authentication and user accounts

---

## Author

Krish Rathod

Built as a learning project to understand:

* LangChain Agents
* Tool Calling
* Streamlit
* Docker
* AI Application Development
