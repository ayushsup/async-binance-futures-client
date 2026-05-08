from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import os
from dotenv import load_dotenv

from bot.client import BinanceAsyncClient
from bot.schemas import OrderRequest, AgentResponse

load_dotenv()
app = FastAPI(title="Primetrade Agent API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/api/place-order", response_model=AgentResponse)
async def place_order(order: OrderRequest):
    reasoning_log = []
    reasoning_log.append("Received tool call: place_order.")
    reasoning_log.append(f"Validating JSON Schema for {order.side} {order.quantity} {order.symbol}...")
    
    # Logic building parameters based on type
    params = {
        "symbol": order.symbol,
        "side": order.side,
        "type": order.order_type,
        "quantity": order.quantity
    }
    
    if order.order_type == "LIMIT":
        if not order.price:
            raise HTTPException(status_code=400, detail="LIMIT orders require a price.")
        params["price"] = order.price
        params["timeInForce"] = "GTC"
    
    reasoning_log.append("Schema and Safety Guardrails passed.")
    reasoning_log.append("Generating HMAC-SHA256 signature and executing Async REST call...")

    api_key = os.getenv("BINANCE_TESTNET_API_KEY")
    api_secret = os.getenv("BINANCE_TESTNET_API_SECRET")
    client = BinanceAsyncClient(api_key, api_secret)

    try:
        result = await client.post_order(params)
        reasoning_log.append(f"Success! OrderID {result.get('orderId')} confirmed.")
        return AgentResponse(
            status="success",
            message="Order executed successfully",
            order_details=result,
            reasoning_log=reasoning_log
        )
    except Exception as e:
        reasoning_log.append(f"Execution Failed: {str(e)}")
        raise HTTPException(status_code=400, detail={"msg": str(e), "logs": reasoning_log})
    
if __name__ == "__main__":
    import uvicorn
    # Using "main:app" with reload=True makes the server auto-restart when you save changes
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)