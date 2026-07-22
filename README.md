# 🤖 AI Multi-Tool Assistant

**Live Demo:**
https://aimultitoolassistant-buwlazhywyhwqhua5v5fej.streamlit.app/

An AI-powered multi-tool assistant built using **LangChain**, **Google Gemini**, **FastAPI**, **Streamlit**, and **Docker**. The assistant intelligently decides when to use external tools, executes them, and returns natural language responses to user queries.

---

## 🚀 Features

* AI-powered conversations using Google Gemini
* LangChain Tool Calling Agent
* Weather Information Retrieval
* GitHub Repository Search
* FastAPI REST API Backend
* Streamlit Frontend Interface
* Pydantic Request & Response Validation
* Dockerized Deployment
* Automatic API Documentation (Swagger UI)
* Error Handling & Fallback Responses

---

## 🛠 Tech Stack

### Backend

* FastAPI
* Pydantic
* LangChain
* Google Gemini

### Frontend

* Streamlit

### DevOps

* Docker

### Utilities

* Python
* Requests
* Python Dotenv

---

## 📂 Project Structure

```text
AI_Multi_Tool_Assistant/
│
├── app.py                 # Streamlit Frontend
├── api.py                 # FastAPI Backend
├── agents.py              # LangChain Agent Logic
├── tools.py               # Custom Tools
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
├── README.md
└── .env
```

---

## 🔧 Available Tools

### 🌤 Weather Tool

Fetches real-time weather information for a city.

**Example Queries**

* What's the weather in Mumbai?
* Weather in Surat

---

### 💻 GitHub Repository Search Tool

Searches GitHub repositories by topic.

**Example Queries**

* Find GitHub repositories about RAG
* Find GitHub repositories about machine learning

---

## 🧠 How It Works

1. User submits a query.
2. Gemini analyzes the request.
3. LangChain determines whether a tool is required.
4. If needed, the appropriate tool is executed.
5. Tool output is sent back to Gemini.
6. Gemini generates the final response.
7. Response is returned through Streamlit or FastAPI.

---

## 📡 FastAPI Endpoints

### Home

```http
GET /
```

Returns API status.

### Health Check

```http
GET /health
```

Returns service health information.

### Chat Endpoint

```http
POST /chat
```

Request:

```json
{
  "query": "weather in surat"
}
```

Response:

```json
{
  "response": "Current weather in Surat..."
}
```

### Swagger Documentation

```text
http://localhost:8000/docs
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone <repository-url>
cd AI_Multi_Tool_Assistant
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

**Windows**

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

Create a `.env` file:

```env
GOOGLE_API_KEY=your_api_key_here
```

---

## ▶️ Running Locally

### Streamlit Frontend

```bash
streamlit run app.py
```

Open:

```text
http://localhost:8501
```

### FastAPI Backend

```bash
uvicorn api:app --reload
```

Open:

```text
http://localhost:8000/docs
```

---

## 🐳 Docker Setup

### Build Image

```bash
docker build -t ai-agent-fastapi .
```

### Run Container

```bash
docker run -p 8000:8000 --env-file .env ai-agent-fastapi
```

Access:

```text
http://localhost:8000/docs
```

---

## 🔮 Future Improvements

* LangGraph-based Multi-Agent Workflow
* MCP Integration
* Conversation Memory
* Multi-Tool Execution
* News Search Tool
* Research Assistant Tool
* Authentication & User Accounts
* Cloud Deployment

---

## 👨‍💻 Author

**Krish Rathod**

Built as a hands-on project to learn and implement:

* Generative AI
* LangChain Agents
* Tool Calling
* FastAPI
* Pydantic
* Docker
* AI Application Development
* REST API Development
