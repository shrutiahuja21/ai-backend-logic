from typing import List, Optional
from pydantic import BaseModel
from datetime import datetime

class StockLevelBase(BaseModel):
    quantity: Optional[int] = 0
    last_updated: Optional[datetime] = None

class StockLevel(StockLevelBase):
    id: int
    sku_id: int
    warehouse_id: int

    class Config:
        from_attributes = True

class ReorderAlertBase(BaseModel):
    threshold: Optional[int] = None
    is_active: Optional[bool] = True

class ReorderAlert(ReorderAlertBase):
    id: int
    sku_id: int
    created_at: datetime

    class Config:
        from_attributes = True

class SKUBase(BaseModel):
    code: Optional[str] = None
    name: Optional[str] = None
    description: Optional[str] = None
    category: Optional[str] = None
    unit_price: Optional[float] = None

class SKUCreate(SKUBase):
    code: str
    name: str

class SKURead(SKUBase):
    id: int
    stock_levels: List[StockLevel] = []
    reorder_alerts: List[ReorderAlert] = []

    class Config:
        from_attributes = True

class StockAlert(BaseModel):
    sku_code: str
    current_stock: int
    threshold: int
    warehouse_name: str
