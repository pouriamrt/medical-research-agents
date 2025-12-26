# Research Assistant Team 🤖

A **multi-agent research assistant** built with [Agno](https://pypi.org/project/agno/) and powered by **OpenAI models**.  
This project coordinates a team of specialist AI agents—each with dedicated tools—to perform tasks such as knowledge base queries, SQL database operations, logical reasoning, PubMed searches, web searches, website crawling, YouTube analysis, GitHub exploration, Hacker News monitoring, email drafting, and general Q&A synthesis.  

The agents collaborate under a **Team Coordinator** that delegates tasks, manages memory, and synthesizes results into clear, well-formatted answers.

--- 

## 🚀 Features

### **Specialist Agents**

- 🧠 **KnowledgeAgent** – Queries a vector database knowledge base with hybrid search capabilities  
- 🗄️ **SQLAgent** – Executes SQL queries on PostgreSQL databases with schema introspection  
- 🔍 **ReasoningAgent** – Performs structured logical reasoning and step-by-step problem analysis  
- 📚 **PubmedAgent** – Searches and summarizes research papers from PubMed  
- 🌐 **InternetSearcher** – Web searches with DuckDuckGo  
- 🕸 **WebCrawler** – Extracts and summarizes website content  
- 📺 **YouTubeAnalyst** – Analyzes YouTube videos and captions  
- 📧 **EmailAssistant** – Drafts and sends professional emails via Resend  
- 💻 **GitHubResearcher** – Explores repositories, pull requests, and issues  
- 📰 **HackerNewsMonitor** – Tracks trending Hacker News stories  
- 🤝 **GeneralAssistant** – Synthesizes information and handles broad queries  

### **Team Coordinator**

- Delegates tasks intelligently to relevant agents based on query type  
- Synthesizes multi-agent outputs into a coherent final answer  
- Maintains **session memory** for contextual follow-ups  
- Enables agentic memory and user memories for persistent context  
- Handles retries with exponential backoff  
- Shares member interactions for collaborative problem-solving  

### **Streamlit UI**

- Chat interface for interacting with the assistant  
- Sidebar with debugging options (team memory & tool logs)  
- Session reset for fresh conversations  
- Real-time streaming responses  
- Session ID tracking  

---

## 📂 Project Structure

```
.
├── agents/
│   ├── __init__.py
│   ├── all_agents.py       # Defines all specialist agents
│   └── create_team.py      # Builds and configures the team
├── notebooks/
│   └── upload_to_db.ipynb  # Notebook for database operations
├── .gitignore
├── .python-version
├── LICENSE
├── main.py                 # Streamlit app entry point
├── pyproject.toml          # Dependencies and project metadata
├── README.md
└── uv.lock                 # Dependency lock file
```

---

## ⚙️ Installation

### 1. Clone the Repository
```bash
git clone <repository-url>
cd BHI_agents_team
```

### 2. Create a Virtual Environment
```bash
python -m venv .venv
source .venv/bin/activate   # Linux/Mac
.venv\Scripts\activate      # Windows
```

### 3. Install Dependencies
```bash
pip install -e .
```

**Key Dependencies:**
- [agno](https://pypi.org/project/agno/) (≥2.0.4) – Multi-agent framework  
- [streamlit](https://streamlit.io) (≥1.49.1) – Frontend for chat UI  
- [crawl4ai](https://pypi.org/project/crawl4ai/) (≥0.7.4) – Website crawling  
- [ddgs](https://pypi.org/project/ddgs/) (≥9.5.2) – DuckDuckGo search  
- [youtube-transcript-api](https://pypi.org/project/youtube-transcript-api/) (≥1.2.2) – Video transcript extraction  
- [resend](https://resend.com/) (≥2.13.1) – Email sending  
- [pygithub](https://pygithub.readthedocs.io/en/latest/) (≥2.8.1) – GitHub API  
- [hackernews](https://pypi.org/project/hackernews/) (≥2.0.0) – Hacker News API  
- [pgvector](https://pypi.org/project/pgvector/) (≥0.4.1) – Vector database support  
- [psycopg](https://pypi.org/project/psycopg/) (≥3.2.10) – PostgreSQL adapter  
- [sqlalchemy](https://pypi.org/project/sqlalchemy/) (≥2.0.43) – SQL toolkit  
- [python-dotenv](https://pypi.org/project/python-dotenv/) (≥1.1.1) – Environment variable management  
- [playwright](https://pypi.org/project/playwright/) (≥1.55.0) – Browser automation for crawling  

---

## 🔑 Environment Variables

Create a `.env` file in the root directory:

```env
# Required: OpenAI Configuration
OPENAI_API_KEY=your_openai_key
MODEL_NAME=gpt-4o  # or gpt-4-turbo, gpt-4, etc.

# Optional: Email Configuration (for EmailAssistant)
RESEND_API_KEY=your_resend_key
EMAIL_FROM=your_email@example.com
EMAIL_TO=default_recipient@example.com

# Optional: GitHub Configuration (for GitHubResearcher)
GITHUB_ACCESS_TOKEN=your_github_token

# Optional: Vector Database Configuration (for KnowledgeAgent)
PGVECTOR_URL=postgresql://user:password@host:port/dbname
PGVECTOR_TABLE=knowledge_table_name
PGVECTOR_CONTENTS_URL=postgresql://user:password@host:port/dbname
PGVECTOR_CONTENTS_TABLE=contents_table_name

# Optional: SQL Database Configuration (for SQLAgent)
SQL_DATABASE_URL=postgresql://user:password@host:port/dbname
```

**Note:** Only `OPENAI_API_KEY` and `MODEL_NAME` are required. Other variables are needed only if you plan to use the corresponding agent features.

---

## ▶️ Usage

### Run the Streamlit App
```bash
streamlit run main.py
```

The app will open in your default browser at `http://localhost:8501`.

### Example Queries

- **Knowledge Base Query:**  
  _"What information do you have about [topic]?"_ → Uses KnowledgeAgent  

- **SQL Database Query:**  
  _"Query the database for all users who signed up in the last month."_ → Uses SQLAgent  

- **Reasoning Query:**  
  _"Reason about the following question: 'What is the capital of France?'"_ → Uses ReasoningAgent  

- **PubMed Search:**  
  _"Search PubMed for recent papers on CRISPR."_ → Uses PubmedAgent (only when explicitly requested)  

- **Web Search:**  
  _"What are the latest AI breakthroughs?"_ → Uses InternetSearcher  

- **Crawl a Website:**  
  _"Crawl https://example.com and summarize the homepage."_ → Uses WebCrawler  

- **YouTube Analysis:**  
  _"Summarize this video: https://youtu.be/dQw4w9WgXcQ"_ → Uses YouTubeAnalyst  

- **Send Email:**  
  _"Draft an email to bob@example.com about our project."_ → Uses EmailAssistant  

- **GitHub Research:**  
  _"Find trending Python repositories this week."_ → Uses GitHubResearcher  

- **Hacker News Trends:**  
  _"What's trending on Hacker News today?"_ → Uses HackerNewsMonitor  

- **Memory Check:**  
  _"What was my first question to you?"_ → Tests memory persistence  

---

## 🧠 Memory & Debugging

### **Memory Features**

- **Session Memory**: Agents remember past interactions during a session  
- **Agentic Memory**: Coordinator maintains its own context between turns  
- **User Memories**: Persistent user-specific memories across sessions  
- **Chat History**: Last 3-5 interactions are shared with agents for context  

### **Debugging Tools**

The Streamlit sidebar provides several debugging options:

- **Show Team Memory Contents**: View the current memory state in a formatted display  
- **Show Tool Execution Logs**: See detailed logs of tool calls and agent interactions  
- **Session Info**: Display current session ID and model name  
- **Clear Chat & Reset Team**: Reset the session and start fresh  

---

## 🛠 Development Notes

- **Python Version**: 3.13+ (see `.python-version`)  
- **Dependency Management**: Uses `pyproject.toml` with `uv.lock` for reproducible builds  
- **Memory**: Session-based memory that persists during the Streamlit session but resets on app restart or manual reset  
- **Agent Coordination**: The team coordinator uses agentic state to make intelligent delegation decisions  
- **Error Handling**: Exponential backoff retry strategy for handling API rate limits  
- **Streaming**: Real-time response streaming for better user experience  

### **Agent Configuration**

- All agents use the same OpenAI model (configurable via `MODEL_NAME`)  
- Agents share an in-memory database for session persistence  
- History context is limited (3-5 runs) to manage token usage  
- Markdown formatting is enabled for all agents  
- Tool execution logs can be filtered from the main response  

---

## 📜 License

MIT License – Copyright (c) 2025 Pouria Mortezaagha

Feel free to use, modify, and distribute.  
