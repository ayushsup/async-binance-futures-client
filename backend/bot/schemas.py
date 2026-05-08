from pydantic import BaseModel, Field, field_validator
from typing import Optional, List

class OrderRequest(BaseModel):
    symbol: str = Field(..., description="Trading pair symbol (e.g., BTCUSDT)")
    side: str = Field(..., pattern="^(BUY|SELL)$")
    order_type: str = Field(..., pattern="^(MARKET|LIMIT|STOP)$")
    quantity: float = Field(..., gt=0, description="Must be greater than 0")
    price: Optional[float] = Field(None, gt=0)
    stop_price: Optional[float] = Field(None, gt=0)

    @field_validator('quantity')
    def check_max_quantity(cls, v):
        if v > 10.0: # Safety Guardrail: Max 10 BTC per order
            raise ValueError("Safety Guardrail Triggered: Quantity exceeds maximum allowed limit (10).")
        return v

class AgentResponse(BaseModel):
    status: str
    message: str
    order_details: Optional[dict] = None
    reasoning_log: List[str]