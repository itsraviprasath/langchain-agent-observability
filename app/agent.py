# ===============================
# Environment (LangFuse only)
# ===============================
from dotenv import load_dotenv
import os

load_dotenv(dotenv_path=".env")


# ===============================
# LLM (Ollama + Mistral)
# ===============================
from langchain_community.chat_models import ChatOllama

llm = ChatOllama(
    model="mistral",
    temperature=0
)


# ===============================
# Tools
# ===============================
from langchain_classic.agents import Tool
from app.tools import search_tool

tools = [
    Tool(
        name="Search",
        func=lambda q: search_tool(q),
        description=(
            "Use this tool to look up definitions or explanations. "
            "Input MUST be a plain text string. "
            "Example Action Input: RAG definition"
        ),
    )
]


# ===============================
# ReAct Prompt (STRICT + CONTRACT-COMPLIANT)
# ===============================
from langchain_core.prompts import PromptTemplate

prompt = PromptTemplate.from_template(
    """You are a strict ReAct agent.

You MUST follow the format EXACTLY.
You are NOT allowed to invent tools or arguments.
You may ONLY use the tools listed below.

TOOLS:
{tools}

You may ONLY choose an action from:
{tool_names}

The Search tool accepts ONLY a plain text string.

CORRECT:
Action: Search
Action Input: RAG definition

INCORRECT:
Action: Search(query="RAG")

FORMAT:

Question: the input question
Thought: your reasoning
Action: one of [{tool_names}]
Action Input: <plain text>
Observation: the result
... (repeat if needed)
Thought: I now know the final answer
Final Answer: the final answer

If no tool is needed, go directly to Final Answer.

Question: {input}
Thought:
{agent_scratchpad}"""
)


# ===============================
# Agent + Executor
# ===============================
from langchain_classic.agents import AgentExecutor, create_react_agent
from langfuse.callback import CallbackHandler

agent = create_react_agent(
    llm=llm,
    tools=tools,
    prompt=prompt
)

langfuse_handler = CallbackHandler()

agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,
    callbacks=[langfuse_handler],
    handle_parsing_errors=True,  # REQUIRED for local LLMs
)


# ===============================
# Public API
# ===============================
def run_agent(query: str) -> str:
    result = agent_executor.invoke({"input": query})
    return result["output"]


def run_agent_no_tools(query: str) -> str:
    """
    Used ONLY for evaluation.
    Disables tools to avoid ReAct parsing instability.
    """
    result = agent_executor.invoke(
        {"input": query},
        config={"configurable": {"disable_tools": True}}
    )
    return result["output"]
