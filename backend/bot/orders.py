from bot.client import BinanceFuturesTestnetClient
from bot.logging_config import logger

def execute_order(client: BinanceFuturesTestnetClient, symbol: str, side: str, order_type: str, quantity: float, price: float = None, stop_price: float = None):
    """Structures the parameters and executes the order via the client layer."""
    
    params = {
        "symbol": symbol.upper(),
        "side": side.upper(),
        "type": order_type.upper(),
        "quantity": quantity
    }

    if order_type.upper() == "LIMIT":
        params["price"] = price
        params["timeInForce"] = "GTC" # Good Till Cancelled
        
    elif order_type.upper() == "STOP":
        params["price"] = price
        params["stopPrice"] = stop_price
        params["timeInForce"] = "GTC"

    logger.info(f"Preparing to place {order_type} {side} order for {quantity} {symbol}...")
    
    try:
        response = client.post_order(params)
        
        # Clean Output Parsing
        order_id = response.get("orderId")
        status = response.get("status")
        executed_qty = response.get("executedQty", 0)
        avg_price = response.get("avgPrice", "0.0")
        
        logger.info("✅ Order executed successfully!")
        logger.info(f"Details -> OrderID: {order_id} | Status: {status} | Executed Qty: {executed_qty} | Avg Price: {avg_price}")
        return response
        
    except Exception as e:
        logger.error(f"❌ Failed to place order: {str(e)}")
        return None