from pydantic import BaseModel, Field
from typing import List, Optional

class LoginRequest(BaseModel):
    username: str
    password: str

class AuthToken(BaseModel):
    token: str
from enum import Enum

class Category(str, Enum):
    FRUITS_VEGGIES = "Fruits & Vegetables"
    DRINKS_COLD_BREW = "Drinks & Cold Brews"
    FRUITS_NUTS = "Fruits & Nuts"
    SPICES_MASALAS = "Spices & Masalas"
    REGIONAL_CLASSICS = "Regional Classics"
    POOJA_ESSENTIALS = "Pooja Essentials"

class Product(BaseModel):
    id: str
    name: str
    category: Category
    price: float
    unit: str
    image: str
    freshness_metadata: Optional[str] = None
    description: str

class CartItem(BaseModel):
    product_id: str
    quantity: int

class BillingBreakdown(BaseModel):
    item_total: float
    gst: float
    delivery_fee: float = 25.0
    handling_fee: float = 5.0
    grand_total: float

class OrderCreate(BaseModel):
    items: List[CartItem]
    address: str
    payment_method: str
    total: float

class Order(BaseModel):
    id: str
    username: str
    items: List[CartItem]
    address: str
    payment_method: str
    total: float
    status: str = "Processing"
    created_at: str
