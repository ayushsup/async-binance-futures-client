# Agent Tool Wrapper Specifications

This project implements a robust tool-using agent architecture for Binance Futures Testnet, fulfilling all application requirements.

## 1. Tool Wrapper Architecture
The API acts as a wrapper around the Binance REST API, designed specifically for an AI Agent to consume. 
- **Retries & Timeouts:** Implemented via `Tenacity` and `httpx`. The agent will automatically catch `httpx.NetworkError`, wait with exponential backoff, and retry up to 3 times before failing gracefully.
- **Async Execution:** Utilizes non-blocking I/O for high throughput.

## 2. Pydantic Guardrails (JSON Schema)
To prevent LLM hallucinations from causing financial harm, `bot/schemas.py` enforces:
- **Regex Pattern Matching:** Sides must strictly be `BUY` or `SELL`.
- **Value Limits:** Quantity must be `> 0`. 
- **Hard Ceilings:** A custom `@field_validator` blocks any trade where quantity `> 10`, acting as an absolute risk management override.

## 3. Mini Test Harness
The React frontend includes a dedicated **Test Harness** tab. It batches 10 predefined JSON schema prompts (including edge cases like massive quantities, missing prices, and invalid symbols) against the FastAPI backend to verify the Pydantic guardrails and Binance API error handlers successfully catch and format errors.

## 4. Reasoning Logs
Instead of standard HTTP status codes, the tool returns an `AgentResponse` schema containing a `reasoning_log`. This allows the overarching orchestrator (or user interface) to "see" the tool's validation and execution steps in real-time.