def validate_inputs(symbol: str, side: str, order_type: str, quantity: float, price: float = None, stop_price: float = None):
    """Validates CLI inputs before sending to the API."""
    
    valid_sides = ["BUY", "SELL"]
    valid_types = ["MARKET", "LIMIT", "STOP"]

    if not symbol.isalnum():
        raise ValueError("Invalid symbol format. Use alphanumeric characters only (e.g., BTCUSDT).")

    if side.upper() not in valid_sides:
        raise ValueError(f"Invalid side. Must be one of {valid_sides}.")

    if order_type.upper() not in valid_types:
        raise ValueError(f"Invalid order type. Must be one of {valid_types}.")

    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero.")

    if order_type.upper() == "LIMIT" and (price is None or price <= 0):
        raise ValueError("A valid price (>0) is required for LIMIT orders.")

    if order_type.upper() == "STOP" and (stop_price is None or stop_price <= 0 or price is None or price <= 0):
        raise ValueError("Both price and stop-price are required for STOP orders.")