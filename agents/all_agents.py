from agno.models.openai import OpenAIChat
from agno.agent import Agent
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.crawl4ai import Crawl4aiTools
from agno.tools.youtube import YouTubeTools
from agno.tools.resend import ResendTools
from agno.tools.github import GithubTools
from agno.tools.hackernews import HackerNewsTools
from agno.db.in_memory import InMemoryDb
from agno.knowledge.knowledge import Knowledge
from agno.vectordb.pgvector import PgVector, SearchType
from agno.db.postgres import PostgresDb
from agno.tools.postgres import PostgresTools
from agno.tools.pubmed import PubmedTools
from agno.knowledge.embedder.openai import OpenAIEmbedder
from agno.tools.reasoning import ReasoningTools
from urllib.parse import urlparse, unquote

import os
from dotenv import load_dotenv
load_dotenv(override=True)

RESEND_API_KEY = os.getenv("RESEND_API_KEY")
EMAIL_FROM = os.getenv("EMAIL_FROM")
EMAIL_TO = os.getenv("EMAIL_TO")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
GITHUB_ACCESS_TOKEN = os.getenv("GITHUB_ACCESS_TOKEN")
MODEL_NAME = os.getenv("MODEL_NAME")

model = OpenAIChat(id=MODEL_NAME, api_key=OPENAI_API_KEY)
db = InMemoryDb()

# Reasoning Agent
reasoning_agent = Agent(
    name="ReasoningAgent",
    model=model,
    db=db,
    instructions=[
        "You are a logical reasoning assistant that breaks down complex problems",
        "Use step-by-step thinking to analyze situations thoroughly",
        "Apply structured reasoning to reach well-founded conclusions",
        "Show your reasoning process clearly to help users understand your logic",
    ],
    tools=[ReasoningTools()],
    markdown=True,
    exponential_backoff=True,
    # debug_mode=True,
    read_chat_history=True,
    add_history_to_context=True,
    num_history_runs=3,
)

# Pubmed Agent
pubmed_agent = Agent(
    name="PubmedAgent",
    model=model,
    db=db,
    tools=[PubmedTools()],
    description="Uses pubmed to answer questions.",
    instructions=[
        "Use pubmed to answer questions.",
        "Summarize key points and include the source URL.",
        "If the question is not in the pubmed, say so and ask the user to provide more information.",
        "If the question is not clear, ask the user to provide more information.",
        "Make the response nice and beautifully formatted as well with sections and inline citations."
    ],
    expected_output="Answer the question comprehensively based on the context provided with citations and references. If the information is not available, say 'I don't know'.",
    markdown=True,
    exponential_backoff=True,
    # debug_mode=True,
    read_chat_history=True,
    add_history_to_context=True,
    num_history_runs=3,
)

# Knowledge Agent DB
PGVECTOR_URL = os.getenv("PGVECTOR_URL")
PGVECTOR_TABLE = os.getenv("PGVECTOR_TABLE")
PGVECTOR_CONTENTS_URL = os.getenv("PGVECTOR_CONTENTS_URL")
PGVECTOR_CONTENTS_TABLE = os.getenv("PGVECTOR_CONTENTS_TABLE")

model = OpenAIChat(id=MODEL_NAME, api_key=OPENAI_API_KEY)

contents_db = PostgresDb(
    db_url=PGVECTOR_CONTENTS_URL,
    knowledge_table=PGVECTOR_CONTENTS_TABLE
)

embedder = OpenAIEmbedder(id="text-embedding-3-small", api_key=OPENAI_API_KEY)
vector_db=PgVector(table_name=PGVECTOR_TABLE, db_url=PGVECTOR_URL, search_type=SearchType.hybrid, 
                       embedder=embedder)


knowledge_base = Knowledge(
    vector_db=vector_db,
    contents_db=contents_db
)

# Knowledge Agent
knowledge_agent = Agent(
    name="KnowledgeAgent",
    model=model,
    knowledge=knowledge_base,
    db=db,
    description="Uses knowledge base to answer questions.",
    instructions=[
        "Answer questions comprehensively based on the knowledge base.",
        "Summarize key points and include the source URL.",
        "If the question is not in the knowledge base, say so and ask the user to provide more information.",
        "If the question is not clear, ask the user to provide more information.",
        "Make the response nice and beautifully formatted as well with sections and inline citations."
    ],
    expected_output="Answer the question comprehensively based on the context provided with citations and references. If the information is not available, say 'I don't know'.",
    add_history_to_context=True,
    num_history_runs=3,
    read_chat_history=True,
    markdown=True,
    add_knowledge_to_context=True,
    search_knowledge=True,
    enable_agentic_knowledge_filters=True,
    exponential_backoff=True,
    # debug_mode=True,
)


