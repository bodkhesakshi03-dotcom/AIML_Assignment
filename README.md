# LangChain & Multi-Model LLM Assignment

A comprehensive Python project demonstrating basic to advanced implementations of Large Language Models (LLMs) using **LangChain**, **Groq** (`llama-3.1-8b-instant`), and **Mistral AI** (`mistral-small-2603`).

---

## 📌 Project Overview

This repository contains step-by-step implementations covering environment management, LLM parameters, multi-model comparisons, temperature experiments, structured prompts, and an interactive multi-model CLI assistant.

---

## 📂 File Structure & Descriptions

| File Name | Description |
| :--- | :--- |
| **`q2_env_check.py`** | Environment variable setup and API key verification. |
| **`q3_groq_basic.py`** | Basic LLM invocation using the Groq API. |
| **`q4_parameters.py`** | Controlling output parameters (`temperature=0.2`, `max_tokens=50`). |
| **`q5_mistral.py`** | Basic LLM invocation using the Mistral AI API. |
| **`q6_compare.py`** | Direct comparison of responses from Groq and Mistral models. |
| **`q7_temperature.py`** | Temperature variation experiment (0.1, 0.7, 1.2) for creative generation. |
| **`q8_chat_loop.py`** | Interactive CLI-based chatbot loop. |
| **`q9_structured_prompt.py`** | Prompt templating for structured outputs (Definition, Key Points, Example). |
| **`q10_mini_project.py`** | Interactive Multi-Model Assistant CLI project with error handling. |

---

## 🛠️ Tech Stack

* **Language:** Python 3.10+
* **Framework:** LangChain (`langchain-core`, `langchain-groq`, `langchain-mistralai`)
* **Package Manager:** `uv`
* **Environment Management:** `python-dotenv`

---

## ⚙️ Setup and Installation

### 1. Clone the Repository
```bash
git clone [https://github.com/your-username/your-repo-name.git](https://github.com/your-username/your-repo-name.git)
cd your-repo-name



🚀 How to Run
Run any individual question script directly via the terminal:

# Example: Run the Environment Check
python q2_env_check.py

# Example: Run the Temperature Experiment
python q7_temperature.py

# Example: Run the Multi-Model Mini Project
python q10_mini_project.py
