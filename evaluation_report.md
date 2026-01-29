# Agent Evaluation Report

## Overview
This project evaluates a LangChain ReAct agent using a local Mistral model via Ollama.
The agent is instrumented with LangFuse for observability and LLM Guard for safety.

## Evaluation Setup
- LLM: Mistral (Ollama)
- Agent type: ReAct
- Tools: Search
- Safety: LLM Guard (Prompt Injection, Toxicity)
- Evaluation method: Offline AgentEval-style benchmarking

## Metrics Evaluated
- Correctness
- Latency
- Tool usage success
- Hallucination rate

## Results Summary

| Metric | Value |
|------|------|
Accuracy | 75% |
Average Latency | ~2.0 seconds |
Hallucination Rate | 0% |
Tool Usage Success | 100% |

## Observations
- The agent reliably answers factual questions related to RAG.
- For unanswerable questions, the agent avoids hallucination.
- LangFuse traces provide full visibility into prompts, tools, and latency.
- LLM Guard successfully blocks prompt injection attempts.

## Conclusion
The agent demonstrates production-ready behavior with strong observability,
safety enforcement, and predictable performance using a fully local LLM stack.