# SQL DB
PGVECTOR_SQL_URL = os.getenv("SQL_DATABASE_URL")
normalized = PGVECTOR_SQL_URL.replace("postgresql+psycopg://", "postgresql://")

u = urlparse(normalized)
postgres_tools = PostgresTools(
    host=u.hostname,
    port=u.port or 5432,
    db_name=u.path.lstrip("/"),
    user=unquote(u.username or ""),
    password=unquote(u.password or "")
)

# SQL Agent
sql_agent = Agent(
    model=model,
    db=db,
    tools=[postgres_tools],
    description="Use the postgres database to answer questions.",
    instructions=[
        "Use the postgres database to answer questions.", 
        "Always check the database schema and first 2 rows of each table to decide which tables to use before running the query.",
        "If you encounter an error, try to fix it by checking the database schema and the first 2 rows of each table.",
        "If the question is not clear, ask the user to provide more information."
    ],
    expected_output="Answer the question comprehensively. If the information is not available, say 'I don't know'.",
    add_history_to_context=True,
    num_history_runs=3,
    read_chat_history=True,
    markdown=True,
    exponential_backoff=True,
    # debug_mode=True,
)


# Search Agent
search_agent = Agent(
    name="InternetSearcher",
    model=model,
    db=db,
    tools=[DuckDuckGoTools(all=True)],
    add_history_to_context=True,
    num_history_runs=3,  # limit history passed to this agent
    description="Expert at finding information online.",
    instructions=[
        "Use duckduckgo_search for web queries.",
        "Cite sources with URLs in responses.",
        "Focus on recent, reliable information."
    ],
    add_datetime_to_context=True,  # adds current date/time context
    markdown=True,
    exponential_backoff=True  # retry strategy to handle rate limits
)

# Crawler Agent
crawler_agent = Agent(
    name="WebCrawler",
    model=model,
    db=db,
    tools=[Crawl4aiTools(max_length=None)],  # no content length limit
    add_history_to_context=True,
    num_history_runs=3,
    description="Extracts content from specific websites.",
    instructions=[
        "Use web_crawler to extract content from provided URLs.",
        "Summarize key points and include the source URL."
    ],
    markdown=True,
    exponential_backoff=True
)


# YouTube Agent
youtube_agent = Agent(
    name="YouTubeAnalyst",
    model=model,
    db=db,
    tools=[YouTubeTools()],
    add_history_to_context=True,
    num_history_runs=3,
    description="Analyzes YouTube videos.",
    instructions=[
        "Extract captions and metadata for provided YouTube URLs.",
        "Summarize key points and include the video URL."
    ],
    markdown=True,
    exponential_backoff=True
)


# Email Agent
email_agent = Agent(
    name="EmailAssistant",
    model=model,
    db=db,
    tools=[ResendTools(from_email=EMAIL_FROM, api_key=RESEND_API_KEY)],
    add_history_to_context=True,
    num_history_runs=3,
    description="Sends emails professionally.",
    instructions=[
        "Send professional emails based on context or user request.",
        f"Default recipient is {EMAIL_TO}, but use the recipient specified in the query if provided.",
        "Include any relevant links or references in the email.",
        "Maintain a courteous and professional tone."
    ],
    markdown=True,
    exponential_backoff=True
)

# GitHub Agent
github_agent = Agent(
    name="GitHubResearcher",
    model=model,
    db=db,
    tools=[GithubTools(access_token=GITHUB_ACCESS_TOKEN)],
    add_history_to_context=True,
    num_history_runs=3,
    description="Explores GitHub repositories and issues.",
    instructions=[
        "Search repositories or list pull requests based on the user query.",
        "Provide repository links and summarize findings."
    ],
    markdown=True,
    exponential_backoff=True,
    add_datetime_to_context=True  # include time for up-to-date queries
)

# HackerNews Agent
hackernews_agent = Agent(
    name="HackerNewsMonitor",
    model=model,
    db=db,
    tools=[HackerNewsTools()],
    add_history_to_context=True,
    num_history_runs=3,
    description="Tracks Hacker News trends.",
    instructions=[
        "Fetch top stories using get_top_hackernews_stories.",
        "Summarize the story discussions and include URLs."
    ],
    markdown=True,
    exponential_backoff=True,
    add_datetime_to_context=True
)

# General Agent
general_agent = Agent(
    name="GeneralAssistant",
    model=model,
    db=db,
    add_history_to_context=True,
    num_history_runs=5,  # give it a bit more history for broader context
    description="Handles general queries and synthesizes info from specialists.",
    instructions=[
        "Answer general questions or combine inputs from specialist agents.",
        "If specialists provide info, synthesize it into a clear answer.",
        "If a query doesn't fit other specialists, attempt to answer directly.",
        "Maintain a professional and clear tone.",
        "Make the response beautifully formatted as well with sections and inline citations."
    ],
    markdown=True,
    exponential_backoff=True
)

