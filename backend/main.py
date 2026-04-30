from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Dict
from schemas import Product, CartItem, BillingBreakdown, Category, LoginRequest, AuthToken, Order, OrderCreate
from data import MOCK_PRODUCTS, UPSELL_RULES, USERS
import base64
from datetime import datetime
import uuid

MOCK_ORDERS: List[Order] = []


app = FastAPI(title="Freshopia API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/products", response_model=List[Product])
async def get_products(category: str = None):
    if category:
        return [p for p in MOCK_PRODUCTS if p.category == category]
    return MOCK_PRODUCTS

@app.post("/billing", response_model=BillingBreakdown)
async def calculate_billing(cart: List[CartItem]):
    item_total = 0.0
    for item in cart:
        product = next((p for p in MOCK_PRODUCTS if p.id == item.product_id), None)
        if product:
            item_total += product.price * item.quantity
    
    gst = item_total * 0.05
    delivery_fee = 25.0 if item_total < 500 else 0.0
    handling_fee = 5.0
    
    grand_total = item_total + gst + delivery_fee + handling_fee
    
    return BillingBreakdown(
        item_total=item_total,
        gst=gst,
        delivery_fee=delivery_fee,
        handling_fee=handling_fee,
        grand_total=grand_total
    )

@app.post("/upsell", response_model=List[Product])
async def get_upsell_suggestions(cart: List[CartItem]):
    suggested_ids = set()
    for item in cart:
        product = next((p for p in MOCK_PRODUCTS if p.id == item.product_id), None)
        if product and product.category in UPSELL_RULES:
            suggested_ids.update(UPSELL_RULES[product.category])
    
    # Filter out items already in cart
    cart_ids = {item.product_id for item in cart}
    final_ids = suggested_ids - cart_ids
    
    return [p for p in MOCK_PRODUCTS if p.id in final_ids][:3]

@app.post("/auth/register", response_model=AuthToken)
async def register(request: LoginRequest):
    if request.username in USERS:
        raise HTTPException(status_code=400, detail="User already exists")
    USERS[request.username] = request.password
    # Mock token (base64 of username)
    token = base64.b64encode(request.username.encode()).decode()
    return AuthToken(token=token)

@app.post("/auth/login", response_model=AuthToken)
async def login(request: LoginRequest):
    # Simple in-memory authentication
    stored_password = USERS.get(request.username)
    if not stored_password or stored_password != request.password:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    # Mock token (base64 of username)
    token = base64.b64encode(request.username.encode()).decode()
    return AuthToken(token=token)

def get_current_user(token: str) -> str:
    try:
        username = base64.b64decode(token.encode()).decode()
        if username in USERS:
            return username
    except:
        pass
    raise HTTPException(status_code=401, detail="Invalid token")

@app.post("/orders", response_model=Order)
async def create_order(order_data: OrderCreate, token: str):
    username = get_current_user(token)
    new_order = Order(
        id=str(uuid.uuid4())[:8],
        username=username,
        items=order_data.items,
        address=order_data.address,
        payment_method=order_data.payment_method,
        total=order_data.total,
        created_at=datetime.now().strftime("%Y-%m-%d %H:%M")
    )
    MOCK_ORDERS.append(new_order)
    return new_order

@app.get("/orders", response_model=List[Order])
async def get_orders(token: str):
    username = get_current_user(token)
    return [o for o in MOCK_ORDERS if o.username == username]

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
