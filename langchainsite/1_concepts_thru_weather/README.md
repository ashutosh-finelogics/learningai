# Agent Weather Project

This project demonstrates three approaches to solving the same problem:

1. Rule-based program
2. LLM-based agent without frameworks
3. LLM-based agent using LangChain

## What is an LLM?

A Large Language Model (LLM) is a neural network trained on large text datasets to predict and generate human-like language.

LLMs are good at:
- Understanding vague language
- Inferring intent
- Planning steps dynamically

## Why use an LLM?

Traditional programs require fixed rules:
if x then y.

LLMs allow:
- Natural language input
- Flexible reasoning
- Dynamic workflows

## What is an Agent?

An agent is a system that:
- Receives a goal
- Plans actions
- Executes tools
- Observes results
- Iterates until done

LLM = planner  
Tools = actions  
Runtime = executor

## Program comparison

| Program | Intelligence | Flexibility | Complexity |
|--------|-------------|-------------|------------|
| rule_based.py | None | Low | Low |
| llm_agent.py | Medium | High | Medium |
| langchain_agent.py | High | High | Low |

## How to run

Install dependencies:

pip install requests geocoder openai langchain

Set environment:

export OPENAI_API_KEY=your_key

Run:

python rule_based.py
python llm_agent.py
python langchain_agent.py

Type "exit" to quit langchain version.

## Purpose

This project is meant for learning and teaching:
- What agents are
- Why LLMs matter
- Why frameworks exist

Feel free to extend it.
