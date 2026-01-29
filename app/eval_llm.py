from langchain_community.chat_models import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableSequence

# Simple LLM for evaluation (NO tools, NO ReAct)
llm = ChatOllama(
    model="mistral",
    temperature=0
)

prompt = PromptTemplate.from_template(
    """Answer the following question clearly and concisely.
If the answer is unknown, say you do not know.

Question: {question}
Answer:"""
)

eval_chain = RunnableSequence(prompt | llm)


def run_eval_llm(question: str) -> str:
    return eval_chain.invoke({"question": question}).content
