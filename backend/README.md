# Binance Futures Testnet Trading Bot

A streamlined, robust Python application to execute Market, Limit, and Stop orders on the Binance Futures Testnet (USDT-M). Built with raw REST API calls (`requests`) to demonstrate direct API handling, signature generation, and structured architectural patterns.

## Features
- **Zero Heavy Dependencies**: Uses `requests` and HMAC SHA-256 for direct API integration instead of wrapping SDKs.
- **Three Order Types**: Supports MARKET, LIMIT, and STOP (Bonus Requirement).
- **Clean Architecture**: Separation of concerns across validation, client, order logic, and CLI layers.
- **Robust Error Handling**: Distinct trapping for validation errors, HTTP errors, and Network timeouts.
- **Dual Logging**: Outputs formatted logs to both console and `trading_bot.log`.

## Setup Instructions

1. **Clone and Setup Virtual Environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt