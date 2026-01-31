# Grand Debate: Real Madrid vs Benfica

This project is a multi-agent debate application where a die-hard Real Madrid fan and a provocative FC Benfica fan engage in heated, high-stakes **trash-talking in Chinese** (使用中文) over controversial football topics.

![UI Screenshot](ui_screenshot.png)

## Overview

The application features two AI agents with distinct personalities:
- **Real Madrid Fan (Gemini)**: Stubborn, passionate, and prone to making excuses for losses. Powered by `gemini-2.5-flash`.
- **Benfica Fan (GPT-4o)**: Provocative, witty, and jubilant about their recent victory over Real Madrid. Powered by `gpt-4o` via `lite-llm`.

The fans interact in real-time using **Google ADK (Agent Development Kit)**, and the debate is streamed to a modern web interface.

## Key Features

- **Multi-Agent Trash-Talking**: High-quality, bilingual-enabled (Chinese primary) debate between different LLMs (Gemini and GPT-4o), featuring authentic fan passion and insults.
- **Tool Usage**: Both agents have access to `google_search` to find stats and match details to support their arguments.
- **Real-time Streaming**: Debates are streamed as Server-Sent Events (SSE) for a dynamic experience.
- **Modern Web UI**: A sleek, responsive interface built with vanilla HTML/CSS and JavaScript.

## Tech Stack

- **Backend**: FastAPI, Google ADK, LiteLLM.
- **Frontend**: Vanilla HTML/CSS, JavaScript (SSE).
- **Package Manager**: [uv](https://github.com/astral-sh/uv).
- **LLMs**: Gemini 2.5 Flash, GPT-4o.

## Setup and Running

1. **Install Dependencies**:
   ```bash
   uv sync
   ```

2. **Environment Variables**:
   Create a `.env` file from the `.env.template` and add your API keys:
   ```bash
   GOOGLE_API_KEY=your_google_api_key
   OPENAI_API_KEY=your_openai_api_key
   ```

3. **Run the Application**:
   ```bash
   uv run python main.py
   ```

4. **Access the UI**:
   Open your browser and navigate to `http://localhost:8000`.
